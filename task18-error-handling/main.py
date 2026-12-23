import asyncio
import logging
import uuid
import json
import os
import tiktoken
from dotenv import load_dotenv
from fastapi import FastAPI, HTTPException
from pydantic import BaseModel


load_dotenv()
API_KEY = os.getenv("OPENAI_API_KEY")
app = FastAPI(title="Task 18 - Error Handling and Timeouts")

logging.basicConfig(
    level=logging.INFO,
    format="%(asctime)s - %(levelname)s - %(message)s"
)

logger = logging.getLogger(__name__)
MAX_TOKENS = 4000
TIMEOUT = 5
MAX_RETRIES = 2
MAX_CONCURRENT_REQUESTS = 3
semaphore = asyncio.Semaphore(MAX_CONCURRENT_REQUESTS)
class ResumeRequest(BaseModel):
    resume_text: str
    job_description: str
    simulate_error: str = "none"

def count_tokens(text):
    try:
        encoding = tiktoken.get_encoding("cl100k_base")
        return len(encoding.encode(text))
    except Exception:
        return len(text.split())
async def mock_llm(resume_text, job_description, error_type):

    if error_type == "timeout":
        await asyncio.sleep(10)

    elif error_type == "rate_limit":
        raise RuntimeError("RATE_LIMIT")

    elif error_type == "invalid_json":
        return "Invalid JSON response"

    elif error_type == "server_error":
        raise RuntimeError("SERVER_ERROR")

    return json.dumps({
        "candidate_name": "Sample Candidate",
        "matched_skills": ["Python", "SQL"],
        "missing_skills": ["AWS"],
        "score": 75
    })

async def analyze_with_retry(resume_text, job_description, error_type):

    for attempt in range(MAX_RETRIES + 1):

        try:

            response = await asyncio.wait_for(
                mock_llm(resume_text, job_description, error_type),
                timeout=TIMEOUT
            )

            result = json.loads(response)

            return result

        except asyncio.TimeoutError:

            logger.warning("LLM request timed out")

        except json.JSONDecodeError:

            logger.warning("Invalid JSON received from LLM")

        except RuntimeError as error:

            if str(error) == "RATE_LIMIT":
                logger.warning("LLM rate limit reached")

                raise HTTPException(
                    status_code=503,
                    detail="AI service is busy. Please try again later."
                )

            logger.warning("LLM server error")

        if attempt < MAX_RETRIES:
            await asyncio.sleep(1)

    raise HTTPException(
        status_code=502,
        detail="Unable to get a valid response from the AI service."
    )

@app.get("/health")
async def health_check():
    return {
        "status": "healthy",
        "message": "API is running"
    }
@app.post("/analyze")
async def analyze_resume(request: ResumeRequest):
    request_id = str(uuid.uuid4())
    logger.info("Request started: %s", request_id)
    try:
        tokens = count_tokens(request.resume_text)
        if tokens > MAX_TOKENS:
            logger.warning(
                "Resume is too long: %s",
                request_id
            )

            raise HTTPException(
                status_code=413,
                detail="Resume is too long. Maximum limit is 4000 tokens."
            )
        result = await analyze_with_retry(
            request.resume_text,
            request.job_description,
            request.simulate_error
        )
        result["token_usage"] = tokens
        result["request_id"] = request_id
        logger.info("Request completed: %s", request_id)
        return result
    except HTTPException:
        logger.error("Request failed: %s", request_id)
        raise
    except Exception:
        logger.exception("Unexpected error: %s", request_id)

        raise HTTPException(
            status_code=502,
            detail="Something went wrong while analyzing the resume."
        )

@app.post("/analyze-batch")
async def analyze_batch(requests: list[ResumeRequest]):
    async def process_resume(request):
        async with semaphore:
            try:
                tokens = count_tokens(request.resume_text)
                if tokens > MAX_TOKENS:
                    return {
                        "status": "failed",
                        "status_code": 413,
                        "message": "Resume is too long."
                    }
                result = await analyze_with_retry(
                    request.resume_text,
                    request.job_description,
                    request.simulate_error
                )
                result["token_usage"] = tokens
                return {
                    "status": "success",
                    "result": result
                }

            except HTTPException as error:

                return {
                    "status": "failed",
                    "status_code": error.status_code,
                    "message": error.detail
                }
    results = await asyncio.gather(
        *[process_resume(item) for item in requests]
    )
    return {
        "total": len(results),
        "results": results
    }
