
import os
import random
import logging

import telebot
from telebot import types

TOKEN = os.getenv("BOT_TOKEN")

if not TOKEN:
    raise RuntimeError("Не знайдено BOT_TOKEN!")

bot = telebot.TeleBot(TOKEN)

logging.basicConfig(level=logging.INFO)
logger = logging.getLogger(__name__)

# Ідеї для вечора
IDEAS = [
    "🎮 Зіграти в кооперативну гру з друзями",
    "🎬 Подивитися фантастичний фільм",
    "🏆 Провести дружній ігровий турнір",
    "🍿 Переглянути кіберспортивний турнір",
    "🎲 Влаштувати вечір ігор"
]


# Головне меню
def main_menu():
    keyboard = types.ReplyKeyboardMarkup(
        resize_keyboard=True
    )

    keyboard.row("🎲 Ідея вечора")
    keyboard.row("ℹ️ Допомога", "🌌 Про бота")

    return keyboard


# Команда запуску
@bot.message_handler(commands=["start"])
def start(message):
    text = (
        "🌌 SINGULARITY\n\n"
        "Вітаю! Радію бачити тебе тут.\n"
        "Я допоможу обрати гру або фільм "
        "для твого вечора.\n\n"
        "Обирай дію в меню нижче!"
    )

    bot.send_message(
        message.chat.id,
        text,
        reply_markup=main_menu()
    )


# Допомога
@bot.message_handler(commands=["help"])
def help_command(message):
    bot.send_message(
        message.chat.id,
        "📚 Команди Singularity:\n\n"
        "/start — запустити бота\n"
        "/help — допомога\n"
        "/pick — випадкова ідея\n\n"
        "Також користуйся кнопками меню!"
    )


# Випадкова ідея
@bot.message_handler(commands=["pick"])
def pick(message):
    idea = random.choice(IDEAS)

    bot.send_message(
        message.chat.id,
        f"🎲 Твоя ідея на вечір:\n\n{idea}",
        reply_markup=main_menu()
    )


# Кнопка ідеї
@bot.message_handler(
    func=lambda message: message.text == "🎲 Ідея вечора"
)
def menu_pick(message):
    pick(message)


# Кнопка допомоги
@bot.message_handler(
    func=lambda message: message.text == "ℹ️ Допомога"
)
def menu_help(message):
    help_command(message)


# Інформація про бота
@bot.message_handler(
    func=lambda message: message.text == "🌌 Про бота"
)
def about(message):
    bot.send_message(
        message.chat.id,
        "🌌 Singularity\n\n"
        "Твій помічник для вибору ігор "
        "та фільмів.\n\n"
        "Створений для гарного настрою!"
    )


# Обробка інших повідомлень
@bot.message_handler(func=lambda message: True)
def unknown(message):
    bot.send_message(
        message.chat.id,
        "🤖 Я поки не розумію це повідомлення.\n"
        "Скористайся меню або введи /help."
    )


# Запуск бота
if __name__ == "__main__":
    logger.info("Singularity запускається...")

    bot.remove_webhook()

    bot.infinity_polling(
        skip_pending=True,
        timeout=30,
        long_polling_timeout=30
    )

