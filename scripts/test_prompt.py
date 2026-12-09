
import json
import os
from pathlib import Path

from groq import Groq

# Find the main project folder
PROJECT_DIR = Path(__file__).resolve().parent.parent

# File locations
EMAILS_FILE = PROJECT_DIR / "data" / "sample_emails.json"
PROMPT_FILE = PROJECT_DIR / "prompts" / "classify_prompt.txt"
RESULTS_DIR = PROJECT_DIR / "results"
RESULTS_FILE = RESULTS_DIR / "results_test.json"

# Check that the API key exists
if not os.environ.get("GROQ_API_KEY"):
    raise RuntimeError(
        "GROQ_API_KEY is missing. Set it in PowerShell before running the script."
    )

# Read the prompt
prompt = PROMPT_FILE.read_text(encoding="utf-8")

# Read the email dataset
with EMAILS_FILE.open("r", encoding="utf-8") as file:
    emails = json.load(file)

# Select the first 5 emails
test_emails = emails[:5]

if len(test_emails) < 5:
    raise ValueError("The dataset must contain at least 5 emails.")

# Connect to Groq
client = Groq()

allowed_categories = {"Booking", "Fee", "General"}
results = []

# Classify each email
for email in test_emails:
    print(f"Classifying email: {email['id']}")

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

    # Convert the AI response into a Python dictionary
    answer = json.loads(response.choices[0].message.content)

    category = answer.get("category")
    reason = answer.get("reason")

    # Verify the AI returned the required information
    if category not in allowed_categories:
        raise ValueError(
            f"Invalid category returned for email {email['id']}: {category}"
        )

    if not isinstance(reason, str) or not reason.strip():
        raise ValueError(f"Missing reason for email {email['id']}")

    results.append({
        "id": email["id"],
        "category": category,
        "reason": reason
    })

# Save all 5 classifications
RESULTS_DIR.mkdir(exist_ok=True)

with RESULTS_FILE.open("w", encoding="utf-8") as file:
    json.dump(results, file, indent=4, ensure_ascii=False)

print(f"\nSuccess! Classified {len(results)} emails.")
print(f"Results saved to: {RESULTS_FILE}")
