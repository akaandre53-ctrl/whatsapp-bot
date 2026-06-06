import os
from dotenv import load_dotenv

load_dotenv()

class Settings:
    GROQ_API_KEY: str = os.getenv("GROQ_API_KEY")
    
    if not GROQ_API_KEY:
        raise ValueError("Erreur : GROQ_API_KEY manquante dans le fichier .env")

settings = Settings()