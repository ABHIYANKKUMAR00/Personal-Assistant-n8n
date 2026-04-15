import streamlit as st
import requests
import uuid

# create the title for the page
st.title("🤝 Your Personal Assistant")

# add subheader
st.subheader("What can your personal assistant do?")

# create a list of what your assistant can do
st.markdown("""
            1. Answer questions on various topics.   
            2. Arrange Calendar events and meetings.  
            3. Read your emails and send replies, can even summarize them for you.
            4. Manage your tasks and to-do lists.
            5. Take quick notes for you.
            6. Track your expenses and budgeting.
            """)

# add chats subheader
st.subheader("💬 Chat with your assistant")

# create a session state for message history
if "messages" not in st.session_state:
    st.session_state.messages = []

# create a unique session ID for this conversation
if "session_id" not in st.session_state:
    st.session_state.session_id = str(uuid.uuid4())

# show the messages in chat history
for message in st.session_state.messages:
    with st.chat_message(message["role"]):
        st.markdown(message["content"])

# create a chat input box
user_message = st.chat_input()

      
# if user sends a message
if user_message:
    with st.chat_message("user"):
        st.markdown(user_message)
        # append the user message to message history
        st.session_state.messages.append({"role": "user", "content": user_message})
    
    # send the user message to the n8n webhook
    response = requests.post(
        "http://localhost:5678/webhook/af66fff1-7199-4796-8567-3237f23edacf",  # replace with your n8n webhook URL
        json={"chatInput": user_message, "sessionId": st.session_state.session_id}

    )
    
    # get the AI response from webhook
    if not response.text.strip():
        ai_response = "Error: n8n se khaali response aaya. Workflow check karo."
    else:
        response_data = response.json()
        if isinstance(response_data, list):
            ai_response = response_data[0].get("output") or response_data[0].get("text") or str(response_data[0])
        elif isinstance(response_data, dict):
            ai_response = response_data.get("output") or response_data.get("text") or response_data.get("message") or str(response_data)
        else:
            ai_response = str(response_data)
    
    # display the AI response in chat
    with st.chat_message("assistant"):
        st.markdown(ai_response)
        # append the AI response to message history
        st.session_state.messages.append({"role": "assistant", "content": ai_response})