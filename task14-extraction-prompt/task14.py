import json
with open("manual_extraction.json", "r", encoding="utf-8") as file:
    results = json.load(file)

with open("task14_output.txt", "w", encoding="utf-8") as file:
    file.write("TASK 14 - RESUME INFORMATION EXTRACTION\n")
    file.write("=" * 50 + "\n")
    file.write("Prompt Version: 1.0\n")
    file.write("Extraction Method: Manual\n")
    file.write("API Status: No credits available\n\n")
    for filename, details in results.items():
        file.write("\nResume: " + filename + "\n")
        file.write("-" * 40 + "\n")
        file.write(json.dumps(details, indent=4) + "\n")

print("Final output saved successfully!")
print("Total resumes recorded:", len(results))
