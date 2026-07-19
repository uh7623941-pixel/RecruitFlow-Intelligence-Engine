from PyPDF2 import PdfReader
from docx import Document


class ResumeParser:

    def extract_text(self, file_path):

        if file_path.endswith(".pdf"):
            return self.extract_pdf(file_path)

        elif file_path.endswith(".docx"):
            return self.extract_docx(file_path)

        else:
            return "Unsupported File"

    def extract_pdf(self, file_path):

        reader = PdfReader(file_path)

        text = ""

        for page in reader.pages:
            page_text = page.extract_text()
            if page_text:
                text += page_text + "\n"

        return text

    def extract_docx(self, file_path):

        document = Document(file_path)

        text = ""

        for paragraph in document.paragraphs:
            text += paragraph.text + "\n"

        return text