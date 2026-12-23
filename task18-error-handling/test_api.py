from fastapi.testclient import TestClient
from main import app
client = TestClient(app)
def test_health_check():
    response = client.get("/health")

    assert response.status_code == 200
    assert response.json()["status"] == "healthy"

def test_successful_analysis():
    response = client.post("/analyze", json={
        "resume_text": "John has Python and SQL skills.",
        "job_description": "Python developer",
        "simulate_error": "none"
    })
    assert response.status_code == 200
    assert response.json()["score"] == 75
def test_timeout_error():
    response = client.post("/analyze", json={
        "resume_text": "John has Python skills.",
        "job_description": "Python developer",
        "simulate_error": "timeout"
    })
    assert response.status_code == 502
def test_rate_limit_error():
    response = client.post("/analyze", json={
        "resume_text": "John has Python skills.",
        "job_description": "Python developer",
        "simulate_error": "rate_limit"
    })
    assert response.status_code == 503
def test_invalid_json_error():
    response = client.post("/analyze", json={
        "resume_text": "John has Python skills.",
        "job_description": "Python developer",
        "simulate_error": "invalid_json"
    })
    assert response.status_code == 502
def test_server_error():
    response = client.post("/analyze", json={
        "resume_text": "John has Python skills.",
        "job_description": "Python developer",
        "simulate_error": "server_error"
    })
    assert response.status_code == 502

def test_resume_too_long():
    response = client.post("/analyze", json={
        "resume_text": "Python developer " * 5000,
        "job_description": "Python developer",
        "simulate_error": "none"
    })
    assert response.status_code == 413

def test_batch_analysis():
    response = client.post("/analyze-batch", json=[
        {
            "resume_text": "John has Python skills.",
            "job_description": "Python developer",
            "simulate_error": "none"
        },
        {
            "resume_text": "Mary has Java skills.",
            "job_description": "Java developer",
            "simulate_error": "none"
        }
    ])

    assert response.status_code == 200
    assert response.json()["total"] == 2
    assert len(response.json()["results"]) == 2




