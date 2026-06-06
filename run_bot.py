import os
from dotenv import load_dotenv
from whatsapp_chatbot_python import GreenAPIBot, Notification
import threading  # Pour éviter de bloquer le bot pendant les appels IA
from app.ai_engine import generer_reponse_boutique

# 1. Chargement des clés
load_dotenv()

ID_INSTANCE = os.getenv("GREEN_API_ID_INSTANCE")
TOKEN_INSTANCE = os.getenv("GREEN_API_TOKEN_INSTANCE")

if not ID_INSTANCE or not TOKEN_INSTANCE:
    raise ValueError("Erreur : Les identifiants GREEN-API sont manquants dans le fichier .env")

# 2. Initialisation du Bot WhatsApp
bot = GreenAPIBot(ID_INSTANCE, TOKEN_INSTANCE)

# Fonction de traitement asynchrone du message
def process_message(notification: Notification, texte_client: str, sender_id: str):
    try:
        # Recommandé : Passer le sender_id à ton moteur IA pour gérer l'historique de la conversation
        # Exemple : generer_reponse_boutique(texte_client, session_id=sender_id)
        reponse_ia = generer_reponse_boutique(texte_client)
        
        if reponse_ia:
            print(f"🚀 Réponse IA envoyée à {sender_id} : {reponse_ia}")
            notification.answer(reponse_ia)
            
    except Exception as e:
        print(f"⚠️ Erreur lors de la génération ou de l'envoi de la réponse Groq : {e}")

# 3. Fonction de routage universelle
@bot.router.message()
def message_handler(notification: Notification):
    try:
        # On extrait les données brutes sous forme de dictionnaire Python
        data = notification.event
        
        # On vérifie si c'est un message reçu et s'il contient du texte
        if data.get("typeWebhook") == "incomingMessageReceived":
            message_data = data.get("messageData", {})
            
            if message_data.get("typeMessage") == "textMessage":
                # Extraction propre du texte et de l'expéditeur
                texte_client = message_data.get("textMessageData", {}).get("textMessage", "").strip()
                sender_id = data.get("senderData", {}).get("sender", "")
                
                if texte_client and sender_id:
                    print(f"\n📩 Message reçu de {sender_id} : {texte_client}")
                    
                    # On délègue le traitement de l'IA à un thread secondaire.
                    # Cela permet au bot de rester disponible IMMEDIATEMENT pour recevoir d'autres messages.
                    threading.Thread(
                        target=process_message, 
                        args=(notification, texte_client, sender_id),
                        daemon=True
                    ).start()
                    
    except Exception as e:
        print(f"⚠️ Une erreur est survenue lors du routage du message : {e}")
        try:
            print(f"Structure de la notification reçue : {notification.event}")
        except:
            pass

# 4. Lancement du bot en écoute continue
if __name__ == "__main__":
    print("🤖 Le bot WhatsApp Chic & Mode est en cours d'exécution locale...")
    bot.run_forever()