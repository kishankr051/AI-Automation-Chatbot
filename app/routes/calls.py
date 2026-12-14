from fastapi import APIRouter, Request
from fastapi.responses import Response
from twilio.twiml.voice_response import VoiceResponse
from app.services.whatsapp_service import send_whatsapp
from app.config import settings

router = APIRouter()


@router.post("/incoming-call")
async def incoming_call(request: Request):

    form = await request.form()

    caller = form.get("From")  # +91XXXXXXXXXX
    print("Incoming call from:", caller)

    message = f"""
Hi 👋

Thanks for calling {settings.COMPANY_NAME}.

Our AI assistant can help you faster here on WhatsApp.

Just send your question and we will assist you immediately.
"""

    # Send WhatsApp message to caller
    send_whatsapp(caller, message)

    # Hang up the call immediately
    voice = VoiceResponse()
    voice.hangup()

    return Response(
        content=str(voice),
        media_type="application/xml"
    )