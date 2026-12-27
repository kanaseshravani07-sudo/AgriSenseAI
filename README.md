# 🌱 AgriSenseAI — Intelligent Soil Analysis & Crop Recommendation

<p align="center">
  <strong>Turning soil data into smarter agricultural decisions using Machine Learning.</strong>
</p>

<p align="center">
  <a href="https://agri-sense-ai-lemon.vercel.app/"><strong>🚀 Live Demo</strong></a> •
  <a href="https://agrisenseai-4css.onrender.com/docs"><strong>📡 API Documentation</strong></a> •
  <a href="https://github.com/kanaseshravani07-sudo/AgriSenseAI"><strong>💻 Source Code</strong></a>
</p>

<p align="center">
  <img src="https://img.shields.io/badge/React-19-61DAFB?logo=react&logoColor=black" />
  <img src="https://img.shields.io/badge/Python-3.12-3776AB?logo=python&logoColor=white" />
  <img src="https://img.shields.io/badge/FastAPI-Backend-009688?logo=fastapi&logoColor=white" />
  <img src="https://img.shields.io/badge/Scikit--learn-ML-F7931E?logo=scikitlearn&logoColor=white" />
  <img src="https://img.shields.io/badge/Vite-Frontend-646CFF?logo=vite&logoColor=white" />
  <img src="https://img.shields.io/badge/Deployment-Vercel%20%7C%20Render-black" />
</p>

## 📌 Overview

**AgriSenseAI** is a full-stack Machine Learning application that analyzes soil characteristics and generates data-driven crop recommendations.

It combines trained ML models, REST APIs, and an interactive React interface to help users understand soil conditions and explore suitable crops based on agricultural parameters and location.

## ✨ Key Features

- **Soil Type Classification:** Predicts soil type across six categories.
- **Soil Quality Analysis:** Estimates soil quality on a 0–100 scale.
- **Crop Recommendation:** Generates the top 5 suitable crop recommendations.
- **Location-Aware Predictions:** Incorporates geographical context into crop recommendations.
- **REST API Integration:** Connects ML inference services with the frontend through FastAPI.
- **Interactive Dashboard:** Presents prediction results in an accessible interface.

## 🛠️ Tech Stack

| Layer | Technologies |
|---|---|
| Frontend | React.js 19, Vite, CSS |
| Backend | Python, FastAPI, Pydantic |
| Machine Learning | Scikit-learn, Random Forest, Gradient Boosting |
| Data Processing | Pandas, NumPy |
| Model Serialization | Joblib |
| Deployment | Vercel, Render |
| Version Control | Git, GitHub |

## 🧠 Machine Learning & API

The application integrates four trained ML models for soil analysis and crop recommendation.

| Endpoint | Method | Function |
|---|---|---|
| `/predict/soil-type` | POST | Soil type classification |
| `/predict/soil-quality` | POST | Soil quality estimation |
| `/predict/general` | POST | General crop recommendation |
| `/predict/location-aware` | POST | Location-aware crop recommendation |
| `/health` | GET | Backend health check |

Interactive API testing is available through [FastAPI Swagger UI](https://agrisenseai-4css.onrender.com/docs).

## 🏗️ Architecture

```text
              React + Vite
                   |
                   | HTTP / JSON
                   ▼
              FastAPI Backend
                   |
          ┌────────┴────────┐
          ▼                 ▼
      Soil Services     Crop Services
          |                 |
          ▼                 ▼
      Soil ML Models    Crop ML Models
          |                 |
          └────────┬────────┘
                   ▼
            Prediction Results
                   |
                   ▼
              React UI
```

## 🚀 Run Locally

### Prerequisites
- Python 3.12+
- Node.js and npm
- Git

### 1. Clone the repository

```bash
git clone https://github.com/kanaseshravani07-sudo/AgriSenseAI.git
cd AgriSenseAI
```

### 2. Setup the backend

```bash
python3 -m venv .venv
source .venv/bin/activate
pip install -r requirements.txt
cd backend
uvicorn main:app --reload --port 8000
```

Backend: `http://127.0.0.1:8000`

API Docs: `http://127.0.0.1:8000/docs`

### 3. Setup the frontend

Open another terminal:

```bash
cd frontend
npm install
```

Create a `.env` file inside `frontend/`:

```env
VITE_API_URL=http://127.0.0.1:8000
```

Start the frontend:

```bash
npm run dev
```

Frontend: `http://localhost:5173`

## ☁️ Live Deployment

| Component | Platform | Link |
|---|---|---|
| Frontend | Vercel | [AgriSenseAI](https://agri-sense-ai-lemon.vercel.app/) |
| Backend | Render | [API Service](https://agrisenseai-4css.onrender.com) |
| API Docs | FastAPI | [Swagger UI](https://agrisenseai-4css.onrender.com/docs) |

## ⚠️ Model Disclaimer

Predictions are ML-generated estimates intended for informational and decision-support purposes. Soil quality scores are not substitutes for laboratory soil testing or professional agronomic advice.

## 👩‍💻 Developer

**Shravani Kanase**  
B.Tech Computer Technology | Software Engineering & Machine Learning

[![GitHub](https://img.shields.io/badge/GitHub-Profile-181717?logo=github)](https://github.com/kanaseshravani07-sudo)

---

<p align="center">
  <strong>Built with Python, Machine Learning & React.</strong><br/>
  <sub>AgriSenseAI — Making agricultural insights more accessible through technology.</sub>
</p>
