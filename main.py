from fastapi import FastAPI
from app.schemas.chat_schema import ChatRequest,ChatResponse
from app.routes.chat import router
app=FastAPI(
  title=  "Enterprise HR Chatbot",
  description="AI-powered HR Employee Support API"
)
app.include_router(router)


  

