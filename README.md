# 🏢 Enterprise API Testing Platform

Production-grade API testing platform demonstrating enterprise QA practices with FastAPI, Playwright, Docker, and CI/CD.

## 🎯 Project Overview

This project showcases professional API testing for a financial services demo API, featuring:
- **FastAPI** backend with realistic business logic (Customer Management, Orders, KYC validation)
- **Playwright** for comprehensive API testing
- **Docker** containerization for consistent environments
- **GitHub Actions** CI/CD with smoke & regression test stages

## 🚀 Quick Start

### Prerequisites
- Docker Desktop
- Node.js 20+ (for tests)

### Run API
```bash
cd docker
docker compose up --build
```

API Documentation: **http://localhost:8000/docs**

### Run Tests (coming soon)
```bash
cd tests
npm install
npm test
```

## 🏗️ Architecture
```
enterprise-api-testing-platform/
├── api/              # FastAPI application
│   ├── main.py       # API endpoints
│   ├── Dockerfile    # Container configuration
│   └── requirements.txt
├── tests/            # Playwright API tests (coming soon)
├── docker/           # Docker Compose setup
│   └── docker-compose.yml
└── .github/          # CI/CD workflows (coming soon)
```

## 📊 Tech Stack

- **Backend:** Python 3.11, FastAPI, Pydantic
- **Testing:** TypeScript, Playwright (planned)
- **Infrastructure:** Docker, Docker Compose
- **CI/CD:** GitHub Actions (planned)

## 🧪 API Features

### Endpoints
- `GET /health` - Health check
- `POST /auth/login` - Authentication
- `POST /customers` - Create customer
- `GET /customers/{id}` - Get customer details
- `PATCH /customers/{id}/kyc` - Update KYC status
- `POST /orders` - Create order

### Business Rules
- KYC verification required for orders
- Duplicate email prevention
- Order total calculation
- Authentication token management

## 🎯 Test Strategy (Planned)

- **Smoke Tests** (@smoke): Critical paths, <2 min
- **Regression Tests** (@regression): Full coverage, <10 min
- **Parallel Execution:** 4 workers
- **Risk-Based Approach:** Focus on high-impact features

## 🚧 Development Status

| Feature | Status |
|---------|--------|
| FastAPI Backend | ✅ Complete |
| Docker Setup | ✅ Complete |
| Playwright Tests | 🔄 In Progress |
| CI/CD Pipeline | 📅 Planned |
| Test Reports | 📅 Planned |

## 📈 Portfolio Highlights

This project demonstrates:
- ✅ Contract-first API design (FastAPI + Pydantic)
- ✅ Docker containerization
- ✅ Professional code structure
- ✅ Enterprise-grade business logic
- 🔄 Test automation (in progress)
- 📅 CI/CD integration (planned)

## 🎯 Built For

Senior QA Automation Engineer / DevOps Engineer portfolio, showcasing skills required for:
- Banking & Financial Services
- E-Government Systems
- Enterprise SaaS Platforms

---

**Author:** Fardin Khan | Senior QA Automation Engineer  
**LinkedIn:** linkedin.com/in/fardin-k-1167bb394

## 📄 License

MIT License - Feel free to use this for learning purposes.