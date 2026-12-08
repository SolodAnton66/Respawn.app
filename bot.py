import os
import random
import telebot
from telebot import types
from dotenv import load_dotenv

# Завантажуємо змінні оточення з файлу .env
load_dotenv()

# Отримуємо токен бота через змінну оточення (у коді не зберігаємо)
TOKEN = os.getenv("BOT_TOKEN")

# Ініціалізуємо бота
bot = telebot.TeleBot(TOKEN)

# Словник для збереження обраної мови кожного користувача (за замовчуванням — українська)
USER_LANG = {}

# Переклади інтерфейсу бота (Українська, Англійська, Польська, Німецька)
TEXTS = {
    "uk": {
        "welcome": (
            "👋 Вітаю у боті <b>«Плейлист та Катки»</b>!\n\n"
            "Я — ваш довідник-підказка для вечірніх ігрових та кіносесій.\n\n"
            "🏠 <b>Головне меню</b>\n\n"
            "Оберіть потрібний розділ:"
        ),
        "menu_title": "🏠 <b>Головне меню</b>\n\nОберіть потрібний розділ:",
        "btn_films": "🎬 Фільми",
        "btn_games": "🎮 Відеоігри",
        "btn_pick": "🎲 Ідея на вечір",
        "btn_profile": "👤 Профіль",
        "btn_settings": "⚙️ Налаштування",
        "btn_balance": "💰 Баланс",
        "btn_notif": "🔔 Сповіщення",
        "btn_help": "ℹ️ Допомога",
        "btn_about": "🤖 Про бота",
        "btn_back_menu": "⬅️ Назад до меню",
        "btn_back": "⬅️ Назад",
        "btn_lang": "🌐 Мова",
        "films_title": "🎬 <b>Кіберспортивний кінотеатр</b>\n\nОберіть жанр фільмів:",
        "games_title": "🎮 <b>Довідник відеоігор для компанії</b>\n\nОберіть категорію ігор:",
        "rand_film_btn": "🎲 Випадковий фільм цього жанру",
        "back_genres_btn": "⬅️ До вибору жанру",
        "rand_game_btn": "🎲 Випадкова гра цієї категорії",
        "back_cats_btn": "⬅️ До категорій ігор",
        "pick_header": "🎲 <b>Підказка на вечір:</b>\n\n",
        "settings_title": "⚙️ <b>Налаштування</b>\n\nОберіть параметр:",
        "lang_title": "🌐 <b>Вибір мови</b>\n\nОберіть зручну мову інтерфейсу:",
        "lang_changed": "✅ Мову змінено на <b>Українську 🇺🇦</b>!",
        "balance_text": "💰 <b>Ваш баланс</b>\n\nБаланс: 0.00 грн",
        "notif_text": "🔔 <b>Сповіщення</b>\n\nНалаштування сповіщень увімкнено.",
        "help_text": (
            "ℹ️ <b>Допомога</b>\n\n"
            "Команди: /start, /help, /pick.\n"
            "Обирайте жанри фільмів у вкладці «Фільми», ігри у «Відеоігри» або тисніть «Ідея на вечір»!"
        ),
        "about_text": (
            "🤖 <b>Про бота «Плейлист та Катки»</b>\n\n"
            "Довідник-підказка для друзів, які разом грають у відеоігри та влаштовують кіновечори — "
            "щоб швидко обирати формат вечора без довгих домовленостей."
        )
    },
    "en": {
        "welcome": (
            "👋 Welcome to <b>«Playlist & Matches»</b>!\n\n"
            "I am your pocket guide for evening gaming and movie sessions.\n\n"
            "🏠 <b>Main Menu</b>\n\n"
            "Choose a section:"
        ),
        "menu_title": "🏠 <b>Main Menu</b>\n\nChoose a section:",
        "btn_films": "🎬 Movies",
        "btn_games": "🎮 Video Games",
        "btn_pick": "🎲 Evening Idea",
        "btn_profile": "👤 Profile",
        "btn_settings": "⚙️ Settings",
        "btn_balance": "💰 Balance",
        "btn_notif": "🔔 Notifications",
        "btn_help": "ℹ️ Help",
        "btn_about": "🤖 About Bot",
        "btn_back_menu": "⬅️ Back to Menu",
        "btn_back": "⬅️ Back",
        "btn_lang": "🌐 Language",
        "films_title": "🎬 <b>Esports Cinema</b>\n\nSelect a movie genre:",
        "games_title": "🎮 <b>Party & Co-op Games Guide</b>\n\nSelect a game category:",
        "rand_film_btn": "🎲 Random movie from this genre",
        "back_genres_btn": "⬅️ Back to genres",
        "rand_game_btn": "🎲 Random game from this category",
        "back_cats_btn": "⬅️ Back to categories",
        "pick_header": "🎲 <b>Idea for tonight:</b>\n\n",
        "settings_title": "⚙️ <b>Settings</b>\n\nSelect an option:",
        "lang_title": "🌐 <b>Language Selection</b>\n\nChoose your preferred language:",
        "lang_changed": "✅ Language changed to <b>English 🇬🇧</b>!",
        "balance_text": "💰 <b>Your Balance</b>\n\nBalance: 0.00 UAH",
        "notif_text": "🔔 <b>Notifications</b>\n\nNotifications are enabled.",
        "help_text": (
            "ℹ️ <b>Help</b>\n\n"
            "Commands: /start, /help, /pick.\n"
            "Browse movie genres in «Movies», games in «Video Games», or tap «Evening Idea»!"
        ),
        "about_text": (
            "🤖 <b>About «Playlist & Matches»</b>\n\n"
            "A quick-pick guide for friends who play video games and host movie nights together — "
            "helping you decide tonight's plan without endless debates."
        )
    },
    "pl": {
        "welcome": (
            "👋 Witaj w bocie <b>«Playlista i Mecze»</b>!\n\n"
            "Jestem Twoim przewodnikiem na wieczorne sesje gier i seanse filmowe.\n\n"
            "🏠 <b>Menu główne</b>\n\n"
            "Wybierz odpowiednią sekcję:"
        ),
        "menu_title": "🏠 <b>Menu główne</b>\n\nWybierz odpowiednią sekcję:",
        "btn_films": "🎬 Filmy",
        "btn_games": "🎮 Gry wideo",
        "btn_pick": "🎲 Pomysł na wieczór",
        "btn_profile": "👤 Profil",
        "btn_settings": "⚙️ Ustawienia",
        "btn_balance": "💰 Saldo",
        "btn_notif": "🔔 Powiadomienia",
        "btn_help": "ℹ️ Pomoc",
        "btn_about": "🤖 O bocie",
        "btn_back_menu": "⬅️ Powrót do menu",
        "btn_back": "⬅️ Wstecz",
        "btn_lang": "🌐 Język",
        "films_title": "🎬 <b>Kino Esportowe</b>\n\nWybierz gatunek filmowy:",
        "games_title": "🎮 <b>Przewodnik po grach dla znajomych</b>\n\nWybierz kategorię gier:",
        "rand_film_btn": "🎲 Losowy film z tego gatunku",
        "back_genres_btn": "⬅️ Do wyboru gatunku",
        "rand_game_btn": "🎲 Losowa gra z tej kategorii",
        "back_cats_btn": "⬅️ Do kategorii gier",
        "pick_header": "🎲 <b>Pomysł na ten wieczór:</b>\n\n",
        "settings_title": "⚙️ <b>Ustawienia</b>\n\nWybierz parametr:",
        "lang_title": "🌐 <b>Wybór języka</b>\n\nWybierz język interfejsu:",
        "lang_changed": "✅ Język zmieniony na <b>Polski 🇵🇱</b>!",
        "balance_text": "💰 <b>Twoje saldo</b>\n\nSaldo: 0.00 UAH",
        "notif_text": "🔔 <b>Powiadomienia</b>\n\nPowiadomienia są włączone.",
        "help_text": (
            "ℹ️ <b>Pomoc</b>\n\n"
            "Komendy: /start, /help, /pick.\n"
            "Wybieraj gatunki filmów w «Filmy», gry w «Gry wideo» lub kliknij «Pomysł na wieczór»!"
        ),
        "about_text": (
            "🤖 <b>O bocie «Playlista i Mecze»</b>\n\n"
            "Poradnik dla znajomych, którzy razem grają w gry i organizują wieczory filmowe — "
            "aby szybko wybrać format wieczoru bez długich dyskusji."
        )
    },
    "de": {
        "welcome": (
            "👋 Willkommen beim Bot <b>«Playlist & Matches»</b>!\n\n"
            "Ich bin euer Ratgeber für gemeinsame Gaming- und Filmabende.\n\n"
            "🏠 <b>Hauptmenü</b>\n\n"
            "Wähle einen Bereich:"
        ),
        "menu_title": "🏠 <b>Hauptmenü</b>\n\nWähle einen Bereich:",
        "btn_films": "🎬 Filme",
        "btn_games": "🎮 Videospiele",
        "btn_pick": "🎲 Abend-Idee",
        "btn_profile": "👤 Profil",
        "btn_settings": "⚙️ Einstellungen",
        "btn_balance": "💰 Guthaben",
        "btn_notif": "🔔 Benachrichtigungen",
        "btn_help": "ℹ️ Hilfe",
        "btn_about": "🤖 Über den Bot",
        "btn_back_menu": "⬅️ Zurück zum Menü",
        "btn_back": "⬅️ Zurück",
        "btn_lang": "🌐 Sprache",
        "films_title": "🎬 <b>E-Sport-Kino</b>\n\nWähle ein Filmgenre:",
        "games_title": "🎮 <b>Spiele-Guide für Freunde</b>\n\nWähle eine Kategorie:",
        "rand_film_btn": "🎲 Zufälliger Film aus diesem Genre",
        "back_genres_btn": "⬅️ Zurück zu den Genres",
        "rand_game_btn": "🎲 Zufälliges Spiel aus dieser Kategorie",
        "back_cats_btn": "⬅️ Zurück zu den Kategorien",
        "pick_header": "🎲 <b>Idee für heute Abend:</b>\n\n",
        "settings_title": "⚙️ <b>Einstellungen</b>\n\nWähle eine Option:",
        "lang_title": "🌐 <b>Sprachauswahl</b>\n\nWähle deine bevorzugte Sprache:",
        "lang_changed": "✅ Sprache wurde auf <b>Deutsch 🇩🇪</b> geändert!",
        "balance_text": "💰 <b>Dein Guthaben</b>\n\nGuthaben: 0.00 UAH",
        "notif_text": "🔔 <b>Benachrichtigungen</b>\n\nBenachrichtigungen sind aktiviert.",
        "help_text": (
            "ℹ️ <b>Hilfe</b>\n\n"
            "Befehle: /start, /help, /pick.\n"
            "Wähle Filmgenres unter «Filme», Spiele unter «Videospiele» oder klicke auf «Abend-Idee»!"
        ),
        "about_text": (
            "🤖 <b>Über «Playlist & Matches»</b>\n\n"
            "Ein praktischer Guide für Freunde, die zusammen zocken und Filmabende planen — "
            "damit ihr euch schnell ohne lange Diskussionen entscheiden könnt."
        )
    }
}

# Допоміжна функція отримання мови користувача
def get_lang(user_id):
    return USER_LANG.get(user_id, "uk")

# Розширена база фільмів за жанрами для вкладки «Фільми»
FILMS = {
    "horror": {
        "title": "👻 Жахи та трилери",
        "list": [
            "<b>П'ять ночей у Фредді / FNAF (2023)</b> — IMDb 5.4. Екранізація культової хорор-гри про охоронця піцерії.",
            "<b>Сайлент Хілл / Silent Hill (2006)</b> — IMDb 6.5. Атмосферний хорор про місто, занурене в туман і кошмари.",
            "<b>Залишитись живим / Stay Alive (2006)</b> — IMDb 5.0. Містична відеогра: помираєш у грі — помираєш у реальності.",
            "<b>Оселя зла / Resident Evil (2002)</b> — IMDb 6.6. Класичний екшн-хорор про зомбі та корпорацію Umbrella.",
            "<b>Клаустрофоби / Escape Room (2019)</b> — IMDb 6.4. Небезпечний смертельний квест на виживання для компанії.",
            "<b>Розмова / Talk to Me (2022)</b> — IMDb 7.1. Сучасний напружений хорор про спіритичні сеанси на вечірках.",
            "<b>Не дихай / Don't Breathe (2016)</b> — IMDb 7.1. Напружений трилер про пограбування, яке пішло не за планом.",
            "<b>Пила: Гра на виживання / Saw (2004)</b> — IMDb 7.6. Культовий психологічний трилер із жорстокими головоломками."
        ]
    },
    "esports": {
        "title": "🏆 Кіберспорт та доку",
        "list": [
            "<b>Free to Play (2014)</b> — IMDb 7.9. Культова документалка про трьох гравців на першому The International з Dota 2.",
            "<b>True Sight: TI8 & TI9 Finals (2019–2020)</b> — IMDb 9.1. Неймовірна напруга фіналів чемпіонату світу з Dota 2.",
            "<b>Ґран Туризмо / Gran Turismo (2023)</b> — IMDb 7.1. Реальна історія геймера, який став професійним автогонщиком.",
            "<b>Аватар короля / The King's Avatar (2019)</b> — IMDb 7.5. Історія легенди кіберспорту, яка повертається на вершину з нуля.",
            "<b>Володарі гри / Beyond the Game (2008)</b> — IMDb 6.6. Документальний фільм про протистояння легенд Warcraft III.",
            "<b>All Work All Play (2015)</b> — IMDb 7.2. Закулісся великих турнірів Intel Extreme Masters.",
            "<b>Кіберспорт: Битва за мільйони (2018)</b> — IMDb 7.0. Як комп'ютерні ігри перетворилися на великий спорт.",
            "<b>Тетріс / Tetris (2023)</b> — IMDb 7.4. Захопливий трилер про битву за права на найвідомішу гру у світі."
        ]
    },
    "scifi": {
        "title": "🚀 Фантастика та VR",
        "list": [
            "<b>Першому гравцю приготуватися (2018)</b> — IMDb 7.4. Масштабні пригоди у віртуальному світі OASIS.",
            "<b>Персонаж / Free Guy (2021)</b> — IMDb 7.1. Веселий екшн про NPC у грі з відкритим світом, який усвідомив себе.",
            "<b>Трон: Спадок / Tron: Legacy (2010)</b> — IMDb 6.8. Неоновий кіберсвіт, світлоцикли та гладіаторські бої.",
            "<b>На межі майбутнього / Edge of Tomorrow (2014)</b> — IMDb 7.9. Фантастичний бойовик із механікою «збереження та рестарту».",
            "<b>Екзистенція / eXistenZ (1999)</b> — IMDb 6.8. Трилер про біо-ігрові приставки, де стирається межа реальності.",
            "<b>Геймер / Gamer (2009)</b> — IMDb 5.7. Бойовик про шутер майбутнього, де гравці керують живими людьми.",
            "<b>Матриця / The Matrix (1999)</b> — IMDb 8.7. Легендарний кіберпанк про симуляцію реальності.",
            "<b>Аліта: Бойовий ангел (2019)</b> — IMDb 7.3. Кіберпанк-екшн із видовищними аренами та перегонами."
        ]
    },
    "comedy": {
        "title": "😂 Комедії та пригоди",
        "list": [
            "<b>Джуманджі: Поклик джунглів (2017)</b> — IMDb 6.9. Четверо друзів потрапляють усередину відеогри в тілах аватарів.",
            "<b>Підземелля і дракони: Честь злодіїв (2023)</b> — IMDb 7.2. Динамічна фентезі-комедія за мотивами настільної RPG.",
            "<b>Скотт Пілігрим проти всіх (2010)</b> — IMDb 7.5. Стильна комедія за законами аркадних файтингів.",
            "<b>Пікселі / Pixels (2015)</b> — IMDb 5.6. Інопланетяни атакують Землю в образі персонажів класичних ігор 80-х.",
            "<b>Хлопці зі стволами / War Dogs (2016)</b> — IMDb 7.1. Авантюрна комедійна драма про двох друзів.",
            "<b>Похмілля у Вегасі / The Hangover (2009)</b> — IMDb 7.7. Класична комедія для перегляду компанією друзів.",
            "<b>SuperПерці / Superbad (2007)</b> — IMDb 7.6. Легендарна молодіжна комедія про вечірку.",
            "<b>Мачо і ботан / 21 Jump Street (2012)</b> — IMDb 7.2. Динамічний комедійний бойовик про напарників."
        ]
    },
    "action": {
        "title": "💥 Екшн та екранізації ігор",
        "list": [
            "<b>Мортал Комбат / Mortal Kombat (2021)</b> — IMDb 6.1. Криваві фаталіті та турнір за порятунок Земного Царства.",
            "<b>Uncharted: Незвідане (2022)</b> — IMDb 6.3. Пригодницький бойовик про пошуки скарбів за відомою серією ігор.",
            "<b>Варкрафт / Warcraft (2016)</b> — IMDb 6.7. Масштабне фентезі про перше зіткнення орків і людей в Азероті.",
            "<b>Принц Персії: Піски часу (2010)</b> — IMDb 6.6. Паркур, магія часу та східні пригоди.",
            "<b>Детектив Пікачу (2019)</b> — IMDb 6.5. Яскравий детективний екшн у світі покемонів.",
            "<b>Їжак Сонік / Sonic the Hedgehog (2020)</b> — IMDb 6.5. Швидкісні пригоди синього їжака та Джима Керрі.",
            "<b>Джон Уік / John Wick (2014)</b> — IMDb 7.4. Еталонний стильний шутер від третьої особи у форматі кіно.",
            "<b>Рейд / The Raid (2011)</b> — IMDb 7.6. Безперервний рукопашний екшн у багатоповерхівці."
        ]
    },
    "anime": {
        "title": "🎌 Аніме про ігри та кіберспорт",
        "list": [
            "<b>Майстри Меча Онлайн / Sword Art Online</b> — IMDb 7.5. Тисячі гравців застрягли у VR-MMORPG, де смерть у грі реальна.",
            "<b>Аватар короля / Quan Zhi Gao Shou</b> — IMDb 7.8. Аніме-адаптація про про-гравця, який будує нову команду.",
            "<b>Немає гри — немає життя / No Game No Life</b> — IMDb 7.6. Брат і сестра потрапляють у світ, де все вирішується іграми.",
            "<b>Кіберпанк: Ті, що біжать по краю (2022)</b> — IMDb 8.3. Шедевр за всесвітом Cyberpunk 2077.",
            "<b>Аркейн / Arcane (2021)</b> — IMDb 9.0. Культовий серіал за всесвітом League of Legends.",
            "<b>Рубіж Шангрі-Ла / Shangri-La Frontier</b> — IMDb 7.7. Про геймера, який обожнює баговані ігри та заходить у топ-VR."
        ]
    }
}

# База відеоігор за категоріями для вкладки «Відеоігри»
GAMES = {
    "coop": {
        "title": "🤝 Кооператив (2–4 гравці)",
        "list": [
            "<b>It Takes Two</b> — шедевральна пригода на двох з унікальними механіками на кожному рівні.",
            "<b>Helldivers 2</b> — динамічний кооперативний шутер на 4 гравців із вибухами та дружньою стріляниною.",
            "<b>Lethal Company</b> — смішний і водночас лякаючий кооп-хорор про збір металобрухту на монстро-місяцях.",
            "<b>Baldur's Gate 3</b> — масштабна RPG для проходження компанією з повною свободою дій.",
            "<b>Deep Rock Galactic</b> — космічні дворфи копають руду та відстрілюються від жуків (до 4 гравців).",
            "<b>Phasmophobia</b> — полювання на привидів із голосовим чатом, який чують монстри.",
            "<b>A Way Out</b> — кінематографічна втеча з в'язниці строго на двох гравців."
        ]
    },
    "esports": {
        "title": "🎯 Кіберспорт та шутери",
        "list": [
            "<b>Counter-Strike 2</b> — класичний командний тактичний шутер 5 на 5.",
            "<b>Dota 2</b> — командна MOBA-стратегія для затяжних вечірніх каток.",
            "<b>Valorant</b> — динамічний тактичний шутер зі здібностями агентів.",
            "<b>Apex Legends</b> — швидка королівська битва для тріо з паркуром та героями.",
            "<b>Rocket League</b> — драйвовий футбол на реактивних авто (матчі по 5 хвилин).",
            "<b>Rainbow Six Siege</b> — тактичний штурм будівель із руйнуванням стін."
        ]
    },
    "party": {
        "title": "🎉 Вечірні фанові ігри",
        "list": [
            "<b>Among Us</b> — класичний пошук зрадника на космічному кораблі.",
            "<b>Party Animals / Gang Beasts</b> — смішні фізичні бійки звірят та чоловічків на аренах.",
            "<b>Gartic Phone</b> — зіпсований телефон із малюванням прямо у браузері.",
            "<b>Jackbox Party Pack</b> — набір вікторин та ігор із керуванням зі смартфонів.",
            "<b>Pummel Party</b> — настільна гра з міні-іграми, де друзі підставляють одне одного.",
            "<b>Content Warning</b> — зйомка страшних відео в підземеллі заради переглядів на YouTube у грі."
        ]
    },
    "survival": {
        "title": "🪓 Виживання та пісочниці",
        "list": [
            "<b>Minecraft</b> — вічна класика будівництва та виживання на власному сервері.",
            "<b>Valheim</b> — виживання вікінгів у процедурному світі з босами та будівництвом драккарів.",
            "<b>Sons of the Forest</b> — виживання на острові з мутантами та будівництвом бази.",
            "<b>Terraria</b> — 2D-пригода з сотнями босів, зброї та підземель.",
            "<b>Rust</b> — жорстке виживання, рейди баз та PvP без правил.",
            "<b>Sea of Thieves</b> — піратські пригоди на одному кораблі, морські бої та пошук скарбів."
        ]
    }
}

# Вбудований список із 5 підказок для швидкого вибору на вечір (/pick)
EVENING_IDEAS = [
    "🎬 Кіносеанс: Перегляд фіналу кіберспортивного турніру (Major з CS2 або The International) під піцу.",
    "🎮 Кооперативна катка: Проходження сюжетної гри на двох або вчотирьох (It Takes Two, Lethal Company або Helldivers 2).",
    "🍿 Документалка + розігрів: Перегляд фільму «Free to Play» або «True Sight», а потім 2–3 рейтингові матчі.",
    "🏆 Міні-турнір серед своїх: Швидкі матчі 1 на 1 або 2 на 2 на виліт у улюбленому шутері чи файтингу.",
    "📽️ Фантастичний кіновечір: Перегляд фільму про віртуальну реальність («Першому гравцю приготуватися» або «Трон: Спадок»)."
]


# ГОЛОВНЕ МЕНЮ З УРАХУВАННЯМ МОВИ КОРИСТУВАЧА
def main_menu(lang="uk"):
    t = TEXTS[lang]
    markup = types.InlineKeyboardMarkup(row_width=2)

    markup.add(
        types.InlineKeyboardButton(t["btn_films"], callback_data="films"),
        types.InlineKeyboardButton(t["btn_games"], callback_data="games")
    )

    markup.add(
        types.InlineKeyboardButton(t["btn_pick"], callback_data="pick_idea"),
        types.InlineKeyboardButton(t["btn_profile"], callback_data="profile")
    )

    markup.add(
        types.InlineKeyboardButton(t["btn_settings"], callback_data="settings"),
        types.InlineKeyboardButton(t["btn_balance"], callback_data="balance")
    )

    markup.add(
        types.InlineKeyboardButton(t["btn_notif"], callback_data="notifications"),
        types.InlineKeyboardButton(t["btn_help"], callback_data="help")
    )

    markup.add(
        types.InlineKeyboardButton(t["btn_about"], callback_data="about")
    )

    return markup


# КОМАНДИ /START ТА /MENU
@bot.message_handler(commands=['start', 'menu'])
def start(message):
    lang = get_lang(message.from_user.id)
    bot.send_message(
        message.chat.id,
        TEXTS[lang]["welcome"],
        reply_markup=main_menu(lang),
        parse_mode="HTML"
    )


# КОМАНДА /HELP
@bot.message_handler(commands=['help'])
def help_command(message):
    lang = get_lang(message.from_user.id)
    bot.send_message(
        message.chat.id,
        TEXTS[lang]["help_text"],
        reply_markup=main_menu(lang),
        parse_mode="HTML"
    )


# КОМАНДА /PICK
@bot.message_handler(commands=['pick'])
def pick_command(message):
    lang = get_lang(message.from_user.id)
    idea = random.choice(EVENING_IDEAS)
    bot.send_message(
        message.chat.id,
        f"{TEXTS[lang]['pick_header']}{idea}",
        parse_mode="HTML"
    )


# ОБРОБКА КНОПОК
@bot.callback_query_handler(func=lambda call: True)
def callback_handler(call):
    lang = get_lang(call.from_user.id)
    t = TEXTS[lang]

    # Вкладка ФІЛЬМИ -> вибір жанру
    if call.data == "films":
        markup = types.InlineKeyboardMarkup(row_width=2)
        markup.add(
            types.InlineKeyboardButton("👻 Жахи", callback_data="genre_horror"),
            types.InlineKeyboardButton("🏆 Кіберспорт", callback_data="genre_esports")
        )
        markup.add(
            types.InlineKeyboardButton("🚀 Фантастика / VR", callback_data="genre_scifi"),
            types.InlineKeyboardButton("😂 Комедії", callback_data="genre_comedy")
        )
        markup.add(
            types.InlineKeyboardButton("💥 Екшн / Ігри", callback_data="genre_action"),
            types.InlineKeyboardButton("🎌 Аніме", callback_data="genre_anime")
        )
        markup.add(
            types.InlineKeyboardButton(t["btn_back_menu"], callback_data="home")
        )

        bot.edit_message_text(
            t["films_title"],
            call.message.chat.id,
            call.message.message_id,
            reply_markup=markup,
            parse_mode="HTML"
        )
        bot.answer_callback_query(call.id)
        return

    # Показ списку фільмів обраного жанру
    elif call.data.startswith("genre_"):
        genre = call.data.replace("genre_", "")
        genre_data = FILMS.get(genre)

        items_text = "\n\n".join(f"• {film}" for film in genre_data["list"])
        text = f"<b>{genre_data['title']}:</b>\n\n{items_text}"

        markup = types.InlineKeyboardMarkup(row_width=1)
        markup.add(
            types.InlineKeyboardButton(t["rand_film_btn"], callback_data=f"rfilm_{genre}"),
            types.InlineKeyboardButton(t["back_genres_btn"], callback_data="films"),
            types.InlineKeyboardButton(t["btn_back_menu"], callback_data="home")
        )

        bot.edit_message_text(
            text,
            call.message.chat.id,
            call.message.message_id,
            reply_markup=markup,
            parse_mode="HTML"
        )
        bot.answer_callback_query(call.id)
        return

    # Випадковий фільм з обраного жанру
    elif call.data.startswith("rfilm_"):
        genre = call.data.replace("rfilm_", "")
        genre_data = FILMS.get(genre)
        chosen = random.choice(genre_data["list"])

        text = f"🍿 <b>{genre_data['title']}:</b>\n\n👉 {chosen}"

        markup = types.InlineKeyboardMarkup(row_width=1)
        markup.add(
            types.InlineKeyboardButton("🔄 Ще / Another", callback_data=f"rfilm_{genre}"),
            types.InlineKeyboardButton("📋 Список / List", callback_data=f"genre_{genre}"),
            types.InlineKeyboardButton(t["back_genres_btn"], callback_data="films")
        )

        bot.edit_message_text(
            text,
            call.message.chat.id,
            call.message.message_id,
            reply_markup=markup,
            parse_mode="HTML"
        )
        bot.answer_callback_query(call.id)
        return

    # Вкладка ВІДЕОІГРИ -> вибір категорії
    elif call.data == "games":
        markup = types.InlineKeyboardMarkup(row_width=2)
        markup.add(
            types.InlineKeyboardButton("🤝 Кооператив", callback_data="gcat_coop"),
            types.InlineKeyboardButton("🎯 Кіберспорт", callback_data="gcat_esports")
        )
        markup.add(
            types.InlineKeyboardButton("🎉 Для вечірок", callback_data="gcat_party"),
            types.InlineKeyboardButton("🪓 Виживання", callback_data="gcat_survival")
        )
        markup.add(
            types.InlineKeyboardButton(t["btn_back_menu"], callback_data="home")
        )

        bot.edit_message_text(
            t["games_title"],
            call.message.chat.id,
            call.message.message_id,
            reply_markup=markup,
            parse_mode="HTML"
        )
        bot.answer_callback_query(call.id)
        return

    # Показ списку ігор обраної категорії
    elif call.data.startswith("gcat_"):
        cat = call.data.replace("gcat_", "")
        cat_data = GAMES.get(cat)

        items_text = "\n\n".join(f"• {game}" for game in cat_data["list"])
        text = f"<b>{cat_data['title']}:</b>\n\n{items_text}"

        markup = types.InlineKeyboardMarkup(row_width=1)
        markup.add(
            types.InlineKeyboardButton(t["rand_game_btn"], callback_data=f"rgame_{cat}"),
            types.InlineKeyboardButton(t["back_cats_btn"], callback_data="games"),
            types.InlineKeyboardButton(t["btn_back_menu"], callback_data="home")
        )

        bot.edit_message_text(
            text,
            call.message.chat.id,
            call.message.message_id,
            reply_markup=markup,
            parse_mode="HTML"
        )
        bot.answer_callback_query(call.id)
        return

    # Випадкова гра з обраної категорії
    elif call.data.startswith("rgame_"):
        cat = call.data.replace("rgame_", "")
        cat_data = GAMES.get(cat)
        chosen = random.choice(cat_data["list"])

        text = f"🎮 <b>{cat_data['title']}:</b>\n\n👉 {chosen}"

        markup = types.InlineKeyboardMarkup(row_width=1)
        markup.add(
            types.InlineKeyboardButton("🔄 Ще / Another", callback_data=f"rgame_{cat}"),
            types.InlineKeyboardButton("📋 Список / List", callback_data=f"gcat_{cat}"),
            types.InlineKeyboardButton(t["back_cats_btn"], callback_data="games")
        )

        bot.edit_message_text(
            text,
            call.message.chat.id,
            call.message.message_id,
            reply_markup=markup,
            parse_mode="HTML"
        )
        bot.answer_callback_query(call.id)
        return

    # Випадкова підказка на вечір з кнопки в меню
    elif call.data == "pick_idea":
        text = f"{t['pick_header']}{random.choice(EVENING_IDEAS)}"

    elif call.data == "profile":
        text = (
            f"<b>{t['btn_profile']}</b>\n\n"
            f"🆔 ID: <code>{call.from_user.id}</code>\n"
            f"👤 Name: {call.from_user.first_name}\n"
            f"📛 Username: @{call.from_user.username or '—'}\n"
            f"🌐 Lang: {lang.upper()}"
        )

    elif call.data == "settings":
        markup = types.InlineKeyboardMarkup()
        markup.add(types.InlineKeyboardButton(t["btn_notif"], callback_data="notifications"))
        markup.add(types.InlineKeyboardButton(t["btn_lang"], callback_data="language"))
        markup.add(types.InlineKeyboardButton(t["btn_back"], callback_data="home"))

        bot.edit_message_text(
            t["settings_title"],
            call.message.chat.id,
            call.message.message_id,
            reply_markup=markup,
            parse_mode="HTML"
        )
        bot.answer_callback_query(call.id)
        return

    # Меню вибору мови (Українська, English, Polski, Deutsch)
    elif call.data == "language":
        markup = types.InlineKeyboardMarkup(row_width=2)
        markup.add(
            types.InlineKeyboardButton("🇺🇦 Українська", callback_data="setlang_uk"),
            types.InlineKeyboardButton("🇬🇧 English", callback_data="setlang_en")
        )
        markup.add(
            types.InlineKeyboardButton("🇵🇱 Polski", callback_data="setlang_pl"),
            types.InlineKeyboardButton("🇩🇪 Deutsch", callback_data="setlang_de")
        )
        markup.add(
            types.InlineKeyboardButton(t["btn_back"], callback_data="settings")
        )

        bot.edit_message_text(
            t["lang_title"],
            call.message.chat.id,
            call.message.message_id,
            reply_markup=markup,
            parse_mode="HTML"
        )
        bot.answer_callback_query(call.id)
        return

    # Застосування обраної мови
    elif call.data.startswith("setlang_"):
        new_lang = call.data.replace("setlang_", "")
        USER_LANG[call.from_user.id] = new_lang
        t = TEXTS[new_lang]

        markup = types.InlineKeyboardMarkup()
        markup.add(types.InlineKeyboardButton(t["btn_back_menu"], callback_data="home"))

        bot.edit_message_text(
            t["lang_changed"],
            call.message.chat.id,
            call.message.message_id,
            reply_markup=markup,
            parse_mode="HTML"
        )
        bot.answer_callback_query(call.id)
        return

    elif call.data == "balance":
        text = t["balance_text"]

    elif call.data == "notifications":
        text = t["notif_text"]

    elif call.data == "help":
        text = t["help_text"]

    elif call.data == "about":
        text = t["about_text"]

    elif call.data == "home":
        bot.edit_message_text(
            t["menu_title"],
            call.message.chat.id,
            call.message.message_id,
            reply_markup=main_menu(lang),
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
            t["btn_back_menu"],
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
if __name__ == "__main__":
    print("Бот «Плейлист та Катки» запущений!")
    bot.infinity_polling()
