# Resume Analyzer and Job Matching System

## 1. Project Purpose

This project is a resume analysis and job matching system developed as part of the LLM assignments.

It accepts resume information and a job description, identifies matching and missing skills, and calculates a matching score.

The project demonstrates resume processing, structured output, API development, error handling, testing, evaluation, and fairness considerations.

**Important:** The current implementation uses local rule-based matching and mock responses. It does not make live OpenAI API calls.

## 2. Project Architecture

The project was developed in stages:

| Task | Description |
|---|---|
| Task 13 | Resume analysis and information extraction |
| Task 14 | Extraction prompt design |
| Task 15 | Validation and retry handling |
| Task 16 | Job description matching and candidate ranking |
| Task 17 | FastAPI resume analyzer |
| Task 18 | API error handling, retries, and batch processing |
| Task 19 | Automated testing and evaluation |
| Task 20 | Documentation and demonstration |

### Main API

The Task 17 FastAPI application is located in `task17-analyzer-api`.

It accepts resume text or a TXT file and a job description.

The API returns:
- Candidate name
- Matching score
- Matched skills
- Missing skills
- Reasoning
- Locally estimated token usage

### Scoring Method

The score is calculated using:

`Matching Score = (Matched Required Skills / Total Required Skills) * 100`

For example, if a resume matches 4 out of 5 required skills, the score is 80%.

This is a rule-based skill matching score, not a complete measure of candidate suitability.

## 3. Requirements

- Python 3.13
- FastAPI
- Uvicorn
- Python Multipart
- Python Dotenv
- OpenAI Python package (listed as a dependency, but no live API call is currently made)
- Tiktoken
- Pytest
- HTTPX

## 4. Setup

Open PowerShell in the repository folder.

Install the dependencies:

```powershell
py -3.13 -m pip install -r .\task17-analyzer-api\requirements.txt
```

## 5. Environment Configuration

Create a `.env` file if required for future API integration.

Example:

```env
OPENAI_API_KEY=your_api_key_here
```

The current local matching implementation does not require an API key.

Never upload a real API key to GitHub.

## 6. Run the API

Navigate to the API folder:

```powershell
cd .\task17-analyzer-api
```

Start the server:

```powershell
py -3.13 -m uvicorn main:app --reload
```

Open the API documentation:

`http://127.0.0.1:8000/docs`

Health check:

`http://127.0.0.1:8000/health`

## 7. Example API Request

Use PowerShell with `curl.exe`:

```powershell
curl.exe -X POST "http://127.0.0.1:8000/analyze" `
  -F "job_description=Python, SQL, FastAPI, AWS, Docker" `
  -F "resume_file=@sample_resume.txt"
```

The response contains the candidate name, matching score, matched skills, missing skills, reasoning, and token usage estimate.

## 8. Error Handling

The API handles several invalid inputs:

| Situation | Expected status |
|---|---:|
| Unsupported file type | 415 |
| Empty resume | 400 |
| Empty job description | 400 |
| File larger than 2 MB | 413 |
| Resume text and file provided together | 400 |

## 9. Testing

Run the Task 17 tests:

```powershell
py -3.13 -m pytest .\task17-analyzer-api\test_api.py -v
```

Run the Task 19 tests:

```powershell
py -3.13 -m pytest .\task19-tests-evaluation\test_api.py -v
```

Task 19 evaluation uses an 8-resume golden dataset.

The improved local skill matching achieved:
- Precision: 100%
- Recall: 100%
- Accuracy (Jaccard): 100%
- Test coverage: 88%

These are results on the supplied test dataset, not a guarantee of real-world performance.

## 10. Limitations

- The current implementation uses predefined skill lists and local matching rules.
- It does not currently use a live LLM API.
- The Task 17 API accepts TXT files only.
- Different words or descriptions of the same skill may not always be recognized.
- The score does not measure communication, practical ability, or overall job suitability.
- Token usage is estimated locally and is not actual API usage.

## 11. Fairness Note

Automated resume scoring can produce unfair or incorrect results.

Candidates may describe the same skills using different words or writing styles. The system may fail to recognize some of those skills and produce a lower score.

Resume information may also be incomplete, which can affect matching and ranking.

A human recruiter should review the original resume, verify the candidate's skills and experience, and make the final hiring decision. The system should only support the recruitment process, not replace human judgment.

## 12. Demo Plan

The five-minute demonstration covers:

1. Explain the purpose and architecture.
2. Start the FastAPI application.
3. Upload the sample resume.
4. Show the structured JSON response.
5. Explain the matching score and missing skills.
6. Demonstrate a failure case by uploading a PDF file.
7. Explain the limitations and fairness considerations.

## 13. Conclusion

This project demonstrates a basic resume analysis and job matching workflow using Python and FastAPI. It also includes error handling, automated tests, evaluation, and fairness considerations.

The output should be treated as decision-support information only. Final hiring decisions must always be made by a human recruiter.