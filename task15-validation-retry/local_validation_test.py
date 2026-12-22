import json
from pydantic import BaseModel, Field, ValidationError
class ResumeData(BaseModel):
    candidate_name: str | None = None
    skills: list[str] = Field(min_length=1)
    years_of_experience: int = Field(ge=0, le=50)
    education: list[str] = Field(default_factory=list)
    strengths: list[str] = Field(default_factory=list)
    gaps: list[str] = Field(default_factory=list)
mock_responses = [
    {
        "candidate_name": "John Mathew",
        "skills": ["Python", "SQL"],
        "years_of_experience": 55,
        "education": ["B.Sc Computer Science"],
        "strengths": ["Problem solving"],
        "gaps": []
    },
    {
        "candidate_name": "John Mathew",
        "skills": ["Python", "SQL"],
        "years_of_experience": 5,
        "education": ["B.Sc Computer Science"],
        "strengths": ["Problem solving"],
        "gaps": []
    }
]

print("TASK 15 - LOCAL VALIDATION TEST")
print("=" * 45)
print("Mode: Simulated responses (no API calls)")

previous_error = ""

for attempt, response in enumerate(mock_responses, start=1):

    print(f"\nAttempt {attempt}")

    try:
        result = ResumeData.model_validate_json(
            json.dumps(response)
        )

        print("Validation successful!")
        print(json.dumps(result.model_dump(), indent=4))
        break

    except ValidationError as error:

        previous_error = str(error)

        print("Validation error:")
        print(previous_error)

        print("Error feedback prepared for retry.")

else:
    print("\nFailure: Validation failed after 2 attempts.")
