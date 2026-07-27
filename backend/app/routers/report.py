from fastapi import APIRouter, Depends, HTTPException
from fastapi.responses import FileResponse
from sqlalchemy.orm import Session
import os

from app.database import get_db
from app.models import Interview
from app.pdf_service import generate_interview_report

router = APIRouter(tags=["Interview Report"])


@router.get("/report/{interview_id}")
def download_report(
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

    answers = interview.answers

    os.makedirs("reports", exist_ok=True)

    filename = f"reports/interview_{interview.id}.pdf"

    generate_interview_report(
        interview,
        answers,
        filename
    )

    return FileResponse(
        path=filename,
        filename=f"Interview_Report_{interview.id}.pdf",
        media_type="application/pdf"
    )