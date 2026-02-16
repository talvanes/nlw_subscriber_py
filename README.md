# NLW Python - Event Management API

A Flask-based REST API for event management with subscriber registration, referral link tracking, and ranking system. This project was built following clean architecture principles with separation of concerns between controllers, repositories, and entities.

## Table of Contents

- [Overview](#overview)
- [Features](#features)
- [Architecture](#architecture)
- [Project Structure](#project-structure)
- [Technologies](#technologies)
- [Prerequisites](#prerequisites)
- [Installation](#installation)
- [Database Setup](#database-setup)
- [Running the Application](#running-the-application)
- [API Endpoints](#api-endpoints)
- [Data Models](#data-models)
- [Validation](#validation)
- [Testing](#testing)
- [API Examples](#api-examples)

## Overview

This application provides a backend service for managing events and their subscribers. It supports:

- Creating events
- Registering subscribers to events
- Generating unique referral links for subscribers
- Tracking subscriber referrals
- Ranking subscribers by referral performance

## Features

### Event Management
- Create new events with unique names
- Prevent duplicate event creation
- Retrieve event information

### Subscriber Management
- Register subscribers to specific events
- Link subscribers to referral codes
- Query subscribers by referral link
- View subscriber rankings per event

### Referral System
- Generate unique referral links for event-subscriber pairs
- Track referrals through link associations
- Aggregate referral statistics for rankings

## Architecture

The project follows **Clean Architecture** principles with clear separation of concerns:

```
┌─────────────────────────────────────────────────────────────┐
│                      Presentation Layer                      │
│  (Routes, HTTP Types, Validators)                           │
├─────────────────────────────────────────────────────────────┤
│                      Business Logic Layer                    │
│  (Controllers)                                              │
├─────────────────────────────────────────────────────────────┤
│                      Data Access Layer                       │
│  (Repositories, Entities, Database Connection)              │
└─────────────────────────────────────────────────────────────┘
```

### Design Patterns Used

- **Repository Pattern**: Abstract data access through repository interfaces
- **Dependency Injection**: Controllers receive repository dependencies
- **Factory Pattern**: Database connection handler with context manager support
- **Blueprint Pattern**: Flask blueprints for modular route organization

## Project Structure

```
nlw_python/
├── run.py                          # Application entry point
├── requirements.txt                # Python dependencies
├── .editorconfig                   # Editor configuration
├── .gitignore                      # Git ignore rules
│
├── init/
│   ├── schema.sql                  # Database schema definition
│   └── api_requests.http           # API request examples for testing
│
├── src/
│   ├── __init__.py
│   │
│   ├── controllers/                # Business Logic Layer
│   │   ├── __init__.py
│   │   ├── events/
│   │   │   ├── __init__.py
│   │   │   └── event_creator.py
│   │   ├── subscribers/
│   │   │   ├── __init__.py
│   │   │   ├── subscriber_creator.py
│   │   │   └── subscriber_manager.py
│   │   └── event_links/
│   │       ├── __init__.py
│   │       └── event_link_creator.py
│   │
│   ├── main/                       # Presentation Layer
│   │   ├── __init__.py
│   │   ├── http_types/
│   │   │   ├── __init__.py
│   │   │   ├── http_request.py
│   │   │   └── http_response.py
│   │   ├── routes/
│   │   │   ├── __init__.py
│   │   │   ├── events.py
│   │   │   ├── subscribers.py
│   │   │   └── event_links.py
│   │   └── server/
│   │       ├── __init__.py
│   │       └── server.py
│   │
│   ├── model/                      # Data Access Layer
│   │   ├── __init__.py
│   │   ├── configs/
│   │   │   ├── __init__.py
│   │   │   ├── base.py
│   │   │   └── connection.py
│   │   ├── entities/
│   │   │   ├── __init__.py
│   │   │   ├── events.py
│   │   │   ├── subscribers.py
│   │   │   └── event_link.py
│   │   └── repositories/
│   │       ├── __init__.py
│   │       ├── event_repository.py
│   │       ├── event_repository_test.py
│   │       ├── subscriber_repository.py
│   │       ├── subscriber_repository_test.py
│   │       ├── event_link_repository.py
│   │       ├── event_link_repository_test.py
│   │       └── interfaces/
│   │           ├── __init__.py
│   │           ├── event_repository.py
│   │           ├── subscriber_repository.py
│   │           └── event_link_repository.py
│   │
│   └── validators/                 # Request Validation
│       ├── __init__.py
│       ├── event_creation_validator.py
│       └── subscriber_creation_validator.py
│
└── base/                           # Virtual environment (Python 3.13)
    ├── bin/
    ├── include/
    └── lib/
```

## Technologies

| Technology | Version | Purpose |
|------------|---------|---------|
| Python | 3.13 | Programming language |
| Flask | 3.1.0 | Web framework |
| SQLAlchemy | 2.0.38 | ORM for database operations |
| SQLite | - | Embedded database |
| Cerberus | 1.3.7 | Request validation |
| pytest | 8.3.4 | Testing framework |

## Prerequisites

- Python 3.13 or higher
- pip (Python package manager)
- Virtual environment support

## Installation

1. **Clone the repository**:
   ```bash
   git clone <repository-url>
   cd nlw_python
   ```

2. **Create and activate a virtual environment**:
   ```bash
   python -m venv venv
   source venv/bin/activate  # On Linux/Mac
   # or
   .\venv\Scripts\activate   # On Windows
   ```

3. **Install dependencies**:
   ```bash
   pip install -r requirements.txt
   ```

## Database Setup

1. **Create the SQLite database** using the provided schema:
   ```bash
   sqlite3 schema.db < init/schema.sql
   ```

   Or manually execute the SQL in [`init/schema.sql`](init/schema.sql):
   ```sql
   -- Creates 'events' Table
   CREATE TABLE events (
       id INTEGER PRIMARY KEY AUTOINCREMENT,
       name TEXT NOT NULL
   );

   -- Creates 'subscribers' Table
   CREATE TABLE subscribers (
       id INTEGER PRIMARY KEY AUTOINCREMENT,
       name TEXT NOT NULL,
       email TEXT NOT NULL,
       link TEXT,
       event_id INTEGER NOT NULL,
       FOREIGN KEY (event_id) REFERENCES events (id) ON DELETE CASCADE ON UPDATE CASCADE
   );

   -- Creates 'event_links' Pivot Table
   CREATE TABLE event_links (
       id INTEGER PRIMARY KEY AUTOINCREMENT,
       event_id INTEGER NOT NULL,
       subscriber_id INTEGER NOT NULL,
       link TEXT,
       FOREIGN KEY (event_id) REFERENCES events (id) ON DELETE CASCADE ON UPDATE CASCADE,
       FOREIGN KEY (subscriber_id) REFERENCES subscribers (id) ON DELETE CASCADE ON UPDATE CASCADE
   );
   ```

2. The database file `schema.db` will be created in the project root.

## Running the Application

Start the Flask development server:

```bash
python run.py
```

The server will start on `http://0.0.0.0:3000` with debug mode enabled.

## API Endpoints

### Events

| Method | Endpoint | Description |
|--------|----------|-------------|
| POST | `/events` | Create a new event |

**Request Body:**
```json
{
    "data": {
        "name": "EventName"
    }
}
```

**Response (201 Created):**
```json
{
    "data": {
        "type": "Event",
        "count": 1,
        "attributes": {
            "event_name": "EventName"
        }
    }
}
```

### Subscribers

| Method | Endpoint | Description |
|--------|----------|-------------|
| POST | `/subscribers` | Register a new subscriber |
| GET | `/subscribers/link/<link>/event/<event_id>` | Get subscribers by referral link |
| GET | `/subscribers/ranking/event/<event_id>` | Get subscriber rankings for an event |

**POST Request Body:**
```json
{
    "data": {
        "name": "Subscriber Name",
        "email": "email@example.com",
        "event_id": 1,
        "link": "event-1-1-1234567"
    }
}
```

**Response (201 Created):**
```json
{
    "data": {
        "type": "Subscriber",
        "count": 1,
        "attributes": {
            "name": "Subscriber Name",
            "email": "email@example.com",
            "event_id": 1,
            "link": "event-1-1-1234567"
        }
    }
}
```

**GET Subscribers by Link Response (200 OK):**
```json
{
    "data": {
        "type": "Subscribers",
        "count": 5,
        "attributes": [
            {
                "name": "Subscriber 1",
                "email": "sub1@example.com"
            },
            {
                "name": "Subscriber 2",
                "email": "sub2@example.com"
            }
        ]
    }
}
```

**GET Rankings Response (200 OK):**
```json
{
    "data": {
        "type": "Ranking",
        "count": 3,
        "attributes": [
            {
                "link": "event-1-1-1234567",
                "total": 15
            },
            {
                "link": "event-1-2-7654321",
                "total": 10
            }
        ]
    }
}
```

### Event Links

| Method | Endpoint | Description |
|--------|----------|-------------|
| POST | `/event-links` | Create a new event link (referral link) |

**Request Body:**
```json
{
    "data": {
        "event_id": 1,
        "subscriber_id": 1
    }
}
```

**Response (201 Created):**
```json
{
    "data": {
        "type": "Event Link",
        "count": 1,
        "attributes": {
            "link": "event-1-1-8809425",
            "event_id": 1,
            "subscriber_id": 1
        }
    }
}
```

## Data Models

### Events Entity

| Field | Type | Description |
|-------|------|-------------|
| id | Integer | Primary key, auto-increment |
| name | String | Event name (required, unique) |

### Subscribers Entity

| Field | Type | Description |
|-------|------|-------------|
| id | Integer | Primary key, auto-increment |
| name | String | Subscriber name (required) |
| email | String | Subscriber email (required) |
| link | String | Referral link (optional) |
| event_id | Integer | Foreign key to events (required) |

### Event Links Entity

| Field | Type | Description |
|-------|------|-------------|
| id | Integer | Primary key, auto-increment |
| event_id | Integer | Foreign key to events (required) |
| subscriber_id | Integer | Foreign key to subscribers (required) |
| link | String | Generated referral link (required) |

## Validation

The API uses **Cerberus** for request validation:

### Event Creation Validator

Validates that the request body contains:
- `data` object with a `name` field (string, required, non-empty)

### Subscriber Creation Validator

Validates that the request body contains:
- `data` object with:
  - `name`: string, required, non-empty
  - `email`: string, required, non-empty
  - `link`: string, optional, non-empty if provided
  - `event_id`: integer, required

## Testing

The project includes pytest for testing. Run tests with:

```bash
pytest
```

Test files are located alongside the repository files:
- [`src/model/repositories/event_repository_test.py`](src/model/repositories/event_repository_test.py)
- [`src/model/repositories/subscriber_repository_test.py`](src/model/repositories/subscriber_repository_test.py)
- [`src/model/repositories/event_link_repository_test.py`](src/model/repositories/event_link_repository_test.py)

## API Examples

Sample API requests are available in [`init/api_requests.http`](init/api_requests.http) for use with REST client tools like VS Code's REST Client extension.

### Example Workflow

1. **Create an Event:**
   ```http
   POST http://127.0.0.1:3000/events
   Content-Type: application/json

   {
       "data": {
           "name": "TechConference2024"
       }
   }
   ```

2. **Create an Event Link for a Subscriber:**
   ```http
   POST http://127.0.0.1:3000/event-links
   Content-Type: application/json

   {
       "data": {
           "event_id": 1,
           "subscriber_id": 1
       }
   }
   ```

3. **Register a Subscriber with a Referral Link:**
   ```http
   POST http://127.0.0.1:3000/subscribers
   Content-Type: application/json

   {
       "data": {
           "name": "John Doe",
           "email": "john@example.com",
           "event_id": 1,
           "link": "event-1-1-8809425"
       }
   }
   ```

4. **View Subscribers by Referral Link:**
   ```http
   GET http://127.0.0.1:3000/subscribers/link/event-1-1-8809425/event/1
   ```

5. **View Event Rankings:**
   ```http
   GET http://127.0.0.1:3000/subscribers/ranking/event/1
   ```

## Error Handling

The API returns appropriate HTTP status codes:

| Status Code | Description |
|-------------|-------------|
| 200 | Success (GET requests) |
| 201 | Created (POST requests) |
| 400 | Bad Request (validation errors) |
| 500 | Internal Server Error |

Error responses include descriptive error messages.

## License

This project is licensed under the terms specified in the [LICENSE](LICENSE) file.

## Author

Created as part of the NLW (Next Level Week) Python program.

---

*Built with Flask and SQLAlchemy following clean architecture principles.*
