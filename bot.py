
import telebot
from telebot import types

TOKEN = "9159012087:AAEhseJjUU77S0pUzqqCn0UnPJXA-BWv2TQ"

# Створюємо екземпляр бота
bot = telebot.TeleBot(TOKEN)


# ГОЛОВНЕ МЕНЮ
def main_menu():
    markup = types.InlineKeyboardMarkup(row_width=2)

    markup.add(
        types.InlineKeyboardButton("👤 Профіль", callback_data="profile"),
        types.InlineKeyboardButton("⚙️ Налаштування", callback_data="settings")
    )

    markup.add(
        types.InlineKeyboardButton("💰 Баланс", callback_data="balance"),
        types.InlineKeyboardButton("🔔 Сповіщення", callback_data="notifications")
    )

    markup.add(
        types.InlineKeyboardButton("ℹ️ Допомога", callback_data="help"),
        types.InlineKeyboardButton("🤖 Про бота", callback_data="about")
    )

    return markup


# КОМАНДА /START
@bot.message_handler(commands=['start', 'menu'])
def start(message):
    bot.send_message(
        message.chat.id,
        "👋 Вітаю!\n\n"
        "🏠 <b>Головне меню</b>\n\n"
        "Оберіть потрібний розділ:",
        reply_markup=main_menu(),
        parse_mode="HTML"
    )


# ОБРОБКА КНОПОК
@bot.callback_query_handler(func=lambda call: True)
def callback_handler(call):

    if call.data == "profile":
        text = (
            "👤 <b>Мій профіль</b>\n\n"
            f"🆔 ID: <code>{call.from_user.id}</code>\n"
            f"👤 Ім'я: {call.from_user.first_name}\n"
            f"📛 Username: @{call.from_user.username or 'Немає'}"
        )

    elif call.data == "settings":
        markup = types.InlineKeyboardMarkup()
        markup.add(
            types.InlineKeyboardButton(
                "🔔 Сповіщення",
                callback_data="notifications"
            )
        )
        markup.add(
            types.InlineKeyboardButton(
                "🌐 Мова",
                callback_data="language"
            )
        )
        markup.add(
            types.InlineKeyboardButton(
                "⬅️ Назад",
                callback_data="home"
            )
        )

        bot.edit_message_text(
            "⚙️ <b>Налаштування</b>\n\nОберіть параметр:",
            call.message.chat.id,
            call.message.message_id,
            reply_markup=markup,
            parse_mode="HTML"
        )
        bot.answer_callback_query(call.id)
        return

    elif call.data == "balance":
        text = "💰 <b>Ваш баланс</b>\n\nБаланс: 0.00 грн"

    elif call.data == "notifications":
        text = "🔔 <b>Сповіщення</b>\n\nНалаштування сповіщень."

    elif call.data == "help":
        text = "ℹ️ <b>Допомога</b>\n\nЯкщо потрібна допомога, зверніться до адміністратора."

    elif call.data == "about":
        text = "🤖 <b>Про бота</b>\n\nДякуємо, що користуєтесь нашим ботом!"

    elif call.data == "language":
        text = "🌐 <b>Мова</b>\n\nДоступна мова: Українська 🇺🇦"

    elif call.data == "home":
        bot.edit_message_text(
            "🏠 <b>Головне меню</b>\n\nОберіть потрібний розділ:",
            call.message.chat.id,
            call.message.message_id,
            reply_markup=main_menu(),
            parse_mode="HTML"
        )
        bot.answer_callback_query(call.id)
        return

    else:
        bot.answer_callback_query(call.id)
        return

    # Кнопка НАЗАД
    markup = types.InlineKeyboardMarkup()
    markup.add(
        types.InlineKeyboardButton(
            "⬅️ Назад до меню",
            callback_data="home"
        )
    )

    bot.edit_message_text(
        text,
        call.message.chat.id,
        call.message.message_id,
        reply_markup=markup,
        parse_mode="HTML"
    )

    bot.answer_callback_query(call.id)


# ЗАПУСК БОТА
print("Бот запущений!")
bot.infinity_polling()



