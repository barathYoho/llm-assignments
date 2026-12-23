from fastapi.testclient import TestClient
from main import app
client = TestClient(app)

def test_health_check():
    response = client.get("/health")

    assert response.status_code == 200
    assert response.json()["status"] == "healthy"

def test_resume_text_analysis():
    data = {
        "resume_text": "Name: John\nSkills: Python, SQL, FastAPI",
        "job_description": "Python, SQL, FastAPI"
    }

    response = client.post("/analyze", data=data)

    assert response.status_code == 200
    assert response.json()["candidate_name"] == "John"
    assert response.json()["score"] == 100

def test_resume_file_upload():
    files = {
        "resume_file": (
            "resume.txt",
            b"Name: David\nSkills: Python, SQL",
            "text/plain"
        )
    }

    data = {
        "job_description": "Python, SQL"
    }

    response = client.post(
        "/analyze",
        data=data,
        files=files
    )

    assert response.status_code == 200
    assert response.json()["candidate_name"] == "David"
    assert response.json()["score"] == 100

def test_invalid_file_type():
    files = {
        "resume_file": (
            "resume.pdf",
            b"Sample PDF content",
            "application/pdf"
        )
    }

    data = {
        "job_description": "Python developer"
    }

    response = client.post(
        "/analyze",
        data=data,
        files=files
    )

    assert response.status_code == 415

def test_empty_resume():
    data = {
        "resume_text": "",
        "job_description": "Python developer"
    }

    response = client.post("/analyze", data=data)

    assert response.status_code == 400

def test_large_resume_file():
    files = {
        "resume_file": (
            "large_resume.txt",
            b"A" * (2 * 1024 * 1024 + 1),
            "text/plain"
        )
    }

    data = {
        "job_description": "Python developer"
    }

    response = client.post(
        "/analyze",
        data=data,
        files=files
    )

    assert response.status_code == 413

def test_empty_job_description():
    data = {
        "resume_text": "Name: John\nSkills: Python",
        "job_description": ""
    }

    response = client.post("/analyze", data=data)

    assert response.status_code == 400

def test_both_resume_inputs():
    data = {
        "resume_text": "Name: John\nSkills: Python",
        "job_description": "Python developer"
    }

    files = {
        "resume_file": (
            "resume.txt",
            b"Name: David\nSkills: SQL",
            "text/plain"
        )
    }

    response = client.post(
        "/analyze",
        data=data,
        files=files
    )

    assert response.status_code == 400
