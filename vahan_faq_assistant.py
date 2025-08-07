import streamlit as st
import fitz  # PyMuPDF
from openai import OpenAI
import os

st.set_page_config(page_title="Vahan FAQ Assistant")
st.title("📄 Vahan Internal FAQ Assistant")

client = OpenAI(api_key=st.secrets["OPENAI_API_KEY"])

uploaded_file = st.file_uploader("Upload your HR Policy PDF", type="pdf")

if uploaded_file:
    with fitz.open(stream=uploaded_file.read(), filetype="pdf") as doc:
        text = ""
        for page in doc:
            text += page.get_text()

    question = st.text_input("What would you like to know?")

    if st.button("Ask") and question:
        prompt = f"""You are an internal company assistant. Answer the employee's question based only on the policy content below.

        [POLICY DOCUMENT]
        {text}

        Question: {question}
        Answer:"""

        response = client.chat.completions.create(
            model="gpt-3.5-turbo",
            messages=[{"role": "user", "content": prompt}],
            temperature=0,
        )

        answer = response.choices[0].message.content
        st.markdown("### ✅ Answer:")
        st.write(answer)
