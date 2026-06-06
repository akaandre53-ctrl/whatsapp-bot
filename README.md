# whatsapp-bot

<!-- whatsapp-bot/
│
├── .env                  # Tes clés secrète(Groq, etc.) - À NE JAMAIS POUSSER SUR GITHUB
├── .gitignore            # Fichier pour ignorer le dossier venv/ et le fichier .env
├── requirements.txt      # La liste des dépendances pour le serveur gratuit (Render)
├── README.md             # Description rapide de ton projet
│
└── app/                  # Le dossier qui contient tout ton code Python
    ├── __init__.py       # Rend le dossier "app" importable
    ├── main.py           # Point d'entrée de l'API FastAPI
    ├── config.py         # Gestion des variables d'environnement et de la sécurité
    ├── ai_engine.py      # Toute la logique liée à Groq et au Prompt Système
    └── webhook.py        # Gestion de la réception et de la réponse WhatsApp (Twilio) -->