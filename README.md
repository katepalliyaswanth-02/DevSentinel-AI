//*

DevSentinel AI
A full-stack developer productivity and DevOps automation platform for reviewing Python code, identifying bugs and security risks, inspecting public GitHub repositories, and troubleshooting deployments.
Portfolio MVP: analysis is rule-based and the developer assistant is knowledge-based, not an LLM. No paid AI API key is required.

Live demo
- Backend
- Health check
- Interactive API documentation
- Frontend: add your deployed Vercel URL here.
- Source repository
Features
Module	Purpose
Authentication	Register, log in, verify JWT identity and log out
Dashboard	Navigate developer tools and view backend status
Repository integration	Retrieve public GitHub repository metadata
Code review	Analyze Python syntax, quality and common risks using AST
Bug detection	Identify supported static bug patterns
Security scanner	Combine AST checks with Bandit findings
Test generator	Generate pytest scaffolds for top-level Python functions
CI/CD monitoring	Inspect recent GitHub Actions workflow runs
Deployment analyzer	Match common failure patterns in pasted logs and suggest fixes
Documentation	Generate README, Python documentation, API templates and installation guides
Developer assistant	Answer supported developer questions using a knowledge base


Technology stack
React, TypeScript, Vite, Tailwind CSS, Axios, React Router, FastAPI, Python, SQLite, PyJWT, Argon2 via pwdlib, Python AST, Bandit, HTTPX, GitHub REST API, pytest, Git, GitHub, Render and Vercel.
Architecture
```mermaid
flowchart TD
    U[Developer] --> F[React frontend / Vercel]
    F -->|HTTPS REST + Bearer JWT| B[FastAPI / Render]
    B --> A[Authentication]
    A --> D[(SQLite)]
    B --> S[Analysis and developer services]
    S --> G[Public GitHub REST API]
    S --> P[AST and Bandit]
```
The frontend collects inputs and sends JSON requests. FastAPI validates requests, checks authentication for developer tools, invokes the relevant service and returns structured results. The browser renders results and supports exports where implemented. User-submitted Python is analyzed rather than executed by the server.
Project structure
Key files from the development workflow (not an exhaustive repository inventory):
----
//*
devsentinel-ai/
├── .github/workflows/ci.yml
├── .gitignore
├── README.md
├── backend/
│   ├── .env.example
│   ├── requirements.txt
│   ├── app/
│   │   ├── main.py
│   │   ├── core/             # database.py, security.py
│   │   ├── schemas/          # request and response models
│   │   ├── routes/           # FastAPI routers
│   │   └── services/         # analysis and business logic
│   └── tests/               # pytest tests
└── frontend/
    ├── package.json
    ├── vite.config.ts
    ├── vercel.json
    └── src/
        ├── App.tsx
        ├── main.tsx
        ├── index.css
        ├── components/
        ├── context/AuthContext.tsx
        ├── pages/
        ├── services/api.ts
        └── types/index.ts

-----    
//*
1. Prerequisites
Install Git, Python (3.12 recommended to match the deployment target), Node.js compatible with the project's Vite version, npm and VS Code. Create GitHub, Render and Vercel accounts. The following commands use Windows PowerShell.
2. Clone the project
git clone https://github.com/katepalliyaswanth-02/DevSentinel-AI.git
cd DevSentinel-AI
code .
3. Configure the backend
cd backend
python -m venv venv
.\venv\Scripts\python.exe -m pip install -r requirements.txt
Copy-Item .env.example .env
.\venv\Scripts\python.exe -c "import secrets; print(secrets.token_hex(32))"
Edit backend/.env, replacing the placeholder with the generated secret:
APP_NAME="DevSentinel AI"
JWT_SECRET_KEY=REPLACE_WITH_GENERATED_SECRET
JWT_ALGORITHM=HS256
ACCESS_TOKEN_EXPIRE_MINUTES=60
SQLITE_DATABASE_PATH=devsentinel.db
FRONTEND_URL=http://localhost:5173
Never commit real secrets or database files. SQLite initializes its users table at application startup. PostgreSQL is not required for this version.

Required Python packages include fastapi, uvicorn, python-dotenv, pyjwt, pwdlib[argon2], python-multipart, httpx, bandit, pytest, pydantic-settings, email-validator and psycopg[binary] (retained for potential PostgreSQL integration).

Start the server from backend/:
.\venv\Scripts\python.exe -m uvicorn app.main:app --reload --reload-dir app --loop asyncio --http h11
Open http://127.0.0.1:8000/api/health and http://127.0.0.1:8000/docs. The root URL returns JSON, not the frontend website.
4. Configure the frontend
Open a second terminal at the repository root:
cd frontend
npm ci
Create frontend/.env.local:
VITE_API_URL=http://127.0.0.1:8000
npm run dev
Open http://localhost:5173. Register a test account with a password of at least 12 characters and log in. Keep both terminals running. The Axios interceptor attaches the session JWT to protected API requests.
5. Development workflow: how the project was built
1. Foundation: create the frontend and backend directories, configure the Python virtual environment and Vite, install dependencies, and implement FastAPI health and feature endpoints.
2. Dashboard: build a responsive sidebar, header, route layout and dashboard. Configure Tailwind and shared CSS. Connect Axios to the backend health endpoint.
3. Code review: define Pydantic models, parse Python using ast.parse, detect supported patterns, calculate a rule-based score, and render findings in the code editor workspace.
4. GitHub integration: validate HTTPS GitHub repository URLs, extract owner and repository names, request metadata from the fixed GitHub API host, and display repository details. Handle not-found and rate-limit responses.
5. Bug and security tools: reuse AST findings for bug detection and run Bandit against temporary Python source files with a timeout. Display severity, line numbers and remediation suggestions.
6. Test generation: inspect top-level function signatures and generate pytest scaffolds. Generated valid-input and edge-case placeholders require manual assertions; they do not prove correctness.
7. CI/CD monitoring: retrieve recent GitHub Actions runs, summarize outcomes and display workflow links. This inspects pipelines; it does not trigger deployments.
8. Deployment troubleshooting: classify supported log patterns, identify likely causes and provide recommended fixes. Avoid echoing raw logs in the response.
9. Documentation: generate Markdown from project inputs or Python AST. API documentation mode produces a template, not automatic endpoint discovery.
10. Developer assistant: match questions against a curated knowledge base and return answers and suggestions. No external LLM is involved.
11. Authentication: initialize SQLite, hash passwords with Argon2, issue expiring JWTs, protect API routers with get_current_user, and implement login, registration and protected React routes.
12. Testing and deployment: run pytest and the frontend production build, publish source code to GitHub, deploy FastAPI to Render, deploy Vite to Vercel and configure CORS.
6. API reference
Use Swagger UI for exact request and response schemas.
Method	Endpoint	Access
GET	/	Public
GET	/api/health	Public
GET	/api/features	Public
POST	/api/auth/register	Public
POST	/api/auth/login	Public
GET	/api/auth/me	JWT
POST	/api/analysis/review	JWT
POST	/api/repositories/connect	JWT
POST	/api/scanner/bugs	JWT
POST	/api/scanner/security	JWT
POST	/api/tests/generate	JWT
POST	/api/pipelines/monitor	JWT
POST	/api/deployment/analyze	JWT
POST	/api/documentation/generate	JWT
POST	/api/assistant/chat	JWT


To test protected endpoints, register and log in through Swagger, copy access_token, click Authorize, and enter the token. Example code review request:
{"language":"python","code":"def divide(a, b):\n    return a / b\n"}
7. Testing
From backend/:
.\venv\Scripts\python.exe -m pytest -q
From frontend/:
npm run build
Tests cover supported analysis, scanning, generation, pipeline summaries, deployment patterns, documentation, assistant and authentication behavior. API integration tests for protected routes must supply valid authentication. Run the suite to establish actual pass counts; no unverified pass count is claimed here.

Manual smoke test: register, log in, connect https://github.com/psf/requests, review Python code, scan security, generate tests, inspect workflows, analyze sample deployment logs, generate Markdown, ask the assistant a supported question, refresh a nested page and log out.
8. Publish to GitHub
For an existing clone, skip initialization and remote creation. For a new local repository, create an empty GitHub repository first, then run from the project root:
git init
git add .
git --no-pager diff --cached --name-only
git commit -m "Complete DevSentinel AI MVP"
git branch -M main
git remote add origin https://github.com/katepalliyaswanth-02/DevSentinel-AI.git
git push -u origin main
Inspect staged files and content before committing. Ignore .env, .env.* (except .env.example), venv/, node_modules/, dist/, __pycache__/, .pytest_cache/, *.pyc, *.db, *.db-* and *.sqlite3. Never publish credentials. If a secret has already been exposed, rotate it.
9. Deploy backend to Render
1. Open https://dashboard.render.com and create a Web Service connected to the GitHub repository.
2. Set branch main, runtime Python, root directory backend.
3. Build command: pip install -r requirements.txt.
4. Start command: python -m uvicorn app.main:app --host 0.0.0.0 --port $PORT.
5. Configure environment variables below and deploy.
Variable	Value
JWT_SECRET_KEY	Newly generated production secret
JWT_ALGORITHM	HS256
ACCESS_TOKEN_EXPIRE_MINUTES	60
SQLITE_DATABASE_PATH	devsentinel.db
PYTHON_VERSION	3.12.10 (recommended target)
APP_NAME	DevSentinel AI
FRONTEND_URL	Actual Vercel origin, once assigned


Check the assigned Render URL at /api/health and /docs. The deployed root endpoint should report status running.
10. Deploy frontend to Vercel
1. Open https://vercel.com/dashboard and import the GitHub repository.
2. Select Vite, root directory frontend, build command npm run build, output directory dist.
3. Set VITE_API_URL=https://devsentinel-ai-1.onrender.com (or your actual backend origin, without /api).
4. Ensure frontend/vercel.json contains the SPA rewrite:
{"rewrites":[{"source":"/(.*)","destination":"/index.html"}]}
5. Deploy, copy the assigned frontend URL, and set it as FRONTEND_URL in Render. Redeploy the backend. If the frontend API environment variable changes, redeploy Vercel as well.
6. Open the frontend URL and perform the smoke tests above.
11. Troubleshooting
Problem	Fix
PowerShell blocks pip.exe	Use .\venv\Scripts\python.exe -m pip
Could not import module main	Render root backend, start module app.main:app
EmailStr import error	Add email-validator to requirements and redeploy
JWT secret configuration error	Set a strong secret in the correct environment
CORS error	Set exact Vercel origin in Render FRONTEND_URL and redeploy
401 Unauthorized	Log in again and verify Bearer token interceptor
Nested page 404	Check Vercel SPA rewrite
Render shows JSON	Normal backend behavior; open Vercel for the UI
GitHub rate limit	Wait for reset; public API access is limited
Git LF/CRLF warning	Normal Windows line-ending warning


12. Limitations and roadmap
This is a portfolio MVP, not a production security auditing service. Static findings can miss defects or produce false positives. The assistant is rule-based. Test scaffolds need manual completion. SQLite on ephemeral Render storage can lose accounts during restarts or redeployments; use test accounts only. Session tokens are browser-accessible and logout does not revoke already issued JWTs. Do not paste confidential source code, credentials or sensitive logs into the public demo.

Future work: PostgreSQL persistence, analysis history, live dashboard analytics, rate limiting, email verification, password recovery, role-based access, team workspaces, pull-request review, Docker, and optional LLM integration.
Author

//*
Yaswanth — GitHub profile.
License
See the repository's LICENSE file for the applicable terms.
