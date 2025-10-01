import os
from typing import List, Dict, Optional
from langchain.text_splitter import RecursiveCharacterTextSplitter
from langchain_community.vectorstores import FAISS
from langchain.schema import Document
from langchain_groq import ChatGroq
from langchain.chains import ConversationalRetrievalChain
from langchain.memory import ConversationBufferMemory
from langchain.prompts import PromptTemplate
from langgraph.graph import StateGraph, END
from typing_extensions import TypedDict
import requests
import numpy as np
import sys

class GraphState(TypedDict):
    """State for LangGraph workflow"""
    query: str
    context: List[str]
    response: str
    chat_history: List[tuple]

# class HuggingFaceEmbeddings:
#     """Custom HuggingFace embeddings using sentence-transformers"""
    
#     def __init__(self, hf_token: str, model_name: str = "sentence-transformers/all-MiniLM-L6-v2"):
#         self.hf_token = hf_token
#         self.model_name = model_name
#         self.api_url = f"https://api-inference.huggingface.co/pipeline/feature-extraction/{model_name}"
#         self.headers = {"Authorization": f"Bearer {hf_token}"}
#         self.embedding_size = 384  # all-MiniLM-L6-v2 produces 384-dim embeddings
    
#     def embed_documents(self, texts: List[str]) -> List[List[float]]:
#         """Embed a list of documents"""
#         embeddings = []
#         for text in texts:
#             # Truncate long texts to avoid API issues
#             truncated_text = text[:1000] if len(text) > 1000 else text
#             embedding = self._get_embedding(truncated_text)
#             embeddings.append(embedding)
#         return embeddings
    
#     def embed_query(self, text: str) -> List[float]:
#         """Embed a single query"""
#         truncated_text = text[:1000] if len(text) > 1000 else text
#         return self._get_embedding(truncated_text)
    
#     def _get_embedding(self, text: str) -> List[float]:
#         """Get embedding from HuggingFace API"""
#         try:
#             response = requests.post(
#                 self.api_url,
#                 headers=self.headers,
#                 json={"inputs": text, "options": {"wait_for_model": True}},
#                 timeout=30
#             )
#             response.raise_for_status()
            
#             # The API returns embeddings in different formats
#             result = response.json()
            
#             # Handle different response formats
#             if isinstance(result, list):
#                 if len(result) > 0 and isinstance(result[0], list):
#                     # Format: [[embedding]]
#                     return result[0]
#                 else:
#                     # Format: [embedding]
#                     return result
#             else:
#                 raise ValueError(f"Unexpected response format: {type(result)}")
                
#         except Exception as e:
#             print(f"Error getting embedding: {str(e)}")
#             # Return a default zero embedding vector
#             return [0.0] * self.embedding_size

from typing import List
from sentence_transformers import SentenceTransformer
import os
from langchain_core.embeddings import Embeddings

class HuggingFaceEmbeddings(Embeddings):
    """Custom HuggingFace embeddings using sentence-transformers (local)."""
    
    def __init__(self, hf_token: str, model_name: str = "sentence-transformers/all-MiniLM-L6-v2"):
        self.hf_token = hf_token
        self.model_name = model_name
        # Keep old vars for compatibility
        self.api_url = None  
        self.headers = {"Authorization": f"Bearer {hf_token}"} if hf_token else {}
        
        # Load model locally
        os.environ["HUGGINGFACE_HUB_TOKEN"] = hf_token
        self.model = SentenceTransformer(model_name, use_auth_token=hf_token if hf_token else None)
        self.embedding_size = self.model.get_sentence_embedding_dimension()
    
    def embed_documents(self, texts: List[str]) -> List[List[float]]:
        """Embed a list of documents"""
        return self.model.encode(texts, convert_to_numpy=True).tolist()
    
    def embed_query(self, text: str) -> List[float]:
        """Embed a single query"""
        return self.model.encode([text], convert_to_numpy=True)[0].tolist()
    
    def __call__(self, text: str) -> List[float]:
        """Allow object to be called directly"""
        return self.embed_query(text)






class RAGEngine:
    """RAG Engine using LangChain, LangGraph, Groq, and HuggingFace"""
    
    def __init__(self, groq_api_key: str, hf_token: str):
        self.groq_api_key = groq_api_key
        self.hf_token = hf_token
        
        # Initialize LLM
        self.llm = ChatGroq(
            groq_api_key=groq_api_key,
            model_name="openai/gpt-oss-120b",
            temperature=0.7
        )
        
        # Initialize embeddings
        self.embeddings = HuggingFaceEmbeddings(hf_token)
        
        # Initialize memory
        self.memory = ConversationBufferMemory(
            memory_key="chat_history",
            return_messages=True,
            output_key="answer"
        )
        
        self.vector_store = None
        self.qa_chain = None
        
        # Initialize LangGraph workflow
        self.workflow = self._create_workflow()
    
    def _create_workflow(self) -> StateGraph:
        """Create LangGraph workflow for RAG"""
        workflow = StateGraph(GraphState)
        
        # Define nodes
        workflow.add_node("retrieve", self._retrieve_context)
        workflow.add_node("generate", self._generate_response)
        
        # Define edges
        workflow.set_entry_point("retrieve")
        workflow.add_edge("retrieve", "generate")
        workflow.add_edge("generate", END)
        
        return workflow.compile()
    
    def _retrieve_context(self, state: GraphState) -> GraphState:
        """Retrieve relevant context from vector store"""
        if self.vector_store is None:
            state["context"] = []
            return state
        
        # Perform similarity search
        docs = self.vector_store.similarity_search(state["query"], k=5)
        state["context"] = [doc.page_content for doc in docs]
        return state
    
    def _generate_response(self, state: GraphState) -> GraphState:
        """Generate response using LLM"""
        context = "\n\n".join(state["context"])
        
        prompt = f"""You are a helpful AI assistant that answers questions based on the provided context.

Context:
{context}

Question: {state["query"]}

Please provide a comprehensive and accurate answer based on the context provided. If the context doesn't contain enough information to answer the question, say so clearly.

Answer:"""
        
        try:
            response = self.llm.predict(prompt)
            state["response"] = response
        except Exception as e:
            state["response"] = f"Error generating response: {str(e)}"
        
        return state
    
    def create_vector_store(self, chunks: List[Dict]):
        """Create FAISS vector store from document chunks"""
        # Convert chunks to LangChain documents
        documents = []
        for chunk in chunks:
            content = chunk.get('content', '')
            metadata = {
                'type': chunk.get('type', 'text'),
                'source': chunk.get('source', 'unknown'),
                'page': chunk.get('page', 0)
            }
            documents.append(Document(page_content=content, metadata=metadata))
        
        # Split documents into smaller chunks
        text_splitter = RecursiveCharacterTextSplitter(
            chunk_size=1000,
            chunk_overlap=200,
            length_function=len
        )
        split_docs = text_splitter.split_documents(documents)
        
        # Create vector store
        self.vector_store = FAISS.from_documents(split_docs, self.embeddings)
        
        # Create QA chain
        self._create_qa_chain()
    
    def _create_qa_chain(self):
        """Create conversational QA chain"""
        # Custom prompt template
        prompt_template = """You are an intelligent AI assistant with access to document content including text, tables, and images.

Use the following pieces of context to answer the question at the end. If you don't know the answer, just say that you don't know, don't try to make up an answer.

When answering:
- Be comprehensive and detailed
- Reference specific information from the context
- If the context contains tables or structured data, explain them clearly
- If images are mentioned, acknowledge them and describe what information they might contain
- Maintain a conversational and helpful tone

Context:
{context}

Chat History:
{chat_history}

Question: {question}

Helpful Answer:"""
        
        PROMPT = PromptTemplate(
            template=prompt_template,
            input_variables=["context", "chat_history", "question"]
        )
        
        self.qa_chain = ConversationalRetrievalChain.from_llm(
            llm=self.llm,
            retriever=self.vector_store.as_retriever(search_kwargs={"k": 5}),
            memory=self.memory,
            return_source_documents=True,
            combine_docs_chain_kwargs={"prompt": PROMPT}
        )
    
    def query(self, question: str) -> str:
        """Query the RAG system"""
        try:
            if self.qa_chain is None:
                return "Please process documents first before asking questions."
            
            # Use the QA chain
            result = self.qa_chain({"question": question})
            answer = result.get("answer", "Sorry, I couldn't generate an answer.")
            
            # Add source information
            sources = result.get("source_documents", [])
            if sources:
                unique_sources = set()
                for doc in sources:
                    source = doc.metadata.get('source', 'unknown')
                    unique_sources.add(source)
                
                if unique_sources:
                    source_text = ", ".join(unique_sources)
                    answer += f"\n\n📚 Sources: {source_text}"
            
            return answer
        
        except Exception as e:
            return f"Error processing query: {str(e)}"
    
    def query_with_graph(self, question: str) -> str:
        """Query using LangGraph workflow"""
        try:
            initial_state = {
                "query": question,
                "context": [],
                "response": "",
                "chat_history": []
            }
            
            result = self.workflow.invoke(initial_state)
            return result.get("response", "No response generated.")
        
        except Exception as e:
            return f"Error processing query with graph: {str(e)}"
    
    def clear_memory(self):
        """Clear conversation memory"""
        self.memory.clear()
