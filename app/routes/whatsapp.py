from fastapi import APIRouter, Request
from fastapi.responses import PlainTextResponse
from app.services.ai_service import generate_response
from app.services.whatsapp_service import send_whatsapp
from app.config import settings

router = APIRouter()


# WEBHOOK VERIFICATION (Meta Step)
@router.get("/whatsapp")
async def verify_webhook(
    hub_mode: str = None,
    hub_verify_token: str = None,
    hub_challenge: str = None
):
    if hub_mode == "subscribe" and hub_verify_token == "mybot123":
        return PlainTextResponse(content=hub_challenge)

    return {"status": "verification failed"}


# RECEIVE WHATSAPP MESSAGE
@router.post("/whatsapp")
async def receive_message(request: Request):

    data = await request.json()
    print("Incoming webhook:", data)

    try:
        message = data["entry"][0]["changes"][0]["value"]["messages"][0]["text"]["body"]
        phone = data["entry"][0]["changes"][0]["value"]["messages"][0]["from"]

        reply = generate_response(message)

        send_whatsapp(phone, reply)

    except Exception as e:
        print("Error processing message:", e)

    return {"status": "ok"}