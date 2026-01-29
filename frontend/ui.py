import streamlit as st
import requests

API_URL = "http://localhost:8000"

st.set_page_config(page_title="Doc Intel Agent", layout="wide")

st.title("🤖 Document Intelligence Agent")

# --- 1. Session State Initialization ---
# We need to store the chat history in session state so it doesn't vanish on rerun
if "messages" not in st.session_state:
    st.session_state.messages = []

# --- 2. Sidebar for Upload (Remains mostly the same) ---
with st.sidebar:
    st.header("Upload Document")
    uploaded_file = st.file_uploader("Choose a PDF or Image", type=["pdf", "png", "jpg", "jpeg"])
    
    if st.button("Process Document") and uploaded_file:
        with st.spinner("Agents are processing..."):
            files = {"file": (uploaded_file.name, uploaded_file, uploaded_file.type)}
            try:
                response = requests.post(f"{API_URL}/upload/", files=files)
                if response.status_code == 200:
                    st.success(f"Indexed! ({response.json()['chunks_processed']} chunks)")
                    # Add a system message to chat history indicating success
                    st.session_state.messages.append({
                        "role": "assistant", 
                        "content": f"I've finished reading **{uploaded_file.name}**. What would you like to know?"
                    })
                else:
                    st.error(f"Error: {response.text}")
            except Exception as e:
                st.error(f"Failed to connect to backend: {e}")

# --- 3. Chat Interface ---

# Display existing chat history
for message in st.session_state.messages:
    with st.chat_message(message["role"]):
        st.markdown(message["content"])

# Handle user input
if prompt := st.chat_input("What would you like to know about your documents?"):
    # 1. Add user message to state and display it
    st.session_state.messages.append({"role": "user", "content": prompt})
    with st.chat_message("user"):
        st.markdown(prompt)

    # 2. Get response from API
    with st.chat_message("assistant"):
        message_placeholder = st.empty()
        message_placeholder.markdown("Thinking...")
        
        try:
            # Call Backend
            response = requests.post(f"{API_URL}/query/", data={"question": prompt})
            
            if response.status_code == 200:
                data = response.json()
                answer = data.get('answer', 'No answer found.')
                sources = list(set(data.get('sources', [])))
                
                # Format the full response with sources
                full_response = answer
                if sources:
                    full_response += "\n\n**Sources:**\n" + "\n".join([f"- `{s}`" for s in sources])
                
                # Display and update state
                message_placeholder.markdown(full_response)
                st.session_state.messages.append({"role": "assistant", "content": full_response})
            else:
                error_msg = "Sorry, I encountered an error retrieving the answer."
                message_placeholder.error(error_msg)
                st.session_state.messages.append({"role": "assistant", "content": error_msg})
                
        except Exception as e:
            error_msg = f"Connection failed: {str(e)}"
            message_placeholder.error(error_msg)
            st.session_state.messages.append({"role": "assistant", "content": error_msg})