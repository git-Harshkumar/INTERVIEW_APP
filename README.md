<div align="center">

  <img src="./assets/project_banner.png" alt="Interviewer AI Banner" width="100%" style="border-radius: 10px; margin-bottom: 20px;" />

  # 🤖 Interviewer AI — Next-Gen Technical & HR Mock Interview Platform

  <p align="center">
    <b>An immersive, AI-driven interview platform featuring 3D animated avatars, real-time emotion & facial proctoring, Groq-powered LLM conversational intelligence, and automated scoring analytics.</b>
  </p>

  <p align="center">
    <a href="#-key-features"><img src="https://img.shields.io/badge/Features-Interactive-cyan?style=for-the-badge&logo=stars" alt="Features"></a>
    <a href="https://react.dev/"><img src="https://img.shields.io/badge/React-19.2-61DAFB?style=for-the-badge&logo=react&logoColor=black" alt="React 19"></a>
    <a href="https://fastapi.tiangolo.com/"><img src="https://img.shields.io/badge/FastAPI-0.100+-009688?style=for-the-badge&logo=fastapi&logoColor=white" alt="FastAPI"></a>
    <a href="https://groq.com/"><img src="https://img.shields.io/badge/Groq_LLM-Llama_3.3_70B-f05032?style=for-the-badge&logo=meta&logoColor=white" alt="Groq Llama 3.3"></a>
    <a href="https://threejs.org/"><img src="https://img.shields.io/badge/Three.js-R3F-black?style=for-the-badge&logo=threedotjs&logoColor=white" alt="Three.js"></a>
    <a href="https://face-api.js.org/"><img src="https://img.shields.io/badge/Face_API-Emotion_Tracking-FF69B4?style=for-the-badge" alt="Face API"></a>
    <a href="#-license"><img src="https://img.shields.io/badge/License-MIT-green.svg?style=for-the-badge" alt="License"></a>
  </p>

  ---
</div>

## 📌 Table of Contents

- [✨ Key Features](#-key-features)
- [🏗️ System Architecture](#️-system-architecture)
- [🔄 Live Interview Sequence Flow](#-live-interview-sequence-flow)
- [🛠️ Tech Stack Matrix](#️-tech-stack-matrix)
- [👁️ Real-time Proctoring & Emotion Analysis](#️-real-time-proctoring--emotion-analysis)
- [🚀 Quick Start Guide](#-quick-start-guide)
  - [Prerequisites](#prerequisites)
  - [1. Backend Setup](#1-backend-setup)
  - [2. Frontend Setup](#2-frontend-setup)
- [🔑 Environment Variables](#-environment-variables)
- [📡 API Endpoints Reference](#-api-endpoints-reference)
- [📁 Project Folder Structure](#-project-folder-structure)
- [📄 License & Acknowledgments](#-license--acknowledgments)

---

## ✨ Key Features

| Feature | Description |
| :--- | :--- |
| **🤖 3D Avatar & WebRTC Video AI** | Interactive 3D avatar powered by **Three.js** / `@react-three/fiber` with dynamic camera moves, lighting, and mouth lip-sync, plus real WebRTC video streaming support via **HeyGen Streaming API**. |
| **🧠 Groq Llama 3.3 70B Engine** | Ultra-low latency conversational turn handling, context-aware technical/HR question generation, adaptive hint generation, and detailed multi-metric answer evaluations. |
| **👁️ Facial & Emotion Proctoring** | Real-time candidate webcam tracking via **face-api.js** to monitor emotional state (*Neutral, Happy, Surprised, Nervous, Focused*), head positioning, and focus attention metrics. |
| **🎙️ Audio Speech Processing** | Integrated speech-to-text with **Groq Whisper** voice transcription and Web Speech API synthesis for fluid hands-free voice interviews. |
| **📄 PDF Resume / CV Parsing** | Candidate resume extraction (`pypdf`) to automatically customize interview questions based on the candidate's actual work experience, tech stack, and target job role. |
| **📊 Performance Analytics Dashboard** | Real-time score summaries (0–100), strength callouts, areas for improvement, category breakdowns, and historical test tracking. |
| **🔐 Dual Authentication** | Flexible authentication supporting both **FastAPI JWT Tokens** (Passlib/Bcrypt) and **Firebase Auth**. |

---

## 🏗️ System Architecture

```mermaid
graph TD
    %% User Layer
    subgraph Client ["💻 Client Layer (Vite + React 19)"]
        UI["React 19 App UI"]
        R3F["Three.js / React Three Fiber Canvas"]
        FaceAPI["face-api.js (Webcam Proctoring & Emotion HUD)"]
        STT["Groq Whisper STT & Web Speech API TTS"]
    end

    %% Gateway & Backend
    subgraph Gateway ["⚡ Backend API (FastAPI)"]
        API["FastAPI App Server"]
        AuthRouter["/auth Router (JWT & Passlib)"]
        InterviewRouter["/interview Router"]
        DB["SQLite / PostgreSQL (SQLAlchemy)"]
    end

    %% External AI & Cloud Services
    subgraph Services ["☁️ Cloud & AI Integration"]
        Groq["Groq AI Engine (Llama 3.3 70B & Whisper)"]
        HeyGen["HeyGen WebRTC Avatar Stream"]
        Firebase["Firebase Auth & Store"]
        PyPDF["pypdf Resume Parser"]
    end

    %% Interactions
    UI -->|Webcam Video Feed| FaceAPI
    UI -->|User Audio Stream| STT
    UI -->|3D Canvas Rendering| R3F
    UI <-->|REST / JSON| API

    API --> AuthRouter
    API --> InterviewRouter
    InterviewRouter --> DB

    InterviewRouter -->|Prompting & Scoring| Groq
    InterviewRouter -->|PDF Text Extraction| PyPDF
    InterviewRouter <-->|WebRTC SDP Handshake| HeyGen
    UI <-->|WebRTC Stream| HeyGen
    UI <-->|Auth Tokens| Firebase
```

---

## 🔄 Live Interview Sequence Flow

```mermaid
sequenceDiagram
    autonumber
    actor Candidate as 👤 Candidate
    participant UI as 💻 React Frontend
    participant Face as 👁️ face-api.js
    participant API as ⚡ FastAPI Backend
    participant Groq as 🧠 Groq AI (Llama 3.3)
    participant Avatar as 🤖 3D Avatar / HeyGen

    Candidate->>UI: Selects Topic, Job Role & Uploads Resume PDF
    UI->>API: POST /interview/upload-cv (Parse PDF)
    API-->>UI: Returns extracted CV Text
    
    Candidate->>UI: Clicks "Start Live Interview"
    UI->>API: POST /interview/chat (Turn 0: Initial Greeting)
    API->>Groq: Generate Persona & Opening Question
    Groq-->>API: Opening Question JSON
    API-->>UI: Response Text + System State

    par Video & Audio Output
        UI->>Avatar: Lip-Sync Voice & Render 3D/WebRTC Avatar
        Avatar-->>Candidate: Speaks Question & Displays Avatar
    and Emotion Monitoring
        UI->>Face: Track Face Landmarks & Expressions
        Face-->>UI: Emotion State (Focused / Confident / Nervous)
    end

    Candidate->>UI: Speaks / Types Answer
    UI->>API: POST /interview/transcribe (Whisper Audio STT)
    API-->>UI: Transcribed Answer Text
    UI->>API: POST /interview/chat (Send Turn Answer)
    API->>Groq: Evaluate Answer & Determine Next Turn
    Groq-->>API: Score (0-100), Feedback & Next Question
    API-->>UI: Updated Score & Response
    UI-->>Candidate: Renders Live Feedback HUD & Next Question
```

---

## 🛠️ Tech Stack Matrix

| Category | Technology | Version | Purpose |
| :--- | :--- | :--- | :--- |
| **Frontend Framework** | React | `^19.2.6` | Modern component UI state management |
| **Build Tool & Bundler** | Vite | `^8.0.12` | Lightning-fast development & HMR |
| **3D Graphics & Canvas** | Three.js / `@react-three/fiber` | `^0.175.0` / `^9.1.0` | Real-time 3D AI avatar rendering |
| **Computer Vision** | `face-api.js` | `^0.22.2` | Real-time facial emotion & landmark tracking |
| **Backend Framework** | FastAPI | `latest` | High-performance async Python web framework |
| **LLM Provider** | Groq (`llama-3.3-70b-versatile`) | `latest` | High-speed AI question generation & evaluation |
| **Speech Recognition** | Groq Whisper (`whisper-large-v3-turbo`) | `latest` | Accurate voice answer transcription |
| **Streaming Avatar** | HeyGen Live Streaming API | `v1/v2` | Real-world lip-synced video avatar streaming |
| **Database & ORM** | SQLAlchemy / SQLite / PostgreSQL | `latest` | Persistent user data, question bank, and answer logs |
| **Authentication** | OAuth2 JWT & Firebase | `^12.14.0` | Secure password hashing, token validation, user sessions |
| **Styling** | Vanilla CSS3 & TailwindCSS | `^3.4.19` | Cyberpunk dark mode & translucent HUD glassmorphism |

---

## 👁️ Real-time Proctoring & Emotion Analysis

Interviewer AI features an integrated web-cam proctoring module built with **face-api.js** that continuously monitors candidate presentation metrics during mock interviews:

- **Expression Detection**: Categorizes real-time facial expressions into *Focused*, *Neutral*, *Happy*, *Surprised*, or *Nervous/Distracted*.
- **Attention Tracking**: Measures head positioning and gaze alignment to calculate an overall Candidate Confidence Score.
- **Visual HUD**: Displays dynamic overlay badges right inside the live interview studio without interrupting video playback.

---

## 🚀 Quick Start Guide

### Prerequisites

Make sure you have the following installed on your local machine:
- **Node.js** (v18.0 or higher) & `npm`
- **Python** (v3.10 or higher) & `pip`
- A free **Groq API Key** from [Groq Console](https://console.groq.com/)

---

### 1. Backend Setup

```bash
# 1. Navigate to the backend directory
cd backend

# 2. Create a Python virtual environment
python -m venv venv

# Activate on Windows:
venv\Scripts\activate
# Activate on macOS/Linux:
# source venv/bin/activate

# 3. Install required dependencies
pip install -r requirements.txt

# 4. Create a .env file in the backend directory
# (See Environment Variables section below)

# 5. Start the FastAPI development server
uvicorn main:app --reload --port 8000
```
> The API server will start running at `http://localhost:8000`. You can test interactive API docs at `http://localhost:8000/docs`.

---

### 2. Frontend Setup

```bash
# 1. Open a new terminal and navigate to the frontend directory
cd frontend

# 2. Install dependencies
npm install

# 3. Download face-api.js neural network models into public directory
# Ensure public/models folder contains face_landmark_68_model, face_expression_model, etc.

# 4. Start the Vite development server
npm run dev
```
> The web application will launch at `http://localhost:5173`.

---

## 🔑 Environment Variables

Create `.env` files in both backend and frontend directories as shown below:

### `backend/.env`
`backend/.env.example` is a copy-paste template of the block below.
```env
# Groq API Configuration
GROQ_API_KEY=your_groq_api_key_here

# JWT Authentication Secret
SECRET_KEY=your_super_secret_jwt_key_change_me
ALGORITHM=HS256
ACCESS_TOKEN_EXPIRE_MINUTES=1440

# HeyGen Avatar Integration (Optional for WebRTC Streaming Avatar)
HEYGEN_API_KEY=your_heygen_api_key_here
HEYGEN_AVATAR_ID=Ann_Therapist_public

# Database Connection (managed Postgres, e.g. Neon or Render).
# On Neon copy the POOLED connection string (host ends in -pooler) and keep
# sslmode=require; the app forces TLS if it is missing.
# SQLite fallback for a machine with no Postgres: sqlite:///./interview.db
DATABASE_URL=postgresql://<user>:<password>@<project>-pooler.<region>.aws.neon.tech/<database>?sslmode=require

# Frontend CORS Origin
FRONTEND_URL=http://localhost:5173
```

---

## 📡 API Endpoints Reference

| Method | Endpoint | Description | Auth Required |
| :--- | :--- | :--- | :---: |
| `POST` | `/register` | Register a new candidate account | ❌ |
| `POST` | `/login` | Authenticate user and issue JWT bearer token | ❌ |
| `GET` | `/me` | Get currently logged-in user profile | ✅ |
| `POST` | `/interview/generate` | Generate topic-specific interview questions | ✅ |
| `POST` | `/interview/chat` | Send conversational turn, get AI feedback & next question | ✅ |
| `POST` | `/interview/evaluate` | Submit answer for immediate scoring (0-100) & feedback | ✅ |
| `POST` | `/interview/transcribe` | Transcribe voice audio using Groq Whisper | ✅ |
| `POST` | `/interview/upload-cv` | Upload candidate resume PDF to extract context text | ✅ |
| `POST` | `/interview/heygen/new` | Initialize WebRTC HeyGen avatar streaming session | ✅ |
| `GET` | `/interview/my-answers` | Retrieve all past user interview answers and scores | ✅ |

---

## 📁 Project Folder Structure

```
interview-app/
├── assets/
│   └── project_banner.png          # High-resolution README banner image
├── backend/
│   ├── routers/
│   │   ├── auth_router.py          # User registration & JWT authentication
│   │   └── interview_router.py     # AI Interview, Groq, Whisper, HeyGen APIs
│   ├── ai_service.py               # Groq LLM prompt chains & PDF parser
│   ├── auth.py                     # Password hashing & JWT verification
│   ├── database.py                 # SQLAlchemy database session & engine
│   ├── main.py                     # FastAPI entry point & CORS configuration
│   ├── models.py                   # SQLAlchemy models (User, Question, Answer)
│   └── requirements.txt            # Python dependencies
├── frontend/
│   ├── public/
│   │   └── models/                 # face-api.js neural network weight files
│   ├── src/
│   ├── App.jsx                     # Core application layout & router
│   ├── LiveInterview.jsx           # Live interview studio, 3D avatar & HUD
│   ├── Auth.jsx                    # Login & Register views
│   ├── Profile.jsx                 # User performance analytics & history
│   ├── Settings.jsx                # Audio, theme & avatar preferences
│   ├── main.jsx                    # React 19 root renderer
│   ├── package.json                # React & Three.js dependencies
│   └── tailwind.config.js          # Tailwind CSS styling configuration
└── README.md                       # Project documentation
```

---

## 📄 License & Acknowledgments

Distributed under the **MIT License**. See `LICENSE` for more information.

- Special thanks to **[Groq](https://groq.com/)** for providing lightning-fast LLM inference.
- Powered by **[Three.js](https://threejs.org/)** and **[face-api.js](https://github.com/justadudewhohacks/face-api.js)**.

<div align="center">
  <sub>Built with ❤️ for candidate preparation and technical excellence.</sub>
</div>
