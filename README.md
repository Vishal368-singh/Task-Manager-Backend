# Task Manager Backend - FastAPI

This is the REST API backend for the Task Manager application built with FastAPI, SQLAlchemy, and PostgreSQL.

## Features

- User authentication with JWT tokens
- Project management and collaboration
- Task management with status tracking
- Role-based access control
- User roles: admin and member
- Task priorities and statuses
- Due date tracking
- RESTful API endpoints

## Prerequisites

- Python 3.10+
- PostgreSQL 12+
- Virtual Environment (py-env)

## Setup

### 1. Activate Virtual Environment

```bash
# On Windows
py-env\Scripts\activate

# On macOS/Linux
source py-env/bin/activate
```

### 2. Install Dependencies

Dependencies are already installed. If needed, reinstall with:

```bash
pip install -r requirement.txt
```

### 3. Configure Database

Update the `.env` file with your PostgreSQL credentials:

```env
DATABASE_URL=postgresql://postgres:password@localhost:5432/taskmanager_db
SECRET_KEY=your-secret-key-here
```

### 4. Create Database

First, create the PostgreSQL database:

```sql
CREATE DATABASE taskmanager_db;
```

The tables will be created automatically when the application starts.

## Running the Server

### Development Mode

```bash
python main.py
```

The server will start at `http://localhost:8000`

### With Uvicorn

```bash
uvicorn main:app --reload
```

## API Documentation

Once the server is running:

- **Swagger UI**: http://localhost:8000/docs
- **ReDoc**: http://localhost:8000/redoc

## Project Structure

```
app/
├── __init__.py
├── config.py              # Configuration settings
├── database.py            # Database connection and session
├── models/                # SQLAlchemy models
│   ├── __init__.py
│   ├── user.py
│   ├── project.py
│   ├── project_member.py
│   └── task.py
├── schemas/               # Pydantic validation schemas
│   ├── __init__.py
│   ├── user.py
│   ├── project.py
│   ├── task.py
│   └── project_member.py
├── routes/                # API endpoints
│   ├── __init__.py
│   ├── auth.py
│   ├── projects.py
│   └── tasks.py
└── utils/                 # Utility functions
    ├── __init__.py
    ├── auth.py            # JWT and password handling
    ├── dependencies.py    # FastAPI dependencies
    └── response.py        # Response formatting
main.py                   # Application entry point
requirement.txt           # Python dependencies
.env                      # Environment variables (local)
.env.example              # Example environment variables
```

## API Endpoints

### Authentication
- `POST /api/auth/signup` - Register new user
- `POST /api/auth/login` - Login user
- `GET /api/auth/me` - Get current user
- `POST /api/auth/refresh` - Refresh access token
- `POST /api/auth/logout` - Logout user

### Projects
- `GET /api/projects` - Get all projects (paginated)
- `GET /api/projects/{id}` - Get project by ID
- `POST /api/projects` - Create new project
- `PUT /api/projects/{id}` - Update project
- `DELETE /api/projects/{id}` - Delete project
- `GET /api/projects/{id}/tasks` - Get project tasks
- `POST /api/projects/{id}/members` - Add member to project
- `DELETE /api/projects/{id}/members/{userId}` - Remove member from project

### Tasks
- `GET /api/tasks` - Get all tasks (paginated)
- `GET /api/tasks/{id}` - Get task by ID
- `POST /api/tasks` - Create new task
- `PUT /api/tasks/{id}` - Update task
- `DELETE /api/tasks/{id}` - Delete task
- `GET /api/tasks/assigned/me` - Get user's assigned tasks
- `GET /api/tasks/overdue` - Get overdue tasks
- `GET /api/tasks/stats` - Get dashboard statistics

## Request/Response Format

### Success Response
```json
{
  "success": true,
  "data": {
    /* response data */
  }
}
```

### Error Response
```json
{
  "success": false,
  "error": "ERROR_CODE",
  "message": "Human readable error message"
}
```

## Authentication

All protected endpoints require a JWT token in the Authorization header:

```bash
Authorization: Bearer <your-jwt-token>
```

## Database Models

### Users
- id (UUID)
- email (unique)
- password_hash
- first_name, last_name
- role (admin/member)
- created_at, updated_at

### Projects
- id (UUID)
- name, description
- owner_id (foreign key to users)
- created_at, updated_at

### ProjectMembers
- id (UUID)
- project_id (foreign key)
- user_id (foreign key)
- role (admin/member)
- joined_at

### Tasks
- id (UUID)
- project_id (foreign key)
- title, description
- status (todo/in_progress/in_review/completed/cancelled)
- priority (low/medium/high/critical)
- assigned_to (foreign key to users)
- created_by (foreign key to users)
- due_date
- created_at, updated_at

## Environment Variables

| Variable | Description | Default |
|----------|-------------|---------|
| DATABASE_URL | PostgreSQL connection string | postgresql://user:password@localhost:5432/taskmanager |
| SECRET_KEY | JWT secret key | your-secret-key-change-this-in-production |
| CORS_ORIGINS | Allowed CORS origins | http://localhost:3000 |
| ACCESS_TOKEN_EXPIRE_MINUTES | JWT token expiry | 30 |
| REFRESH_TOKEN_EXPIRE_DAYS | Refresh token expiry | 7 |

## Development Notes

- The API uses JWT for authentication
- Passwords are hashed using bcrypt
- All timestamps are in UTC
- UUIDs are used for all primary keys
- Relationships are properly configured with SQLAlchemy

## Next Steps

1. Configure your PostgreSQL database
2. Update the `.env` file with correct credentials
3. Run the application
4. Visit http://localhost:8000/docs for interactive API documentation

## License

MIT
