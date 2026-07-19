import json
import requests
import streamlit as st

API_URL = "http://127.0.0.1:8000/assistant"

st.set_page_config(
    page_title="Personal AI Assistant",
    page_icon="🤖",
    layout="wide",
)

# ----------------------------
# Custom CSS
# ----------------------------

st.markdown("""
<style>
.main-title{
    font-size:40px;
    font-weight:bold;
}

.card{
    background-color:#1f2937;
    padding:20px;
    border-radius:12px;
    text-align:center;
    color:white;
}

.small{
    color:#cccccc;
}
</style>
""", unsafe_allow_html=True)

# ----------------------------
# Header
# ----------------------------

st.markdown(
    '<p class="main-title">🤖 Personal AI Assistant</p>',
    unsafe_allow_html=True,
)

st.caption("Powered by Groq • Gmail • Google Calendar")

st.divider()

# ----------------------------
# Dashboard
# ----------------------------

col1, col2, col3 = st.columns(3)

with col1:
    st.markdown("""
    <div class="card">
    <h2>📧 Gmail</h2>
    <p class="small">Connected</p>
    </div>
    """, unsafe_allow_html=True)

with col2:
    st.markdown("""
    <div class="card">
    <h2>📅 Calendar</h2>
    <p class="small">Connected</p>
    </div>
    """, unsafe_allow_html=True)

with col3:
    st.markdown("""
    <div class="card">
    <h2>🤖 Groq AI</h2>
    <p class="small">Online</p>
    </div>
    """, unsafe_allow_html=True)

st.divider()

# ----------------------------
# Chat History
# ----------------------------

if "messages" not in st.session_state:
    st.session_state.messages = []

# ----------------------------
# Sidebar
# ----------------------------

with st.sidebar:

    st.title("⚡ Quick Actions")

    if st.button("📧 Latest Emails"):
        st.session_state.messages.append(
            {
                "role": "user",
                "content": "Show my latest emails"
            }
        )

    if st.button("📖 Read Latest Email"):
        st.session_state.messages.append(
            {
                "role": "user",
                "content": "Read my latest email"
            }
        )

    if st.button("📅 Upcoming Events"):
        st.session_state.messages.append(
            {
                "role": "user",
                "content": "Show upcoming events"
            }
        )

    if st.button("➕ Create Meeting"):
        st.session_state.messages.append(
            {
                "role": "user",
                "content": "Create meeting tomorrow"
            }
        )

    st.divider()

    st.subheader("Example Prompts")

    st.write("• What is RAG?")
    st.write("• Show my latest emails")
    st.write("• Read my latest email")
    st.write("• Create meeting tomorrow")
    st.write("• Send email to abc@gmail.com saying Hello")

    st.divider()

    if st.button("🗑 Clear Chat"):
        st.session_state.messages = []
        st.rerun()

# ----------------------------
# Display Chat
# ----------------------------

for msg in st.session_state.messages:
    with st.chat_message(msg["role"]):
        st.markdown(msg["content"])

# ----------------------------
# User Input
# ----------------------------

prompt = st.chat_input("Ask anything...")

if prompt:
    st.session_state.messages.append(
        {
            "role": "user",
            "content": prompt
        }
    )
    st.rerun()

# ----------------------------
# Send to Backend
# ----------------------------

if (
    st.session_state.messages
    and st.session_state.messages[-1]["role"] == "user"
):

    prompt = st.session_state.messages[-1]["content"]

    with st.chat_message("assistant"):

        with st.spinner("Thinking..."):

            try:

                response = requests.post(
                    API_URL,
                    json={
                        "prompt": prompt
                    },
                    timeout=120,
                )

                response.raise_for_status()

                data = response.json()

                if "response" in data:
                    answer = data["response"]

                else:
                    answer = json.dumps(
                        data,
                        indent=2,
                    )

            except Exception as e:

                answer = f"❌ Error:\n\n{e}"

            st.markdown(answer)

            st.session_state.messages.append(
                {
                    "role": "assistant",
                    "content": answer
                }
            )