import ast
import re
from fastapi import HTTPException
from app.schemas.documentation import DocumentationRequest, DocumentationResponse


def format_items(value: str) -> str:
    items = [item.strip() for item in re.split(r'[,\n]+', value) if item.strip()]
    return '\n'.join(f'- {item}' for item in items) or '- To be documented'


def generate_readme(request: DocumentationRequest) -> str:
    return f'''# {request.project_name}

## Overview

{request.description or 'Project description goes here.'}

## Features

{format_items(request.features)}

## Technology Stack

{format_items(request.tech_stack)}

## Repository

{request.repository_url or 'Repository URL to be added.'}

## Getting Started

1. Clone the repository.
2. Install dependencies.
3. Configure environment variables.
4. Start the application.

## Environment Variables

Refer to project configuration. Never commit secrets.

## Usage

Start the application using the commands for your technology stack.

## Testing

Run automated tests before deployment.

## Deployment

Verify the production build, configure environment variables and check service health.

## Contributing

Fork the repository, create a branch and submit a pull request.

## License

Add the license selected by the project owner.
'''


def get_function_signature(node):
    prefix = 'async def' if isinstance(node, ast.AsyncFunctionDef) else 'def'
    signature = f'{prefix} {node.name}({ast.unparse(node.args)})'
    if node.returns:
        signature += ' -> ' + ast.unparse(node.returns)
    return signature


def document_function(node, level=3):
    return [
        f"{'#' * level} `{node.name}`", '',
        '```python', get_function_signature(node), '```', '',
        f'**Source line:** {node.lineno}', '', '**Description:**', '',
        ast.get_docstring(node) or 'No docstring provided.', ''
    ]


def generate_python_docs(request: DocumentationRequest) -> str:
    if not request.source_code.strip():
        raise HTTPException(status_code=400, detail='Python source code is required.')
    try:
        tree = ast.parse(request.source_code)
    except SyntaxError as error:
        raise HTTPException(status_code=400, detail=f'Invalid Python syntax at line {error.lineno}: {error.msg}') from error
    function_types = (ast.FunctionDef, ast.AsyncFunctionDef)
    functions = [node for node in tree.body if isinstance(node, function_types)]
    classes = [node for node in tree.body if isinstance(node, ast.ClassDef)]
    content = [f'# {request.project_name} - Python Documentation', '', '## Module Overview', '',
               ast.get_docstring(tree) or request.description or 'Automatically extracted Python documentation.', '', '## Functions', '']
    if not functions:
        content.append('No top-level functions found.')
    for node in functions:
        content.extend(document_function(node))
    content.extend(['', '## Classes', ''])
    if not classes:
        content.append('No top-level classes found.')
    for node in classes:
        bases = ', '.join(ast.unparse(base) for base in node.bases)
        content.extend([f'### `{node.name}`', '', f'**Source line:** {node.lineno}', '',
                        f'**Base classes:** {bases or "None"}', '', ast.get_docstring(node) or 'No class docstring provided.', '', '#### Methods', ''])
        methods = [method for method in node.body if isinstance(method, function_types)]
        if not methods:
            content.append('No methods found.')
        for method in methods:
            content.extend(document_function(method, level=5))
    content.extend(['', '## Documentation Summary', '', f'- Top-level functions: {len(functions)}',
                    f'- Top-level classes: {len(classes)}', '- Source code was not executed.'])
    return '\n'.join(content)


def generate_api_docs(request: DocumentationRequest) -> str:
    return f'''# {request.project_name} - API Documentation

## Overview

{request.description or 'REST API documentation template.'}

## Base URL

```text
https://your-api.example.com
```

## Authentication

If JWT authentication is enabled:

```http
Authorization: Bearer YOUR_ACCESS_TOKEN
```

## Content Type

```http
Content-Type: application/json
```

## Example Endpoints

These are examples, not discovered project routes.

| Method | Endpoint | Description |
| --- | --- | --- |
| GET | /api/health | Check API health |
| GET | /api/items | Retrieve items |
| POST | /api/items | Create an item |
| PUT | /api/items/{{id}} | Update an item |
| DELETE | /api/items/{{id}} | Delete an item |

## Example Request

```json
{{"name": "Example Item", "description": "Sample description"}}
```

## Example Response

```json
{{"id": 1, "name": "Example Item", "status": "created"}}
```

## HTTP Status Codes

| Code | Meaning |
| --- | --- |
| 200 | Successful request |
| 201 | Resource created |
| 400 | Invalid request |
| 401 | Authentication required |
| 403 | Access forbidden |
| 404 | Resource not found |
| 422 | Validation error |
| 500 | Internal server error |

## Error Handling

Document the API error response structure.

## Rate Limiting

Specify applicable rate limits.

## Security

- Validate incoming requests.
- Protect sensitive endpoints.
- Store secrets in environment variables.
- Use HTTPS in production.
'''


def generate_installation(request: DocumentationRequest) -> str:
    stack = request.tech_stack.lower()
    repository = request.repository_url or 'YOUR_REPOSITORY_URL'
    content = [f'# {request.project_name} - Installation Guide', '', '## Prerequisites', '',
               '- Git', '- A code editor', '- Required language runtimes', '', '## Clone the Repository', '',
               '```bash', f'git clone {repository}', '```', '', 'Open the cloned project directory.', '', '## Install Dependencies', '']
    if any(item in stack for item in ('python', 'fastapi', 'django', 'flask')):
        content.extend(['### Python Backend', '', 'Open the backend directory if applicable.', '', '```powershell',
                        'python -m venv venv', r'.\venv\Scripts\Activate.ps1', 'python -m pip install -r requirements.txt', '```', ''])
    if any(item in stack for item in ('react', 'node', 'vite', 'javascript', 'typescript', 'next.js')):
        content.extend(['### JavaScript Frontend', '', 'Open the frontend directory if applicable.', '', '```bash', 'npm install', '```', ''])
    content.extend(['## Environment Configuration', '', 'Configure required environment variables. Never commit secrets.', '', '## Start the Application', ''])
    if 'fastapi' in stack:
        content.extend(['### Example FastAPI Start Command', '', '```bash', 'python -m uvicorn app.main:app --reload', '```', '', 'Adjust the module path to your project.', ''])
    if 'react' in stack or 'vite' in stack:
        content.extend(['### Example Frontend Start Command', '', '```bash', 'npm run dev', '```', ''])
    content.extend(['## Verification', '', '- Verify backend and frontend startup.', '- Run automated tests.', '', '## Troubleshooting', '', '- Check runtime versions.', '- Check dependencies and environment configuration.', '- Review application logs.'])
    return '\n'.join(content)


def generate_documentation(request: DocumentationRequest) -> DocumentationResponse:
    generators = {'readme': generate_readme, 'python': generate_python_docs, 'api': generate_api_docs, 'installation': generate_installation}
    filenames = {'readme': 'README.md', 'python': 'PYTHON_DOCUMENTATION.md', 'api': 'API_DOCUMENTATION.md', 'installation': 'INSTALLATION.md'}
    content = generators[request.documentation_type](request).strip() + '\n'
    lines = content.splitlines()
    return DocumentationResponse(project_name=request.project_name, documentation_type=request.documentation_type,
                                 filename=filenames[request.documentation_type], content=content,
                                 total_lines=len(lines), word_count=len(content.split()),
                                 sections=sum(line.startswith('## ') for line in lines))
