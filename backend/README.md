# 🚀 Nivaran Backend
### Crowdsourced Civic Issue Reporting and Resolution System
A platform for citizens to report civic issues and track their resolution, while authorities manage, prioritize, and resolve complaints efficiently

## 📂 Project Structure

```
backend/
├── app.py                  # Main application entry point
├── .env                    # Environment variables
├── .dockerignore           # Docker ignore file
├── dockerfile              # Dockerfile for containerization
├── requirements.txt        # Python dependencies
├── README.md               # Project documentation
├── application/
│   ├── __init__.py
│   ├── config.py           # Configuration settings
│   ├── api/                # API endpoints
│   ├── models/             # Data Models
│   ├── schemas/            # Data validation schemas
│   ├── services/           # Business logic
│   └── utils/              # Utility functions
│   └── middleware/         # Custom middlewares
```

## ✨ Features 
- 📝 Report civic problems (photos, GPS, voice/text)
- 📊 Real-time complaint tracking
- 🌐 Multilingual reporting & public dashboard
- 🤖 AI-powered triage, escalation, and SLA tracking
- ☁️ Cloud-native, scalable, open-source stack (Flask, MongoDB, Redis)

## 🛠 Tech Stack
- Backend: Python (Flask)
- Database / Cache: MongoDB, Redis
- Containerization: Docker / Docker Compose

## ⚡Installation and setup

### 1. Clone the repo
``` bash
git clone https://github.com/dhruvbansalup/nivaran.git
cd nivaran
```

### 2. Create environment variables
``` bash
python3 setup-env.py
```

### 3. Build and launch the backend
``` bash
docker compose up --build
```
### 4. Backend runs on
http://localhost:5000

### 5. Stop the backend with
```bash
docker compose down
```

## ⚠️ Notes
- Admins log in directly; no registration required
- Citizen reports are automatically categorized and routed using AI
- Professionals/Authorities manage issue resolution via dashboards
- Environment variables are in .env