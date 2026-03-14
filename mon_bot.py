import telebot

# Votre Token API personnel
TOKEN = '8797526172:AAEKiLizSzu7YywumIfFbucsjj6y2v04NXY'
bot = telebot.TeleBot(TOKEN)

@bot.message_handler(commands=['start'])
def send_welcome_photo(message):
    # Remplacez l'URL ci-dessous par le lien direct vers votre photo
    photo_url = "https://images.unsplash.com/photo-1518770660439-4636190af475"
    
    try:
        # Envoie la photo avec un petit mot de bienvenue
        bot.send_photo(
            message.chat.id, 
            photo_url, 
            caption=f"Bonjour {message.from_user.first_name} ! Voici la photo demandée."
        )
    except Exception as e:
        bot.reply_to(message, "Désolé, je n'ai pas pu charger l'image.")
        print(f"Erreur : {e}")

print("Le bot est lancé... Appuyez sur Ctrl+C pour l'arrêter.")
bot.polling()

