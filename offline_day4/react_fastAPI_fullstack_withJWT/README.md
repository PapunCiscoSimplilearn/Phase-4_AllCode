# Employee Management App

A full-stack employee management application with a React frontend and a FastAPI backend. It uses JWT bearer tokens for authentication, role-based access for admin operations, and SQLite by default.

## Features

- Register and sign in with username and password.
- View a protected dashboard and employee list.
- Manage employee records with admin access.
- Manage application users from the admin view.
- Explore the API through FastAPI's Swagger UI.

## Requirements

- Python 3.10 or newer
- Node.js and npm

## Backend setup

From the repository directory:

```sh
cd BackEnd
python3 -m venv .venv
source .venv/bin/activate
pip install -r requirements.txt
```

Create `BackEnd/.env` and set a secret key. Generate a key with:

```sh
python -c "import secrets; print(secrets.token_hex(32))"
```

Use the generated value in this configuration:

```dotenv
SECRET_KEY=replace_with_generated_value
```

`DATABASE_URL` is optional and defaults to `sqlite:///./employee.db` (a local SQLite database created relative to the backend directory). `ALGORITHM` defaults to `HS256`, and `ACCESS_TOKEN_EXPIRE_MINUTES` defaults to `30`.

Start the API from `BackEnd/` with the virtual environment active:

```sh
uvicorn main:app --reload
```

The API is available at `http://localhost:8000`; interactive documentation is at `http://localhost:8000/docs`.

### Create an admin account

In a second terminal, activate the backend virtual environment and run:

```sh
cd BackEnd
source .venv/bin/activate
python create_admin.py
```

The script prompts for an admin password of at least eight characters. Regular registrations receive the `USER` role.

## Frontend setup

In a second terminal, from the repository directory:

```sh
cd FrontEnd/frontend
npm install
npm run dev
```

Open `http://localhost:5173`. The frontend currently sends API requests to `http://localhost:8000`; the backend CORS configuration allows the Vite development origin at `http://localhost:5173`.

Useful frontend checks:

```sh
npm run lint
npm run build
```

## Local configuration and data

Keep `BackEnd/.env` local and use a unique secret key outside development. The backend ignore rules exclude local environment files and SQLite databases; `.env.example` files may be committed as templates.