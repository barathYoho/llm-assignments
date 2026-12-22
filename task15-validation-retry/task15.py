import json
from pathlib import Path
from openai import OpenAI
from pydantic import BaseModel, Field, ValidationError

MODEL = "gpt-4o-mini"
MAX_ATTEMPTS = 3
class ResumeData(BaseModel):
    candidate_name: str | None = None
    skills: list[str] = Field(min_length=1)
    years_of_experience: int = Field(ge=0, le=50)
    education: list[str] = Field(default_factory=list)
    strengths: list[str] = Field(default_factory=list)
    gaps: list[str] = Field(default_factory=list)

client = OpenAI()
def extract_resume(resume_text, filename):

    logs = []
    previous_error = ""

    for attempt in range(1, MAX_ATTEMPTS + 1):

        print(f"\nAttempt {attempt}")

        prompt = f"""
Extract information from the following resume.

Return only a valid JSON object with these fields:
- candidate_name
- skills
- years_of_experience
- education
- strengths
- gaps

Rules:
1. Never invent information.
2. Skills must contain at least one item.
3. Years of experience must be between 0 and 50.
4. If experience is not mentioned, use 0.
5. If information is missing, use null or an empty list.
6. Correct the previous validation error if one is provided.

Previous validation error:
{previous_error}

Resume:
{resume_text}
"""

        try:

            response = client.chat.completions.create(
                model=MODEL,
                temperature=0,
                response_format={"type": "json_object"},
                messages=[
                    {
                        "role": "system",
                        "content": "You are a careful resume extraction assistant."
                    },
                    {
                        "role": "user",
                        "content": prompt
                    }
                ]
            )

            output = response.choices[0].message.content

            usage = response.usage

            input_tokens = usage.prompt_tokens if usage else 0
            output_tokens = usage.completion_tokens if usage else 0
            total_tokens = usage.total_tokens if usage else 0
            try:

                result = ResumeData.model_validate_json(output)

                logs.append({
                    "attempt": attempt,
                    "status": "success",
                    "input_tokens": input_tokens,
                    "output_tokens": output_tokens,
                    "total_tokens": total_tokens
                })

                print("Validation successful!")

                return {
                    "status": "success",
                    "data": result.model_dump(),
                    "attempts": logs
                }

            except ValidationError as error:

                previous_error = str(error)

                logs.append({
                    "attempt": attempt,
                    "status": "validation error",
                    "error": previous_error,
                    "input_tokens": input_tokens,
                    "output_tokens": output_tokens,
                    "total_tokens": total_tokens
                })

                print("Validation error:")
                print(previous_error)

                if attempt < MAX_ATTEMPTS:
                    print("Sending error feedback for retry...")

        except Exception as error:

            logs.append({
                "attempt": attempt,
                "status": "API error",
                "error": str(error),
                "input_tokens": 0,
                "output_tokens": 0,
                "total_tokens": 0
            })

            print("API error:", error)
            return {
                "status": "failure",
                "message": "API request failed. Check API credits and connection.",
                "attempts": logs
            }

    return {
        "status": "failure",
        "message": "Validation failed after 3 attempts.",
        "attempts": logs
    }
def main():

    all_results = {}

    resume_files = [
        "messy_resume.txt",
        "empty_resume.txt"
    ]

    for filename in resume_files:

        print("\n" + "=" * 50)
        print("Resume:", filename)
        print("=" * 50)

        file_path = Path(filename)
        if not file_path.exists():

            all_results[filename] = {
                "status": "failure",
                "message": "Resume file not found.",
                "attempts": []
            }

            print("Error: Resume file not found.")
            continue

        resume_text = file_path.read_text(
            encoding="utf-8"
        ).strip()
        if not resume_text:

            all_results[filename] = {
                "status": "failure",
                "message": "Resume is empty. No information available.",
                "attempts": [
                    {
                        "attempt": 0,
                        "status": "skipped",
                        "input_tokens": 0,
                        "output_tokens": 0,
                        "total_tokens": 0
                    }
                ]
            }

            print("Status: failure - Resume is empty.")
            continue

        result = extract_resume(resume_text, filename)

        all_results[filename] = result

        print("\nFinal status:", result["status"])

        for log in result["attempts"]:

            print(
                f"Attempt {log['attempt']} | "
                f"Status: {log['status']} | "
                f"Input tokens: {log['input_tokens']} | "
                f"Output tokens: {log['output_tokens']} | "
                f"Total tokens: {log['total_tokens']}"
            )
    with open(
        "task15_output.txt",
        "w",
        encoding="utf-8"
    ) as file:

        json.dump(
            all_results,
            file,
            indent=4
        )

    print("\n" + "=" * 50)
    print("TASK 15 COMPLETED")
    print("=" * 50)
    print("Output saved to task15_output.txt")


if __name__ == "__main__":
    main()
