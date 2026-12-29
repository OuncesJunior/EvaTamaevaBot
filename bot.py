import os
import wgram
import time
import random

TOKEN = os.environ.get("BOT_TOKEN")

bot = wgram.start(TOKEN)

RIDDLES = [
    ("Та самая, которая воздух дует на париках и пускает водопады", "ЦбВб"),
    ("Знаешь, кто сыграл роль водопада в фильме «Человек-паук под прикрытием»?", "Ева Тамаева"),
    ("Всегда был в Испании, Франции, ... в Барселоне в будущем", "Крутой Создатель)"),
]

WHO_AM_I = "Я Тамаева Ева — крутая актриса, тиктокерша, будущий блогер, хороший друг и непослушная цбвб."

HOW_ARE_YOU = [
    "Отлично, я Ева 😊",
    "Всё супер! А у тебя?",
    "Скучаю по тебе 💜",
]

last_riddle = {}

@bot.on()
def handle(msg):
    text = (msg.text or "").strip()
    low = text.lower()

    if low in ["привет", "пр", "хай", "вассап", "васап"]:
        return "Привет, я Ева"

    if low in ["/я", "я", "/я@evatamaevabot"]:
        return "ЦБВБ"

    if low in ["/хасбик", "хасбик", "/хасбик@evatamaevabot"]:
        return "Мой брат."

    if low in ["/похвалить", "похвалить", "/похвалить@evatamaevabot"]:
        return "Рома хороший"

    if "кот" in low:
        url = f"https://cataas.com/cat?t={int(time.time() * 1000)}"
        msg.reply_photo(url, caption="Мяу! 🐱")
        return None

    if low in ["как дела", "как дела?", "как ты", "как ты?"]:
        return random.choice(HOW_ARE_YOU)

    if low in ["/help", "помощь", "что умеешь", "помоги"]:
        return (
            "Я умею:\n"
            "• здороваться — напиши «Привет»\n"
            "• говорить про Хасбика\n"
            "• хвалить Рому\n"
            "• присылать котов 🐱\n"
            "• загадывать загадки\n"
            "• говорить, кто ты\n"
            "Напиши /start, чтобы увидеть кнопки."
        )

    if low in ["/шутка", "шутка", "расскажи шутку", "загадка"]:
        riddle_text, answer = random.choice(RIDDLES)
        last_riddle[msg.chat.id] = answer
        kb = wgram.InlineKeyboard(("Кто?", "who"))
        msg.reply(riddle_text, keyboard=kb)
        return None

    if low in ["/ктоя", "кто я", "кто я?"]:
        return WHO_AM_I

    if low == "/start":
        kb = wgram.Keyboard(
            ["Я", "Хасбик", "Похвалить"],
            ["Кот", "Помощь", "Шутка", "Кто я?"]
        )
        msg.reply("Привет! Я твой бот.", keyboard=kb)
        return None

    return "Я не поняла 🤔 Напиши /start или выбери кнопку."

@bot.on_button("who")
def who_answer(cb):
    answer = last_riddle.get(cb.chat_id, "Не знаю 😅")
    cb.answer(answer)

bot.run()
