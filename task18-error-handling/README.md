# Task 18 - Error Handling and Timeouts

## Project Description

This project demonstrates error handling and timeout management in a FastAPI resume analysis application.

It handles common AI service errors such as timeouts, rate limits, invalid JSON responses, and server errors. It also checks the resume token limit and uses request IDs for logging.

The LLM response is mocked for testing, so no real OpenAI API credits are used.

## Features

- FastAPI resume analysis endpoint.
- Timeout handling.
- Retry mechanism for temporary failures.
- Friendly error messages.
- Rate-limit handling.
- Invalid JSON response handling.
- Resume token limit of 4,000 tokens.
- Request ID logging.
- Batch resume analysis with a concurrency limit of 3.
- Health check endpoint.

## Installation

Install the required packages:

```bash
py -3.13 -m pip install -r requirements.txt
```

## Run the Application

```bash
py -3.13 -m uvicorn main:app --reload
```

Open Swagger documentation:

http://127.0.0.1:8000/docs

## API Endpoints

| Method | Endpoint | Description |
|---|---|---|
| GET | `/health` | Checks API status |
| POST | `/analyze` | Analyzes one resume |
| POST | `/analyze-batch` | Analyzes multiple resumes |

## Manual Testing Results

| Failure case | Status code | Message |
|---|---:|---|
| LLM timeout | 502 | Unable to get a valid response from the AI service. |
| LLM rate limit | 503 | AI service is busy. Please try again later. |
| Invalid JSON response | 502 | Unable to get a valid response from the AI service. |
| LLM server error | 502 | Unable to get a valid response from the AI service. |
| Resume exceeds 4,000 tokens | 413 | Resume is too long. Maximum limit is 4000 tokens. |

All five failure cases were manually tested.

## Bonus - Batch Analysis

The `/analyze-batch` endpoint supports multiple resume requests.

- Tested with 4 resumes.
- All 4 requests completed successfully.
- Maximum concurrent requests: 3.

## Technologies Used

- Python 3.13
- FastAPI
- Uvicorn
- Pydantic
- Tiktoken
- Python asyncio
- Pytest

## Conclusion

This project demonstrates how to handle errors, manage request timeouts, validate input size, log requests, and process multiple resumes safely using FastAPI.