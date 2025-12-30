import streamlit as st
import os
from google import genai
from pypdf import PdfReader
from dotenv import load_dotenv

load_dotenv()
client = genai.Client(api_key=os.getenv("GEMINI_API_KEY"))

st.set_page_config(page_title="AI Document Chatbot", page_icon="📚")
st.title("📚 AI Smart Document Chatbot")

# 1. ส่วน Upload ไฟล์
uploaded_file = st.file_uploader("เลือกไฟล์ PDF เพื่อให้ AI ช่วยสรุปหรือตอบคำถาม", type="pdf")

if uploaded_file is not None:
    # อ่านเนื้อหาจาก PDF
    reader = PdfReader(uploaded_file)
    text_content = {}
    i = 0
    for page in reader.pages:
        text_content[i] = page.extract_text()
        i += 1

    st.success("อ่านไฟล์เรียบร้อยแล้ว! พิมพ์คำถามด้านล่างได้เลย")

    # 2. ส่วน Chat Input
    user_question = st.text_input("อยากรู้อะไรเกี่ยวกับไฟล์นี้?")

    if user_question:
        with st.spinner("AI กำลังหาคำตอบจากเอกสาร..."):
            # สร้าง Prompt ที่ส่งทั้งเนื้อหาไฟล์และคำถามไปพร้อมกัน
            full_prompt = f"นี่คือเนื้อหาจากเอกสารเป็นรูปแบบ dictionary:\n{text_content}\n\nคำถาม: {user_question}\nตอบเป็นภาษาไทยแบบเข้าใจง่าย และเมื่อตอบคำถามให้ระบุด้วยว่าเนื้อหานั้นๆมาจากหน้าไหนของเอกสารที่แนบไปโดยมี key ของตัวแปรที่เก็บเอกสารเป็นตัวเลขหน้า page"

        response = client.models.generate_content(
            model="gemini-2.5-flash-lite",
            contents=full_prompt
        )

        st.markdown("### 🤖 คำตอบจาก AI:")

        st.write(response.text)
