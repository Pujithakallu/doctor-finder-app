# doctor-finder-app
# Doctor Search API

## Overview

Doctor Search API is a lightweight REST API built with **FastAPI** and **SQLAlchemy** that helps users find doctors based on their medical issue, city, and insurance provider.

The application automatically maps a user's health issue to the appropriate medical specialty and searches the database for matching doctors.

---

## Features

- Search doctors based on symptoms or medical issues
- Automatic specialty mapping
- SQLite database integration using SQLAlchemy
- REST API built with FastAPI
- Simple and lightweight architecture

---

## Tech Stack

- Python 3.x
- FastAPI
- SQLAlchemy ORM
- SQLite

---

## Project Structure

```
project/
│
├── main.py          # FastAPI application
├── database.py      # Database configuration and models
├── doctors.db       # SQLite database
└── README.md
```

---

## Database Schema

### Doctor

| Field | Type |
|---------|---------|
| id | Integer (Primary Key) |
| name | String |
| specialty | String |
| city | String |
| insurance | String |
| rating | Integer |

---

## How It Works

When a user searches for a doctor, the API first determines the appropriate medical specialty based on the health issue.

Current mapping rules include:

| User Issue | Specialty |
|------------|------------|
| skin, rash | Dermatologist |
| knee, bone | Orthopedic |
| diabetes | Endocrinologist |
| anything else | General Physician |

After identifying the specialty, the API searches the database using:

- Specialty
- City
- Insurance

The matching doctors are then returned as the response.

---

## Installation

Clone the repository

```bash
git clone <repository-url>
cd doctor-search-api
```

Install dependencies

```bash
pip install fastapi uvicorn sqlalchemy
```

---

## Run the Application

```bash
uvicorn main:app --reload
```

Server starts at

```
http://127.0.0.1:8000
```

Swagger Documentation

```
http://127.0.0.1:8000/docs
```

---

## API Endpoint

### Search Doctors

**GET**

```
/search
```

### Query Parameters

| Parameter | Description |
|------------|-------------|
| issue | Medical issue or symptom |
| city | Doctor's city |
| insurance | Insurance provider |

---

### Example Request

```
GET /search?issue=skin rash&city=Dallas&insurance=Aetna
```

---

### Example Response

```json
{
  "specialty": "Dermatologist",
  "doctors": [
    {
      "id": 1,
      "name": "Dr. John Smith",
      "specialty": "Dermatologist",
      "city": "Dallas",
      "insurance": "Aetna",
      "rating": 5
    }
  ]
}
```

---

## Core Components

### database.py

Responsible for:

- Creating the SQLite database connection
- Configuring SQLAlchemy
- Defining the Doctor model
- Creating database tables automatically

### main.py

Responsible for:

- Initializing the FastAPI application
- Mapping symptoms to medical specialties
- Searching the database
- Returning matching doctor records

---

## Future Enhancements

- Support multiple symptoms
- Search by doctor rating
- Pagination
- Fuzzy symptom matching
- JWT Authentication
- PostgreSQL/MySQL support
- AI-powered symptom classification
- Insurance validation
- Appointment booking integration

---

## Author

Sujan Reddy
