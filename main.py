"""
PDF to Audio - Convert PDF text to speech.
"""
import sys
import PyPDF2
from gtts import gTTS

class PDFToAudio:
    def __init__(self, filepath: str):
        self.filepath = filepath
        self.text = ""

    def extract(self):
        reader = PyPDF2.PdfReader(self.filepath)
        pages = [page.extract_text() for page in reader.pages]
        self.text = " ".join(pages)
        return self.text

    def convert(self, output: str = "output.mp3", lang: str = "en"):
        if not self.text:
            self.extract()
        gTTS(text=self.text, lang=lang, slow=False).save(output)
        print(f"Audio saved: {output}")

if __name__ == "__main__":
    if len(sys.argv) < 2:
        print("Usage: python main.py document.pdf")
        sys.exit(1)
    c = PDFToAudio(sys.argv[1])
    c.extract()
    c.convert()
