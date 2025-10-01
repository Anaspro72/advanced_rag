LLM_CONFIG = {
    'model_name': 'openai/gpt-oss-120b',
    'temperature': 0.7,
    'max_tokens': 2048,
}

# Alternative Groq models you can use:
# - llama-3.1-70b-versatile (default, best balance)
# - llama-3.1-8b-instant (faster, less capable)
# - mixtral-8x7b-32768 (large context window)
# - gemma2-9b-it (Google's model)


EMBEDDING_CONFIG = {
    'model_name': 'sentence-transformers/all-MiniLM-L6-v2',
    'embedding_size': 384,
}

# Alternative embedding models (all work with HuggingFace Inference API):
# - sentence-transformers/all-MiniLM-L6-v2 (default, fast, 384 dims)
# - sentence-transformers/all-mpnet-base-v2 (better quality, 768 dims)
# - sentence-transformers/paraphrase-multilingual-MiniLM-L12-v2 (multilingual)


VECTOR_STORE_CONFIG = {
    'similarity_top_k': 5,
    'search_type': 'similarity',  
}


TEXT_SPLITTER_CONFIG = {
    'chunk_size': 1000,
    'chunk_overlap': 200,
    'separators': ['\n\n', '\n', ' ', ''],
}


DOCUMENT_CONFIG = {
    'max_file_size_mb': 50,
    'supported_formats': ['.pdf', '.doc', '.docx', '.csv'],
    'extract_images': True,
    'extract_tables': True,
}


UI_CONFIG = {
    'page_title': '🤖 AI RAG Assistant',
    'page_icon': '🤖',
    'layout': 'wide',
    'theme': 'dark',
}


MEMORY_CONFIG = {
    'max_history_length': 10,  
    'return_messages': True,
}


RAG_CONFIG = {
    'use_reranking': False,  
    'use_hyde': False,  
    'streaming': False,  
}
