# Vehicle Maintenance Management (Django)

A complete Django web application for personal vehicle and maintenance tracking, with authentication and per-user data isolation.

---

## Table of Contents

- [Overview](#overview)
- [Features](#features)
- [Tech Stack](#tech-stack)
- [Project Structure](#project-structure)
- [Data Model](#data-model)
- [Requirements](#requirements)
- [Getting Started](#getting-started)
- [Configuration](#configuration)
- [Usage](#usage)
- [Main Routes](#main-routes)
- [Security and Access Control](#security-and-access-control)
- [Development Notes](#development-notes)
- [Roadmap Ideas](#roadmap-ideas)
- [License](#license)

---

## Overview

This project helps users register vehicles and log maintenance records (preventive or corrective), keeping all information scoped to each authenticated account.

It is ideal as:

- a practical CRUD + authentication Django reference;
- a base for fleet or workshop management evolutions;
- a portfolio project focused on full-stack fundamentals.

---

## Features

- User registration and login.
- Dashboard with user metrics:
  - total vehicles;
  - total maintenance records.
- Full CRUD for vehicles.
- Full CRUD for maintenance records.
- Maintenance details page.
- Maintenance type classification:
  - Preventive;
  - Corrective.
- Logout flow.
- User ownership enforced across all operations.

---

## Tech Stack

- **Backend:** Django 6
- **Database:** SQLite (default)
- **Frontend:** Django Templates + utility-style CSS classes
- **Auth:** Django authentication system
- **Language:** Python 3

---

## Project Structure

```text
vehicle-management-django/
├── controle/
│   ├── migrations/
│   ├── templates/
│   │   ├── manutencoes/
│   │   ├── veiculos/
│   │   └── registration/
│   ├── admin.py
│   ├── forms.py
│   ├── models.py
│   ├── urls.py
│   └── views.py
├── manutencao_veiculos/
│   ├── settings.py
│   ├── urls.py
│   ├── asgi.py
│   └── wsgi.py
├── db.sqlite3
└── manage.py
```

---

## Data Model

### Vehicle (`Veiculo`)

- `placa` (license plate)
- `marca` (brand)
- `modelo` (model)
- `ano` (year)
- `proprietario` (owner, linked to `User`)

### Maintenance (`Manutencao`)

- `veiculo` (linked vehicle)
- `data` (date)
- `descricao` (description)
- `custo` (cost)
- `tipo` (Preventive/Corrective)

---

## Requirements

- Python 3.10+ (recommended: 3.12 or 3.13)
- pip
- Virtual environment tool (`venv`)

---

## Getting Started

### 1) Clone the repository

```bash
git clone https://github.com/MatheusSousa28/vehicle-management-django.git
cd vehicle-management-django
```

### 2) Create and activate a virtual environment

**Linux/macOS**

```bash
python3 -m venv .venv
source .venv/bin/activate
```

**Windows (PowerShell)**

```powershell
python -m venv .venv
.\.venv\Scripts\Activate.ps1
```

### 3) Install dependencies

```bash
pip install -r requirements.txt
```

> If you prefer manual install, use `pip install django`.

### 4) Apply migrations

```bash
python manage.py migrate
```

### 5) (Optional) Create an admin user

```bash
python manage.py createsuperuser
```

### 6) Run the development server

```bash
python manage.py runserver
```

Open: `http://127.0.0.1:8000`

---

## Configuration

Main settings are in:

- `manutencao_veiculos/settings.py`

Current defaults include:

- SQLite database in `db.sqlite3`;
- `DEBUG = True` (development mode);
- authentication redirects:
  - login URL: `/accounts/login/`
  - post-login redirect: `/`
  - post-logout redirect: `/accounts/login/`

For production, make sure to configure at least:

- `DEBUG = False`
- secure `SECRET_KEY`
- properly configured `ALLOWED_HOSTS`
- static/media file strategy
- production-grade database

---

## Usage

1. Register a new account (`/cadastro/`) or sign in (`/accounts/login/`).
2. On the home page, view your personal totals.
3. Add vehicles under **Vehicles**.
4. Add maintenance records under **Maintenance**, selecting one of your own vehicles.
5. Edit, view details, or delete records as needed.

---

## Main Routes

- `/` → Home dashboard
- `/cadastro/` → User registration
- `/accounts/login/` → Login
- `/logout/` → Logout
- `/veiculos/` → Vehicle list
- `/veiculos/cadastrar/` → Create vehicle
- `/veiculos/editar/<id>/` → Edit vehicle
- `/veiculos/excluir/<id>/` → Delete vehicle
- `/manutencoes/` → Maintenance list
- `/manutencoes/cadastrar/` → Create maintenance
- `/manutencoes/editar/<id>/` → Edit maintenance
- `/manutencoes/excluir/<id>/` → Delete maintenance
- `/manutencoes/detalhe/<id>/` → Maintenance detail
- `/admin/` → Django admin

---

## Security and Access Control

This application applies ownership checks so each user can only access and modify:

- their own vehicles;
- maintenance records related to their vehicles.

Protected pages use login requirements and filtered querysets in forms/views.

---

## Development Notes

- The project currently uses SQLite by default for simplicity.
- UI templates are server-rendered with Django templates.
- Forms include CSS class customization for consistent styling.

---

## Roadmap Ideas

- Export maintenance reports (CSV/PDF).
- Add odometer tracking and service intervals.
- Maintenance reminders/notifications.
- Cost dashboards by period and vehicle.
- Vehicle document management.

---

## License

Define your preferred license (for example, MIT) and add a `LICENSE` file.
