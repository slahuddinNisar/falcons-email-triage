
# Falcons Sports Club - Email Triage Tool Handover

## 1. Project Overview

This tool uses the Groq AI API to classify Falcons Sports Club emails into three categories:

- Booking
- Fee
- General

It processes emails from the sample dataset and saves the classification results.

## 2. How to Use the Tool

### Requirements
- Python installed
- Groq API key
- Groq Python library

### Install the library

```powershell
python -m pip install groq
```

### Set the API key

In PowerShell:

```powershell
$env:GROQ_API_KEY="your_api_key"
```

### Run the classification script

```powershell
python scripts/classify_emails.py
```

The script processes all 20 sample emails.

## 3. Output Files

- `results/results_full.json` - Contains the classification of all 20 emails.
- `results/results_test.json` - Contains the initial test results for 5 emails.
- `reports/summary_report.txt` - Shows the number of emails in each category.
- `logs/errors.log` - Stores errors encountered during classification.

## 4. Summary Report

The summary report shows:

- Total emails processed.
- Number of Booking emails.
- Number of Fee emails.
- Number of General emails.
- Number of Unclassified emails.

## 5. Error Handling

The tool uses try/except to handle API or classification errors. Invalid classifications are marked as Unclassified, and errors are recorded in the log file.

## 6. What This Tool Does Not Do

- It does not send emails.
- It does not reply to emails automatically.
- It does not delete or move emails from an inbox.
- It does not connect directly to the club's email inbox.
- It does not guarantee that every AI classification is correct.
- It does not replace human review.

## 7. Limitations

- Classification depends on the quality of the email content.
- AI may sometimes misunderstand an email.
- A working internet connection and valid Groq API key are required.
- API availability and usage limits may affect processing.
- The current project uses sample emails rather than a live email inbox.

## 8. Maintenance

To add more sample emails, update:

`data/sample_emails.json`

Run the classification script again to generate updated results, then run the summary script:

```powershell
python scripts/create_summary.py
```

## 9. Project Handover

The project source code, prompt, results, logs, summary report, and documentation are maintained in the GitHub repository.
