from aiogram import Bot, Dispatcher
from aiogram import F
import os
from handlers import router
from dotenv import load_dotenv

load_dotenv()
bot = Bot(token=os.getenv("TOKEN"))

dp = Dispatcher()

dp.include_router(router)

async def main():
    await dp.start_polling(bot)
    
if __name__ == "__main__":
    import asyncio
    asyncio.run(main())