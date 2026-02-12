# SwiftIndia Online Ticket Booking

SwiftIndia is a Django-based web app for online ticket booking.

## Features
- Browse routes and seats
- Book tickets
- Payment flow
- Booking history

## Tech Stack
- Python 3
- Django
- SQLite (default)

## Getting Started
1. Create and activate a virtual environment.
2. Install dependencies.
3. Run migrations.
4. Start the server.

```bash
python -m venv venv
venv\Scripts\activate
pip install -r requirements.txt
python manage.py migrate
python manage.py runserver
```

Open `http://127.0.0.1:8000/` in your browser.

## Project Structure
- `booking/` app for booking logic
- `swiftroute_project/` Django project settings and URLs
- `templates/` HTML templates

## Notes
- The default database is `db.sqlite3`.
- Static and media directories are not committed by default.
