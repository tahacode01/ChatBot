# Convertir en minuscules pour comparaison
texte = input("Parle-moi : ").lower()

# Chercher un mot-clé
if "bonjour" in texte:
    print("Salut !")
elif "comment ça va" in texte:
    print("Je vais bien, merci !")
elif "le goat du foot?" in texte:
    print("est-ce une question sérieuse? le fondateur du messball, Léo Messi !")
else:
    print("Désolé, je ne comprends pas.")

faq = {
    "bonjour": "Salut !",
    "comment ça va": "Je vais bien, merci !",
    "ton nom": "Je suis ChatPy, ton chatbot."
}

while True:
    question = input("Tu : ").lower()
    if question == "quit":
        print("Au revoir !")
        break
    reponse = faq.get(question, "Désolé, je ne comprends pas.")
    print("Bot :", reponse)

faq = {
    "bonjour": "Salut !",
    "salut": "Salut !",
    "comment ça va": "Je vais bien, merci !",
    "ça va": "Je vais bien, merci !"
}

import random

faq = {
    "bonjour": ["Salut !", "Hello !", "Coucou !"]
}

print(random.choice(faq["bonjour"]))

