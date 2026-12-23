import json
import logging
import re
from fastapi import FastAPI, File, HTTPException, UploadFile
app = FastAPI(title="Task 19 - Tests and Evaluation")
logging.basicConfig(level=logging.INFO)
logger = logging.getLogger(__name__)

SKILLS = [
    "Python",
    "Java",
    "SQL",
    "Machine Learning",
    "Deep Learning",
    "FastAPI",
    "Django",
    "AWS",
    "Docker",
    "Git",
    "Excel",
    "Communication"
]

EXTRACTION_PROMPT = """
Extract all technical and professional skills from the resume.

Recognise common abbreviations and alternative names:
- Structured Query Language means SQL.
- Relational database queries and database querying mean SQL.
- Amazon Web Services means AWS.
- ML means Machine Learning.
- DL means Deep Learning.
- Containerization technology and Docker containers mean Docker.
- Spreadsheet analysis and spreadsheet tools mean Excel.
- Interpersonal communication means Communication.

Return only valid JSON with a skills list.
Use the standard skill names.
Do not add skills that are not supported by the resume.
"""

SKILL_ALIASES = {
    "Python": [
        r"\bPython\b",
        r"\bPython programming\b"
    ],
    "Java": [
        r"\bJava\b"
    ],
    "SQL": [
        r"\bSQL\b",
        r"\bStructured Query Language\b",
        r"\brelational database queries\b",
        r"\bdatabase querying\b"
    ],
    "Machine Learning": [
        r"\bMachine Learning\b",
        r"\bML\b"
    ],
    "Deep Learning": [
        r"\bDeep Learning\b",
        r"\bDL\b"
    ],
    "FastAPI": [
        r"\bFastAPI\b"
    ],
    "Django": [
        r"\bDjango\b"
    ],
    "AWS": [
        r"\bAWS\b",
        r"\bAmazon Web Services\b",
        r"\bAWS cloud services\b"
    ],
    "Docker": [
        r"\bDocker\b",
        r"\bcontainerization technology\b",
        r"\bDocker containers\b"
    ],
    "Git": [
        r"\bGit\b",
        r"\bGit version control\b"
    ],
    "Excel": [
        r"\bExcel\b",
        r"\bspreadsheet analysis\b",
        r"\bspreadsheet tools\b"
    ],
    "Communication": [
        r"\bCommunication\b",
        r"\binterpersonal communication\b"
    ]
}

def mock_llm(resume_text):
    found_skills = []
    for skill, aliases in SKILL_ALIASES.items():
        for alias in aliases:
            if re.search(alias, resume_text, re.IGNORECASE):
                found_skills.append(skill)
                break
    return json.dumps({
        "skills": found_skills
    })

def extract_skills(resume_text):
    for attempt in range(2):
        try:
            response = mock_llm(resume_text)
            result = json.loads(response)

            if not isinstance(result, dict):
                raise ValueError("Invalid response format")

            if not isinstance(result.get("skills"), list):
                raise ValueError("Skills must be a list")
            return result
        except (json.JSONDecodeError, ValueError) as error:
            logger.warning(
                "Extraction attempt %s failed: %s",
                attempt + 1,
                error
            )
    raise HTTPException(
        status_code=502,
        detail="Unable to extract skills from the resume."
    )

@app.get("/health")
async def health_check():
    return {"status": "healthy"}

@app.post("/extract")
async def extract_resume(file: UploadFile = File(...)):

    allowed_types = [".txt", ".pdf", ".docx"]

    filename = (file.filename or "").lower()

    if not any(filename.endswith(ext) for ext in allowed_types):

        raise HTTPException(
            status_code=415,
            detail="Unsupported file type. Upload TXT, PDF or DOCX."
        )

    content = await file.read()

    if not content.strip():

        raise HTTPException(
            status_code=400,
            detail="Uploaded resume file is empty."
        )

    try:
        resume_text = content.decode("utf-8")

    except UnicodeDecodeError:

        raise HTTPException(
            status_code=400,
            detail="Unable to read the uploaded resume."
        )

    result = extract_skills(resume_text)

    return {
        "filename": file.filename,
        "skills": result["skills"],
        "total_skills": len(result["skills"])
    }

