from fastapi import APIRouter, Request
from fastapi.responses import Response
from twilio.twiml.messaging_response import MessagingResponse
from app.services.ai_service import generate_response

router = APIRouter()

@router.post("/twilio")
async def twilio_webhook(request: Request):
    form = await request.form()

    message = form.get("Body")
    sender = form.get("From")  # whatsapp:+91XXXXXXXXXX

    print("Incoming message:", message)
    print("Sender:", sender)

    # Generate AI response with memory
    reply = generate_response(message, sender)

    # Twilio response
    twiml = MessagingResponse()
    twiml.message(reply)

    return Response(
        content=str(twiml),
        media_type="application/xml"
    )