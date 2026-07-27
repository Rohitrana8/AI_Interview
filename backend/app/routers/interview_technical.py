from fastapi import APIRouter, Depends, HTTPException
from sqlalchemy.orm import Session
import os
import PyPDF2

from app.database import get_db
from app.auth import oauth2_scheme, verify_token
from app.crud import get_user_by_email
from app.ai_service import generate_technical_questions

router = APIRouter(tags=["Technical Interview"])


@router.get("/technical-interview")
def technical_interview(
    token: str = Depends(oauth2_scheme),
    db: Session = Depends(get_db)
):
    # Logged-in user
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

    text = ""

    try:
        with open(user.resume, "rb") as pdf_file:
            reader = PyPDF2.PdfReader(pdf_file)

            for page in reader.pages:
                page_text = page.extract_text()

                if page_text:
                    text += page_text + "\n"

    except Exception as e:
        raise HTTPException(
            status_code=500,
            detail=f"Unable to read resume: {str(e)}"
        )

    try:
        technical_questions = generate_technical_questions(text)

        return {
            "technical_questions": technical_questions
        }

    except Exception as e:
        raise HTTPException(
            status_code=500,
            detail=f"AI Error: {str(e)}"
        )