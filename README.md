# JobTracker – AI-Powered Job Application Management

A backend application built with **FastAPI** to simplify and organize the job application tracking process. JobTracker provides RESTful APIs for managing job applications, tracking application statuses, and maintaining application records.

The long-term vision is to evolve JobTracker into an **AI-powered career management platform**, integrating machine learning and LLM capabilities to provide intelligent insights into job applications.

## 🚀 Project Vision

Managing multiple job applications across different platforms can become difficult. JobTracker aims to provide a centralized system to manage the entire application journey, from application submission to final selection.

Future AI integration will focus on making the platform more intelligent through automated insights and personalized assistance.

## 🛠️ Tech Stack

| Technology | Purpose |
|---|---|
| Python | Backend development |
| FastAPI | REST API framework |
| PostgreSQL | Relational database |
| SQLAlchemy | Database ORM |
| Pydantic | Data validation |
| Docker | Containerization |
| uv | Python dependency management |

*Adjust this list as the implementation evolves.*

## ✨ Current Features

- RESTful API development using FastAPI.
- Job application management.
- Structured request and response validation.
- Database integration.
- Application status management.
- Interactive API documentation through Swagger UI.

## 🧠 Planned AI Integration

The future goal is to integrate AI capabilities into JobTracker.

Potential features include:

- **AI Resume Analysis:** Analyze resumes against job descriptions.
- **Job Matching:** Recommend relevant opportunities based on skills and experience.
- **Application Insights:** Generate insights into application progress and patterns.
- **AI Career Assistant:** Provide personalized career guidance and application assistance.
- **Interview Preparation:** Generate role-specific interview questions.

These features are planned and are not part of the current backend implementation.

## 📁 Project Structure

```text
JobTracker/
│
├── backend/
│   ├── app/
│   │   ├── __init__.py
│   │   ├── main.py
│   │   │
│   │   ├── core/
│   │   │   ├── __init__.py
│   │   │   └── config.py
│   │   │
│   │   └── db/
│   │       ├── __init__.py
│   │       └── session.py
│   │
│   ├── Dockerfile
│   ├── compose.yaml
│   ├── pyproject.toml
│   ├── uv.lock
│   └── .env.example
│
└── README.md
```

### 📦 Core Modules

| Module | Responsibility |
|---|---|
| `main.py` | FastAPI application entry point |
| `core/config.py` | Application configuration and environment variables |
| `db/session.py` | Database connection and session management |
| `__init__.py` | Marks directories as Python packages |

## ⚙️ Getting Started

### 1. Clone the Repository

```bash
git clone https://github.com/shirshanag/JobTracker.git
cd JobTracker/backend
```

### 2. Install Dependencies

Install [uv](https://docs.astral.sh/uv/) if you haven't already.

```bash
uv sync
```

### 3. Configure Environment Variables

Create a `.env` file using `.env.example` as a reference.

```env
DATABASE_URL=your_database_url
```

Never commit your actual `.env` file.

### 4. Run the Development Server

```bash
uv run uvicorn app.main:app --reload
```

### 5. Explore API Documentation

Once the server is running, visit:

- Swagger UI: http://127.0.0.1:8000/docs
- ReDoc: http://127.0.0.1:8000/redoc

## 🐳 Running with Docker

Build and start the application using Docker Compose:

```bash
docker compose up --build
```

Stop the containers:

```bash
docker compose down
```

## 🗺️ Development Roadmap

- [x] Initial FastAPI backend setup
- [ ] Complete job application CRUD operations
- [ ] Database integration and migrations
- [ ] Authentication and authorization
- [ ] Docker-based deployment
- [ ] Automated testing
- [ ] AI-powered resume analysis
- [ ] Intelligent job matching
- [ ] LLM-powered career assistant

## 🤝 Contributing

Contributions, suggestions, and feedback are welcome.

1. Fork the repository.
2. Create a feature branch.
3. Commit your changes.
4. Open a Pull Request.

## 👨‍💻 Author

**Shirsha Nag**

- GitHub: [@shirshanag](https://github.com/shirshanag)

---

⭐ If you find this project interesting, consider giving it a star!

*Building towards a smarter, AI-driven job application management experience.*
