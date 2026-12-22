import os
import re
import pymupdf
import tiktoken
resume_folder = "resumes"
tokenizer = tiktoken.get_encoding("cl100k_base")

def clean_text(text):
    text = re.sub(r"[ \t]+", " ", text)
    text = re.sub(r"(?m)^\s*\d+\s*$", "", text)
    text = re.sub(
        r"(?im)^\s*(resume|curriculum vitae)\s*$", "", text
    )
    text = re.sub(r"\n+", "\n", text)
    return text.strip()

def read_resume(path):

    try:
        if not os.path.exists(path):
            return None, "File not found"
        file_type = os.path.splitext(path)[1].lower()
        if file_type == ".pdf":
            pdf = pymupdf.open(path)
            text = ""
            for page in pdf:
                text += page.get_text() + "\n"
            pdf.close()
            if not text.strip():
                return None, "No text found (scanned or empty PDF)"

        elif file_type == ".txt":
            with open(path, "r", encoding="utf-8") as file:
                text = file.read()
        else:
            return None, "Unsupported file format"

        if not text.strip():
            return None, "Resume is empty"
        text = clean_text(text)
        return text, None
    except Exception as error:
        return None, str(error)
    
print("          AI RESUME ANALYZER")

if not os.path.exists(resume_folder):
    print("Resume folder not found.")

else:

    for filename in sorted(os.listdir(resume_folder)):

        file_path = os.path.join(resume_folder, filename)

        if filename.lower().endswith((".pdf", ".txt")):

            resume_text, error = read_resume(file_path)

            if error:

                print(f"{filename}: Error - {error}")

            else:

                character_count = len(resume_text)
                token_count = len(tokenizer.encode(resume_text))

                print(
                    f"{filename}: {character_count} characters, "
                    f"{token_count} tokens"
                )


print("\nResume processing completed.")

