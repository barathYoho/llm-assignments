
# Task 17 - Resume Analyzer API

## Project Overview

This project is a Resume Analyzer API built using Python and FastAPI.

It accepts resume text or a TXT file and compares the resume with a given job description. It identifies matching skills, missing skills, and calculates a resume matching score.

## Features

- Analyze resume text.
- Upload and analyze TXT resume files.
- Extract candidate name.
- Identify matching skills.
- Identify missing skills.
- Calculate resume matching score.
- Validate uploaded file type.
- Limit uploaded file size to 2 MB.
- Estimate token usage locally.
- Provide API health check.

## Technologies Used

- Python 3.13
- FastAPI
- Uvicorn
- Tiktoken
- Python-dotenv
- Pytest

## Installation

Install the required packages:

```bash
py -3.13 -m pip install -r requirements.txt
```

## Environment Setup

Create a `.env` file in the project folder:

```env
OPENAI_API_KEY=your_api_key_here
```

The API key is loaded from the environment file and should not be uploaded to GitHub.

Note: The current analyzer uses local skill matching and does not make an OpenAI API request.

## Run the Application

```bash
py -3.13 -m uvicorn main:app --reload
```

## API Endpoints

### 1. Health Check

Method: GET

Endpoint:

`/health`

Checks whether the API is running.

### 2. Resume Analysis

Method: POST

Endpoint:

`/analyze`

Accepts:
- Resume text or a TXT file.
- Job description.

Returns:
- Candidate name.
- Matching score.
- Matched skills.
- Missing skills.
- Analysis reasoning.
- Locally estimated token usage.
- Estimated API cost (zero because no API call is made).

## API Documentation

After starting the application, open:

`http://127.0.0.1:8000/docs`

## Run Tests

```bash
py -3.13 -m pytest test_api.py -v
```

## Test Results

All 8 automated tests passed.

The tests cover health checks, text analysis, TXT file uploads, invalid file types, empty inputs, oversized files, and conflicting resume inputs.

## Note

Token usage is estimated locally using Tiktoken. It is not actual OpenAI API usage.
