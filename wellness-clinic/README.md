# Wellness Clinic

A simple desktop app (Python + Tkinter) for a clinic front desk. Patients enter their name, date of birth, and gender to register or check in, select their symptoms, get a basic diagnosis suggestion, and book an appointment with the right kind of doctor.

## Features
- Patient registration / returning-patient lookup (MySQL-backed)
- Symptom checklist across categories (general, respiratory, gastrointestinal, etc.)
- Simple rule-based diagnosis suggestion
- Appointment booking with time slot selection

## Requirements
- Python 3
- MySQL server running locally, with a `clinic` database containing `users` and `doctors` tables

## Setup
1. Install dependencies:
   ```
   pip install -r requirements.txt
   ```
2. Set your MySQL connection details as environment variables (see `main.py`), or edit the `connect()` function with your local credentials.
3. Run the app:
   ```
   python main.py
   ```

## Note
This is a learning project and not intended for real medical diagnosis.
