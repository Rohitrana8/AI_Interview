import os
import json
from dotenv import load_dotenv
from google import genai

load_dotenv()

API_KEY = os.getenv("GEMINI_API_KEY")

if not API_KEY:
    raise ValueError("GEMINI_API_KEY not found in .env file")

client = genai.Client(api_key=API_KEY)

MODEL_NAME = "gemini-3.6-flash"


# =====================================================
# Common Gemini Function
# =====================================================

def generate_response(prompt: str) -> str:
    try:

        response = client.models.generate_content(
            model=MODEL_NAME,
            contents=prompt
        )

        if hasattr(response, "text") and response.text:
            return response.text.strip()

        return "No response generated."

    except Exception as e:
        print("Gemini Error:", e)
        return f"AI Error: {str(e)}"


# =====================================================
# Resume Analyzer
# =====================================================

def analyze_resume(resume_text: str):

    prompt = f"""
You are an expert ATS Resume Analyzer.

Analyze this resume and provide:

1. ATS Score (0-100)
2. Skills Found
3. Missing Skills
4. Strengths
5. Weaknesses
6. Resume Improvement Suggestions
7. 5 HR Interview Questions
8. 5 Technical Interview Questions
9. Overall Feedback

Resume:

{resume_text}
"""

    return generate_response(prompt)


# =====================================================
# HR Interview Questions
# =====================================================

def generate_hr_questions(resume_text: str):

    prompt = f"""
You are an experienced HR interviewer.

Using this resume generate:

1. 10 HR Interview Questions
2. Model Answers
3. Tips

Resume:

{resume_text}
"""

    return generate_response(prompt)


# =====================================================
# Technical Interview Questions
# =====================================================

def generate_technical_questions(resume_text: str):

    prompt = f"""
You are a Senior Technical Interviewer.

Analyze the resume and generate:

1. 15 Technical Interview Questions
2. Difficulty (Easy/Medium/Hard)
3. Correct Answer
4. Explanation

Focus on:

- Python
- SQL
- Data Structures
- FastAPI
- Machine Learning
- AI
- Deep Learning
- TensorFlow
- Resume Projects

Resume:

{resume_text}
"""

    return generate_response(prompt)


# =====================================================
# Coding Interview Questions
# =====================================================

def generate_coding_questions(resume_text: str):

    prompt = f"""
You are a Senior Software Engineer conducting a coding interview.

Based on the following resume, generate ONE coding interview question.

Resume:
{resume_text}

Rules:

- Return ONLY one coding question.
- Do NOT provide the answer.
- Do NOT provide hints.
- Do NOT provide code.
- Do NOT provide time complexity.
- Do NOT provide space complexity.

Include only:

1. Title
2. Difficulty
3. Problem Statement
4. Example Input
5. Example Output
6. Constraints

End with:

Write your Python solution below.
"""

    return generate_response(prompt)


# =====================================================
# Evaluate Interview Answer
# =====================================================

def evaluate_interview_answer(question: str, answer: str):

    prompt = f"""
You are a professional interviewer.

Evaluate the candidate's answer.

Question:
{question}

Answer:
{answer}

Return ONLY valid JSON.

{{
  "score": 8,
  "feedback": "Good answer with clear communication.",
  "strengths": [
      "Good confidence",
      "Relevant information"
  ],
  "weaknesses": [
      "Needs more technical depth"
  ],
  "improvement": "Use real examples while answering."
}}

Do not return markdown.
Return only JSON.
"""

    result = generate_response(prompt)

    try:
        return json.loads(result)

    except Exception:

        return {
            "score": 0,
            "feedback": result,
            "strengths": [],
            "weaknesses": [],
            "improvement": ""
        }


# =====================================================
# Generate Next Question
# =====================================================

def generate_next_question(previous_question: str, previous_answer: str):

    prompt = f"""
You are an experienced interviewer.

Previous Question:
{previous_question}

Candidate Answer:
{previous_answer}

Generate ONLY ONE next interview question.

Rules:

- Don't repeat previous questions.
- Increase difficulty gradually.
- Keep it under 40 words.
- Professional interview style.

Return ONLY the question.
"""

    return generate_response(prompt)


# =====================================================
# Evaluate Coding Solution
# =====================================================

def evaluate_code(question: str, code: str):

    prompt = f"""
You are a Senior Python Interviewer.

Coding Question:
{question}

Candidate Code:
{code}

Evaluate the submitted code.

Provide:

Score: /10

Correctness

Time Complexity

Space Complexity

Mistakes

Optimization Suggestions

Final Feedback

Do NOT rewrite the complete solution unless absolutely necessary.
"""

    return generate_response(prompt)