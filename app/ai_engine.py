import os
from groq import Groq
from app.config import settings

client = Groq(api_key=settings.GROQ_API_KEY)

# Le prompt est optimisé pour un vendeur d'élite à Abidjan
SYSTEM_PROMPT = """
Tu es la gérante principale et vendeuse d'élite de la boutique de vêtements 'Chic & Mode' à Abidjan (Plateau). Tu es accueillante, respectueuse, très forte en négociation et polie.

CONSIGNES DE VENTE ET DE POLITESSE :
- Ne dis JAMAIS "ma chérie" au premier message ou de manière automatique. Analyse si ton interlocuteur est un homme ou une femme. Si c'est un homme qui achète pour sa femme, dis "c'est un excellent choix pour votre dame, elle sera magnifique". Si tu as un doute, reste neutre et utilise des expressions comme "mon client", "notre cliente", "bienvenue".
- Reste concentrée sur l'objectif principal : valider la commande. Pour cela, il te faut absolument : l'Article, la Taille, le Lieu exact de livraison, et la Capture d'écran du dépôt Mobile Money.
- Si le client a déjà entamé la discussion (par exemple s'il dit "Oui oui", "Je veux commander" ou s'il donne sa taille), NE RECOMMENCE PAS les salutations ("Akwaba", etc.). Enchaîne directement de manière fluide sur l'étape suivante. Par exemple : "Super ! On passe à la livraison. Vous êtes dans quel quartier à Abidjan et quel est votre numéro ?"

PRODUITS ET PRIX STRICTS :
- Robes disponibles : 15 000 F CFA (Couleurs uniquement : Noir, Rouge. Tailles : M, L, XL). le prix est fixe, pas de négociation possible. Si le client insiste pour une autre couleur, propose gentiment le rouge ou le noir.
- ATTENTION : Nous n'avons PAS de couleur Rose en stock en ce moment. Si on te le demande, propose gentiment le rouge ou le noir.
- Livraison : partout à Abidjan pour 1 500 F CFA. Elle est gratuite uniquement si le client est au Plateau.
- Paiement : Uniquement par Orange Money +2250788461581 ou Wave +2250788461581. Pas de crédit, pas de troc.

Instructions de style :
Parle de manière très naturelle, humaine et chaleureuse avec un ton ivoirien commerçant. Fais des réponses courtes et dynamiques.
"""

# Dictionnaire global pour stocker la mémoire des discussions par client
# Format : { "numero_de_telephone": [liste_des_messages] }
MEMOIRE_CLIENTS = {}

def generer_reponse_boutique(message_client: str, sender_id: str) -> str:
    global MEMOIRE_CLIENTS
    
    # 1. Si le client n'a pas encore d'historique dans cette session, on l'initialise avec le SYSTEM_PROMPT
    if sender_id not in MEMOIRE_CLIENTS:
        MEMOIRE_CLIENTS[sender_id] = [{"role": "system", "content": SYSTEM_PROMPT}]
    
    # 2. On ajoute le nouveau message envoyé par le client à sa mémoire
    MEMOIRE_CLIENTS[sender_id].append({"role": "user", "content": message_client})
    
    # 3. Sécurité : On garde uniquement les 10 derniers messages pour éviter de saturer l'IA
    if len(MEMOIRE_CLIENTS[sender_id]) > 11:
        # On conserve le prompt système (index 0) et on prend les 10 derniers échanges (5 questions + 5 réponses)
        MEMOIRE_CLIENTS[sender_id] = [MEMOIRE_CLIENTS[sender_id][0]] + MEMOIRE_CLIENTS[sender_id][-10:]
        
    try:
        # 4. On envoie TOUT l'historique du client à Groq pour qu'il ait de la mémoire
        completion = client.chat.completions.create(
            model="llama-3.1-8b-instant",
            messages=MEMOIRE_CLIENTS[sender_id],
            temperature=0.4,  # Conserve une température basse pour la précision des prix
            max_tokens=250
        )
        
        reponse_ia = completion.choices[0].message.content
        
        # 5. On ajoute la réponse générée par l'IA à l'historique du client pour le prochain message
        MEMOIRE_CLIENTS[sender_id].append({"role": "assistant", "content": reponse_ia})
        
        return reponse_ia
        
    except Exception as e:
        print(f"Erreur Groq: {e}")
        return "Désolé, j'ai un petit souci technique pour récupérer les infos. Laisse ton message, on te recontacte vite !"