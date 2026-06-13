from pathlib import Path
import shutil
from fastapi import APIRouter, Depends, File, Form, HTTPException, UploadFile, status
from sqlalchemy.orm import Session

from app.core.config import settings
from app.db.deps import get_db
from app.models.document import Document
from app.models.user import User
from app.schemas.document import DocumentResponse
from app.models.chunk import DocumentChunk
from app.services.pdf import extract_text_from_pdf
from app.services.text import chunk_text

router = APIRouter()


@router.post("/documents", response_model=DocumentResponse, status_code=status.HTTP_201_CREATED)
def upload_document(owner_id: int = Form(...), file: UploadFile = File(...), db: Session = Depends(get_db)):
    user = db.query(User).filter(User.id == owner_id).first()
    if user is None:
        raise HTTPException(
            status_code=status.HTTP_404_NOT_FOUND,
            detail="Owner user not found",
        )

    upload_dir = Path(settings.UPLOAD_DIR)
    upload_dir.mkdir(parents=True, exist_ok=True)

    file_path = upload_dir / file.filename

    with file_path.open("wb") as buffer:
        shutil.copyfileobj(file.file, buffer)

    extracted_text = None
    if file.filename.lower().endswith(".pdf"):
        extracted_text = extract_text_from_pdf(str(file_path))

    document = Document(
        file_name=file.filename,
        stored_file_path=str(file_path),
        extracted_text=extracted_text,
        owner_id=owner_id,
    )

    db.add(document)
    db.commit()
    db.refresh(document)

    if extracted_text:
        chunks = chunk_text(extracted_text)

        for index, chunk_content in enumerate(chunks):
            chunk = DocumentChunk(
                document_id=document.id,
                chunk_index=index,
                content=chunk_content,
            )
            db.add(chunk)
        db.commit()

    return document


@router.get("/documents", response_model=list[DocumentResponse])
def list_documents(db: Session = Depends(get_db)):
    documents = db.query(Document).all()
    return documents

@router.get("/documents/{document_id}/chunks")
def get_document_chunks(document_id:int,db:Session=Depends(get_db)):
    document=db.query(Document).filter(Document.id==document_id)
    if document is None:
        raise HTTPException(
            status_code=status.HTTP_404_NOT_FOUND,
            detail="Document not found",
        )
    chunks=(
        db.query(DocumentChunk)
        .filter(DocumentChunk.document_id == document_id)
        .order_by(DocumentChunk.chunk_index)
        .all()
    )
    return chunks 