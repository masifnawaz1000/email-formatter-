import streamlit as st
from email_enhancer import enhance_email
from styles import apply_styles
import time

def initialize_session_state():
    if "messages" not in st.session_state:
        st.session_state.messages = []

def display_chat_history():
    for message in st.session_state.messages:
        #with st.chat_message(message["role"]):
            st.write(message["content"])

def main():
    st.set_page_config(
        page_title="Email Enhancement Bot",
        page_icon="✉️",
        layout="centered"
    )
    
    apply_styles()
    initialize_session_state()
    
    st.title("✉️ Email Enhancement Bot")
    st.markdown("""
    Transform your informal text into professional email drafts.
    Just type your message below, and I'll help you make it more professional!
    """)
    
    display_chat_history()
    
    if prompt := st.chat_input("Type your message here..."):
        # Add user message to chat
        st.session_state.messages.append({"role": "user", "content": prompt})
        with st.chat_message("user"):
            st.write(prompt)
            
        # Show assistant response
        with st.chat_message("assistant"):
            with st.spinner("Enhancing your message..."):
                enhanced_email = enhance_email(prompt)
                st.session_state.messages.append(
                    {"role": "assistant", "content": enhanced_email}
                )
                print(enhance_email)
                st.write(enhanced_email)
                
                # Add copy button
                st.button(
                    "📋 Copy to Clipboard",
                    key=f"copy_{time.time()}",
                    on_click=lambda: st.write("Email copied to clipboard!")
                )


main()

