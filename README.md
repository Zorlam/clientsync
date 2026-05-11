# ClientSync Dashboard

ClientSync Dashboard is a lightweight business automation system built with Flask that simulates real-world customer data synchronization workflows. It connects to an external API, stores structured data in a database, and provides a clean dashboard for monitoring sync activity, logs, and analytics.

The project is designed to demonstrate backend engineering skills, API integration, scheduling automation, and full-stack web application structure.

---

## Key Features

### Authentication
- Secure user login and logout system
- Session-based access control using Flask-Login

### Dashboard Analytics
- Overview of total synced records
- Success and failure metrics
- Last sync timestamp
- Live system status indicators

### Data Synchronization
- Manual sync trigger via dashboard or API
- Automated background sync every 5 minutes using APScheduler
- Fetches data from external API and stores it in a structured database
- Prevents duplicate entries during sync operations

### Customer Management
- View all synced customer records
- Search and filter by status or name
- Structured and paginated data display

### Sync Logs
- Full history of sync operations
- Tracks success, failure, and error messages
- Timestamped logging for debugging and monitoring

### Data Export
- Export customer data to CSV format for external use

### REST API
- `/api/sync/trigger` — Manually trigger data sync
- `/api/sync/status` — Get last sync status
- `/api/sync/logs` — Retrieve sync history
- `/api/customers` — Fetch customer data with filters
- `/api/customers/export` — Download data as CSV
- `/api/stats` — Dashboard metrics

---

## Tech Stack

**Backend**
- Python
- Flask
- SQLAlchemy
- Flask-Login
- APScheduler

**Frontend**
- HTML
- CSS
- Vanilla JavaScript

**Database**
- SQLite (development)
- Easily configurable to PostgreSQL for production

---

## Architecture Overview

- Flask application structured using modular Blueprints
- Service layer handles API integration and sync logic
- SQLAlchemy ORM manages database operations
- APScheduler runs background sync jobs
- REST API layer enables frontend-backend communication

---

## Project Structure

```text
app/
├── models/
├── routes/
├── services/
├── templates/
├── static/
├── extensions.py
└── __init__.py
Setup Instructions
# Clone repository
git clone https://github.com/yourusername/clientsync.git
cd clientsync

# Create virtual environment
python -m venv venv
venv\Scripts\activate  # Windows
source venv/bin/activate  # Mac/Linux

# Install dependencies
pip install -r requirements.txt

# Create environment variables
echo SECRET_KEY=your-secret-key > .env

# Run application
python run.py
Create Admin User
flask shell
from app.extensions import db
from app.models.user import User

user = User(username="admin")
user.set_password("password123")

db.session.add(user)
db.session.commit()
Design Goals

This project was built to simulate a real-world backend system used in business environments such as:

CRM data synchronization tools
SaaS admin dashboards
Internal business automation systems

The focus was on:

clean backend architecture
API-driven design
automation workflows
scalability and readability
Deployment Ready

The project is designed for deployment on:

Railway
Render
Heroku (legacy)
Any Flask-compatible cloud environment
Future Improvements
PostgreSQL migration
Role-based access control (admin vs user)
Email notifications on sync failure
Docker containerization
Frontend upgrade to React
Author

Built as a portfolio project to demonstrate backend development, API integration, and automation systems using Python and Flask.