# 🎯 CareerCraft AI

An intelligent AI-powered job preparation companion built with **Google ADK**, **Gemini**, and deployed on **Google Cloud Run**.

## 🚀 Live Demo

**API Endpoint:** https://careercraft-ai-925761157342.us-central1.run.app

## 🛠️ What It Does

CareerCraft AI is a multi-tool AI agent that helps professionals prepare for their job search end-to-end:

| Tool | Description |
|---|---|
| 🔍 JD Decoder | Decodes job descriptions to reveal what employers really want |
| 🏢 Culture Analyzer | Analyzes company culture and interview style |
| 📄 Resume Enhancer | Rewrites resume bullets to be ATS-optimized and impactful |
| 💼 LinkedIn Builder | Builds recruiter-optimized LinkedIn profile sections |
| 🎯 Interview Generator | Generates role-specific interview questions with tips |

## 🧠 Architecture
```
User Request (HTTP POST)
       ↓
FastAPI Endpoint (/chat)
       ↓
Google ADK Runner
       ↓
Gemini 2.5 Flash (decides which tools to use)
       ↓
Tool(s) Execute
       ↓
Structured Response
```

## 🔧 Tech Stack

- **AI Framework:** Google Agent Development Kit (ADK) 0.3.0
- **Model:** Gemini 2.5 Flash via Vertex AI
- **Backend:** FastAPI + Uvicorn
- **Deployment:** Google Cloud Run (serverless)
- **Auth:** Vertex AI IAM (no API keys needed)

## 📡 API Usage

**Health Check:**
```bash
curl https://careercraft-ai-925761157342.us-central1.run.app/health
```

**Chat with the agent:**
```bash
curl -X POST https://careercraft-ai-925761157342.us-central1.run.app/chat \
  -H "Content-Type: application/json" \
  -d '{"message": "Decode this JD: Looking for a Python developer with cloud experience", "session_id": "s1", "user_id": "u1"}'
```

## 💡 Example Prompts

- `"Decode this JD for a fresher: [paste JD here]"`
- `"Analyze Google's culture for a PM role"`
- `"Enhance my resume bullets for a Data Analyst role in tech: [paste bullets]"`
- `"Build my LinkedIn profile — I am a fresher Python developer"`
- `"Generate first round interview questions for a startup SWE role"`
- `"I have an interview at Amazon next week for SDE role — full prep please"`

## 🗂️ Project Structure
```
careercraft-ai/
├── agent/
│   ├── agent.py          # ADK agent with Gemini
│   └── tools/
│       ├── jd_decoder.py
│       ├── culture_analyzer.py
│       ├── resume_enhancer.py
│       ├── linkedin_builder.py
│       └── interview_generator.py
├── main.py               # FastAPI HTTP server
├── requirements.txt      # Dependencies
└── Dockerfile            # Container config
```

## 🏗️ Deploy Your Own
```bash
# 1. Clone the repo
git clone https://github.com/YOUR_USERNAME/careercraft-ai
cd careercraft-ai

# 2. Deploy to Cloud Run
gcloud run deploy careercraft-ai \
  --source . \
  --region us-central1 \
  --allow-unauthenticated \
  --set-env-vars GOOGLE_CLOUD_PROJECT=YOUR_PROJECT_ID,GOOGLE_CLOUD_LOCATION=us-central1,GOOGLE_GENAI_USE_VERTEXAI=TRUE \
  --memory 1Gi \
  --port 8080
```
