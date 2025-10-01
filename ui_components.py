import streamlit as st

def inject_custom_css():
    """Inject custom CSS for beautiful UI"""
    st.markdown("""
        <style>
        /* Import Google Fonts */
        @import url('https://fonts.googleapis.com/css2?family=Poppins:wght@300;400;500;600;700&display=swap');
        
        /* Global Styles */
        * {
            font-family: 'Poppins', sans-serif;
        }
        
        .stApp {
            background: linear-gradient(135deg, #667eea 0%, #764ba2 100%);
            background-attachment: fixed;
        }
        
        /* Header Animation */
        .header-container {
            text-align: center;
            padding: 2rem 0;
            animation: fadeInDown 1s ease-out;
        }
        
        @keyframes fadeInDown {
            from {
                opacity: 0;
                transform: translateY(-30px);
            }
            to {
                opacity: 1;
                transform: translateY(0);
            }
        }
        
        .main-title {
            font-size: 3.5rem;
            font-weight: 700;
            background: linear-gradient(135deg, #fff 0%, #f0f0f0 100%);
            -webkit-background-clip: text;
            -webkit-text-fill-color: transparent;
            background-clip: text;
            margin-bottom: 0.5rem;
            text-shadow: 2px 2px 4px rgba(0,0,0,0.1);
        }
        
        .subtitle {
            font-size: 1.2rem;
            color: rgba(255, 255, 255, 0.9);
            font-weight: 300;
        }
        
        /* Chat Container */
        .chat-container {
            background: rgba(255, 255, 255, 0.95);
            border-radius: 20px;
            padding: 2rem;
            min-height: 500px;
            max-height: 600px;
            overflow-y: auto;
            box-shadow: 0 20px 60px rgba(0, 0, 0, 0.3);
            backdrop-filter: blur(10px);
            animation: fadeIn 0.8s ease-out;
        }
        
        @keyframes fadeIn {
            from {
                opacity: 0;
                transform: scale(0.95);
            }
            to {
                opacity: 1;
                transform: scale(1);
            }
        }
        
        /* Chat Messages */
        .user-message {
            background: linear-gradient(135deg, #667eea 0%, #764ba2 100%);
            color: white;
            padding: 1rem 1.5rem;
            border-radius: 20px 20px 5px 20px;
            margin: 1rem 0;
            margin-left: 20%;
            box-shadow: 0 4px 15px rgba(102, 126, 234, 0.4);
            animation: slideInRight 0.5s ease-out;
        }
        
        @keyframes slideInRight {
            from {
                opacity: 0;
                transform: translateX(50px);
            }
            to {
                opacity: 1;
                transform: translateX(0);
            }
        }
        
        .assistant-message {
            background: linear-gradient(135deg, #f093fb 0%, #f5576c 100%);
            color: white;
            padding: 1rem 1.5rem;
            border-radius: 20px 20px 20px 5px;
            margin: 1rem 0;
            margin-right: 20%;
            box-shadow: 0 4px 15px rgba(245, 87, 108, 0.4);
            animation: slideInLeft 0.5s ease-out;
        }
        
        @keyframes slideInLeft {
            from {
                opacity: 0;
                transform: translateX(-50px);
            }
            to {
                opacity: 1;
                transform: translateX(0);
            }
        }
        
        /* Info Card */
        .info-card {
            background: rgba(255, 255, 255, 0.95);
            border-radius: 15px;
            padding: 1.5rem;
            box-shadow: 0 10px 30px rgba(0, 0, 0, 0.2);
            animation: fadeIn 1s ease-out;
        }
        
        .info-card h3 {
            color: #667eea;
            margin-bottom: 1rem;
            font-weight: 600;
        }
        
        .info-card ul {
            list-style: none;
            padding: 0;
        }
        
        .info-card li {
            padding: 0.5rem 0;
            color: #333;
            font-size: 0.95rem;
        }
        
        /* Sidebar Styling */
        .css-1d391kg, [data-testid="stSidebar"] {
            background: linear-gradient(180deg, rgba(102, 126, 234, 0.95) 0%, rgba(118, 75, 162, 0.95) 100%);
        }
        
        .css-1d391kg h1, .css-1d391kg h2, .css-1d391kg h3,
        [data-testid="stSidebar"] h1, [data-testid="stSidebar"] h2, [data-testid="stSidebar"] h3 {
            color: white !important;
        }
        
        .css-1d391kg label, [data-testid="stSidebar"] label {
            color: white !important;
            font-weight: 500;
        }
        
        /* Input Fields */
        .stTextInput input, .stTextArea textarea {
            border-radius: 10px;
            border: 2px solid #667eea;
            padding: 0.75rem;
            transition: all 0.3s ease;
        }
        
        .stTextInput input:focus, .stTextArea textarea:focus {
            border-color: #764ba2;
            box-shadow: 0 0 0 3px rgba(118, 75, 162, 0.2);
        }
        
        /* Buttons */
        .stButton button {
            border-radius: 25px;
            padding: 0.75rem 2rem;
            font-weight: 600;
            transition: all 0.3s ease;
            border: none;
            box-shadow: 0 4px 15px rgba(0, 0, 0, 0.2);
        }
        
        .stButton button:hover {
            transform: translateY(-2px);
            box-shadow: 0 6px 20px rgba(0, 0, 0, 0.3);
        }
        
        /* File Uploader */
        .uploadedFile {
            border-radius: 10px;
            background: rgba(255, 255, 255, 0.1);
            padding: 0.5rem;
            margin: 0.5rem 0;
        }
        
        /* Progress Bar */
        .stProgress > div > div {
            background: linear-gradient(90deg, #667eea 0%, #764ba2 100%);
            border-radius: 10px;
        }
        
        /* Success/Error Messages */
        .stSuccess, .stError, .stWarning, .stInfo {
            border-radius: 10px;
            padding: 1rem;
            animation: slideInDown 0.5s ease-out;
        }
        
        @keyframes slideInDown {
            from {
                opacity: 0;
                transform: translateY(-20px);
            }
            to {
                opacity: 1;
                transform: translateY(0);
            }
        }
        
        /* Footer */
        .footer {
            text-align: center;
            padding: 2rem 0;
            color: rgba(255, 255, 255, 0.8);
            font-size: 0.9rem;
            animation: fadeIn 1.5s ease-out;
        }
        
        /* Scrollbar */
        ::-webkit-scrollbar {
            width: 10px;
        }
        
        ::-webkit-scrollbar-track {
            background: rgba(255, 255, 255, 0.1);
            border-radius: 10px;
        }
        
        ::-webkit-scrollbar-thumb {
            background: linear-gradient(135deg, #667eea 0%, #764ba2 100%);
            border-radius: 10px;
        }
        
        ::-webkit-scrollbar-thumb:hover {
            background: linear-gradient(135deg, #764ba2 0%, #667eea 100%);
        }
        
        /* Chat Input */
        .stChatInput {
            border-radius: 25px;
        }
        
        /* Expander */
        .streamlit-expanderHeader {
            background: rgba(255, 255, 255, 0.1);
            border-radius: 10px;
            color: white;
            font-weight: 500;
        }
        
        /* Spinner */
        .stSpinner > div {
            border-top-color: #667eea !important;
        }
        </style>
    """, unsafe_allow_html=True)

def create_chat_message(role: str, content: str):
    """Create a styled chat message"""
    if role == "user":
        st.markdown(f"""
            <div class="user-message">
                <strong>👤 You:</strong><br>
                {content}
            </div>
        """, unsafe_allow_html=True)
    else:
        st.markdown(f"""
            <div class="assistant-message">
                <strong>🤖 Assistant:</strong><br>
                {content}
            </div>
        """, unsafe_allow_html=True)

def create_sidebar():
    """Create sidebar with API inputs and file uploader"""
    st.markdown("""
        <h2 style='color: white; text-align: center; margin-bottom: 2rem;'>⚙️ Configuration</h2>
    """, unsafe_allow_html=True)
    
    
    with st.expander("🔑 API Keys", expanded=True):
        groq_api_key = st.text_input(
            "Groq API Key",
            type="password",
            help="Enter your Groq API key from https://console.groq.com",
            placeholder="gsk_..."
        )
        
        hf_token = st.text_input(
            "HuggingFace Token",
            type="password",
            help="Enter your HuggingFace token from https://huggingface.co/settings/tokens",
            placeholder="hf_..."
        )
    
    st.markdown("<br>", unsafe_allow_html=True)
    
    
    with st.expander("📁 Upload Documents", expanded=True):
        uploaded_files = st.file_uploader(
            "Choose files",
            type=['pdf', 'doc', 'docx', 'csv'],
            accept_multiple_files=True,
            help="Upload PDF, DOC, DOCX, or CSV files"
        )
        
        if uploaded_files:
            st.success(f"✅ {len(uploaded_files)} file(s) uploaded")
            for file in uploaded_files:
                st.text(f"📄 {file.name}")
    
    st.markdown("<br>", unsafe_allow_html=True)
    
    
    with st.expander("ℹ️ How to Use", expanded=False):
        st.markdown("""
            **Step 1:** Enter your API keys
            - Get Groq API from [console.groq.com](https://console.groq.com)
            - Get HF Token from [huggingface.co](https://huggingface.co/settings/tokens)
            
            **Step 2:** Upload documents
            - Support: PDF, DOC, DOCX, CSV
            - Multiple files allowed
            
            **Step 3:** Process documents
            - Click "Process Documents"
            - Wait for processing
            
            **Step 4:** Start chatting!
            - Ask questions about your documents
            - Get intelligent answers
        """)
    
    return groq_api_key, hf_token, uploaded_files
