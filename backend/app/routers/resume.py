from fastapi import APIRouter, UploadFile, File, Depends
from sqlalchemy.orm import Session
import shutil
import os
import PyPDF2

from app.database import get_db
from app.auth import oauth2_scheme, verify_token
from app.crud import get_user_by_email
from app.ai_service import analyze_resume

router = APIRouter(tags=["Resume"])


@router.post("/upload-resume")
def upload_resume(
    file: UploadFile = File(...),
    token: str = Depends(oauth2_scheme),
    db: Session = Depends(get_db)
):
    # Get logged-in user
    email = verify_token(token)
    user = get_user_by_email(db, email)

    # Allow only PDF and DOCX
    if not file.filename.endswith((".pdf", ".docx")):
        return {"message": "Only PDF and DOCX files are allowed"}

    # Create uploads folder
    os.makedirs("uploads", exist_ok=True)

    # Save file
    file_path = f"uploads/{user.id}_{file.filename}"

    with open(file_path, "wb") as buffer:
        shutil.copyfileobj(file.file, buffer)

    # Save path in database
    user.resume = file_path
    db.commit()

    return {
        "message": "Resume uploaded successfully",
        "file": file_path
    }


@router.get("/analyze-resume")
def analyze_uploaded_resume(
    token: str = Depends(oauth2_scheme),
    db: Session = Depends(get_db)
):
    # Get logged-in user
    email = verify_token(token)
    user = get_user_by_email(db, email)

    if not user:
        return {"message": "User not found"}

    if not user.resume:
        return {"message": "Please upload your resume first."}

    if not os.path.exists(user.resume):
        return {"message": "Resume file not found."}

    # Read Resume
    text = ""

    if user.resume.endswith(".pdf"):
        with open(user.resume, "rb") as pdf_file:
            reader = PyPDF2.PdfReader(pdf_file)

            for page in reader.pages:
                page_text = page.extract_text()
                if page_text:
                    text += page_text + "\n"

    else:
        return {"message": "DOCX analysis not implemented yet."}

    # Analyze Resume
    try:
        result = analyze_resume(text)

        return {
            "analysis": result
        }

    except Exception as e:
        import traceback
        traceback.print_exc()

        return {
            "error": str(e)
        }