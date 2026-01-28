# Pet Adoption Management System (Base Project)
Windows Desktop App using **PySide6 (Qt)** + **SQLAlchemy** + **MySQL** (OOP, layered architecture) with a **Sidebar Dashboard** layout.

## 1) Prerequisites
- Python 3.10+ recommended
- MySQL Server (local or remote)

## 2) Create Database
Create an empty database (example: `pet_adoption`).

```sql
CREATE DATABASE pet_adoption CHARACTER SET utf8mb4 COLLATE utf8mb4_unicode_ci;
```

## 3) Configure Connection
Edit `config.py` OR set environment variables:
- `PAMS_DB_USER`
- `PAMS_DB_PASSWORD`
- `PAMS_DB_HOST`
- `PAMS_DB_NAME`

## 4) Install Dependencies
```bash
pip install -r requirements.txt
```

## 5) Run
```bash
python app.py
```

On first run, the app will create tables and seed a default admin user if none exists:
- Username: `admin`
- Password: `admin123`

## 6) Packaging (PyInstaller)
```bash
pyinstaller --noconsole --name PetAdoptionApp --onefile app.py
```

## Architecture
UI (PySide6) -> Controllers -> Services -> Repositories -> SQLAlchemy Models -> MySQL
