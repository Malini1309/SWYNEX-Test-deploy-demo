# SWYNEX Test and Deploy Demo

## Project
Recruitment Portal - Task 4: Test and Deploy Demo

## Objective
Test invalid status transitions and unauthorized access before demo deployment.

## Input
- practice-data.csv
- 24 records
- Fields: application_id, role, status, submitted_date, reviewer_role

## Workflow
Original Input -> Validation Testing -> QA Report -> Demo Deployment

## Valid Transitions
- open -> pending
- pending -> closed

## Invalid Transitions
- closed -> open
- closed -> pending
- open -> closed

## Access Rule
- recruiter: Allowed to update status
- viewer: Not allowed to update status

## Files
- app.py
- requirements.txt
- practice-data.csv
- data-dictionary.csv
- validation.csv
- qa-report.md

## Setup
pip install -r requirements.txt
streamlit run app.py

## Limitations
- Synthetic practice data only
- No real authentication system
- Demo deployment only, not production
