# BizPilot – AI Business Decision Partner

BizPilot is a business management and decision-support application designed for small retail businesses and independent shop owners.

The goal is to help business owners manage their daily operations and understand their business performance through meaningful, data-driven insights.

## Project Goals

- Manage sales and expenses.
- Track inventory.
- Monitor business performance through analytics.
- Provide AI-assisted business insights based on actual business data.

## Technology Stack

### Backend
- Python 3.10
- Django 5.2
- Django REST Framework (planned)
- PostgreSQL (planned)

### Frontend
- Flutter
- Dart

### Other Tools
- Git and GitHub
- JWT authentication (planned)
- LLM API integration (planned)

## Current Development Status

**Phase 1: Project Foundation**

- [x] Python environment setup
- [x] Django project created
- [x] Git initialised
- [x] Initial project commit
- [x] Python dependencies recorded

## Local Setup

### 1. Clone the repository

```bash
git clone [YOUR_REPOSITORY_URL]
cd bizpilot
```

### 2. Create and activate the virtual environment

```powershell
cd backend
python -m venv venv
.\venv\Scripts\Activate.ps1
```

### 3. Install dependencies

```powershell
python -m pip install -r requirements.txt
```

### 4. Run the development server

```powershell
python manage.py runserver
```

Open `http://127.0.0.1:8000/` in your browser.

## Project Structure

```text
bizpilot/
├── backend/
│   ├── config/
│   ├── manage.py
│   └── requirements.txt
├── .gitignore
└── README.md
```

## Development Approach

Each major component will follow this cycle:

1. Research
2. Decide
3. Design
4. Implement
5. Test
6. Freeze

The project is being developed incrementally, with a focus on backend engineering fundamentals and practical implementation.