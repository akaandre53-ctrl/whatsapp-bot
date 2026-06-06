from fastapi import APIRouter, Form, Response
from twilio.twiml.messaging_response import MessagingResponse
from app.ai_engine import generer_reponse_boutique

router = APIRouter()

@router.post("/whatsapp")
async def whatsapp_webhook(Body: str = Form(...)):
    # 1. On passe le texte reçu du client à notre moteur IA
    reponse_ia = generer_reponse_boutique(Body)
    
    # 2. On formate la réponse au format XML exigé par Twilio
    twilio_response = MessagingResponse()
    twilio_response.message(reponse_ia)
    
    return Response(content=str(twilio_response), media_type="application/xml")