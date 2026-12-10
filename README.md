
# AI Email Triage for Falcons Sports Club

## Project Overview

The AI Email Triage project aims to help Falcons Sports Club manage incoming emails more efficiently.

The club receives many emails about bookings, membership fees, events, complaints, and general enquiries.

This project will eventually use Artificial Intelligence and Large Language Models (LLMs) to classify emails into different categories and help prioritize important requests.

## Current Task - Task 1

This task focuses on setting up the Python project structure and creating a sample dataset of 20 realistic club emails.

The AI classification functionality will be developed in later tasks.

## Project Structure

```text
falcons-email-triage/
│
├── data/
│   └── sample_emails.json
│
└── README.md
```

## Dataset Information

The sample_emails.json file contains exactly 20 sample emails.

Each email contains three fields:

- id: A unique identification number for the email.
- subject: The subject of the email.
- body: The actual email message.

The dataset covers different topics, including:

- Bookings and reservations
- Membership fees and payments
- Sports events and tournaments
- General enquiries
- Complaints and facility issues

## How to View the Dataset

1. Open the project folder.
2. Open the data folder.
3. Open sample_emails.json using VS Code or any text editor.
4. Review the sample email objects.

## How to Add More Emails

To add another email:

1. Open data/sample_emails.json.
2. Add a comma after the previous email object.
3. Create a new object with id, subject, and body fields.
4. Give the new email a unique ID.
5. Save the file.

Example:

{
  "id": 21,
  "subject": "New Sports Facility Enquiry",
  "body": "Hello, I would like information about the new sports facilities."
}

Make sure that the JSON syntax is valid.

## Technologies Used

- Python
- JSON
- Git
- GitHub
- Visual Studio Code

## Project Status

Task 1: Project setup and sample email dataset - Completed.

Future tasks will include developing the AI classification prompt, processing emails, handling errors, and generating a summary report.





## Task 2: Email Classification Prompt Test

This task tests an AI prompt that classifies emails into three categories:
Booking, Fee, and General.

### Project files
- prompts/classify_prompt.txt: Contains the email classification instructions.
- scripts/test_prompt.py: Reads five emails and sends them to the Groq AI model.
- results/results_test.json: Stores the five classification results.

### How to run

1. Install the required library:

   pip install groq

2. Set your Groq API key in PowerShell:

   $env:GROQ_API_KEY="your_api_key"

3. Run the script:

   python scripts/test_prompt.py

The script reads five sample emails, classifies them, validates the categories, and saves the results in results/results_test.json.






---

## Task 3: Full Email Classification and Error Handling

In this task, I updated the email classification system to process all 20 sample emails using the Groq API.

### Features
- Processes all 20 sample emails.
- Uses try/except for API error handling.
- Validates AI-generated categories.
- Assigns Unclassified when classification fails or the category is invalid.
- Logs errors in logs/errors.log.
- Saves classification results in results/results_full.json.

### Files
- `scripts/classify_emails.py` - Main classification script.
- `results/results_full.json` - Contains all 20 classification results.
- `logs/errors.log` - Stores classification errors.

### How to Run

Set the Groq API key in PowerShell:

`$env:GROQ_API_KEY="your_api_key"`

Run the script:

`python scripts/classify_emails.py`






---

## Task 4: Summary Report and Project Handover

Created a summary report showing the classification counts for all 20 emails.

### Summary Report
See `reports/summary_report.txt` for the category counts.

### Handover Documentation
For installation instructions, usage, output explanations, and limitations, see the [HANDOVER.md](HANDOVER.md) document.

