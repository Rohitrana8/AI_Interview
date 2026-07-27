from fastapi import APIRouter, Depends, HTTPException
from sqlalchemy.orm import Session
import PyPDF2
import os

from app.database import get_db
from app.auth import oauth2_scheme, verify_token
from app.crud import get_user_by_email
from app.ai_service import (
    generate_coding_questions,
    evaluate_code
)
from app.schemas import CodeEvaluationRequest

router = APIRouter(tags=["Coding Interview"])


# ==========================================
# Generate Coding Questions
# ==========================================
@router.get("/coding-interview")
def coding_interview(
    token: str = Depends(oauth2_scheme),
    db: Session = Depends(get_db)
):
    email = verify_token(token)
    user = get_user_by_email(db, email)

    if not user:
        raise HTTPException(status_code=404, detail="User not found")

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

    with open(user.resume, "rb") as pdf:
        reader = PyPDF2.PdfReader(pdf)

        for page in reader.pages:
            text = page.extract_text()

            if text:
                resume_text += text + "\n"

    questions = generate_coding_questions(resume_text)

    return {
        "success": True,
        "coding_questions": questions
    }


# ==========================================
# Evaluate Candidate Code
# ==========================================
@router.post("/coding-interview/evaluate")
def evaluate_candidate_code(
    data: CodeEvaluationRequest
):

    result = evaluate_code(
        data.question,
        data.code
    )

    return {
        "success": True,
        "feedback": result
    }