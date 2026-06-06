from fastapi import FastAPI
from app.webhook import router as webhook_router

app = FastAPI(title="Abidjan WhatsApp Bot API", version="1.0")

# On inclut nos routes WhatsApp
app.include_router(webhook_router)

@app.get("/")
def read_root():
    return {"status": "Le bot tourne parfaitement ! Envoie un message sur WhatsApp pour tester."}