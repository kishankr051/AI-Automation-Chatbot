from fastapi import FastAPI
from app.routes import chatbot, whatsapp, calls
from app.routes.twilio import router as twilio_router

app = FastAPI(title="FUCK YOUR PRICE")

# register routes
app.include_router(chatbot.router)
app.include_router(whatsapp.router)
app.include_router(calls.router)
app.include_router(twilio_router)

@app.get("/")
def home():
    return {"message": "AI Support Bot Running"}