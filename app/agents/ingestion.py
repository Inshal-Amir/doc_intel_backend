import os
from langchain_community.document_loaders import PyPDFLoader
import pytesseract
from PIL import Image

class IngestionAgent:
    def process_file(self, file_path: str, file_type: str) -> str:
        """
        Routes the file to the correct extractor based on type.
        """
        if "pdf" in file_type:
            return self._extract_from_pdf(file_path)
        elif "image" in file_type:
            return self._extract_from_image(file_path)
        else:
            raise ValueError(f"Unsupported file type: {file_type}")

    def _extract_from_pdf(self, path: str) -> str:
        loader = PyPDFLoader(path)
        pages = loader.load()
        text = "\n".join([page.page_content for page in pages])
        return self._clean_text(text)

    def _extract_from_image(self, path: str) -> str:
        # Requires Tesseract installed on the system
        try:
            image = Image.open(path)
            text = pytesseract.image_to_string(image)
            return self._clean_text(text)
        except Exception as e:
            return f"Error processing image: {str(e)}"

    def _clean_text(self, text: str) -> str:
        # Basic cleanup: remove excessive whitespace
        return " ".join(text.split())