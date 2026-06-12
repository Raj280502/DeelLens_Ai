from pathlib import Path 
from pypdf import PdfReader


def extract_text_from_pdf(file_path:str)->str:
    pdf_path=Path(file_path)
    reader=PdfReader(pdf_path)

    pages_text:list[str]=[]

    for page in reader.pages:
        page_text=page.extract_text() or " "
        pages_text.append(page_text.strip())

    full_text="\n".join(text for text in pages_text if text)

    return full_text
