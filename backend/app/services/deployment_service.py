import re

from app.schemas.deployment import (
    DeploymentIssue,
    DeploymentResponse
)


ERROR_RULES = [

    {
        "pattern": r"ModuleNotFoundError|No module named",
        "title": "Missing Python Dependency",
        "severity": "high",
        "category": "Dependencies",
        "root_cause": (
            "A required Python module is unavailable "
            "in the active environment."
        ),
        "solution": [
            "Identify the missing package from the error.",
            "Install it in the correct virtual environment.",
            "Add the required package to requirements.txt.",
            "Rebuild and redeploy the application."
        ]
    },

    {
        "pattern": r"ImportError|cannot import name",
        "title": "Python Import Failure",
        "severity": "high",
        "category": "Dependencies",
        "root_cause": (
            "An imported module or object is unavailable "
            "or incompatible."
        ),
        "solution": [
            "Verify the import statement.",
            "Check installed package versions.",
            "Check for circular imports.",
            "Test the application locally."
        ]
    },

    {
        "pattern": r"Cannot find module|ERR_MODULE_NOT_FOUND",
        "title": "Missing Node.js Module",
        "severity": "high",
        "category": "Dependencies",
        "root_cause": (
            "A Node.js dependency or imported file "
            "could not be resolved."
        ),
        "solution": [
            "Verify the module or file name.",
            "Check package.json.",
            "Install the missing dependency.",
            "Run npm run build before deployment."
        ]
    },

    {
        "pattern": r"ERESOLVE|dependency conflict",
        "title": "Dependency Version Conflict",
        "severity": "high",
        "category": "Dependencies",
        "root_cause": (
            "Installed packages have incompatible "
            "dependency requirements."
        ),
        "solution": [
            "Review the dependency conflict details.",
            "Use compatible package versions.",
            "Update package.json and the lock file.",
            "Run npm ci and verify the build."
        ]
    },

    {
        "pattern": r"EADDRINUSE|Address already in use",
        "title": "Port Already in Use",
        "severity": "high",
        "category": "Networking",
        "root_cause": (
            "Another process is using the required port."
        ),
        "solution": [
            "Identify the process using the port.",
            "Stop the conflicting process if appropriate.",
            "Configure the correct application port.",
            "Restart the application."
        ]
    },

    {
        "pattern": (
            r"No open ports detected|"
            r"port scan timeout|"
            r"failed to bind"
        ),
        "title": "Application Port Binding Failure",
        "severity": "critical",
        "category": "Networking",
        "root_cause": (
            "The hosting platform cannot reach "
            "the application's listening port."
        ),
        "solution": [
            "Bind the backend to 0.0.0.0.",
            "Use the port supplied by the hosting platform.",
            "Verify the production start command.",
            "Restart and check deployment logs."
        ]
    },

    {
        "pattern": (
            r"ECONNREFUSED|Connection refused|"
            r"could not connect to server"
        ),
        "title": "Service Connection Failure",
        "severity": "high",
        "category": "Networking",
        "root_cause": (
            "The application cannot connect to "
            "a required service."
        ),
        "solution": [
            "Verify the service hostname and port.",
            "Confirm the required service is running.",
            "Check firewall and network settings.",
            "Verify connection configuration."
        ]
    },

    {
        "pattern": (
            r"password authentication failed|"
            r"database authentication failed"
        ),
        "title": "Database Authentication Failure",
        "severity": "critical",
        "category": "Database",
        "root_cause": (
            "Database credentials are invalid "
            "or incorrectly configured."
        ),
        "solution": [
            "Verify the database username.",
            "Verify the database password securely.",
            "Check DATABASE_URL configuration.",
            "Confirm the database user has access."
        ]
    },

    {
        "pattern": (
            r"KeyError:\s*['\"]?[A-Z][A-Z0-9_]+|"
            r"environment variable.*(?:missing|not set)|"
            r"DATABASE_URL.*(?:missing|not set|required)"
        ),
        "title": "Missing Configuration Variable",
        "severity": "critical",
        "category": "Configuration",
        "root_cause": (
            "A required environment variable "
            "may not be configured."
        ),
        "solution": [
            "Identify the required environment variable.",
            "Open the hosting environment settings.",
            "Configure the required value securely.",
            "Redeploy the application."
        ]
    },

    {
        "pattern": (
            r"JavaScript heap out of memory|"
            r"MemoryError|OOMKilled|out of memory"
        ),
        "title": "Memory Limit Exceeded",
        "severity": "critical",
        "category": "Resources",
        "root_cause": (
            "The application or build process "
            "has exceeded available memory."
        ),
        "solution": [
            "Inspect application memory usage.",
            "Reduce unnecessary build operations.",
            "Optimize memory-intensive code.",
            "Increase available memory if necessary."
        ]
    },

    {
        "pattern": r"error TS\d+",
        "title": "TypeScript Compilation Error",
        "severity": "high",
        "category": "Build",
        "root_cause": (
            "TypeScript compilation failed because "
            "of a source code or type error."
        ),
        "solution": [
            "Read the TypeScript error code.",
            "Open the referenced source file.",
            "Correct the type or import error.",
            "Run npm run build locally."
        ]
    },

    {
        "pattern": r"SyntaxError|IndentationError",
        "title": "Source Code Syntax Error",
        "severity": "high",
        "category": "Code",
        "root_cause": (
            "The source code contains invalid syntax "
            "or incorrect indentation."
        ),
        "solution": [
            "Locate the reported source file and line.",
            "Correct the syntax or indentation.",
            "Run local validation and tests.",
            "Commit the corrected code."
        ]
    },

    {
        "pattern": r"permission denied|EACCES",
        "title": "Permission Error",
        "severity": "high",
        "category": "Permissions",
        "root_cause": (
            "The process does not have permission "
            "to access a required resource."
        ),
        "solution": [
            "Identify the restricted file or directory.",
            "Check the application's user permissions.",
            "Grant only the minimum required access.",
            "Avoid unnecessary administrator privileges."
        ]
    },

    {
        "pattern": r"No space left on device|ENOSPC",
        "title": "Storage or Resource Limit Reached",
        "severity": "critical",
        "category": "Resources",
        "root_cause": (
            "A storage or system resource limit "
            "may have been reached."
        ),
        "solution": [
            "Inspect disk and system resource usage.",
            "Remove unnecessary build artifacts safely.",
            "Review cache and temporary files.",
            "Increase resource capacity if required."
        ]
    },

    {
        "pattern": (
            r"failed to solve|"
            r"failed to build.*docker|"
            r"Dockerfile parse error"
        ),
        "title": "Docker Build Failure",
        "severity": "high",
        "category": "Container",
        "root_cause": (
            "Docker failed while processing "
            "a build instruction."
        ),
        "solution": [
            "Inspect the failing Dockerfile instruction.",
            "Verify the base image and build context.",
            "Check COPY and RUN commands.",
            "Build the Docker image locally."
        ]
    },

    {
        "pattern": r"502 Bad Gateway|504 Gateway Timeout",
        "title": "Gateway or Upstream Failure",
        "severity": "high",
        "category": "Networking",
        "root_cause": (
            "The gateway cannot obtain a valid "
            "response from the upstream application."
        ),
        "solution": [
            "Verify the backend is running.",
            "Check the application health endpoint.",
            "Review upstream application logs.",
            "Investigate startup and response times."
        ]
    },

    {
        "pattern": (
            r"build failed|"
            r"command.*exited with.*(?:code|status)\s*[1-9]\d*|"
            r"exit status [1-9]\d*"
        ),
        "title": "Build Command Failed",
        "severity": "medium",
        "category": "Build",
        "root_cause": (
            "A build or deployment command "
            "returned a non-zero exit status."
        ),
        "solution": [
            "Review the errors preceding this message.",
            "Verify the configured build command.",
            "Run the build command locally.",
            "Fix the underlying error before redeployment."
        ]
    }
]


def detect_platform(logs: str) -> str:

    text = logs.lower()

    patterns = [
        ("vercel", r"\bvercel\b"),
        ("render", r"render\.com|render deployment|==> deploying"),
        ("docker", r"\bdockerfile\b|\bdocker build\b"),
        ("python", r"\bpython\b|\buvicorn\b|modulenotfounderror|traceback"),
        ("nodejs", r"\bnpm\b|\bnode\.js\b|\bvite\b|typescript")
    ]

    for platform, pattern in patterns:

        if re.search(pattern, text):

            return platform

    return "unknown"


def analyze_deployment(
    logs: str,
    platform: str = "auto"
) -> DeploymentResponse:

    lines = logs.splitlines()

    detected_platform = (
        detect_platform(logs)
        if platform == "auto"
        else platform
    )

    issues = []

    detected_rules = set()

    for line_number, line in enumerate(
        lines,
        start=1
    ):

        for rule in ERROR_RULES:

            if rule["title"] in detected_rules:

                continue

            if re.search(
                rule["pattern"],
                line,
                re.IGNORECASE
            ):

                issues.append(
                    DeploymentIssue(
                        title=rule["title"],
                        severity=rule["severity"],
                        category=rule["category"],
                        line=line_number,
                        root_cause=rule["root_cause"],
                        solution=rule["solution"]
                    )
                )

                detected_rules.add(rule["title"])

    severity_order = {
        "critical": 0,
        "high": 1,
        "medium": 2
    }

    issues.sort(
        key=lambda issue: (
            severity_order.get(issue.severity, 3),
            issue.line
        )
    )

    critical = sum(
        issue.severity == "critical"
        for issue in issues
    )

    high = sum(
        issue.severity == "high"
        for issue in issues
    )

    medium = sum(
        issue.severity == "medium"
        for issue in issues
    )

    if critical or high:

        status = "action_required"

    elif issues:

        status = "warning"

    else:

        status = "no_known_issues"

    recommendations = []

    if issues:

        recommendations = [
            "Resolve critical issues before redeploying.",
            "Reproduce the failure locally.",
            "Run the application tests and build checks.",
            "Review the deployment logs after each fix."
        ]

        summary = (
            f"Detected {len(issues)} distinct known "
            f"error patterns in {len(lines)} log lines."
        )

    else:

        recommendations = [
            "Review the complete deployment logs.",
            "Verify application health manually.",
            "Check platform-specific deployment settings."
        ]

        summary = (
            "No recognized error patterns were detected. "
            "This does not guarantee deployment success."
        )

    return DeploymentResponse(
        platform=detected_platform,
        status=status,
        total_lines=len(lines),
        total_issues=len(issues),
        critical=critical,
        high=high,
        medium=medium,
        issues=issues,
        summary=summary,
        recommendations=recommendations
    )