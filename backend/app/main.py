from fastapi import FastAPI
from fastapi.middleware.cors import CORSMiddleware
from app.routes.chatbot_routes import router as chat_router

app = FastAPI(title="Chatbot AI API")

app.add_middleware(
    CORSMiddleware,
    allow_origins=["*"],  # ubah di production
    allow_credentials=True,
    allow_methods=["*"],
    allow_headers=["*"],
)

app.include_router(chat_router, prefix="/chat", tags=["Chat"])
