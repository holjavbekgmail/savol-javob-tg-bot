import asyncio, random
from aiogram import Bot, Dispatcher, types
from aiogram.filters import Command
from aiogram.types import ReplyKeyboardMarkup, KeyboardButton

TOKEN = ""

bot = Bot(token=TOKEN)
dp = Dispatcher()


questions = [
    ["Yer Quyosh atrofida to‘liq bir marta aylanishi qancha vaqt oladi?",
     "A) 1 yil", "B) 7 kun", "C) 1 oy", "D) 24 soat"],

    ["Qaysi davlat poytaxti — Tokio?",
     "A) Yaponiya", "B) Janubiy Koreya", "C) Xitoy", "D) Tailand"],

    ["Kompyuterda ma’lumotlarni vaqtinchalik saqlovchi xotira turi qaysi?",
     "A) RAM", "B) SSD", "C) HDD", "D) ROM"],

    ["“Romeo va Juletta” asari muallifi kim?",
     "A) Uilyam Shekspir", "B) Mark Tven", "C) Lev Tolstoy", "D) Ernest Xeminguey"],
]

@dp.message(Command("start"))
async def start_handler(message: types.Message):
    await message.answer("Savol-javob boshlash ushun /question komandasini jo'nating")


@dp.message(Command("question"))
async def question_handler(message: types.Message):
    random_number = random.randint(0,3)
    keyboard = ReplyKeyboardMarkup(
        keyboard=[
            [KeyboardButton(text=questions[random_number][1]), KeyboardButton(text=questions[random_number][2])],
            [KeyboardButton(text=questions[random_number][3]), KeyboardButton(text=questions[random_number][4])],
        ],
        resize_keyboard=True
    )
    await message.answer(questions[random_number][0],reply_markup=keyboard)

@dp.message()
async def answer_check(message: types.Message, ):
    right_answers = []
    for i in range(0, 4):
        right_answers.append(questions[i][1])

    if message.text in right_answers:
        await message.answer("✅ To‘g‘ri!")
    else:
        await message.answer("❌ Xato\nqaytadan urinib ko‘ring")


async def main() -> None:
    await dp.start_polling(bot)

if __name__ == "__main__":
    asyncio.run(main())
