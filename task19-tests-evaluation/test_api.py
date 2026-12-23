import json
from io import BytesIO
from unittest.mock import patch
from fastapi.testclient import TestClient
from main import app

client = TestClient(app)

def test_successful_extraction():
    response = client.post(
        "/extract",
        files={
            "file": (
                "resume.txt",
                b"Python, SQL and AWS skills",
                "text/plain"
            )
        }
    )
    assert response.status_code == 200
    assert "Python" in response.json()["skills"]
    assert "SQL" in response.json()["skills"]


def test_invalid_json_then_success():
    with patch(
        "main.mock_llm",
        side_effect=[
            "This is not JSON",
            json.dumps({"skills": ["Python", "SQL"]})
        ]
    ) as mocked:

        response = client.post(
            "/extract",
            files={
                "file": (
                    "resume.txt",
                    b"Python and SQL developer",
                    "text/plain"
                )
            }
        )

    assert response.status_code == 200
    assert response.json()["skills"] == ["Python", "SQL"]
    assert mocked.call_count == 2


def test_empty_file():
    response = client.post(
        "/extract",
        files={
            "file": (
                "empty.txt",
                b"",
                "text/plain"
            )
        }
    )

    assert response.status_code == 400
    assert response.json()["detail"] == (
        "Uploaded resume file is empty."
    )


def test_wrong_file_type():
    response = client.post(
        "/extract",
        files={
            "file": (
                "resume.jpg",
                b"Some resume content",
                "image/jpeg"
            )
        }
    )

    assert response.status_code == 415
    assert "Unsupported file type" in response.json()["detail"]
