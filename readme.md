# Property Management System

A REST API for managing properties, units, members (tenants), and rental contracts.
Built with Django + Django REST Framework, JWT authentication, and PostgreSQL.

## Requirements
- Python 3.11+
- PostgreSQL

## Setup

1. Clone and enter the project:
   ```
   git clone https://github.com/RaKAsHASH/property-management.git
   cd property-management-system
   ```

2. Create and activate a virtual environment:
   ```
   python3 -m venv .venv
   source .venv/bin/activate
   ```

3. Install dependencies:
   ```
   pip install -r requirements.txt
   ```

4. Create the PostgreSQL database (in `psql`):
   ```sql
   CREATE DATABASE property_app OWNER <your_db_user>;
   ```

5. Configure environment variables — copy the example and fill in your values:
   ```
   cp .env.example .env
   ```

6. Run migrations:
   ```
   python manage.py migrate
   ```

7. (Optional) Create an admin user for the Django admin at `/admin`:
   ```
   python manage.py createsuperuser
   ```

8. Start the server:
   ```
   python manage.py runserver
   ```

The API runs at `http://127.0.0.1:8000/api/`.

## Authentication
All endpoints except register/login require a JWT.
1. `POST /api/auth/register` with an email and password.
2. `POST /api/auth/login` with the same credentials to get an `access` token.
3. Send it on every other request as a header: `Authorization: Bearer <access>`.

## Endpoints
| Method | Path | Purpose |
|---|---|---|
| POST | /api/auth/register | Register a staff user |
| POST | /api/auth/login | Get JWT tokens |
| POST | /api/properties | Create a property |
| GET  | /api/properties | List properties |
| GET  | /api/properties/:id | One property |
| POST | /api/properties/:id/units | Add a unit to a property |
| GET  | /api/units?status= | List units (optional status filter) |
| POST | /api/members | Create a member |
| GET  | /api/members | List members |
| POST | /api/contracts | Create a contract |
| GET  | /api/contracts?active=true | List contracts (optional active filter) |