"""PDF Reader Action — Opens PDFs and reads them aloud using TTS."""

import os
import subprocess
import platform
from actions.base import BaseAction
from utils.logger import get_logger

logger = get_logger(__name__)


class PDFReaderAction(BaseAction):
    """Opens a PDF file and optionally reads its content aloud."""

    action_name = "open_pdf"

    def execute(self, params: dict) -> str:
        file_path = params.get("file_path", "")
        read_aloud = params.get("read_aloud", False)
        
        if not file_path:
            return "No PDF file path provided."
        if not os.path.exists(file_path):
            return f"PDF file not found: {file_path}"
        
        # Open the PDF with the default system viewer
        self._open_file(file_path)
        result = f"Opened PDF: {os.path.basename(file_path)}"
        
        if read_aloud:
            text = self._extract_text(file_path)
            if text:
                result += " Reading aloud..."
                params["_extracted_text"] = text[:2000]
            else:
                result += " Could not extract text from this PDF."
        
        logger.info(result)
        return result

    def _open_file(self, file_path: str):
        """Open file with default system application."""
        system = platform.system()
        if system == "Windows":
            os.startfile(file_path)
        elif system == "Linux":
            subprocess.Popen(["xdg-open", file_path])
        elif system == "Darwin":
            subprocess.Popen(["open", file_path])

    def _extract_text(self, file_path: str) -> str:
        """Extract text content from a PDF."""
        try:
            import fitz  # PyMuPDF
            doc = fitz.open(file_path)
            text = ""
            for page in doc:
                text += page.get_text()
            doc.close()
            return text.strip()
        except ImportError:
            logger.error("PyMuPDF not installed. Run: pip install PyMuPDF")
            return ""
        except Exception as e:
            logger.error(f"PDF extraction error: {e}")
            return ""
