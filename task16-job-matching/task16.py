import json
import csv
from pathlib import Path

with open("resume_data.json", "r", encoding="utf-8") as file:
    resumes = json.load(file)

with open("job_descriptions.json", "r", encoding="utf-8") as file:
    jobs = json.load(file)

def normalize(text):
    return text.lower().replace("-", " ").strip()

def match_resume(resume, job):

    required_skills = job["required_skills"]

    resume_text = " ".join(
        resume.get("skills", [])
        + resume.get("strengths", [])
    )
    resume_text = normalize(resume_text)
    matched_skills = []
    missing_skills = []
    for skill in required_skills:
        skill_text = normalize(skill)

        if skill_text in resume_text:
            matched_skills.append(skill)
        else:
            missing_skills.append(skill)

    total_required = len(required_skills)
    matched_count = len(matched_skills)

    score = round((matched_count / total_required) * 100)

    reasoning = (
        f"The candidate matches {matched_count} out of "
        f"{total_required} required skills. "
        f"{len(missing_skills)} required skills are missing."
    )
    return {
        "score": score,
        "matched_skills": matched_skills,
        "missing_skills": missing_skills,
        "reasoning": reasoning
    }

all_results = []
ranking_results = []

print("=" * 65)
print("TASK 16 - JOB DESCRIPTION MATCHING")
print("=" * 65)
print("Scoring method: Deterministic local skill matching")
print("Consistency test: Two identical local runs")
print("LLM API: Not used (API credits unavailable)")

for job_name, job in jobs.items():

    print("\n" + "=" * 65)
    print("JOB:", job_name)
    print("=" * 65)

    job_results = []

    for filename, resume in resumes.items():

        candidate = resume.get("candidate_name", "Unknown")

        run1 = match_resume(resume, job)
        run2 = match_resume(resume, job)
        consistent = run1["score"] == run2["score"]
        result = {
            "job": job_name,
            "resume": filename,
            "candidate_name": candidate,
            "run1_score": run1["score"],
            "run2_score": run2["score"],
            "score": run1["score"],
            "consistent": consistent,
            "matched_skills": run1["matched_skills"],
            "missing_skills": run1["missing_skills"],
            "reasoning": run1["reasoning"]
        }

        job_results.append(result)
        all_results.append(result)
    job_results.sort(
        key=lambda item: item["score"],
        reverse=True
    )
    print("\nRANKING TABLE")
    print("-" * 65)
    for rank, result in enumerate(job_results, start=1):

        result["rank"] = rank
        ranking_results.append(result)

        print(
            f"Rank {rank}: {result['candidate_name']} "
            f"({result['resume']})"
        )
        print("Score:", result["score"], "/ 100")
        print("Matched:", result["matched_skills"])
        print("Missing:", result["missing_skills"])
        print("Consistent:", result["consistent"])
        print("-" * 40)

consistent_count = sum(
    1 for item in all_results if item["consistent"]
)
print("\n" + "=" * 65)
print("CONSISTENCY SUMMARY")
print("=" * 65)
print("Total resume-job pairs:", len(all_results))
print("Consistent pairs:", consistent_count)
print("Inconsistent pairs:", len(all_results) - consistent_count)
print(
    "Note: Both runs use the same deterministic local method. "
    "This is not an LLM temperature-0 test."
)

with open(
    "ranking_table.csv",
    "w",
    newline="",
    encoding="utf-8"
) as file:

    fieldnames = [
        "job",
        "rank",
        "candidate_name",
        "resume",
        "score",
        "run1_score",
        "run2_score",
        "consistent",
        "matched_skills",
        "missing_skills",
        "reasoning"
    ]

    writer = csv.DictWriter(
        file,
        fieldnames=fieldnames
    )

    writer.writeheader()

    for result in ranking_results:

        row = result.copy()

        row["matched_skills"] = ", ".join(
            row["matched_skills"]
        )

        row["missing_skills"] = ", ".join(
            row["missing_skills"]
        )

        writer.writerow(row)

with open(
    "task16_output.txt",
    "w",
    encoding="utf-8"
) as file:
    file.write("TASK 16 - JOB DESCRIPTION MATCHING\n")
    file.write("=" * 50 + "\n")
    file.write("Method: Local deterministic skill matching\n")
    file.write("API status: Not used - no API credits\n\n")
    for job_name in jobs:
        file.write("\nJOB: " + job_name + "\n")
        file.write("-" * 50 + "\n")

        job_results = [
            item for item in ranking_results
            if item["job"] == job_name
        ]

        for result in job_results:

            file.write(
                f"\nRank {result['rank']}: "
                f"{result['candidate_name']}\n"
            )

            file.write(
                f"Resume: {result['resume']}\n"
            )

            file.write(
                f"Score: {result['score']}/100\n"
            )

            file.write(
                f"Matched skills: "
                f"{result['matched_skills']}\n"
            )

            file.write(
                f"Missing skills: "
                f"{result['missing_skills']}\n"
            )

            file.write(
                f"Reasoning: {result['reasoning']}\n"
            )

            file.write(
                f"Run 1: {result['run1_score']} | "
                f"Run 2: {result['run2_score']} | "
                f"Consistent: {result['consistent']}\n"
            )

            file.write("-" * 40 + "\n")

    file.write("\nConsistency summary\n")
    file.write(
        f"Consistent pairs: {consistent_count}/"
        f"{len(all_results)}\n"
    )
print("\n" + "=" * 65)
print("TASK 16 COMPLETED")
print("=" * 65)
print("Total resumes:", len(resumes))
print("Total jobs:", len(jobs))
print("Total comparisons:", len(all_results))
print("Ranking saved: ranking_table.csv")
print("Full results saved: task16_output.txt")
