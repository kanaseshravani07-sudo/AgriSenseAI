\<div align="center">

# 🌱 AgriSense AI

### **Full-Stack Machine Learning Decision Support System for Smart Agriculture**

*Real-time soil classification, quality scoring, and location-aware crop recommendations powered by FastAPI, React 19, and Scikit-learn.*

<p>
  <img src="https://img.shields.io/badge/Python-3.12-3776AB?style=for-the-badge&logo=python&logoColor=white" alt="Python" />
  <img src="https://img.shields.io/badge/FastAPI-009688?style=for-the-badge&logo=fastapi&logoColor=white" alt="FastAPI" />
  <img src="https://img.shields.io/badge/React-19-20232A?style=for-the-badge&logo=react&logoColor=61DAFB" alt="React" />
  <img src="https://img.shields.io/badge/Vite-646CFF?style=for-the-badge&logo=vite&logoColor=white" alt="Vite" />
  <img src="https://img.shields.io/badge/Scikit--Learn-F7931E?style=for-the-badge&logo=scikitlearn&logoColor=white" alt="Scikit-Learn" />
</p>

<p>
  <a href="https://github.com/kanaseshravani07-sudo/AgriSenseAI"><b>📂 Repository</b></a> •
  <a href="#-api-reference"><b>🔌 API Docs</b></a> •
  <a href="#-quick-start"><b>🚀 Quick Start</b></a>
</p>

</div>

---

## 🎯 Overview

**AgriSense AI** is an end-to-end agricultural intelligence platform that translates raw soil and environmental parameters into actionable farming insights via a decoupled REST API and modern React interface.

- **🌱 Soil Type Classification:** Identifies soil profiles across **6 distinct categories**.
- **📊 Soil Quality Scoring:** Estimates soil health on a continuous **0–100 index**.
- **🌾 Smart Crop Recommendation:** Ranks the **top 5 suitable crops** based on input parameters.
- **📍 Location-Aware Intelligence:** Integrates regional/state-level context to refine predictions.

---

## 🏗️ System Architecture

```text
React 19 (Vite) ──► FastAPI + Pydantic ──► ML Inference Layer (Joblib) ──► JSON Response
