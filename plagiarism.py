from io import BytesIO
from docx import Document
from pypdf import PdfReader
from rapidfuzz import fuzz
import re


def extract_text(file, extension):
    content = file.read()

    if extension == ".txt":
        return content.decode("utf-8", errors="ignore")

    elif extension == ".pdf":
        reader = PdfReader(BytesIO(content))
        return " ".join(
            page.extract_text() or ""
            for page in reader.pages
        )

    elif extension == ".docx":
        document = Document(BytesIO(content))
        return " ".join(
            paragraph.text
            for paragraph in document.paragraphs
        )

    raise ValueError("Unsupported file format")


def normalize_text(text):
    text = text.lower()
    text = re.sub(r'\s+', ' ', text)
    return text.strip()


def check_plagiarism(text1, text2):
    text1 = normalize_text(text1)
    text2 = normalize_text(text2)

    if not text1 or not text2:
        raise ValueError("One of the documents is empty.")

    similarity = fuzz.ratio(text1, text2)

    return round(similarity, 2)
