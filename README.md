# KanMind Backend

## About the Project

KanMind is a task and project management application developed as part of the Developer Akademie Backend course.

This repository contains the Django REST Framework backend of the KanMind application. It provides the REST API for user authentication, boards, tasks, comments, and related functionality.

The corresponding frontend is maintained in a separate repository.

**Frontend Repository:**  

https://github.com/Developer-Akademie-Backendkurs/project.KanMind

**Backend Repository:**  

https://github.com/AkviS24/KanMind

---

## Technologies

The backend is built with:

- Python 3
- Django 6.1.3
- Django REST Framework 3.18.0
- Django REST Framework Token Authentication
- Gunicorn
- SQLite
- Coverage.py
- pycodestyle

---

## Features

### Authentication

- User registration
- User login
- Token-based authentication
- Email address lookup

### Boards

- Create boards
- List accessible boards
- View board details
- Update board members
- Update board title
- Delete boards
- Add and remove board members
- Permission handling for board members and owners
- Board task statistics

### Tasks

- Create tasks
- Retrieve task details
- Update tasks
- Delete tasks
- Assign tasks to users
- Assign reviewers to tasks
- Filter tasks assigned to the current user
- Filter tasks currently being reviewed
- Validate assignee and reviewer board membership
- Task permissions based on board membership

### Comments

- Create comments for tasks
- Retrieve task comments
- Delete comments
- Automatically assign the authenticated user as comment author
- Permission handling for comment authors

---

## Requirements

Make sure the following software is installed:

- Python 3.x
- Git

The project dependencies are listed in `requirements.txt`.

---

## Environment Variables

Create a `.env` file in the root directory of the backend project, at the same level as `manage.py`.

For local development, configure the required variables:

    SECRET_KEY=your-local-development-secret
    DEBUG=True
    ALLOWED_HOSTS=127.0.0.1,localhost
    CORS_ALLOWED_ORIGINS=http://127.0.0.1:5500,http://localhost:5500

For production, copy `.env.example` to `.env` and replace the example secret with a newly generated key:

    python -c "import secrets; print(secrets.token_urlsafe(64))"

The `.env` file is included in `.gitignore` and must not be committed to the repository. Never use the example secret in a live deployment.

---

## Installation

### 1. Clone the repository

    git clone https://github.com/AkviS24/KanMind.git
    cd KanMind

### 2. Create a virtual environment

    python -m venv .venv

### 3. Activate the virtual environment

**Windows:**

    .venv\Scripts\activate

**macOS/Linux:**

    source .venv/bin/activate

### 4. Install the dependencies

    pip install -r requirements.txt

### 5. Apply database migrations

    python manage.py migrate

This creates the required SQLite database and applies all Django migrations.

### 6. Start the development server

    python manage.py runserver

The development server will normally be available at:

    http://127.0.0.1:8000/

---

## Running Tests

The project contains automated tests covering authentication, boards, tasks, permissions, serializers, and models.

To run the complete test suite:

    python manage.py test

The current test suite contains **121 automated tests**, including the hosting-readiness tests.

Expected result for the existing suite:

    Found 121 test(s).

    ...
    Ran 121 tests
    OK

---

## Test Coverage

The project uses Coverage.py to measure test coverage.

Run the tests with coverage:

    coverage run manage.py test

Display the coverage report:

    coverage report

The latest GitHub Actions run for this branch reports **99% overall test coverage**.

This exceeds the required minimum test coverage of **95%**.

---

## Code Quality

The codebase follows common Python, Django, and PEP 8 conventions.

The codebase is structured into separate Django applications:

- `auth_app` – authentication and user functionality
- `board_app` – board management
- `task_app` – task and comment functionality
- `core` – Django project configuration and health endpoint

The project also uses `pycodestyle` for Python code style checks.

Relevant classes and methods are documented using Python docstrings to describe their purpose and functionality.

---

## API Structure

The API is organized into the following main areas.

### Authentication

| Method | Endpoint | Description |
|---|---|---|
| POST | `/api/registration/` | Register a new user |
| POST | `/api/login/` | Authenticate a user |
| GET | `/api/email-check/` | Check whether an email address belongs to an existing user |

### Boards

| Method | Endpoint | Description |
|---|---|---|
| GET | `/api/boards/` | Retrieve boards accessible to the authenticated user |
| POST | `/api/boards/` | Create a new board |
| GET | `/api/boards/<board_id>/` | Retrieve a specific board |
| PATCH | `/api/boards/<board_id>/` | Update board information and members |
| DELETE | `/api/boards/<board_id>/` | Delete a board |

### Tasks

| Method | Endpoint | Description |
|---|---|---|
| GET | `/api/tasks/assigned-to-me/` | Retrieve tasks assigned to the authenticated user |
| GET | `/api/tasks/reviewing/` | Retrieve tasks assigned to the authenticated user as reviewer |
| POST | `/api/tasks/` | Create a new task |
| GET | `/api/tasks/<task_id>/` | Retrieve a specific task |
| PATCH | `/api/tasks/<task_id>/` | Update a task |
| DELETE | `/api/tasks/<task_id>/` | Delete a task |

### Comments

| Method | Endpoint | Description |
|---|---|---|
| GET | `/api/tasks/<task_id>/comments/` | Retrieve comments belonging to a task |
| POST | `/api/tasks/<task_id>/comments/` | Create a new comment |
| DELETE | `/api/tasks/<task_id>/comments/<comment_id>/` | Delete a comment |

Authentication is required for protected API endpoints.

The public login and registration endpoints use scoped request limits (10 login attempts per minute and 5 registrations per hour per client IP). These limits apply independently to both the production and demo backend. In production, each instance stores its throttle cache in its own SQLite database so the Gunicorn workers share limits without sharing demo and production cache data. DRF token authentication still uses the project's existing non-expiring tokens; token lifecycle changes are intentionally not introduced as part of this deployment preparation.

The API uses token-based authentication. After successful registration or login, the API returns an authentication token that can be used to access protected endpoints.

For the complete endpoint specification, refer to the KanMind API endpoint documentation provided by the Developer Akademie.

---

## Project Structure

    KanMind/

    │
    ├── auth_app/
    │   ├── api/
    │   │   ├── serializers.py
    │   │   ├── urls.py
    │   │   └── views.py
    │   ├── migrations/
    │   ├── tests/
    │   ├── admin.py
    │   └── models.py
    │
    ├── board_app/
    │   ├── api/
    │   │   ├── serializers.py
    │   │   ├── urls.py
    │   │   └── views.py
    │   ├── migrations/
    │   ├── tests/
    │   ├── admin.py
    │   └── models.py
    │
    ├── task_app/
    │   ├── api/
    │   │   ├── permissions.py
    │   │   ├── serializers.py
    │   │   ├── urls.py
    │   │   └── views.py
    │   ├── migrations/
    │   ├── tests/
    │   ├── admin.py
    │   └── models.py
    │
    ├── core/
    │   ├── health.py
    │   ├── settings.py
    │   ├── tests.py
    │   └── urls.py
    │
    ├── manage.py
    ├── requirements.txt
    └── README.md

---

## Frontend

The KanMind frontend is maintained in a separate repository.

**KanMind Frontend:**  

https://github.com/Developer-Akademie-Backendkurs/project.KanMind

The frontend communicates with this Django REST API.

---

## Development

When working on the project, make sure the virtual environment is activated before running Django commands.

**Windows:**

    .venv\Scripts\activate

### Useful commands

Check the Django project:

    python manage.py check

Run the test suite:

    python manage.py test

Run tests with coverage:

    coverage run manage.py test

Display the coverage report:

    coverage report

Start the development server:

    python manage.py runserver

---

## Production Deployment (T-95)

The T-95 production setup uses Docker Compose, Gunicorn, and SQLite. The production database and collected static files are stored in persistent directories on the Toshiba storage. The production API and the public demo use separate databases and static-file directories.

### 1. Prepare the environment

Copy `.env.example` to `.env` and generate unique values for both `SECRET_KEY` and `KANMIND_DEMO_SECRET_KEY`. Keep `DEBUG=False` and configure the production domains in `ALLOWED_HOSTS` and `CSRF_TRUSTED_ORIGINS`. Verify that HTTPS is already working before starting the service because the production configuration forces `SECURE_SSL_REDIRECT=True`.

The example paths point to:

- Production database: `/srv/storage/webhosting/projects/KanMind/data`
- Production static files: `/srv/storage/webhosting/projects/KanMind/staticfiles`
- Demo database: `/srv/storage/webhosting/projects/KanMind/demo-data`
- Demo static files: `/srv/storage/webhosting/projects/KanMind/demo-staticfiles`

Do not commit the production `.env` file.

### 2. Prepare persistent directories

Create the directories on the T-95:

    sudo mkdir -p /srv/storage/webhosting/projects/KanMind/data
    sudo mkdir -p /srv/storage/webhosting/projects/KanMind/staticfiles
    sudo mkdir -p /srv/storage/webhosting/projects/KanMind/demo-data
    sudo mkdir -p /srv/storage/webhosting/projects/KanMind/demo-staticfiles

If an existing SQLite database should be retained, back it up and copy it into the persistent `data` directory before the first container start. Do not overwrite an existing production database.

After copying the database, grant the container user (UID/GID 10001) access to the four directories:

    sudo chown -R 10001:10001 /srv/storage/webhosting/projects/KanMind/data
    sudo chown -R 10001:10001 /srv/storage/webhosting/projects/KanMind/staticfiles
    sudo chown -R 10001:10001 /srv/storage/webhosting/projects/KanMind/demo-data
    sudo chown -R 10001:10001 /srv/storage/webhosting/projects/KanMind/demo-staticfiles

### 3. Build and start the production backend

Run this command from the backend repository directory:

    docker compose up --build -d kanmind-backend
    docker compose logs -f kanmind-backend

The production container applies migrations and collects static files before starting Gunicorn. It listens only on `127.0.0.1:8002`.

The demo service is deliberately assigned to the Compose profile `on-demand`. A normal `docker compose up` does not start it. The host agent is configured to start only `kanmind-demo-backend` when an authorized visitor requests the demo.

The host agent uses `--no-build` and must not build an image during a visitor request. Build the demo image once, after preparing the environment and before enabling the host agent:

    docker compose --profile on-demand -p kanmind-demo build kanmind-demo-backend

The host agent does not use this repository's Compose file directly. It uses a separate, root-owned Compose file under /etc/t95-demo-agent/compose/. Before enabling the agent, that host-side file must be prepared and checked separately. It must define the same on-demand profile, kanmind-demo-backend service and healthcheck, with all bind-mount paths reviewed and protected. Updating this repository does not automatically update the host-side Compose file.

For a controlled manual demo test, use the same Compose project name as the host agent:

    docker compose --profile on-demand -p kanmind-demo up -d --no-build kanmind-demo-backend

Check its state:

    docker compose --profile on-demand -p kanmind-demo ps kanmind-demo-backend

Stop only the demo service:

    docker compose --profile on-demand -p kanmind-demo stop kanmind-demo-backend

The demo service has its own database and static-file directory. On first start it creates the configured guest account and three sample tasks in the demo database. The guest account is never created in the production database.

Set `KANMIND_DEMO_SECRET_KEY` to a second generated secret. Set `KANMIND_GUEST_EMAIL` and `KANMIND_GUEST_PASSWORD` to the existing public guest-login values configured in the frontend. Keep these values in the server-side `.env` file; do not commit them.

Both services use `restart: "no"`. The demo service is started on demand and is not automatically started after a server reboot.

### 4. Container readiness check

The demo container exposes an internal `GET /health/` endpoint. It executes a simple database query and returns HTTP 200 only when the database is reachable. Database errors return HTTP 503 without exposing internal error details. Other HTTP methods are rejected.

The Compose healthcheck calls this endpoint through Python's standard library; no additional package or `curl` binary is required. The healthcheck has a 120-second startup grace period to allow the demo's migrations, guest-data initialization and static-file collection to finish.

Only the exact `health/` path is exempted from Django's HTTPS redirect so the internal HTTP healthcheck can work. All other paths remain subject to the existing HTTPS redirect setting.

Do not add a public Nginx route for `/health/`.

### 5. Configure Nginx

The production API may be routed to the production backend after the host-side deployment checks have been completed. Do not expose the demo API, demo static files, or demo frontend through public Nginx locations until the Permission Handler and its `auth_request` protection are installed and tested.

The later demo integration must protect every relevant path, including the demo HTML, assets, API, uploads and downloads. A frontend login or an unprotected API prefix is not sufficient access control.

The `SECURE_SSL_REDIRECT` setting relies on Nginx forwarding the original protocol through `X-Forwarded-Proto`. HSTS remains disabled until HTTPS has been checked in production.

### 6. Run the production configuration check

After the environment and Nginx configuration are in place, run:

    docker compose run --rm --entrypoint python kanmind-backend manage.py check --deploy

Review all warnings before making the service publicly available. The HSTS warning is expected while `SECURE_HSTS_SECONDS=0`; enable HSTS only after HTTPS has been verified.

---

## License

This project was developed as part of the Developer Akademie Backend course.
