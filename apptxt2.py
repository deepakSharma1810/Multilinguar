import streamlit as st
from summarizer_agent import SummarizerAgent, extract_text_from_pdf, extract_text_from_docx

def main():
    st.title("Lightweight Multilingual Document Summarizer")

    uploaded_file = st.file_uploader("Upload a PDF or Word file", type=["pdf", "docx"])
    target_lang = st.text_input("Enter target language code (e.g., 'en', 'es', 'fr', 'hi')", "") or None

    if not uploaded_file:
        return

    if uploaded_file.type == "application/pdf":
        text = extract_text_from_pdf(uploaded_file)
    elif uploaded_file.type == "application/vnd.openxmlformats-officedocument.wordprocessingml.document":
        text = extract_text_from_docx(uploaded_file)
    else:
        st.error("Unsupported file type.")
        return

    if not text.strip():
        st.warning("No text found in the document.")
        return

    agent = SummarizerAgent()
    result = agent.run(text, target_lang)

    st.subheader("Detected Language")
    st.write(result["input_lang"])

    st.subheader("English Summary")
    st.write(result["summary_en"])

    st.subheader("Final Summary")
    st.write(result["final_summary"])

if __name__ == "__main__":
    main()