from langdetect import detect
from transformers import pipeline
from deep_translator import GoogleTranslator
import PyPDF2
import docx

class SummarizerAgent:
    def __init__(self, model_name="t5-small"):  # lightweight model
        self.summarizer = pipeline("summarization", model=model_name)

    def detect_language(self, text):
        return detect(text)

    def translate(self, text, source_lang, target_lang):
        if source_lang == target_lang:
            return text
        return GoogleTranslator(source=source_lang, target=target_lang).translate(text)

    def summarize(self, text, max_length=80, min_length=20):
        return self.summarizer(text, max_length=max_length, min_length=min_length, do_sample=False)[0]["summary_text"]

    def run(self, text, target_lang=None):
        input_lang = self.detect_language(text)
        text_en = self.translate(text, source_lang=input_lang, target_lang="en")
        summary_en = self.summarize(text_en)

        final_lang = target_lang or input_lang
        final_summary = self.translate(summary_en, source_lang="en", target_lang=final_lang)

        return {
            "input_lang": input_lang,
            "summary_en": summary_en,
            "final_summary": final_summary,
        }

def extract_text_from_pdf(uploaded_file):
    reader = PyPDF2.PdfReader(uploaded_file)
    return "".join(page.extract_text() or "" for page in reader.pages)

def extract_text_from_docx(uploaded_file):
    doc = docx.Document(uploaded_file)
    return "\n".join(para.text for para in doc.paragraphs)