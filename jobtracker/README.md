<div align="center">

# 💼 Job Tracker

**A small REST API to keep track of your job applications.**

[![Python](https://img.shields.io/badge/Python-3.13+-3776AB?style=for-the-badge&logo=python&logoColor=white)](https://www.python.org/)
[![FastAPI](https://img.shields.io/badge/FastAPI-009688?style=for-the-badge&logo=fastapi&logoColor=white)](https://fastapi.tiangolo.com/)
[![SQLModel](https://img.shields.io/badge/SQLModel-7E56C2?style=for-the-badge&logo=sqlalchemy&logoColor=white)](https://sqlmodel.tiangolo.com/)
[![Pydantic](https://img.shields.io/badge/Pydantic-E92063?style=for-the-badge&logo=pydantic&logoColor=white)](https://docs.pydantic.dev/)
[![SQLite](https://img.shields.io/badge/SQLite-003B57?style=for-the-badge&logo=sqlite&logoColor=white)](https://www.sqlite.org/)
[![uv](https://img.shields.io/badge/uv-DE5FE9?style=for-the-badge&logo=uv&logoColor=white)](https://docs.astral.sh/uv/)

[Getting started](#-getting-started) •
[API](#-api) •
[Security](#-security) •
[Architecture](#-architecture) •
[Evolution](#-the-evolution-three-versions)

</div>

---

Job Tracker stores the jobs you save or apply to, and lets you create, read, update and delete them over HTTP. Every user has an account and only sees their own jobs. It is also a learning project: the code started as a single file, was split into layers and is now [grouped by feature](#-the-evolution-three-versions).

## 🚀 Getting started

You need [uv](https://docs.astral.sh/uv/getting-started/installation/). Run every command from the `jobtracker` folder, the one containing `pyproject.toml`.

**1. Install the dependencies and create your `.env` file**

```bash
uv sync
cp .env.example .env
```

**2. Create a secret key** and paste it in `.env`, after `SECRET_KEY=`

```bash
uv run python -c "import secrets; print(secrets.token_hex(32))"
```

**3. Start the development server**

```bash
uv run fastapi dev
```

The API is now available at <http://127.0.0.1:8000>. The app location is read from `[tool.fastapi]` in `pyproject.toml`, so there is no path to pass.

You can also start it from Python, through the `start()` function in `main.py`:

```bash
uv run python -m src.main
```

Either way, these two messages in the terminal mean that everything is up:

```text
Uvicorn running on http://127.0.0.1:8000
Database ready: database.db
```

> [!NOTE]
> `database.db` and its tables are created on first startup, in the folder you run the command from. Both `.env` and `database.db` are looked up there, so always start the server from `jobtracker`.

> [!WARNING]
> Tables that already exist are never changed. If your `database.db` comes from a version without users, its `job` table has no `user_id` column and `/jobs` fails: delete the file (you lose its data) and restart.

### Environment variables

| Variable | Required | Default | Meaning |
| :--- | :---: | :--- | :--- |
| `SECRET_KEY` | ✅ | – | Signs the tokens, at least 32 characters. Without it the app does not start |
| `ALGORITHM` | – | `HS256` | Signing algorithm |
| `ACCESS_TOKEN_EXPIRE_MINUTES` | – | `30` | How long a login lasts |
| `PORT` | – | `8000` | Server port, see below |

<details>
<summary><b>Use a custom port</b></summary>

<br>

Set the port in `.env`:

```env
PORT=8080
```

Then load the file when starting the server:

```bash
uv run --env-file .env fastapi dev
# or
uv run --env-file .env python -m src.main
```

</details>

### Interactive docs

With the server running, you can try every endpoint from the browser:

- **Swagger UI**: <http://127.0.0.1:8000/docs>
- **ReDoc**: <http://127.0.0.1:8000/redoc>

To use the `/jobs` endpoints from Swagger:

1. create a user with `POST /users/`;
2. click **Authorize** at the top right, type username and password and leave the other fields empty;
3. from now on Swagger sends the token with every request, until you log out or reload the page.

> [!TIP]
> Swagger fills the `PATCH` body with every field set to a placeholder such as `"string"`. Delete the fields you don't want to change, otherwise the placeholders are saved.

## 🔌 API

| Method | Path | Login | Description | Success |
| :--- | :--- | :---: | :--- | :--- |
| `GET` | `/health` | – | Health check | `200` |
| `POST` | `/users/` | – | Sign up | `201` and the new user |
| `POST` | `/users/token` | – | Log in, with a form | `200` and the token |
| `GET` | `/users/me` | 🔒 | Get your own user | `200` and the user |
| `POST` | `/jobs/` | 🔒 | Create a job | `201` and the new job |
| `GET` | `/jobs/` | 🔒 | List your jobs, paginated | `200` and a list |
| `GET` | `/jobs/{job_id}` | 🔒 | Get one of your jobs | `200` and the job |
| `PATCH` | `/jobs/{job_id}` | 🔒 | Update only the fields you send | `200` and the updated job |
| `DELETE` | `/jobs/{job_id}` | 🔒 | Delete a job | `204`, no body |

The endpoints with 🔒 need the header `Authorization: Bearer <token>`.

**Pagination:** `GET /jobs/` accepts `offset` (default `0`, minimum `0`) and `limit` (default `10`, from `1` to `10`). For example, `/jobs/?offset=10&limit=5` skips the first 10 jobs and returns up to 5.

### User fields

| Field | Type | Required | Accepted values |
| :--- | :--- | :---: | :--- |
| `id` | integer | – | Generated by the database |
| `username` | string | ✅ | Any text, unique |
| `email` | string | ✅ | A valid email, unique |
| `full_name` | string or `null` | – | Any text |
| `password` | string | ✅ | At least 8 characters. Only sent when signing up, never returned |

### Job fields

| Field | Type | Required | Accepted values |
| :--- | :--- | :---: | :--- |
| `id` | integer | – | Generated by the database |
| `user_id` | integer | – | The owner, taken from the token |
| `job_title` | string | ✅ | Any text |
| `company` | string | ✅ | Any text |
| `city` | string | ✅ | Any text |
| `applied_at` | string or `null` | – | Any text, no date format is enforced |
| `mode` | string | ✅ | `onsite`, `hybrid`, `remote` |
| `source` | string | ✅ | `LinkedIn`, `Indeed`, `other` |
| `status` | string | ✅ | `saved`, `applied`, `interview`, `offer`, `rejected` |

### Examples

**Create a job** with `POST /jobs/`:

```json
{
  "job_title": "Backend Developer",
  "company": "Acme",
  "city": "Berlin",
  "applied_at": "2026-01-15",
  "mode": "remote",
  "source": "LinkedIn",
  "status": "applied"
}
```

**Move it to the interview stage** with `PATCH /jobs/1`. The other fields stay as they are:

```json
{ "status": "interview" }
```

### How `PATCH` treats missing and `null` fields

| Body | Meaning | Result |
| :--- | :--- | :--- |
| `{}` | Nothing to change | `200`, job unchanged |
| `{"city": "Rome"}` | Change the city | `200`, only the city changes |
| `{"applied_at": null}` | Clear an optional field | `200`, field cleared |
| `{"city": null}` | Clear a required field | `422`, rejected |

### Errors

| Status | When | Body |
| :--- | :--- | :--- |
| `401` | The token is missing, or it is not valid or expired | `{"detail": "Not authenticated"}` or `{"detail": "Could not validate credentials"}` |
| `401` | Wrong username or password | `{"detail": "Incorrect username or password"}` |
| `404` | You have no job with that `id` | `{"detail": "Job not found"}` |
| `409` | Username or email already taken | `{"detail": "Username or email already registered"}` |
| `422` | The input is not valid | `detail` lists each invalid field and the reason |

## 🔐 Security

Two questions, two answers:

- **Authentication, who are you?** You log in with username and password and receive a token.
- **Authorization, what can you access?** Only the jobs whose `user_id` is yours.

### The flow

```mermaid
sequenceDiagram
    participant C as Client
    participant A as API
    participant D as Database

    Note over C,D: 1. Sign up
    C->>A: POST /users/ (username, email, password)
    A->>A: hash the password
    A->>D: save the user with the hash
    A-->>C: 201, the user without the hash

    Note over C,D: 2. Log in
    C->>A: POST /users/token (username, password)
    A->>D: find the user
    A->>A: compare the password with the hash
    A-->>C: 200, signed token

    Note over C,D: 3. Use the API
    C->>A: GET /jobs/ with the token
    A->>A: check signature and expiry
    A->>D: load the user, then their jobs
    A-->>C: 200, only their jobs
```

### How FastAPI protects an endpoint

An endpoint is private when it has a `CurrentUser` parameter:

```python
@router.get('/{job_id}', status_code=status.HTTP_200_OK)
def get_one_job(session: SessionDep, current_user: CurrentUser, job_id: int) -> Job:
    return job_service.get_job(session, current_user.id, job_id)
```

`CurrentUser` is a dependency: FastAPI runs it before the endpoint. Each step can stop the request.

```mermaid
flowchart TD
    Request([Request]) --> Scheme["<b>oauth2_scheme</b><br>reads the Authorization header"]
    Scheme -->|token| Decode["<b>decode_access_token</b><br>checks signature and expiry"]
    Decode -->|user id| User["<b>get_current_user</b><br>loads the user"]
    User -->|User| Endpoint["<b>endpoint</b>"]
    Endpoint -->|user id| Service["<b>service</b><br>filters by user_id"]
    Scheme -.->|no token| E401([401])
    Decode -.->|not valid| E401
    User -.->|user not found| E401
    Service -.->|not your job| E404([404])
```

### Choices

| Choice | Why |
| :--- | :--- |
| Passwords are hashed with Argon2 | Who reads the database does not get the passwords |
| The token contains only the user `id` and the expiry | It is signed but not encrypted, so anyone holding it can read it |
| The secret key is in `.env` | Who knows it can create a token for any user |
| `user_id` comes from the token, never from the body | A client can't create a job for someone else, or give one away |
| Another user's job returns `404`, not `403` | The answer does not reveal that the job exists |
| Wrong username and wrong password give the same error, in a similar time | A login attempt does not reveal which usernames exist |

> [!IMPORTANT]
> This is a learning project. Before going online it would also need HTTPS, a limit on login attempts, and a way to revoke a token before it expires.

## 🧱 Architecture

The code is grouped by feature: everything about jobs is in `features/jobs/`. Inside a feature, each layer has one responsibility and only calls the one below it.

```mermaid
flowchart TD
    Client([Client]) -->|HTTP request| Router
    Router["<b>router.py</b><br>paths, status codes, input"] --> Service["<b>service.py</b><br>queries and logic"]
    Service --> DB[(SQLite)]
    Deps["<b>dependencies.py</b><br>session and current user"] -.->|injected by FastAPI| Router
    Service -.->|JobNotFoundError<br>UserAlreadyExistsError| Handler["<b>main.py</b><br>exception handlers"]
    Handler -.->|404 or 409| Client
```

| Layer | Responsibility |
| :--- | :--- |
| `main.py` | Creates the app, includes the routers, turns the errors of the services into `404` and `409`, starts the server with `start()` |
| `features/*/router.py` | Everything about HTTP: paths, status codes, query parameters |
| `features/*/service.py` | Reads and writes the data. Imports nothing from FastAPI |
| `features/*/models.py` | The tables and the shape of requests and responses |
| `features/users/dependencies.py` | `CurrentUser`, the logged in user |
| `core/` | Settings, database, session, password hashing and tokens. Shared by the features, never imports from them |

`jobs` imports `CurrentUser` from `users`, and `users` knows nothing about `jobs`. Keeping one direction avoids circular imports.

A feature only contains the files it needs: `health` has no logic, so it has no `service.py`.

**One model per purpose.** `JobBase` holds the shared fields, and three classes build on it:

- `Job` is the database table and adds the `id` and the owner, `user_id`;
- `JobCreate` validates the body of a `POST`;
- `JobUpdate` validates the body of a `PATCH`: every field is optional, but required fields can't be set to `null`.

Users follow the same idea: `UserCreate` receives the password, `User` stores its hash, and `UserPublic` is the response, with neither of them.

**One session per request.** `SessionDep` opens a database session for each request and closes it at the end. Routers receive it from FastAPI and pass it to the service as a normal argument, so the service also works outside a web request, for example in a script.

### Project structure

```text
jobtracker/
├── src/
│   ├── main.py                 # App, routers and exception handlers
│   ├── core/
│   │   ├── config.py           # Settings read from .env
│   │   ├── database.py         # Engine and table creation
│   │   ├── dependencies.py     # SessionDep
│   │   └── security.py         # Password hashing and tokens
│   └── features/
│       ├── health/
│       │   ├── models.py       # Health check response
│       │   └── router.py       # GET /health
│       ├── jobs/
│       │   ├── models.py       # Job table and validation models
│       │   ├── router.py       # /jobs endpoints
│       │   └── service.py      # Job queries and JobNotFoundError
│       └── users/
│           ├── dependencies.py # CurrentUser
│           ├── models.py       # User table, validation models and Token
│           ├── router.py       # /users endpoints
│           └── service.py      # User queries and UserAlreadyExistsError
├── .env.example                # Environment variables template
├── pyproject.toml              # Metadata, dependencies and app entrypoint
└── uv.lock                     # Locked dependency versions
```

## 🔄 The evolution: three versions

The project was reorganized twice, each time because the previous structure had become uncomfortable.

| Version | Organized by | Why it changed |
| :--- | :--- | :--- |
| **1. Single file** | Nothing, all in `main.py` | Every change touched the same file of about 140 lines, and the "job not found" check was repeated in three endpoints |
| **2. Layers**, similar to MVC | Type of file: models, routers, services | Each feature was spread over three folders, and users would have added one more file to each |
| **3. Features**, the current one | Topic: jobs, users, health | – |

Version 3 keeps the layers of version 2: they are now inside each feature.

### Structure

<table>
<tr><th>1. Single file</th><th>2. Layers</th><th>3. Features</th></tr>
<tr valign="top"><td>

```text
src/
└── main.py
```

</td><td>

```text
src/
├── main.py
├── core/
│   └── database.py
├── models/
│   ├── health.py
│   └── job.py
├── routers/
│   ├── health_router.py
│   └── jobs_router.py
└── services/
    └── job_service.py
```

</td><td>

```text
src/
├── main.py
├── core/
│   ├── config.py
│   ├── database.py
│   ├── dependencies.py
│   └── security.py
└── features/
    ├── health/
    ├── jobs/
    │   ├── models.py
    │   ├── router.py
    │   └── service.py
    └── users/
        ├── dependencies.py
        ├── models.py
        ├── router.py
        └── service.py
```

</td></tr>
</table>

### Code

The same endpoint, `GET /jobs/{job_id}`, in the three versions.

**1. Single file**: the endpoint runs the query and also decides the HTTP error.

```python
# main.py
@app.get('/jobs/{job_id}')
def get_one_job(session: SessionDep, job_id: int) -> Job:
    job = session.get(Job, job_id)
    if not job:
        raise HTTPException(status_code=404, detail="Job not found")
    return job
```

**2. Layers**: HTTP, query and error each have their own place.

```python
# routers/jobs_router.py: handles HTTP
@router.get('/{job_id}', status_code=status.HTTP_200_OK)
def get_one_job(session: SessionDep, job_id: int) -> Job:
    return job_service.get_job(session, job_id)

# services/job_service.py: finds the job
def get_job(session: Session, job_id: int) -> Job:
    job = session.get(Job, job_id)
    if not job:
        raise JobNotFoundError()
    return job

# main.py: translates the error into HTTP
@app.exception_handler(JobNotFoundError)
def job_not_found_handler(request: Request, exc: JobNotFoundError):
    return JSONResponse(status_code=404, content={"detail": "Job not found"})
```

**3. Features**: same layers, now in `features/jobs/`. The job must also belong to the user. `main.py` does not change.

```python
# features/jobs/router.py: handles HTTP and asks for the user
@router.get('/{job_id}', status_code=status.HTTP_200_OK)
def get_one_job(session: SessionDep, current_user: CurrentUser, job_id: int) -> Job:
    return job_service.get_job(session, current_user.id, job_id)

# features/jobs/service.py: finds the job among those of the user
def get_job(session: Session, user_id: int, job_id: int) -> Job:
    job = session.exec(
        select(Job).where(Job.id == job_id, Job.user_id == user_id)
    ).first()
    if not job:
        raise JobNotFoundError()
    return job
```

### Behavior

| Request | 1. Single file | 2. Layers | 3. Features |
| :--- | :--- | :--- | :--- |
| Use `/jobs` without logging in | Allowed | Allowed | `401` |
| List the jobs | Everyone's | Everyone's | Only yours |
| Create a job | `200` | `201 Created` | `201 Created` |
| Update a job | `PATCH /job/{job_id}`, response without `id` | `PATCH /jobs/{job_id}`, full job returned | Same as 2 |
| Set a required field to `null` | `500 Internal Server Error` | `422` naming the invalid field | Same as 2 |
| Delete a job | `200` with an empty job | `204 No Content` | Same as 2 |
| List with `limit=-1` | Every job, bypassing the maximum of 10 | `422` | Same as 2 |

> [!WARNING]
> Clients written for version 2 must now log in and send the token with every request to `/jobs`.
