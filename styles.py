import streamlit as st

def apply_styles():
    """Apply custom CSS styles to the Streamlit app"""
    st.markdown("""
        <style>
        /* Main container styles */
        .main {
            padding: 2rem;
        }
        
        /* Chat message styles */
        .stChatMessage {
            background-color: #f8f9fa;
            border-radius: 10px;
            padding: 1rem;
            margin: 0.5rem 0;
        }
        
        /* Input box styles */
        .stTextInput > div > div > input {
            border-radius: 20px;
        }
        
        /* Button styles */
        .stButton > button {
            border-radius: 20px;
            background-color: #2E86C1;
            color: white;
            border: none;
            padding: 0.5rem 1rem;
            transition: all 0.3s ease;
        }
        
        .stButton > button:hover {
            background-color: #2874A6;
            transform: translateY(-2px);
        }
        
        /* Title styles */
        h1 {
            color: #2E86C1;
            font-weight: 700;
            margin-bottom: 2rem;
        }
        
        /* Description text styles */
        .markdown-text-container {
            color: #555;
            font-size: 1.1rem;
            margin-bottom: 2rem;
        }
        
        /* Spinner styles */
        .stSpinner {
            text-align: center;
            margin: 1rem 0;
        }
        </style>
    """, unsafe_allow_html=True)

