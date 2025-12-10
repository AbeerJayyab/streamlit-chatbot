import streamlit as st
st.title("This is a title text")
st.title('_This_ is :blue[a title]: speech_ballon:')

st.title('$E = mc^2$')
st.header('This is a header')
st.subheader('This is a subheader')
st.text("This is plain text with no formatting ")
st.write("This is plain text using st.write")
data = {"Name": "Alice", "Age":30, "Occupation": "Engineer"}
st.json(data)
with st.chat_message("AI"):
    st.write("Hello there")

prompt = st.chat_input("Type your message", max_chars = 50)
if prompt:
    st.write(f"User message: {prompt}")
