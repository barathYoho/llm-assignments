# Task 19 – Tests and Evaluation

## Project Description

This project tests and evaluates a resume skill extraction system using Python, FastAPI and Pytest.

The system extracts technical and professional skills from resume text and compares the extracted skills with expected results using a golden dataset of 8 resumes.

## Features

- Automated API testing using Pytest and TestClient.
- Mock LLM responses for testing.
- Invalid JSON handling with retry support.
- Empty file validation.
- Unsupported file type validation.
- Golden dataset evaluation.
- Precision, recall and accuracy calculation.
- Baseline and improved extraction comparison.
- Test coverage measurement.

## Project Files

- `main.py` – FastAPI application and skill extraction.
- `test_api.py` – Automated API tests.
- `golden_set.json` – Dataset containing 8 sample resumes and expected skills.
- `evaluate.py` – Baseline and improved extraction evaluation.
- `requirements.txt` – Required Python packages.
- `.gitignore` – Files excluded from Git.

## Installation

Install dependencies:

```bash
py -3.13 -m pip install -r requirements.txt
```

## Run Tests

```bash
py -3.13 -m pytest test_api.py -v -p no:cacheprovider
```

### Test Results

All 4 automated tests passed.

1. Successful skill extraction.
2. Invalid JSON followed by successful retry.
3. Empty resume file validation.
4. Unsupported file type validation.

## Skill Extraction Evaluation

The golden dataset contains 8 resumes.

### Baseline Results

| Metric | Score |
|---|---:|
| Precision | 1.0000 |
| Recall | 0.5938 |
| Accuracy (Jaccard) | 0.5938 |

### Improved Results

| Metric | Score |
|---|---:|
| Precision | 1.0000 |
| Recall | 1.0000 |
| Accuracy (Jaccard) | 1.0000 |

### Improvement

Recall and accuracy improved by 0.4062 each.

The main weakness in the baseline extractor was its inability to recognise alternative skill names and abbreviations.

The improved extractor uses synonym matching for examples such as:

- Structured Query Language → SQL
- Amazon Web Services → AWS
- ML → Machine Learning
- DL → Deep Learning
- Spreadsheet analysis → Excel
- Containerization technology → Docker

## Repeated Evaluation

The improved extractor was evaluated twice.

Average score difference between the two runs: **0.0000**.

This indicates consistent results on the current golden dataset.

## Code Coverage

Command:

```bash
py -3.13 -m pytest test_api.py -v -p no:cacheprovider --cov=main --cov-report=term-missing
```

Coverage results:

- Total statements: 49
- Covered statements: 43
- Missed statements: 6
- Code coverage: **88%**
- Tests passed: 4

## Technologies Used

- Python 3.13
- FastAPI
- Pytest
- HTTPX
- pytest-cov
- Regular Expressions
- JSON

## Note

This assignment uses a deterministic local mock extractor to demonstrate testing and evaluation. It does not make live LLM API calls. The synonym-aware improvement is implemented using predefined alias rules rather than an actual AI prompt execution.

