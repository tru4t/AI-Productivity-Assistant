import streamlit as st
import google.generativeai as genai
from pypdf import PdfReader

api_key = st.secrets["GOOGLE_API_KEY"]
genai.configure(api_key=api_key)

model = genai.GenerativeModel("models/gemini-3.5-flash")

st.title("🤖 AI Productivity Assistant")

task = st.sidebar.selectbox(
    "Choose Feature:",
    [
        "Summarize Meeting Notes",
        "Generate Action Items",
        "Rewrite Emails",
        "Create Presentation Outlines",
        "Generate LinkedIn Posts",
        "Brainstorm Ideas",
        "Translate Text",
        "Create Study Notes"
    ]
)

user_text = st.text_area("Input Text or Prompt:", height=200)

uploaded_file = st.file_uploader("Upload a PDF document", type=["None"])

if uploaded_file is not None:
    reader = PdfReader(uploaded_file)
    pdf_text = ""
    for page in reader.pages:
        pdf_text += page.extract_text() or ""
    
    st.success("PDF uploaded and extracted successfully!")

if st.button("Run Task"):
    if not user_text:
        st.warning("Please enter text first.")
    else:
        task_prompts = {
            "Summarize Meeting Notes": "Summarize key discussion points from these meeting notes:",
            "Generate Action Items": "Extract action items and assignees from this text:",
            "Rewrite Emails": "Rewrite this email to make it professional, clear, and concise:",
            "Create Presentation Outlines": "Create a structured slide-by-slide presentation outline based on:",
            "Generate LinkedIn Posts": "Write an engaging LinkedIn post based on:",
            "Brainstorm Ideas": "Brainstorm 5 innovative ideas or approaches for:",
            "Translate Text": "Translate the following text to English (or specify target language):",
            "Create Study Notes": "Convert this information into structured study notes with key terms and bullet points:"
        }
        
        prompt = f"{task_prompts[task]}\n\n{user_text}"
        
        response = client.models.generate_content(
            model='gemini-2.5-flash',
            contents=prompt
        )
        
        st.subheader("Output:")
        st.write(response.text)
