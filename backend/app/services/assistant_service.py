
import re

from app.schemas.assistant import AssistantResponse


KNOWLEDGE_BASE = [

    {
        "keywords": [
            "modulenotfounderror",
            "no module named",
            "missing python module"
        ],
        "category": "Python",
        "answer": """
## Missing Python Module

This error occurs when Python cannot locate
a required module in the active environment.

### How to fix it

1. Verify the active Python environment.
2. Identify the missing package.
3. Install the required package.
4. Add the dependency to requirements.txt.

### Installation command

```powershell
python -m pip install package_name
```

### Verify installed packages

```powershell
python -m pip list
```

If you are using a Windows virtual environment:

```powershell
.\\venv\\Scripts\\python.exe -m pip install package_name
```

Replace `package_name` with the actual package name.
""",
        "suggestions": [
            "How to create a Python virtual environment?",
            "How to generate requirements.txt?",
            "How to start FastAPI?"
        ]
    },

    {
        "keywords": [
            "virtual environment",
            "venv",
            "python environment"
        ],
        "category": "Python",
        "answer": """
## Python Virtual Environment

A virtual environment isolates project dependencies.

### Create the environment

```powershell
python -m venv venv
```

### Activate on Windows

```powershell
.\\venv\\Scripts\\Activate.ps1
```

### Install dependencies

```powershell
python -m pip install -r requirements.txt
```

### Save installed dependencies

```powershell
python -m pip freeze > requirements.txt
```

### Deactivate

```powershell
deactivate
```

If activation is blocked, use the virtual environment's
Python executable directly.
""",
        "suggestions": [
            "How to generate requirements.txt?",
            "How to fix ModuleNotFoundError?"
        ]
    },

    {
        "keywords": [
            "requirements.txt",
            "pip freeze",
            "python dependencies"
        ],
        "category": "Python",
        "answer": """
## Managing Python Dependencies

The requirements.txt file contains the Python packages
required by your application.

### Generate the file

```powershell
python -m pip freeze > requirements.txt
```

### Install dependencies

```powershell
python -m pip install -r requirements.txt
```

Generate the file from a clean project environment
to avoid including unrelated packages.

Do not commit the virtual environment directory.
""",
        "suggestions": [
            "How to create a virtual environment?",
            "How to deploy FastAPI on Render?"
        ]
    },

    {
        "keywords": [
            "cors",
            "cross-origin",
            "access-control-allow-origin"
        ],
        "category": "FastAPI",
        "answer": """
## CORS Error

CORS stands for Cross-Origin Resource Sharing.

A browser may block frontend requests when the backend
does not allow the frontend's origin.

### FastAPI configuration

```python
from fastapi.middleware.cors import CORSMiddleware

app.add_middleware(
    CORSMiddleware,
    allow_origins=[
        "http://localhost:5173",
        "http://127.0.0.1:5173"
    ],
    allow_credentials=True,
    allow_methods=["*"],
    allow_headers=["*"]
)
```

### Production recommendation

Add your actual deployed frontend URL to allow_origins.

Avoid allowing every origin for authenticated APIs.
Restart the backend after changing configuration.
""",
        "suggestions": [
            "How to connect React with FastAPI?",
            "How to deploy frontend on Vercel?"
        ]
    },

    {
        "keywords": [
            "connect react with fastapi",
            "connect frontend",
            "axios",
            "api integration"
        ],
        "category": "Full Stack",
        "answer": """
## Connect React with FastAPI

React communicates with FastAPI using HTTP requests.

### Install Axios

```bash
npm install axios
```

### Create an API client

```typescript
import axios from 'axios'

const api = axios.create({
  baseURL: import.meta.env.VITE_API_URL
    || 'http://127.0.0.1:8000'
})

export default api
```

### Make a request

```typescript
const response = await api.get('/api/health')
console.log(response.data)
```

Ensure the backend is running and CORS is configured.

For production, set VITE_API_URL to your backend URL.
""",
        "suggestions": [
            "How to fix CORS errors?",
            "How to start FastAPI?"
        ]
    },

    {
        "keywords": [
            "fastapi",
            "uvicorn",
            "start backend"
        ],
        "category": "FastAPI",
        "answer": """
## FastAPI Backend

FastAPI is a Python framework for building REST APIs.

### Install dependencies

```powershell
python -m pip install fastapi uvicorn
```

### Create main.py

```python
from fastapi import FastAPI

app = FastAPI()

@app.get("/")
def root():
    return {"status": "running"}
```

### Start the server

```powershell
python -m uvicorn main:app --reload
```

For a project containing app/main.py:

```powershell
python -m uvicorn app.main:app --reload
```

### API documentation

Open http://127.0.0.1:8000/docs in your browser.
""",
        "suggestions": [
            "How to fix CORS errors?",
            "How to deploy FastAPI on Render?"
        ]
    },

    {
        "keywords": [
            "ts1192",
            "no default export",
            "default export"
        ],
        "category": "TypeScript",
        "answer": """
## TypeScript Default Export Error

This error occurs when a file is imported as a default
export but does not provide one.

### Correct default export

```tsx
export default function Dashboard() {
  return <h1>Dashboard</h1>
}
```

### Correct import

```tsx
import Dashboard from './pages/Dashboard'
```

For named exports, use curly brackets in the import.

```tsx
import { Dashboard } from './pages/Dashboard'
```

The import style must match the export style.
""",
        "suggestions": [
            "How to fix TS2305?",
            "How to build a React application?"
        ]
    },

    {
        "keywords": [
            "ts2305",
            "has no exported member",
            "named export"
        ],
        "category": "TypeScript",
        "answer": """
## TypeScript Missing Export Error

TS2305 means the imported member is not exported
by the specified module.

### Example interface

```typescript
export interface User {
  id: number
  name: string
}
```

### Correct type import

```typescript
import type { User } from './types'
```

### Troubleshooting

1. Verify the exported member name.
2. Check spelling and capitalization.
3. Verify the import path.
4. Save the source file.
5. Run the TypeScript production build.

```bash
npm run build
```
""",
        "suggestions": [
            "How to fix TS1192?",
            "How to build a React application?"
        ]
    },

    {
        "keywords": [
            "react blank screen",
            "white screen",
            "blank page"
        ],
        "category": "React",
        "answer": """
## React Blank Screen

A blank screen usually indicates a JavaScript
runtime error or incorrect application configuration.

### Troubleshooting steps

1. Open browser Developer Tools.
2. Check the Console tab for errors.
3. Verify component imports and exports.
4. Verify the root element in index.html.
5. Verify main.tsx renders App.
6. Check React Router configuration.

### Validate the production build

```bash
npm run build
```

### Restart Vite

```bash
npm run dev -- --force
```

Fix the first reported console error before
investigating additional errors.
""",
        "suggestions": [
            "How to fix TS1192?",
            "How to fix TS2305?"
        ]
    },

    {
        "keywords": [
            "react",
            "vite",
            "frontend build"
        ],
        "category": "React",
        "answer": """
## React and Vite Development

React is used to build component-based interfaces.
Vite provides development and build tooling.

### Create a React TypeScript project

```bash
npm create vite@latest my-app -- --template react-ts
cd my-app
npm install
npm run dev
```

### Production build

```bash
npm run build
```

The production output is normally stored in dist.

For an existing project, do not recreate the project.
Run the commands from its existing frontend directory.
""",
        "suggestions": [
            "How to deploy frontend on Vercel?",
            "How to connect React with FastAPI?"
        ]
    },

    {
        "keywords": [
            "non-fast-forward",
            "fetch first",
            "git push rejected",
            "failed to push"
        ],
        "category": "Git",
        "answer": """
## Git Push Rejected

The remote branch contains commits that your local
branch does not contain.

### Inspect your current changes

```bash
git status
git fetch origin
```

Commit or safely stash unfinished changes before
rebasing.

### Integrate remote commits

```bash
git pull --rebase origin main
```

Resolve conflicts if Git reports any.

### Push again

```bash
git push origin main
```

Avoid force pushing because it may overwrite
other developers' work.
""",
        "suggestions": [
            "How to push a project to GitHub?",
            "How to resolve Git merge conflicts?"
        ]
    },

    {
        "keywords": [
            "merge conflict",
            "rebase conflict"
        ],
        "category": "Git",
        "answer": """
## Git Merge Conflict

A conflict occurs when Git cannot automatically
combine changes.

### Resolve the conflict

1. Run git status.
2. Open the conflicting files.
3. Review both versions of the changes.
4. Remove conflict markers after resolving.
5. Stage the resolved files.

```bash
git add path/to/resolved-file
```

If you are rebasing:

```bash
git rebase --continue
```

If you are merging:

```bash
git commit
```

Run tests before pushing the resolved changes.
""",
        "suggestions": [
            "How to fix Git push rejected?",
            "How to push a project to GitHub?"
        ]
    },

    {
        "keywords": [
            "github",
            "git push",
            "git repository"
        ],
        "category": "Git",
        "answer": """
## Publish a Project to GitHub

First create an empty GitHub repository.

### Initialize the local repository

```bash
git init
git status
```

Review your .gitignore file before staging files.

### Commit the project

```bash
git add .
git commit -m "Initial project commit"
git branch -M main
```

### Connect the remote

```bash
git remote add origin YOUR_REPOSITORY_URL
git push -u origin main
```

If origin already exists, inspect it using:

```bash
git remote -v
```

Never commit .env files, passwords, API keys,
node_modules or virtual environments.
""",
        "suggestions": [
            "How to fix Git push rejected?",
            "How to deploy FastAPI on Render?"
        ]
    },

    {
        "keywords": [
            "render",
            "no open ports detected",
            "port binding"
        ],
        "category": "Deployment",
        "answer": """
## Deploy FastAPI on Render

### General deployment configuration

- Service type: Web Service
- Root directory: backend
- Build command: pip install -r requirements.txt

### Start command

```bash
python -m uvicorn app.main:app --host 0.0.0.0 --port $PORT
```

### Environment variables

Configure required values such as:

- DATABASE_URL
- JWT_SECRET_KEY
- FRONTEND_URL

Only configure variables actually used by your project.

### Troubleshooting

- Check deployment logs.
- Verify the application module path.
- Verify installed dependencies.
- Bind the server to 0.0.0.0.
- Use the hosting platform's assigned port.

Verify the current hosting configuration before deployment.
""",
        "suggestions": [
            "How to deploy frontend on Vercel?",
            "How to configure PostgreSQL?"
        ]
    },

    {
        "keywords": [
            "vercel",
            "frontend deployment"
        ],
        "category": "Deployment",
        "answer": """
## Deploy React on Vercel

### Prepare the application

```bash
npm run build
```

### General project configuration

- Framework: Vite
- Root directory: frontend
- Build command: npm run build
- Output directory: dist

### Environment variable

Set VITE_API_URL to your deployed backend URL.

### React Router configuration

For client-side routes, create vercel.json:

```json
{
  "rewrites": [
    {
      "source": "/(.*)",
      "destination": "/index.html"
    }
  ]
}
```

Redeploy after changing environment variables.
Verify the deployed frontend can access the backend.
""",
        "suggestions": [
            "How to deploy FastAPI on Render?",
            "How to fix CORS errors?"
        ]
    },

    {
        "keywords": [
            "docker",
            "dockerfile",
            "container"
        ],
        "category": "DevOps",
        "answer": """
## Docker Containerization

Docker packages an application with its dependencies.

### Example FastAPI Dockerfile

```dockerfile
FROM python:3.12-slim

WORKDIR /app

COPY requirements.txt .
RUN pip install --no-cache-dir -r requirements.txt

COPY . .

RUN useradd --create-home appuser
USER appuser

EXPOSE 8000

CMD ["python", "-m", "uvicorn", "app.main:app", "--host", "0.0.0.0", "--port", "8000"]
```

### Build the image

```bash
docker build -t devsentinel-backend .
```

### Run the container

```bash
docker run --rm -p 8000:8000 devsentinel-backend
```

Create a .dockerignore file to exclude .env,
venv, caches and unnecessary files.

Use a supported Python version compatible
with your project's dependencies.
""",
        "suggestions": [
            "What is CI/CD?",
            "How to deploy FastAPI on Render?"
        ]
    },

    {
        "keywords": [
            "ci/cd",
            "github actions",
            "pipeline"
        ],
        "category": "DevOps",
        "answer": """
## CI/CD Pipeline

CI means Continuous Integration.
CD means Continuous Delivery or Deployment.

### Typical pipeline

1. Developer pushes code.
2. Automated workflow starts.
3. Dependencies are installed.
4. Automated tests run.
5. Application build is verified.
6. Approved changes are deployed.

### Benefits

- Earlier bug detection.
- Consistent build processes.
- Automated quality checks.
- Reduced manual deployment work.

GitHub Actions is one platform used to automate
these workflows.
""",
        "suggestions": [
            "How to use Docker?",
            "How to run pytest?"
        ]
    },

    {
        "keywords": [
            "collected 0 items",
            "no tests ran",
            "pytest collection"
        ],
        "category": "Testing",
        "answer": """
## Pytest Test Discovery Problem

Pytest is running but has not discovered test functions.

### Verify the test filename

The file should normally start with test_.

Example: tests/test_example.py

### Verify the function name

```python
def test_addition():
    assert 2 + 2 == 4
```

### Discover tests

```powershell
python -m pytest tests --collect-only -q
```

### Run tests

```powershell
python -m pytest tests -v
```

Check that the file is saved and located in the
correct backend directory.
""",
        "suggestions": [
            "How to run pytest?",
            "How to fix Python NameError?"
        ]
    },

    {
        "keywords": [
            "pytest",
            "unit testing",
            "test cases"
        ],
        "category": "Testing",
        "answer": """
## Python Automated Testing

Pytest is a framework for writing and running tests.

### Install pytest

```powershell
python -m pip install pytest
```

### Example test

```python
def add(a, b):
    return a + b

def test_add():
    assert add(2, 3) == 5
```

### Run all tests

```powershell
python -m pytest tests -v
```

Test normal inputs, edge cases and expected failures.
""",
        "suggestions": [
            "How to fix collected 0 items?",
            "What is CI/CD?"
        ]
    },

    {
        "keywords": [
            "nameerror",
            "is not defined",
            "undefined variable"
        ],
        "category": "Python",
        "answer": """
## Python NameError

A NameError occurs when Python cannot find
a referenced variable or function.

### Example

```python
print(username)
```

If username has not been defined, this raises NameError.

### Correct code

```python
username = "Developer"
print(username)
```

### Troubleshooting

1. Verify the variable or function exists.
2. Check spelling and capitalization.
3. Verify imports.
4. Check the variable's scope.
5. Ensure the required code was not accidentally removed.

Read the traceback to locate the failing line.
""",
        "suggestions": [
            "How to fix ModuleNotFoundError?",
            "How to run pytest?"
        ]
    },

    {
        "keywords": [
            "postgresql",
            "database_url",
            "database connection"
        ],
        "category": "Database",
        "answer": """
## PostgreSQL Database Configuration

PostgreSQL is a relational database suitable
for production applications.

### Example connection URL

```text
postgresql://USERNAME:PASSWORD@HOST:5432/DATABASE
```

Store the actual connection URL in an environment
variable named DATABASE_URL.

### Python example

```python
import os
import psycopg

with psycopg.connect(os.environ["DATABASE_URL"]) as conn:
    with conn.cursor() as cursor:
        cursor.execute("SELECT 1")
        print(cursor.fetchone())
```

Never hardcode production database credentials.

Verify SSL requirements and network access
for your database provider.
""",
        "suggestions": [
            "What is JWT authentication?",
            "How to secure API keys?"
        ]
    },

    {
        "keywords": [
            "jwt",
            "authentication",
            "access token"
        ],
        "category": "Security",
        "answer": """
## JWT Authentication

JWT stands for JSON Web Token.

It is commonly used to represent authenticated
user sessions.

### Authentication workflow

1. User submits login credentials.
2. Backend verifies the password hash.
3. Backend creates a signed access token.
4. Client sends the token with protected requests.
5. Backend verifies the signature and token expiry.

### Authorization header

```http
Authorization: Bearer YOUR_ACCESS_TOKEN
```

### Security recommendations

- Hash passwords using Argon2 or bcrypt.
- Use a strong signing secret.
- Set token expiration times.
- Validate the token algorithm and signature.
- Use HTTPS in production.
- Never place passwords inside JWT payloads.

JWT payloads are not encrypted by default.
""",
        "suggestions": [
            "How to secure API keys?",
            "How to configure PostgreSQL?"
        ]
    },

    {
        "keywords": [
            "api key",
            "secret",
            "environment variable",
            "security"
        ],
        "category": "Security",
        "answer": """
## Secure Application Configuration

Never hardcode sensitive credentials in source code.

### Example .env configuration

```text
DATABASE_URL=YOUR_DATABASE_URL
JWT_SECRET_KEY=YOUR_SECRET_KEY
```

### Add to .gitignore

```text
.env
.env.*
!.env.example
venv/
node_modules/
__pycache__/
```

### Read environment variables

```python
import os

secret = os.getenv("JWT_SECRET_KEY")
```

Configure production secrets through your hosting
platform's environment settings.

If a real secret is exposed, revoke or rotate it.
Removing it from the latest commit is not sufficient.
""",
        "suggestions": [
            "What is JWT authentication?",
            "How to deploy FastAPI on Render?"
        ]
    }
]


DEFAULT_SUGGESTIONS = [
    "How to fix ModuleNotFoundError?",
    "How to connect React with FastAPI?",
    "How to deploy FastAPI on Render?",
    "How to fix Git push rejected?",
    "What is JWT authentication?"
]


def keyword_matches(message: str, keyword: str) -> bool:

    pattern = (
        r"(?<!\w)"
        + re.escape(keyword)
        + r"(?!\w)"
    )

    return bool(re.search(pattern, message))


def generate_assistant_response(
    message: str
) -> AssistantResponse:

    normalized = " ".join(
        message.lower().strip().split()
    )

    if normalized in {
        "hi", "hello", "hey", "good morning"
    }:

        return AssistantResponse(
            answer=(
                "## Hello, Developer!\n\n"
                "I am the DevSentinel Developer Assistant.\n\n"
                "I can help with Python, React, FastAPI, "
                "Git, Docker, testing, databases, "
                "security and deployment troubleshooting.\n\n"
                "Select a suggested question or describe "
                "your programming problem."
            ),
            category="General",
            matched=True,
            suggestions=DEFAULT_SUGGESTIONS
        )

    best_match = None
    best_score = 0

    for entry in KNOWLEDGE_BASE:

        matched_keywords = [
            keyword
            for keyword in entry["keywords"]
            if keyword_matches(normalized, keyword)
        ]

        if not matched_keywords:
            continue

        score = sum(
            len(keyword)
            for keyword in matched_keywords
        )

        if score > best_score:

            best_score = score
            best_match = entry

    if best_match:

        return AssistantResponse(
            answer=best_match["answer"].strip(),
            category=best_match["category"],
            matched=True,
            suggestions=best_match["suggestions"]
        )

    return AssistantResponse(
        answer=(
            "## More Information Needed\n\n"
            "I could not find a matching solution "
            "in my current knowledge base.\n\n"
            "Please provide:\n\n"
            "1. The programming language or framework.\n"
            "2. The exact error message.\n"
            "3. The command you attempted.\n"
            "4. Relevant code without sensitive information.\n\n"
            "I currently support common Python, React, "
            "FastAPI, Git, Docker, testing, database "
            "and deployment topics."
        ),
        category="General",
        matched=False,
        suggestions=DEFAULT_SUGGESTIONS
    )
