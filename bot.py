import os
import random
import telebot
from dotenv import load_dotenv

# Завантажуємо змінні оточення з файлу .env
load_dotenv()

# Отримуємо токен бота через змінну оточення (у коді не зберігаємо)
TOKEN = os.getenv("BOT_TOKEN")

# Ініціалізуємо бота
bot = telebot.TeleBot(TOKEN)

# Вбудований список із 5 підказок для швидкого вибору на вечір
EVENING_IDEAS = [
    "🎬 Кіносеанс: Перегляд фіналу кіберспортивного турніру (Major з CS2 або The International) під піцу.",
    "🎮 Кооперативна катка: Проходження сюжетної гри на двох або вчотирьох (It Takes Two, Lethal Company або Helldivers 2).",
    "🍿 Документалка + розігрів: Перегляд фільму «Free to Play» або «True Sight», а потім 2–3 рейтингові матчі.",
    "🏆 Міні-турнір серед своїх: Швидкі матчі 1 на 1 або 2 на 2 на виліт у улюбленому шутері чи файтингу.",
    "📽️ Фантастичний кіновечір: Перегляд фільму про віртуальну реальність («Першому гравцю приготуватися» або «Трон: Спадок»)."
]


# Обробник команди /start
@bot.message_handler(commands=["start"])
def send_welcome(message):
    text = (
        "👋 Вітаю у боті «Плейлист та Катки»! 🎮🎬\n\n"
        "Я — твій довідник-підказка для вечірніх ігрових та кіносесій. "
        "Допоможу компанії друзів швидко обрати формат вечора без довгих суперечок.\n\n"
        "Натисни /pick, щоб отримати випадкову ідею на вечір, або /help для довідки."
    )
    bot.send_message(message.chat.id, text)


# Обробник команди /help
@bot.message_handler(commands=["help"])
def send_help(message):
    text = (
        "ℹ️ Довідка по командах бота «Плейлист та Катки»:\n\n"
        "/start — привітання та опис бота\n"
        "/pick — отримати випадкову ідею на вечір (зі списку 5 варіантів)\n"
        "/help — показати цей список команд"
    )
    bot.send_message(message.chat.id, text)


# Обробник власної команди /pick
@bot.message_handler(commands=["pick"])
def pick_idea(message):
    chosen_idea = random.choice(EVENING_IDEAS)
    bot.send_message(message.chat.id, f"🎲 Твій формат на цей вечір:\n\n{chosen_idea}")


# Запуск нескінченного циклу опитування серверів Telegram
if __name__ == "__main__":
    print("Бот «Плейлист та Катки» запущений!")
    bot.infinity_polling()
