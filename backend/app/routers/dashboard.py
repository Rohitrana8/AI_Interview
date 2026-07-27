from fastapi import APIRouter, Depends, HTTPException
from sqlalchemy.orm import Session
from sqlalchemy import func

from app.database import get_db
from app.models import Interview
from app.schemas import DashboardResponse
from app.auth import oauth2_scheme, verify_token
from app.crud import get_user_by_email

router = APIRouter(tags=["Dashboard"])


# =====================================================
# Overall User Dashboard
# =====================================================

@router.get("/dashboard")
def user_dashboard(
    token: str = Depends(oauth2_scheme),
    db: Session = Depends(get_db)
):

    email = verify_token(token)

    user = get_user_by_email(db, email)

    if not user:
        raise HTTPException(
            status_code=404,
            detail="User not found"
        )

    interviews = (
        db.query(Interview)
        .filter(Interview.user_id == user.id)
        .all()
    )

    total_interviews = len(interviews)

    completed_interviews = len(
        [i for i in interviews if i.status == "Completed"]
    )

    average_score = (
        db.query(func.avg(Interview.overall_score))
        .filter(Interview.user_id == user.id)
        .scalar()
    )

    highest_score = (
        db.query(func.max(Interview.overall_score))
        .filter(Interview.user_id == user.id)
        .scalar()
    )

    return {
        "total_interviews": total_interviews,
        "completed_interviews": completed_interviews,
        "average_score": round(average_score or 0, 2),
        "highest_score": highest_score or 0
    }


# =====================================================
# Single Interview Dashboard
# =====================================================

@router.get("/dashboard/{interview_id}", response_model=DashboardResponse)
def get_dashboard(
    interview_id: int,
    db: Session = Depends(get_db)
):

    interview = (
        db.query(Interview)
        .filter(Interview.id == interview_id)
        .first()
    )

    if not interview:
        raise HTTPException(
            status_code=404,
            detail="Interview not found"
        )

    return DashboardResponse(
        overall_score=interview.overall_score,
        hr_score=interview.hr_score,
        technical_score=interview.technical_score,
        coding_score=interview.coding_score,
        total_questions=interview.total_questions,
        answered_questions=interview.answered_questions,
        status=interview.status
    )