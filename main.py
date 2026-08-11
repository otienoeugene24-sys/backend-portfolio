from fastapi import FastAPI
from fastapi.responses import HTMLResponse

app = FastAPI()

# TODO: Replace these with your actual details
STUDENT_NAME = "Eugene Otieno"
ADMISSION_NUMBER = "C027-01-0911/2024"
STUDENT_EMAIL = "otieno.eugene24@students.dkut.ac.ke"

# TODO: Replace each URL with your actual GitHub repo link for that lesson
LESSON_URLS = {
    1: "[LESSON 1 GITHUB URL]",
    2: "[LESSON 2 GITHUB URL]",
    3: "https://github.com/otienoeugene24-sys/gighub-api",
    4: "https://github.com/otienoeugene24-sys/library-api",
    5: "https://github.com/otienoeugene24-sys/product-api",
    6: "https://github.com/otienoeugene24-sys/bookstore-api",
    7: "https://github.com/otienoeugene24-sys/healthtrack-api",
    8: "https://github.com/otienoeugene24-sys/clinicguard-api",
    9: "https://github.com/otienoeugene24-sys/sendit-api",
    10: "https://github.com/otienoeugene24-sys/product-api-clouddeploy",
}

LESSONS = [
    {
        "num": 1,
        "title": "HTTP & Your First API",
        "topic": "FastAPI + Uvicorn, HTTP Methods, Status Codes",
    },
    {
        "num": 2,
        "title": "Docker - Packaging Your API",
        "topic": "Containers, Dockerfiles, Docker Compose",
    },
    {
        "num": 3,
        "title": "Routing, Parameters & Request Bodies",
        "topic": "Path Parameters, Query Parameters, Pydantic Validation",
    },
    {
        "num": 4,
        "title": "PostgreSQL & SQLModel – Your First Database",
        "topic": "ORM, Database Migrations, SQLModel",
    },
    {
        "num": 5,
        "title": "CRUD Operations",
        "topic": "Create, Read, Update, Delete with Error Handling",
    },
    {
        "num": 6,
        "title": "Error Handling & Validation",
        "topic": "HTTPException, Custom Validators, Global Handlers",
    },
    {
        "num": 7,
        "title": "User Authentication – JWT & Password Hashing",
        "topic": "JWT Tokens, bcrypt, Login/Register Endpoints",
    },
    {
        "num": 8,
        "title": "Authorization & Rate Limiting",
        "topic": "RBAC, Dependency Injection, Rate Limiting",
    },
    {
        "num": 9,
        "title": "File Uploads & External APIs",
        "topic": "File Validation, httpx, Environment Variables",
    },
    {
        "num": 10,
        "title": "Testing & Deployment (Cloud)",
        "topic": "Pytest, CI/CD, Render Deployment",
    },
]


def render_assignment(lesson: dict) -> str:
    url = LESSON_URLS[lesson["num"]]
    return f"""
    <div class="assignment">
        <a href="{url}" target="_blank">
            <span class="badge">Lesson {lesson['num']}</span>
            <span>{lesson['title']}</span>
            <span class="lesson-topic">&mdash; {lesson['topic']}</span>
        </a>
    </div>
    """


@app.get("/", response_class=HTMLResponse)
async def portfolio():
    assignments_html = "\n".join(render_assignment(l) for l in LESSONS)

    html_content = f"""
    <html>
    <head>
        <title>Student Portfolio - Backend Assignments</title>
        <style>
            body {{
                font-family: 'Segoe UI', Arial, sans-serif;
                margin: 40px;
                background: #f5f5f5;
            }}
            .container {{
                max-width: 900px;
                margin: 0 auto;
                background: white;
                padding: 30px;
                border-radius: 10px;
                box-shadow: 0 2px 10px rgba(0,0,0,0.1);
            }}
            h1 {{
                color: #2c3e50;
                border-bottom: 3px solid #3498db;
                padding-bottom: 10px;
            }}
            .student-info {{
                background: #e8f4fd;
                padding: 15px;
                border-radius: 8px;
                margin: 20px 0;
            }}
            .student-info strong {{
                color: #2c3e50;
            }}
            .admission {{
                font-size: 1.2em;
                color: #2980b9;
                font-weight: bold;
            }}
            .assignment {{
                margin: 12px 0;
                padding: 15px;
                background: #f8f9fa;
                border-radius: 8px;
                border-left: 4px solid #3498db;
                transition: all 0.3s ease;
            }}
            .assignment:hover {{
                background: #e8f4fd;
                transform: translateX(5px);
            }}
            .assignment a {{
                color: #0366d6;
                text-decoration: none;
                font-weight: 500;
                display: flex;
                align-items: center;
                gap: 10px;
            }}
            .assignment a:hover {{
                text-decoration: underline;
            }}
            .badge {{
                display: inline-block;
                background: #3498db;
                color: white;
                padding: 2px 10px;
                border-radius: 12px;
                font-size: 0.8em;
            }}
            .lesson-topic {{
                color: #7f8c8d;
                font-size: 0.9em;
            }}
            .footer {{
                margin-top: 30px;
                text-align: center;
                color: #95a5a6;
                font-size: 0.9em;
                border-top: 1px solid #ecf0f1;
                padding-top: 20px;
            }}
        </style>
    </head>
    <body>
        <div class="container">
            <h1>📚 Backend Development Portfolio</h1>

            <div class="student-info">
                <p>👨‍🎓 <strong>Student Name:</strong> {STUDENT_NAME}</p>
                <p>🎓 <strong>Admission Number:</strong> <span class="admission">{ADMISSION_NUMBER}</span></p>
                <p>📧 <strong>Email:</strong> {STUDENT_EMAIL}</p>
            </div>

            <h2>📝 Backend Assignments</h2>
            <p style="color: #7f8c8d; margin-bottom: 20px;">Click on any assignment to view the complete code on GitHub</p>

            {assignments_html}

            <div class="footer">
                <p>📍 Deployed on Render | 📅 Last Updated: August 2026</p>
                <p style="font-size: 0.8em;">⚠️ Click on any assignment link to view the complete source code on GitHub</p>
            </div>
        </div>
    </body>
    </html>
    """
    return HTMLResponse(content=html_content)