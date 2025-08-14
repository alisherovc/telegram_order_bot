from aiogram import Bot, Dispatcher
from handlers import user_router, admin_router
import asyncio
from database import create_tables

BOT_TOKEN = "8260708678:AAElQOdcfUxhdeRz32wH1T2HPx3qiOo-0ig"
bot = Bot(token=BOT_TOKEN)

dp = Dispatcher()

async def on_startup():
    dp.include_router(user_router)
    dp.include_router(admin_router)
    create_tables()
    print("Bot ishga tushdi...")
    await dp.start_polling(bot) 



if __name__ == "__main__":
    asyncio.run(on_startup()) 
     