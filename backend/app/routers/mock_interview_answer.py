import re

from fastapi import APIRouter, Depends, HTTPException
from sqlalchemy.orm import Session

from app.database import get_db
from app.models import Interview, InterviewAnswer
from app.schemas import InterviewAnswerRequest
from app.ai_service import (
    evaluate_interview_answer,
    generate_next_question
)

router = APIRouter(tags=["Mock Interview"])


@router.post("/mock-interview/answer")
def answer_question(
    data: InterviewAnswerRequest,
    db: Session = Depends(get_db)
):
    try:

        # ==============================
        # Find Interview
        # ==============================
        interview = (
            db.query(Interview)
            .filter(Interview.id == data.interview_id)
            .first()
        )

        if not interview:
            raise HTTPException(
                status_code=404,
                detail="Interview not found"
            )

        # ==============================
        # AI Evaluation
        # ==============================
        evaluation = evaluate_interview_answer(
            data.question,
            data.answer
        )

        # ==============================
        # Extract Score from AI Response
        # ==============================
        score = 0

        match = re.search(r"(\d+)\s*/\s*10", evaluation)

        if match:
            score = int(match.group(1))
        else:
            match = re.search(r"Score.*?(\d+)", evaluation, re.IGNORECASE)

            if match:
                score = int(match.group(1))

        # ==============================
        # Generate Next Question
        # ==============================
        next_question = generate_next_question(
            data.question,
            data.answer
        )

        # ==============================
        # Save Interview Answer
        # ==============================
        interview_answer = InterviewAnswer(
            interview_id=data.interview_id,
            question=data.question,
            answer=data.answer,
            feedback=evaluation,
            score=score
        )

        db.add(interview_answer)

        # ==============================
        # Update Interview Progress
        # ==============================
        interview.answered_questions += 1

        interview.hr_score += score

        interview.overall_score = (
            interview.hr_score +
            interview.technical_score +
            interview.coding_score
        )

        # Auto Complete Interview
        if interview.answered_questions >= interview.total_questions:
            interview.status = "Completed"

        db.commit()
        db.refresh(interview)

        # ==============================
        # Response
        # ==============================
        return {
            "message": "Answer evaluated successfully",
            "score": score,
            "evaluation": evaluation,
            "next_question": next_question,
            "answered_questions": interview.answered_questions,
            "total_questions": interview.total_questions,
            "overall_score": interview.overall_score,
            "status": interview.status
        }

    except HTTPException:
        raise

    except Exception as e:
        db.rollback()
        raise HTTPException(
            status_code=500,
            detail=str(e)
        )