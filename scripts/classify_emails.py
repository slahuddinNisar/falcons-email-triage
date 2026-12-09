
import json
import os
import logging
from pathlib import Path

from groq import Groq

# Main project folder
PROJECT_DIR = Path(__file__).resolve().parent.parent

# File locations
EMAILS_FILE = PROJECT_DIR / "data" / "sample_emails.json"
PROMPT_FILE = PROJECT_DIR / "prompts" / "classify_prompt.txt"
RESULTS_DIR = PROJECT_DIR / "results"
RESULTS_FILE = RESULTS_DIR / "results_full.json"
LOGS_DIR = PROJECT_DIR / "logs"
LOG_FILE = LOGS_DIR / "errors.log"

# Create required folders and log file
RESULTS_DIR.mkdir(exist_ok=True)
LOGS_DIR.mkdir(exist_ok=True)
LOG_FILE.touch(exist_ok=True)

# Configure error logging
logging.basicConfig(
    filename=str(LOG_FILE),
    level=logging.ERROR,
    format="%(asctime)s - %(levelname)s - %(message)s",
    force=True
)

# Check API key
if not os.environ.get("GROQ_API_KEY"):
    raise RuntimeError(
        "GROQ_API_KEY is missing. Set it in PowerShell before running."
    )

# Read prompt and all emails
prompt = PROMPT_FILE.read_text(encoding="utf-8")

with EMAILS_FILE.open("r", encoding="utf-8") as file:
    emails = json.load(file)

print(f"Total emails found: {len(emails)}")

# Connect to Groq
client = Groq()

allowed_categories = {"Booking", "Fee", "General"}
results = []

# Process every email
for email in emails:
    email_id = email.get("id", "Unknown")
    print(f"Classifying email: {email_id}")

    # Default result if classification fails
    category = "Unclassified"
    reason = "Classification could not be completed."

    try:
        response = client.chat.completions.create(
            model="openai/gpt-oss-20b",
            messages=[
                {"role": "system", "content": prompt},
                {
                    "role": "user",
                    "content": (
                        f"Subject: {email['subject']}\n\n"
                        f"Email body: {email['body']}"
                    )
                }
            ],
            response_format={"type": "json_object"},
            temperature=0
        )

        answer = json.loads(response.choices[0].message.content)

        returned_category = answer.get("category")
        returned_reason = answer.get("reason")

        if returned_category not in allowed_categories:
            raise ValueError(
                f"Invalid category: {returned_category}"
            )

        if not isinstance(returned_reason, str) or not returned_reason.strip():
            raise ValueError("Missing or invalid reason.")

        category = returned_category
        reason = returned_reason

    except Exception:
        logging.exception(
            "Failed to classify email %s", email_id
        )

    results.append({
        "id": email_id,
        "category": category,
        "reason": reason
    })

# Save all results
with RESULTS_FILE.open("w", encoding="utf-8") as file:
    json.dump(results, file, indent=4, ensure_ascii=False)

print("\nClassification completed!")
print(f"Total processed: {len(results)}")
print(f"Results saved to: {RESULTS_FILE}")
print(f"Error log saved to: {LOG_FILE}")
