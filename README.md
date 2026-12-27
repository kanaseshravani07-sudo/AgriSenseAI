# 🌱 AgriSense AI
### *Smart Agriculture. Powered by Machine Learning.*

<p align="center">
  AI-powered agriculture decision support system for intelligent soil analysis and crop recommendations.
</p>

<p align="center">
  <img src="https://img.shields.io/badge/Python-3776AB?style=for-the-badge&logo=python&logoColor=white" alt="Python" />
  <img src="https://img.shields.io/badge/FastAPI-009688?style=for-the-badge&logo=fastapi&logoColor=white" alt="FastAPI" />
  <img src="https://img.shields.io/badge/React-20232A?style=for-the-badge&logo=react&logoColor=61DAFB" alt="React" />
  <img src="https://img.shields.io/badge/Vite-646CFF?style=for-the-badge&logo=vite&logoColor=white" alt="Vite" />
  <img src="https://img.shields.io/badge/Scikit--Learn-F7931E?style=for-the-badge&logo=scikitlearn&logoColor=white" alt="Scikit-learn" />
</p>

---

## ✨ What is AgriSense AI?

AgriSense AI combines machine learning and agricultural data to generate meaningful farming insights.

### 🌾 Core Features

| Feature | Description |
|:---|:---|
| 🌱 Soil Detection | Predicts soil type across 6 categories |
| 📊 Soil Analysis | Estimates soil quality on a 0–100 scale |
| 🌾 Crop Recommendation | Suggests the top 5 suitable crops |
| 📍 Location Intelligence | Incorporates state information into recommendations |

## ⚙️ Tech Stack

- **Frontend:** React 19, Vite, CSS
- **Backend:** Python, FastAPI, Pydantic
- **ML:** Scikit-learn, Random Forest, Gradient Boosting
- **Data:** Pandas, NumPy
- **Model Storage:** Joblib

## 🧠 ML Models

| Model | Algorithm |
|:---|:---|
| Soil Type | Random Forest Classifier |
| Soil Quality | Gradient Boosting Regressor |
| General Crop | Random Forest Classifier |
| Location-Aware Crop | Random Forest Classifier |

## 🏗️ Architecture

```text
       👤 USER
          |
          ▼
    ⚛️ REACT FRONTEND
          |
          ▼
      ⚡ FASTAPI
          |
          ▼
   🧠 ML PREDICTION SERVICES
          |
     ┌────┼────┬────┐
     ▼    ▼    ▼    ▼
   Soil  Soil  Crop  Location
   Type Quality Rec. Rec.
          |
          ▼
    📊 RESULTS
```

## 🚀 Run Locally

**1. Clone**

```bash
git clone https://github.com/kanaseshravani07-sudo/AgriSenseAI.git
cd AgriSenseAI
```

**2. Backend**

```bash
python3.12 -m venv .venv
source .venv/bin/activate
pip install -r requirements.txt
cd backend
python -m uvicorn main:app --reload
```

**3. Frontend** — open another terminal:

```bash
cd frontend
npm ci
cp .env.example .env.local
npm run dev
```

**Access the application:**

- Frontend: http://localhost:5173
- API: http://127.0.0.1:8000
- API Documentation: http://127.0.0.1:8000/docs

## 🔌 API Endpoints

| Method | Endpoint | Purpose |
|:---|:---|:---|
| POST | `/predict/soil-type` | Soil classification |
| POST | `/predict/soil-quality` | Soil quality estimation |
| POST | `/predict/general` | Crop recommendation |
| POST | `/predict/location-aware` | Location-aware recommendation |
| GET | `/health` | API health check |

## 📊 Dataset Transparency

- Soil type: Trained using a 12,000-row sensor crop dataset.
- Soil quality: 15,000 formula-generated samples.
- Crop models: Original training datasets and provenance are not included in this repository.

*Soil quality predictions are not substitutes for laboratory testing. Model predictions are indicative, not guarantees of crop success.*

## 🔮 What's Next?

- Real-world agricultural dataset integration.
- Model validation using independent field data.
- Explainable AI.
- Advanced regional crop insights.

## 👩‍💻 Author

**Shravani Kanase**

[GitHub Profile](https://github.com/kanaseshravani07-sudo) · [Project Repository](https://github.com/kanaseshravani07-sudo/AgriSenseAI)

---

<p align="center">
  🌱 <b>AgriSense AI</b>
  <br/>
  <i>Turning Agricultural Data into Meaningful Insights.</i>
</p>