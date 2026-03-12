import streamlit as st
import requests

API_URL = "http://127.0.0.1:8000/ask"

st.set_page_config(page_title="AI Research Assistant", page_icon="🤖")

st.title("🤖 AI Research Assistant")
st.write("Ask questions from your document knowledge base")

question = st.text_input("Enter your question")

if st.button("Ask AI"):

    if question:

        with st.spinner("Thinking..."):

            response = requests.post(
                API_URL,
                json={"question": question}
            )

            if response.status_code == 200:

                data = response.json()

                # extract the actual text answer
                answer_text = data["answer"]["result"]

                st.success("Answer")
                st.markdown(f"### 💡 {answer_text}")

            else:
                st.error("API Error")