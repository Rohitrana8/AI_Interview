from fastapi import APIRouter, Depends, HTTPException
from sqlalchemy.orm import Session

from app.database import get_db
from app.auth import oauth2_scheme, verify_token
from app.crud import get_user_by_email
from app.models import Interview, InterviewAnswer

from app.ai_service import (
    evaluate_interview_answer,
    generate_next_question
)

router = APIRouter(tags=["Mock Interview"])


# ===========================
# Start Interview
# ===========================
@router.post("/mock-interview/start")
def start_mock_interview(
    token: str = Depends(oauth2_scheme),
    db: Session = Depends(get_db)
):

    # Get logged-in user
    email = verify_token(token)
    user = get_user_by_email(db, email)

    if not user:
        raise HTTPException(
            status_code=404,
            detail="User not found"
        )

    # Create interview
    interview = Interview(
        user_id=user.id,
        status="In Progress",
        overall_score=0,
        hr_score=0,
        technical_score=0,
        coding_score=0,
        total_questions=10,
        answered_questions=0
    )

    db.add(interview)
    db.commit()
    db.refresh(interview)

    return {
        "message": "Mock Interview Started Successfully",
        "interview_id": interview.id,
        "question": "Tell me about yourself.",
        "status": interview.status,
        "total_questions": interview.total_questions,
        "answered_questions": interview.answered_questions
    }


# ===========================
# Submit Answer
# ===========================
@router.post("/mock-interview/answer")
def answer_question(
    data: dict,
    db: Session = Depends(get_db)
):

    interview_id = data.get("interview_id")
    question = data.get("question")
    answer = data.get("answer")

    if not answer:
        raise HTTPException(
            status_code=400,
            detail="Answer is required"
        )

    # -----------------------------
    # AI Evaluation
    # -----------------------------
    evaluation = evaluate_interview_answer(
        question,
        answer
    )

    # -----------------------------
    # Next AI Question
    # -----------------------------
    next_question = generate_next_question(
        question,
        answer
    )

    # -----------------------------
    # Save Answer
    # -----------------------------
    interview_answer = InterviewAnswer(
        interview_id=interview_id,
        question=question,
        answer=answer,
        feedback=evaluation.get("feedback"),
        score=evaluation.get("score")
    )

    db.add(interview_answer)

    # -----------------------------
    # Update Interview Progress
    # -----------------------------
    interview = db.query(Interview).filter(
        Interview.id == interview_id
    ).first()

    if interview:

        interview.answered_questions += 1

        total = interview.answers + [interview_answer]

        scores = [a.score for a in total if a.score is not None]

        if scores:
            interview.overall_score = round(
                sum(scores) / len(scores)
            )

    db.commit()

    return {
        "feedback": evaluation.get("feedback"),
        "score": evaluation.get("score"),
        "strengths": evaluation.get("strengths"),
        "weaknesses": evaluation.get("weaknesses"),
        "improvement": evaluation.get("improvement"),
        "next_question": next_question
    }