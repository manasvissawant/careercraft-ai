import os
from fastapi import FastAPI, HTTPException
from pydantic import BaseModel
from google.adk.runners import Runner
from google.adk.sessions import InMemorySessionService
from google.genai import types
from agent import career_agent

app = FastAPI(
    title="CareerCraft AI",
    description="Your end-to-end AI job preparation companion",
    version="1.0.0"
)

session_service = InMemorySessionService()
runner = Runner(
    agent=career_agent,
    app_name="careercraft_ai",
    session_service=session_service
)

class ChatRequest(BaseModel):
    message: str
    session_id: str = "default-session"
    user_id: str = "default-user"

class ChatResponse(BaseModel):
    response: str
    session_id: str

@app.get("/")
async def root():
    return {
        "name": "CareerCraft AI",
        "status": "running",
        "description": "Your end-to-end AI job preparation companion",
        "tools": [
            "decode_job_description",
            "analyze_company_culture",
            "enhance_resume_bullets",
            "build_linkedin_profile",
            "generate_interview_questions"
        ],
        "usage": "POST /chat with {message, session_id, user_id}"
    }

@app.get("/health")
async def health():
    return {"status": "healthy"}

@app.post("/chat", response_model=ChatResponse)
async def chat(request: ChatRequest):
    try:
        session_service.create_session(
            app_name="careercraft_ai",
            user_id=request.user_id,
            session_id=request.session_id
        )

        content = types.Content(
            role="user",
            parts=[types.Part(text=request.message)]
        )

        final_response = ""
        for event in runner.run(
            user_id=request.user_id,
            session_id=request.session_id,
            new_message=content
        ):
            if event.is_final_response():
                if event.content and event.content.parts:
                    final_response = event.content.parts[0].text
                    break

        return ChatResponse(
            response=final_response,
            session_id=request.session_id
        )

    except Exception as e:
        raise HTTPException(status_code=500, detail=str(e))

if __name__ == "__main__":
    import uvicorn
    port = int(os.environ.get("PORT", 8080))
    uvicorn.run(app, host="0.0.0.0", port=port)
