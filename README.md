# Patient Management System – FastAPI

A simple REST API built using **FastAPI** and **Pydantic** to manage patient records. It supports creating, viewing, updating, deleting, and sorting patient data using JSON file storage.

## Features

- **Create Patient:** Add new patient records.
- **View All Patients:** Retrieve all patient records.
- **View Specific Patient:** Fetch patient details using Patient ID.
- **Update Patient:** Update specific patient information.
- **Delete Patient:** Remove a patient record.
- **Sort Patients:** Sort patient records by age.
- **Data Validation:** Validate incoming data using Pydantic models.
- **Error Handling:** Handle invalid requests and missing patient records using HTTP exceptions.

## Tech Stack

- Python
- FastAPI
- Pydantic
- JSON (File-based Storage)

## Project Structure

```text
Patient-Management-System/
│
├── main.py
├── patient.json
└── README.md
```

## Installation & Setup

**1. Clone the repository**

```bash
git clone <your-repository-url>
cd Patient-Management-System
```

**2. Install dependencies**

```bash
pip install fastapi uvicorn
```

**3. Run the application**

```bash
uvicorn main:app --reload
```

**4. Open API Documentation**

Visit:

- Swagger UI: http://127.0.0.1:8000/docs
- ReDoc: http://127.0.0.1:8000/redoc

## API Endpoints

| Method | Endpoint | Description |
|---|---|---|
| GET | `/` | Check API status |
| GET | `/view` | View all patients |
| GET | `/patient/{patient_id}` | View specific patient |
| GET | `/sort?sort_by=age` | Sort patients by age |
| POST | `/create` | Create a patient |
| PUT | `/edit/{patient_id}` | Update patient details |
| DELETE | `/delete/{patient_id}` | Delete a patient |

## Sample Patient Data

Use this JSON format for creating a patient:

```json
{
    "id": "101",
    "name": "Amit Kumar",
    "age": 25,
    "gender": "Male",
    "email": "amit@example.com",
    "phone": 9876543210,
    "blood_group": "O+",
    "disease": "Fever",
    "doctor": "Dr. Sharma",
    "apointment_data": "2026-12-15",
    "status": "Active"
}
```

## Data Storage

Patient records are stored in a local `patient.json` file.

- `load_data()` – Reads patient records from JSON.
- `save_data()` – Saves updated records into JSON.

## Learning Outcomes

- Understanding REST API architecture.
- Building CRUD operations using FastAPI.
- Using Pydantic for request validation.
- Working with Path and Query parameters.
- Handling HTTP exceptions and status codes.
- Managing JSON-based data storage.
- Implementing partial updates using `model_dump(exclude_unset=True)`.

---

**Author:** Uttam Keshari  
**Domain:** Backend Development | FastAPI