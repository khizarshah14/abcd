# Rental Marketplace MVP

## 1. MVP Purpose
A hyper-local, trust-first, high-conversion rental marketplace designed to validate the peer-to-peer rental model in Pakistan. The platform connects owners with idle items to renters who need them, facilitating secure transactions via local payment methods.

## 2. Core Features
*   **User Accounts**: Email/Phone signup, JWT Auth, Profiles.
*   **Listings**: Create, Edit, Delete, Availability Management, S3 Image Uploads.
*   **Discovery**: Keyword Search, Filters (Category, Price, Location), Map View.
*   **Bookings**: Date selection, Price calculation, Owner Approval flow.
*   **Payments**: Integrated local gateways (Easypaisa, JazzCash, etc.), Escrow system, Commission logic.
*   **Localization**: English/Urdu language switching.
*   **Reviews**: Two-sided rating system.
*   **Messaging**: Real-time chat for accepted bookings.
*   **Notifications**: Email, SMS, In-app alerts.
*   **Admin Panel**: Operations management.

## 3. Tech Stack
*   **Backend**: Python 3.12, Flask, SQLAlchemy, PostgreSQL, Redis, Celery.
*   **Frontend**: Jinja2 Templates, Bootstrap 5, Vanilla JS + HTMX.
*   **Infrastructure**: Docker, AWS (EC2, RDS, S3, CloudFront).

## 4. Prerequisites
*   Python 3.12+
*   Docker & Docker Compose
*   Node.js (optional, for frontend asset management if needed)
*   Git
*   AWS Account (for S3, SES)
*   Payment Gateway Credentials (Sandbox/Live)

## 5. Step-by-Step Implementation Guide

### Phase 1: Project Setup & Infrastructure

#### 1.1 Initialize Project
```bash
mkdir rental-marketplace
cd rental-marketplace
git init
python -m venv venv
source venv/bin/activate  # Windows: venv\Scripts\activate
```

#### 1.2 Directory Structure
Create the following structure:
```
rental-marketplace/
├── app/
│   ├── __init__.py
│   ├── auth/
│   ├── listings/
│   ├── bookings/
│   ├── payments/
│   ├── messaging/
│   ├── static/
│   └── templates/
├── config.py
├── run.py
├── requirements.txt
├── Dockerfile
└── docker-compose.yml
```

#### 1.3 Docker Setup
Create `docker-compose.yml` for PostgreSQL and Redis:
```yaml
version: '3.8'
services:
  db:
    image: postgres:15
    environment:
      POSTGRES_USER: user
      POSTGRES_PASSWORD: password
      POSTGRES_DB: rental_db
    ports:
      - "5432:5432"
    volumes:
      - postgres_data:/var/lib/postgresql/data

  redis:
    image: redis:7
    ports:
      - "6379:6379"

volumes:
  postgres_data:
```

#### 1.4 Install Dependencies
Create `requirements.txt`:
```
Flask
Flask-SQLAlchemy
Flask-Migrate
Flask-Login
Flask-JWT-Extended
psycopg2-binary
redis
celery
boto3
Pillow
python-dotenv
gunicorn
```
Run: `pip install -r requirements.txt`

### Phase 2: Backend Core

#### 2.1 Database Configuration
In `config.py`:
```python
import os

class Config:
    SQLALCHEMY_DATABASE_URI = os.getenv('DATABASE_URL', 'postgresql://user:password@localhost/rental_db')
    SQLALCHEMY_TRACK_MODIFICATIONS = False
    SECRET_KEY = os.getenv('SECRET_KEY', 'dev-key')
    # Add S3, Redis, Mail configs here
```

#### 2.2 User Model & Auth
In `app/auth/models.py`:
*   Define `User` class with fields: `id`, `email`, `phone`, `password_hash`, `is_verified`, `profile_pic`.
*   Implement password hashing with `werkzeug.security`.

In `app/auth/routes.py`:
*   `/register`: Handle Email/Phone registration.
*   `/login`: Issue JWT tokens.
*   `/profile`: View/Edit profile.

### Phase 3: Listings & Search

#### 3.1 Listing Model
In `app/listings/models.py`:
*   Define `Listing` class: `title`, `description`, `price_per_day`, `location`, `owner_id`.
*   Define `ListingImage` class: `url`, `listing_id`.

#### 3.2 S3 Integration
*   Configure `boto3` client in `app/utils/s3.py`.
*   Create upload route that accepts files, uploads to S3, and saves URL to DB.

#### 3.3 Search Logic
*   Implement full-text search using SQLAlchemy filters or PostgreSQL `tsvector`.
*   Create filters for Category, Price Range, and Location.

### Phase 4: Booking & Payments

#### 4.1 Booking Model
In `app/bookings/models.py`:
*   Define `Booking`: `listing_id`, `renter_id`, `start_date`, `end_date`, `total_price`, `status` (pending, accepted, rejected, completed).

#### 4.2 Payment Logic
*   **Escrow**: When booking is requested/accepted, funds are "held" (logically or via payment provider hold).
*   **Commission**: Calculate platform fee (e.g., 10%).
*   **Payout**: Create a Celery task to release funds to Owner after rental end date + buffer.

### Phase 5: Frontend Integration

#### 5.1 Base Template
Create `app/templates/base.html` with Bootstrap 5 CDN links and a responsive Navbar.

#### 5.2 Views
*   **Home**: Featured listings, Search bar.
*   **Listing Detail**: Carousel for images, Booking form, Owner info.
*   **Dashboard**: Tabs for "My Listings", "My Bookings", "My Rentals".

#### 5.3 Language Switching
*   Use `Flask-Babel` or a custom dictionary approach.
*   Store preference in Cookie.
*   Create `en.json` and `ur.json` for translations.

### Phase 6: Deployment

#### 6.1 Production Config
*   Set `FLASK_ENV=production`.
*   Use Gunicorn as WSGI server: `gunicorn -w 4 run:app`.
*   Set up Nginx as reverse proxy.

#### 6.2 CI/CD
*   Create `.github/workflows/deploy.yml` to build Docker image and push to AWS ECR, then deploy to EC2.

## 6. Running Locally
1.  Start services: `docker-compose up -d`
2.  Apply migrations: `flask db upgrade`
3.  Run app: `flask run`
4.  Access at `http://localhost:5000`

## 7. API Documentation
(Brief overview of key endpoints)
*   `POST /api/auth/register`
*   `POST /api/auth/login`
*   `GET /api/listings`
*   `POST /api/bookings`

## 8. Contributing
1.  Fork the repo.
2.  Create a feature branch.
3.  Submit a Pull Request.
