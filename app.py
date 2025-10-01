import streamlit as st
import os
from pathlib import Path
import time
from typing import List, Dict
import json
import sys


st.set_page_config(
    page_title="🤖 AI RAG Assistant",
    page_icon="🤖",
    layout="wide",
    initial_sidebar_state="expanded"
)


from document_processor import DocumentProcessor
from rag_engine import RAGEngine
from ui_components import inject_custom_css, create_chat_message, create_sidebar


if 'messages' not in st.session_state:
    st.session_state.messages = []
if 'rag_engine' not in st.session_state:
    st.session_state.rag_engine = None
if 'documents_processed' not in st.session_state:
    st.session_state.documents_processed = False
if 'processing' not in st.session_state:
    st.session_state.processing = False

def initialize_rag_engine(groq_api_key: str, hf_token: str):
    """Initialize RAG engine with API keys"""
    try:
        with st.spinner("🔧 Initializing RAG Engine..."):
            st.session_state.rag_engine = RAGEngine(groq_api_key, hf_token)
        return True
    except Exception as e:
        st.error(f"❌ Error initializing RAG engine: {str(e)}")
        return False

def process_documents(uploaded_files, groq_api_key: str, hf_token: str):
    """Process uploaded documents"""
    if not uploaded_files:
        st.warning("⚠️ Please upload at least one document.")
        return False
    
    try:
        
        if st.session_state.rag_engine is None:
            if not initialize_rag_engine(groq_api_key, hf_token):
                return False
        
        st.session_state.processing = True
        progress_bar = st.progress(0)
        status_text = st.empty()
        
        
        temp_dir = Path("temp_uploads")
        temp_dir.mkdir(exist_ok=True)
        
        file_paths = []
        for idx, uploaded_file in enumerate(uploaded_files):
            status_text.text(f"📥 Saving {uploaded_file.name}...")
            progress_bar.progress((idx + 1) / (len(uploaded_files) * 2))
            
            file_path = temp_dir / uploaded_file.name
            with open(file_path, "wb") as f:
                f.write(uploaded_file.getbuffer())
            file_paths.append(str(file_path))
        
        
        status_text.text("🔍 Processing documents and extracting content...")
        processor = DocumentProcessor()
        all_chunks = []
        
        for idx, file_path in enumerate(file_paths):
            status_text.text(f"📄 Processing {Path(file_path).name}...")
            progress_bar.progress((len(uploaded_files) + idx + 1) / (len(uploaded_files) * 2))
            
            chunks = processor.process_document(file_path)
            all_chunks.extend(chunks)
        
        
        status_text.text("🧠 Creating vector database...")
        progress_bar.progress(0.95)
        st.session_state.rag_engine.create_vector_store(all_chunks)
        
        
        import shutil
        shutil.rmtree(temp_dir)
        
        progress_bar.progress(1.0)
        status_text.text("✅ Documents processed successfully!")
        time.sleep(1)
        progress_bar.empty()
        status_text.empty()
        
        st.session_state.documents_processed = True
        st.session_state.processing = False
        st.success(f"✅ Successfully processed {len(uploaded_files)} document(s) with {len(all_chunks)} chunks!")
        return True
        
    except Exception as e:
        st.session_state.processing = False
        st.error(f"❌ Error processing documents: {str(e)}")
        import traceback
        st.error(traceback.format_exc())
        return False

def main():
    
    inject_custom_css()
    
    
    st.markdown("""
        <div class="header-container">
            <h1 class="main-title">🤖 AI RAG Assistant</h1>
            <p class="subtitle">Intelligent Document Analysis with Vision & Understanding</p>
        </div>
    """, unsafe_allow_html=True)
    
    
    with st.sidebar:
        groq_api_key, hf_token, uploaded_files = create_sidebar()
    
    
    col1, col2 = st.columns([2, 1])
    
    with col2:
        st.markdown("""
            <div class="info-card">
                <h3>📚 Features</h3>
                <ul>
                    <li>📄 Process PDF, DOC, DOCX, CSV files</li>
                    <li>🖼️ Extract images, tables & graphs</li>
                    <li>🧠 Advanced vision understanding</li>
                    <li>💬 Natural conversation flow</li>
                    <li>⚡ Powered by Groq & HuggingFace</li>
                </ul>
            </div>
        """, unsafe_allow_html=True)
        
        
        if uploaded_files and groq_api_key and hf_token:
            if st.button("🚀 Process Documents", use_container_width=True, type="primary"):
                process_documents(uploaded_files, groq_api_key, hf_token)
    
    with col1:
        
        st.markdown('<div class="chat-container">', unsafe_allow_html=True)
        
        
        for message in st.session_state.messages:
            create_chat_message(message["role"], message["content"])
        
        st.markdown('</div>', unsafe_allow_html=True)
        
        
        if st.session_state.documents_processed:
            user_query = st.chat_input("💭 Ask me anything about your documents...")
            
            if user_query:
                
                st.session_state.messages.append({"role": "user", "content": user_query})
                create_chat_message("user", user_query)
                
                
                with st.spinner("🤔 Thinking..."):
                    try:
                        response = st.session_state.rag_engine.query(user_query)
                        st.session_state.messages.append({"role": "assistant", "content": response})
                        create_chat_message("assistant", response)
                        st.rerun()
                    except Exception as e:
                        error_msg = f"❌ Error: {str(e)}"
                        st.error(error_msg)
        else:
            st.info("👆 Please upload documents and click 'Process Documents' to start chatting!")
    
    
    st.markdown("""
        <div class="footer">
            <p>Built with ❤️ using Streamlit, LangChain, LangGraph & Groq</p>
        </div>
    """, unsafe_allow_html=True)

if __name__ == "__main__":
    main()






