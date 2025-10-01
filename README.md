# AI RAG Assistant 

A powerful  Retrieval-Augmented Generation (RAG) application built with Streamlit, LangChain, LangGraph, and Groq.

## Features

- **Multi-Format Support**: Process PDF, DOC, DOCX, and CSV files
- **Vision Understanding**: Extract and analyze images, tables, and graphs
- **Advanced RAG**: Powered by LangChain and LangGraph workflows
- **Fast Inference**: Uses Groq API for lightning-fast LLM responses
- **Beautiful UI**: Modern, animated ChatGPT-style interface
- **Conversational**: Natural conversation flow with memory
- **Secure**: API keys entered directly in the UI

## Quick Start

### Prerequisites

- Python 3.8 or higher
- Groq API Key ([Get it here](https://console.groq.com))
- HuggingFace Token ([Get it here](https://huggingface.co/settings/tokens))

### Installation

1. **Clone or download this repository**

2. **Install dependencies**
```bash
pip install -r requirements.txt
```

3. **Additional Requirements**

For PDF image extraction, you need to install Poppler:

- **Windows**: Download from [here](https://github.com/oschwartz10612/poppler-windows/releases/) and add to PATH
- **Linux**: 
  ```bash
  sudo apt-get install poppler-utils
  ```
- **macOS**:
  ```bash
  brew install poppler
  ```

For OCR (optional):
- **Windows**: Download Tesseract from [here](https://github.com/UB-Mannheim/tesseract/wiki)
- **Linux**:
  ```bash
  sudo apt-get install tesseract-ocr
  ```
- **macOS**:
  ```bash
  brew install tesseract
  ```

### Running the Application

```bash
streamlit run app.py
```

The application will open in your default browser at `http://localhost:8501`

## How to Use

1. **Enter API Keys**
   - Add your Groq API key
   - Add your HuggingFace token

2. **Upload Documents**
   - Click "Upload Documents" in the sidebar
   - Select one or more files (PDF, DOC, DOCX, CSV)
   - Supported formats handle text, tables, and images

3. **Process Documents**
   - Click the " Process Documents" button
   - Wait for processing to complete
   - The system will extract and index all content

4. **Start Chatting**
   - Type your question in the chat input
   - Get intelligent answers based on your documents
   - Ask follow-up questions naturally

## Architecture

### Components

- **Frontend**: Streamlit with custom CSS and animations
- **Document Processing**: Multi-format parser with vision support
- **Embeddings**: HuggingFace Sentence Transformers (all-MiniLM-L6-v2)
- **Vector Store**: FAISS for efficient similarity search
- **LLM**: Groq API (Llama 3.1 70B)
- **Orchestration**: LangChain + LangGraph for workflow management

### Workflow

```
Documents → Extract Content → Chunk Text → Generate Embeddings → Store in FAISS
                                                                         ↓
User Query → Embed Query → Similarity Search → Retrieve Context → LLM Generate → Response
```

## Project Structure

```
advanced_rag/
├── app.py                  # Main Streamlit application
├── ui_components.py        # UI styling and components
├── document_processor.py   # Document parsing and extraction
├── rag_engine.py          # RAG engine with LangChain/LangGraph
├── requirements.txt       # Python dependencies
└── README.md             # This file
```

## Features in Detail

### Document Processing
- **PDF**: Text extraction, table parsing, image extraction
- **DOCX**: Paragraph and table extraction
- **CSV**: Data analysis and statistical summaries

### RAG Capabilities
- Context-aware responses
- Multi-document understanding
- Table and data interpretation
- Conversation memory
- Source attribution

### UI Features
- Gradient backgrounds with animations
- Smooth message transitions
- Real-time processing updates
- Responsive design
- Dark mode friendly

## Configuration

### Embedding Model
The application uses `sentence-transformers/all-MiniLM-L6-v2` by default. You can modify this in `rag_engine.py`:

```python
self.embeddings = HuggingFaceEmbeddings(
    hf_token, 
    model_name="sentence-transformers/all-MiniLM-L6-v2"
)
```

### LLM Model
Default model is `llama-3.1-70b-versatile`. Change in `rag_engine.py`:

```python
self.llm = ChatGroq(
    groq_api_key=groq_api_key,
    model_name="llama-3.1-70b-versatile"
)
```

### Chunk Size
Adjust chunking parameters in `rag_engine.py`:

```python
text_splitter = RecursiveCharacterTextSplitter(
    chunk_size=1000,
    chunk_overlap=200
)
```

## Troubleshooting

### Common Issues

1. **"Error getting embedding"**
   - Check your HuggingFace token is valid
   - Ensure you have internet connection
   - Token must have read access

2. **"PDF image extraction failed"**
   - Install Poppler (see installation section)
   - Verify Poppler is in your PATH

3. **"Module not found"**
   - Reinstall requirements: `pip install -r requirements.txt`
   - Use a virtual environment

4. **Slow processing**
   - First request to HuggingFace API may be slow (model loading)
   - Subsequent requests are faster
   - Consider reducing chunk size for large documents

## Security

- API keys are never stored on disk
- All processing happens locally
- Keys are only kept in session state
- Clear browser data to remove keys

## Contributing

Feel free to submit issues, fork the repository, and create pull requests for any improvements.

## License

This project is open source and available under the MIT License.

## Acknowledgments

- Streamlit for the amazing framework
- LangChain for RAG capabilities
- Groq for fast LLM inference
- HuggingFace for embedding models
- Meta for Llama models

## Support

For issues and questions:
- Open an issue on GitHub
- Check the documentation
- Review the troubleshooting section

---

Built with ❤️ using Streamlit, LangChain, LangGraph & Groq
