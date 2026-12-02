import asyncio
import os
from config import BOT_TOKEN, OWNER_ID
from aiogram import Bot, Dispatcher, F
from aiogram.filters import CommandStart
from aiogram.types import (
    Message,
    InlineKeyboardMarkup,
    InlineKeyboardButton,
)
from dotenv import load_dotenv

load_dotenv()

BOT_TOKEN = os.getenv("BOT_TOKEN")
OWNER_ID = int(os.getenv("OWNER_ID", "0"))

bot = Bot(token=BOT_TOKEN)
dp = Dispatcher()


@dp.message(CommandStart())
async def start(message: Message):
    keyboard = InlineKeyboardMarkup(
        inline_keyboard=[
            [
                InlineKeyboardButton(
                    text="Посмотреть информацию",
                    callback_data="gift_info"
                )
            ]
        ]
    )

    await message.answer(
        "🎁 Telegram Gifts\n\n"
        "Здесь можно ознакомиться с добровольной "
        "передачей Telegram-подарков.",
        reply_markup=keyboard
    )


@dp.callback_query(F.data == "gift_info")
async def gift_info(callback):
    await callback.message.answer(
        "Для передачи подарка используйте "
        "официальную функцию Telegram.\n\n"
        "Получатель: GLOKER"
    )
    await callback.answer()


@dp.message(F.text.startswith("/notify"))
async def notify_owner(message: Message):
    if message.from_user.id != OWNER_ID:
        return

    await message.answer("Бот работает. Получатель настроен.")


async def main():
    await dp.start_polling(bot)


if __name__ == "__main__":
    asyncio.run(main())

