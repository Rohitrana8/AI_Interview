from pydantic import BaseModel, EmailStr


# ==============================
# User Registration
# ==============================
class UserCreate(BaseModel):
    full_name: str
    email: EmailStr
    password: str


# ==============================
# User Login
# ==============================
class UserLogin(BaseModel):
    email: EmailStr
    password: str


# ==============================
# JWT Token
# ==============================
class Token(BaseModel):
    access_token: str
    token_type: str


# ==============================
# Mock Interview Schemas
# ==============================
class InterviewAnswerRequest(BaseModel):
    interview_id: int
    question: str
    answer: str


class InterviewResponse(BaseModel):
    score: int
    feedback: str
    next_question: str


# ==============================
# Dashboard Schema
# ==============================
class DashboardResponse(BaseModel):
    overall_score: int
    hr_score: int
    technical_score: int
    coding_score: int
    total_questions: int
    answered_questions: int
    status: str



class CodeEvaluationRequest(BaseModel):
    question: str
    code: str