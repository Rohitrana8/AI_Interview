from fastapi import APIRouter, Depends, HTTPException
from sqlalchemy.orm import Session
import PyPDF2
import os

from app.database import get_db
from app.auth import oauth2_scheme, verify_token
from app.crud import get_user_by_email
from app.ai_service import generate_hr_questions

router = APIRouter(tags=["HR Interview"])


@router.get("/hr-interview")
def hr_interview(
    token: str = Depends(oauth2_scheme),
    db: Session = Depends(get_db)
):
    # Logged in user
    email = verify_token(token)
    user = get_user_by_email(db, email)

    if not user:
        raise HTTPException(
            status_code=404,
            detail="User not found"
        )

    if not user.resume:
        raise HTTPException(
            status_code=400,
            detail="Please upload your resume first."
        )

    if not os.path.exists(user.resume):
        raise HTTPException(
            status_code=404,
            detail="Resume file not found."
        )

    resume_text = ""

    try:
        with open(user.resume, "rb") as pdf_file:
            reader = PyPDF2.PdfReader(pdf_file)

            for page in reader.pages:
                page_text = page.extract_text()

                if page_text:
                    resume_text += page_text + "\n"

    except Exception:
        raise HTTPException(
            status_code=500,
            detail="Unable to read resume."
        )

    questions = generate_hr_questions(resume_text)

    return {
        "success": True,
        "hr_questions": questions
    }