import json
import re
from main import SKILLS, SKILL_ALIASES, extract_skills
def baseline_extract(resume_text):
    found_skills = []
    for skill in SKILLS:

        pattern = r"\b" + re.escape(skill) + r"\b"

        if re.search(pattern, resume_text, re.IGNORECASE):
            found_skills.append(skill)

    return found_skills

def improved_extract(resume_text):
    return extract_skills(resume_text)["skills"]
def calculate_metrics(expected, predicted):

    expected = set(expected)
    predicted = set(predicted)
    true_positive = len(expected & predicted)
    false_positive = len(predicted - expected)
    false_negative = len(expected - predicted)
    precision = (
        true_positive / (true_positive + false_positive)
        if true_positive + false_positive else 0
    )
    recall = (
        true_positive / (true_positive + false_negative)
        if true_positive + false_negative else 0
    )
    accuracy = (
        true_positive / len(expected | predicted)
        if expected | predicted else 1
    )

    return precision, recall, accuracy

def evaluate_method(resumes, extraction_function, method_name):

    totals = {
        "precision": 0,
        "recall": 0,
        "accuracy": 0
    }
    print("\n" + "=" * 55)
    print(method_name)
    print("=" * 55)

    for item in resumes:

        expected = item["expected_skills"]
        predicted = extraction_function(item["resume"])

        precision, recall, accuracy = calculate_metrics(
            expected, predicted
        )
        totals["precision"] += precision
        totals["recall"] += recall
        totals["accuracy"] += accuracy
        print(f"\nResume {item['id']}")
        print("Expected:", expected)
        print("Extracted:", predicted)
        print(f"Precision: {precision:.2f}")
        print(f"Recall: {recall:.2f}")
        print(f"Accuracy: {accuracy:.2f}")

    count = len(resumes)

    averages = {
        metric: value / count
        for metric, value in totals.items()
    }

    print("\nAverage results:")
    for metric, value in averages.items():
        print(f"{metric.capitalize()}: {value:.4f}")

    return averages


def main():

    with open("golden_set.json", "r", encoding="utf-8") as file:
        resumes = json.load(file)

    print("\nTASK 19 - BASELINE VS IMPROVED EVALUATION")
    baseline_results = evaluate_method(
        resumes,
        baseline_extract,
        "BASELINE EXTRACTION"
    )

    improved_results = evaluate_method(
        resumes,
        improved_extract,
        "IMPROVED EXTRACTION"
    )

    print("\n" + "=" * 55)
    print("FINAL COMPARISON")
    print("=" * 55)

    for metric in ["precision", "recall", "accuracy"]:

        before = baseline_results[metric]
        after = improved_results[metric]
        difference = after - before
        print(f"\n{metric.capitalize()}")
        print(f"Before improvement: {before:.4f}")
        print(f"After improvement:  {after:.4f}")
        print(f"Improvement:        {difference:+.4f}")
    second_run = evaluate_method(
        resumes,
        improved_extract,
        "SECOND IMPROVED RUN"
    )
    differences = [
        abs(improved_results[metric] - second_run[metric])
        for metric in ["precision", "recall", "accuracy"]
    ]

    average_difference = sum(differences) / len(differences)

    print("\nAverage score difference between two improved runs:")
    print(f"{average_difference:.4f}")


if __name__ == "__main__":
    main()
