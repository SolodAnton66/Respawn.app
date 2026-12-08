Іimport os
import random
import telebot
from telebot import types
from dotenv import load_dotenv

# Завантажуємо змінні оточення з файлу .env
load_dotenv()

# Отримуємо токен бота безпечно через змінну оточення
TOKEN = os.getenv("BOT_TOKEN")

# Створюємо екземпляр бота
bot = telebot.TeleBot(TOKEN)

# Словник для збереження обраної мови користувачів (за замовчуванням — українська)
USER_LANG = {}

# Переклади інтерфейсу бота (Українська, Англійська, Польська, Німецька)
TEXTS = {
    "uk": {
        "welcome": (
            "👋 Вітаю у боті <b>«Плейлист та Катки»</b>! 🎮🎬\n\n"
            "Я — ваш довідник-підказка для вечірніх ігрових та кіносесій. "
            "Допоможу компанії друзів швидко обрати формат вечора без довгих домовленостей.\n\n"
            "🏠 <b>Головне меню</b> — оберіть розділ:"
        ),
        "menu": "🏠 <b>Головне меню «Плейлист та Катки»</b>\n\nОберіть потрібний розділ:",
        "btn_films": "🎬 Фільми",
        "btn_games": "🎮 Відеоігри",
        "btn_pick": "🎲 Ідея на вечір",
        "btn_profile": "👤 Профіль",
        "btn_settings": "⚙️ Налаштування",
        "btn_help": "ℹ️ Довідка",
        "btn_about": "🤖 Про бота",
        "btn_back_menu": "⬅️ Назад до меню",
        "btn_back": "⬅️ Назад",
        "btn_lang": "🌐 Мова",
        "films_title": "🎬 <b>Кіберспортивний кінотеатр</b>\n\nОберіть жанр фільмів:",
        "games_title": "🎮 <b>Довідник відеоігор</b>\n\nОберіть категорію ігор:",
        "rand_film": "🎲 Випадковий фільм цього жанру",
        "back_genres": "⬅️ До жанрів фільмів",
        "rand_game": "🎲 Випадкова гра цієї категорії",
        "back_cats": "⬅️ До категорій ігор",
        "pick_title": "🎲 <b>Твій формат на цей вечір:</b>\n\n",
        "settings_title": "⚙️ <b>Налаштування</b>\n\nОберіть параметр:",
        "lang_title": "🌐 <b>Вибір мови</b>\n\nОберіть зручну мову інтерфейсу:",
        "lang_ok": "✅ Мову змінено на <b>Українську 🇺🇦</b>!",
        "help_text": (
            "📋 <b>Доступні команди:</b>\n\n"
            "/start — привітання та головне меню\n"
            "/pick — випадкова підказка на вечір\n"
            "/help — список команд і довідка"
        ),
        "about_text": (
            "🤖 <b>Про бота «Плейлист та Катки»</b>\n\n"
            "Створено для друзів, які разом грають у відеоігри та влаштовують кіновечори — "
            "щоб швидко обирати формат спільного вечора."
        )
    },
    "en": {
        "welcome": (
            "👋 Welcome to <b>«Playlist & Matches»</b>! 🎮🎬\n\n"
            "Your quick guide for evening gaming and movie sessions with friends.\n\n"
            "🏠 <b>Main Menu</b> — choose a section:"
        ),
        "menu": "🏠 <b>Main Menu</b>\n\nChoose a section:",
        "btn_films": "🎬 Movies",
        "btn_games": "🎮 Video Games",
        "btn_pick": "🎲 Evening Idea",
        "btn_profile": "👤 Profile",
        "btn_settings": "⚙️ Settings",
        "btn_help": "ℹ️ Help",
        "btn_about": "🤖 About",
        "btn_back_menu": "⬅️ Back to Menu",
        "btn_back": "⬅️ Back",
        "btn_lang": "🌐 Language",
        "films_title": "🎬 <b>Esports Cinema</b>\n\nSelect a movie genre:",
        "games_title": "🎮 <b>Video Games Guide</b>\n\nSelect a game category:",
        "rand_film": "🎲 Random movie from this genre",
        "back_genres": "⬅️ Back to genres",
        "rand_game": "🎲 Random game from this category",
        "back_cats": "⬅️ Back to categories",
        "pick_title": "🎲 <b>Your plan for tonight:</b>\n\n",
        "settings_title": "⚙️ <b>Settings</b>\n\nSelect an option:",
        "lang_title": "🌐 <b>Language</b>\n\nChoose your language:",
        "lang_ok": "✅ Language set to <b>English 🇬🇧</b>!",
        "help_text": (
            "📋 <b>Available commands:</b>\n\n"
            "/start — welcome message and main menu\n"
            "/pick — random evening activity idea\n"
            "/help — commands list and help"
        ),
        "about_text": (
            "🤖 <b>About «Playlist & Matches»</b>\n\n"
            "Built for friends who play games and watch movies together to quickly pick tonight's vibe."
        )
    },
    "pl": {
        "welcome": (
            "👋 Witaj w bocie <b>«Playlista i Mecze»</b>! 🎮🎬\n\n"
            "Twój przewodnik na wieczorne sesje gier i seanse filmowe ze znajomymi.\n\n"
            "🏠 <b>Menu główne</b> — wybierz sekcję:"
        ),
        "menu": "🏠 <b>Menu główne</b>\n\nWybierz sekcję:",
        "btn_films": "🎬 Filmy",
        "btn_games": "🎮 Gry wideo",
        "btn_pick": "🎲 Pomysł na wieczór",
        "btn_profile": "👤 Profil",
        "btn_settings": "⚙️ Ustawienia",
        "btn_help": "ℹ️ Pomoc",
        "btn_about": "🤖 O bocie",
        "btn_back
