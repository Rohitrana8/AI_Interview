from fastapi import FastAPI

from fastapi.middleware.cors import CORSMiddleware
from app.database import Base, engine
from app.routers import (
    auth,
    users,
    resume,
    interview,
    interview_technical,
    interview_coding,
    mock_interview,
    mock_interview_answer,
)
from app.routers import dashboard
from app.routers import report
from app.routers import coding_judge

app = FastAPI(title="AI Interview Preparation Assistant")
app.add_middleware(
    CORSMiddleware,
    allow_origins=[
        "http://localhost:5173",
        "https://ai-interview-one-weld.vercel.app",
    ],
    allow_credentials=True,
    allow_methods=["*"],
    allow_headers=["*"],
)

Base.metadata.create_all(bind=engine)


@app.get("/")
def home():
    return {"message": "Backend Running Successfully 🚀"}


app.include_router(auth.router)
app.include_router(users.router)
app.include_router(resume.router)
app.include_router(interview.router)
app.include_router(interview_technical.router)
app.include_router(interview_coding.router)
app.include_router(mock_interview.router)
app.include_router(mock_interview_answer.router)
app.include_router(dashboard.router)
app.include_router(report.router)
app.include_router(coding_judge.router)