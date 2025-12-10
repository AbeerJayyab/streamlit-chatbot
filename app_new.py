from openai import OpenAI
import streamlit as st

st.set_page_config(page_title="Streamlit Chatbot", page_icon="💬")

client = OpenAI(api_key=st.secrets["OPENAI_API_KEY"])


st.title("Chatbot")

if "messages" not in st.session_state:
    st.session_state["messages"] = []

# Display message history
for msg in st.session_state["messages"]:
    with st.chat_message(msg["role"]):
        st.write(msg["content"])

user_input = st.chat_input("Type your message...")

if user_input:
    st.session_state["messages"].append({"role": "user", "content": user_input})

    with st.chat_message("user"):
        st.write(user_input)

    # Call OpenAI
    response = client.chat.completions.create(
        model=st.session_state["openai_model"],
        messages=st.session_state["messages"]
    )

    bot_reply = response.choices[0].message["content"]

    st.session_state["messages"].append({"role": "assistant", "content": bot_reply})

    with st.chat_message("assistant"):
        st.write(bot_reply)
col1, col2 = st.columns(2)

with col1:
    if st.button("👍 Useful"):
        st.success("Thanks for the feedback!")

with col2:
    if st.button("👎 Not useful"):
        st.warning("We will improve!")

if "openai_model" not in st.session_state:
    st.session_state["openai_model"] = "gpt-4o"

model = st.sidebar.selectbox(
    "Choose model:",
    ["gpt-4o", "gpt-4o-mini", "gpt-4.1"],
    index=0
)

st.session_state["openai_model"] = model
if st.sidebar.button("Reset Chat"):
    st.session_state["messages"] = []
st.markdown("### 🤖 Welcome to your personal AI chatbot!")
