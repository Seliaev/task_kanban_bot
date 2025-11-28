import asyncio
import logging
from aiogram import Bot, Dispatcher, types, F
from aiogram.filters import Command
from notion_client import AsyncClient

# Импорт наших модулей
from app.config import load_config
from app.services.parser import parse_report
from app.services.imgbb import upload_to_imgbb
from app.services.notion import create_notion_page

# Загрузка конфигурации
config = load_config()

# Инициализация
bot = Bot(token=config.tg_token)
dp = Dispatcher()
notion = AsyncClient(auth=config.notion_token)

logging.basicConfig(level=logging.INFO)


@dp.message(Command("start"))
async def cmd_start(message: types.Message):
    if message.from_user.id != config.admin_id:
        return
    await message.answer("Бот Prima Service готов к работе!")


@dp.message(F.text | F.photo)
async def handle_message(message: types.Message):
    # Проверка прав доступа
    if message.from_user.id != config.admin_id:
        return

    status_msg = await message.reply("⏳ Обрабатываю заявку...")

    # 1. Получение текста (из сообщения или подписи)
    text_content = message.text or message.caption
    if not text_content:
        await status_msg.edit_text("❌ Ошибка: Пришлите текст или фото с описанием.")
        return

    # 2. Обработка фото (если есть)
    image_url = None
    if message.photo:
        await status_msg.edit_text("📸 Загружаю фото на сервер...")
        try:
            photo = message.photo[-1]  # Берем лучшее качество
            file_io = await bot.download(photo)
            image_url = await upload_to_imgbb(file_io.read(), config.imgbb_key)

            if not image_url:
                await message.answer("⚠️ Не удалось загрузить фото, создаю тикет без него.")
        except Exception as e:
            logging.error(f"Upload error: {e}")

    # 3. Парсинг и сохранение в Notion
    await status_msg.edit_text("📝 Записываю в базу знаний...")

    report_data = parse_report(text_content)
    page_url = await create_notion_page(
        client=notion,
        database_id=config.database_id,
        data=report_data,
        original_text=text_content,
        image_url=image_url
    )

    if page_url:
        await status_msg.edit_text(
            f"✅ **Тикет создан!**\n\n"
            f"⚙️ **Machine:** {report_data['machine']}\n"
            f"🚨 **Alarm:** {report_data['alarm']}\n"
            f"❗️ **Problem:** {report_data['problem']}\n"
            f"🔗 [Открыть в Notion]({page_url})",
            parse_mode="Markdown"
        )
    else:
        await status_msg.edit_text("❌ Ошибка при создании в Notion. Проверьте логи.")


async def main():
    try:
        await dp.start_polling(bot)
    finally:
        await bot.session.close()


if __name__ == "__main__":
    asyncio.run(main())