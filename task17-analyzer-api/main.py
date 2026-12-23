import os
import re
import tiktoken
from dotenv import load_dotenv
from fastapi import FastAPI, UploadFile, File, Form, HTTPException

load_dotenv()
API_KEY = os.getenv("OPENAI_API_KEY")
app = FastAPI(
    title="Resume Analyzer API",
    description="Upload a resume and compare it with a job description.",
    version="1.0.0"
)
MAX_FILE_SIZE = 2 * 1024 * 1024
ALLOWED_EXTENSION = ".txt"

def extract_skills(text):
    skills_list = [
        "python", "java", "sql", "machine learning",
        "deep learning", "html", "css", "javascript",
        "fastapi", "flask", "pandas", "numpy",
        "tensorflow", "pytorch", "excel",
        "data analysis", "git", "power bi", "aws"
    ]
    text = text.lower()
    found_skills = []
    for skill in skills_list:
        pattern = r"\b" + re.escape(skill) + r"\b"
        if re.search(pattern, text):
            found_skills.append(skill)
    return found_skills

def get_candidate_name(resume_text):
    match = re.search(
        r"\bname\s*[:\-]\s*(.*?)(?=\s+(?:skills|experience)\s*[:\-]|\n|$)",
        resume_text,
        re.IGNORECASE
    )
    if match:
        return match.group(1).strip()
    return "Not provided"
def count_tokens(text):

    try:
        encoding = tiktoken.get_encoding("cl100k_base")
        return len(encoding.encode(text))
    except Exception:
        return len(text.split())


def analyze_resume(resume_text, job_description):
    resume_skills = extract_skills(resume_text)
    job_skills = extract_skills(job_description)

    matched_skills = [
        skill for skill in job_skills
        if skill in resume_skills
    ]

    missing_skills = [
        skill for skill in job_skills
        if skill not in resume_skills
    ]

    if job_skills:
        score = round(
            len(matched_skills) / len(job_skills) * 100
        )
    else:
        score = 0

    candidate_name = get_candidate_name(resume_text)

    reasoning = (
        f"The resume matches {len(matched_skills)} "
        f"out of {len(job_skills)} required skills. "
        f"The overall matching score is {score}%."
    )

    total_tokens = count_tokens(
        resume_text + " " + job_description
    )

    return {
        "candidate_name": candidate_name,
        "score": score,
        "matched_skills": matched_skills,
        "missing_skills": missing_skills,
        "reasoning": reasoning,
        "token_usage": {
            "total_tokens": total_tokens,
            "usage_type": "locally estimated"
        },
        "estimated_cost_usd": 0.0
    }

@app.get("/health")
def health_check():
    return {
        "status": "healthy",
        "message": "Resume Analyzer API is running"
    }
@app.post("/analyze")
async def analyze(
    job_description: str = Form(""),
    resume_text: str = Form(None),
    resume_file: UploadFile = File(None)
):

    if not job_description.strip():
        raise HTTPException(
            status_code=400,
            detail="Job description cannot be empty"
        )
    if resume_file and resume_text:
        raise HTTPException(
            status_code=400,
            detail="Provide either resume text or a resume file, not both"
        )
    if resume_file:
        filename = resume_file.filename or ""
        if not filename.lower().endswith(ALLOWED_EXTENSION):
            raise HTTPException(
                status_code=415,
                detail="Only TXT resume files are supported"
            )
        content = await resume_file.read(MAX_FILE_SIZE + 1)

        if len(content) > MAX_FILE_SIZE:
            raise HTTPException(
                status_code=413,
                detail="Resume file size must not exceed 2 MB"
            )
        try:
            resume_text = content.decode("utf-8")

        except UnicodeDecodeError:
            raise HTTPException(
                status_code=400,
                detail="Resume file must contain valid UTF-8 text"
            )
    if not resume_text or not resume_text.strip():
        raise HTTPException(
            status_code=400,
            detail="Please provide resume text or upload a resume file"
        )

    result = analyze_resume(
        resume_text,
        job_description
    )
    return result



