# 🏥 Hospital Appointment Booking System

A full-stack web application for managing hospital appointments between doctors and patients, built with Django.

## Features

- **Role-based Authentication** — Separate registration and dashboards for Doctors and Patients
- **Appointment Booking** — Patients can browse doctors and book available time slots
- **Double-Booking Prevention** — Database-level constraint (`unique_together`) ensures no two patients can book the same doctor at the same date/time
- **Prescription Management** — Doctors can add prescriptions and mark appointments as completed
- **Profile Management** — Users can update their personal/professional details
- **Admin Panel** — Django's built-in admin for managing all records

## Tech Stack

- **Backend:** Python, Django
- **Frontend:** HTML, CSS
- **Database:** SQLite

## Database Design

- `Profile` — extends Django's User model with a role (doctor/patient)
- `Doctor` — specialization, fees, available days
- `Patient` — age, address
- `Appointment` — links doctor + patient with date/time/status, has a unique constraint on (doctor, date, time_slot) to prevent double-booking
- `Prescription` — linked one-to-one with an appointment

## Installation & Setup

```bash
# Clone the repository
git clone <your-repo-url>
cd hospital_appointment

# Create and activate virtual environment
python -m venv venv
venv\Scripts\activate      # Windows
source venv/bin/activate   # Mac/Linux

# Install dependencies
pip install -r requirements.txt

# Run migrations
python manage.py migrate

# Create admin account
python manage.py createsuperuser

# Run the server
python manage.py runserver
```

Visit `http://127.0.0.1:8000/register/` to get started.



## Future Improvements

- Email notifications for appointment confirmations
- Search/filter doctors by specialization
- Appointment cancellation
- Payment integration