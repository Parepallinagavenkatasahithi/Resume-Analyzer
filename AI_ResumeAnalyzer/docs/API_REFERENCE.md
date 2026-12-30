# API Quick Reference — AI Resume Analyzer

| Area | Typical Endpoint | Description |
|---|---|---|
| Health | `GET /health` | Service liveness check |
| Auth | `POST /api/auth/register`, `POST /api/auth/login` | User registration and JWT authentication |
| Analysis | `POST /api/analyze` | Upload and score a `.pdf` or `.docx` resume |
| History | `GET /api/history`, `DELETE /api/history/{id}` | Retrieve or delete saved analyses |
| Job Match | `POST /api/match` | Match a resume against a target job description |
