import logging
from datetime import datetime
from typing import Dict, Optional, Any
from notion_client import AsyncClient


async def create_notion_page(
        client: AsyncClient,
        database_id: str,
        data: Dict[str, str],
        original_text: str,
        image_url: Optional[str] = None
) -> Optional[str]:
    """
    Создает новую страницу в базе данных Notion.

    Args:
        client: Инициализированный клиент Notion.
        database_id: ID базы данных.
        data: Словарь с данными тикета (machine, alarm, etc.).
        original_text: Исходный текст сообщения.
        image_url: Ссылка на изображение (опционально).

    Returns:
        URL созданной страницы или None при ошибке.
    """
    try:
        # Формирование блоков контента (тело страницы)
        blocks: list[dict[str, Any]] = [
            {"object": "block", "type": "heading_2",
             "heading_2": {"rich_text": [{"text": {"content": "Problem Description"}}]}},
            {"object": "block", "type": "paragraph",
             "paragraph": {"rich_text": [{"text": {"content": f"Problem: {data['problem']}"}}]}},
            {"object": "block", "type": "heading_3",
             "heading_3": {"rich_text": [{"text": {"content": "Already Checked"}}]}},
            {"object": "block", "type": "paragraph", "paragraph": {
                "rich_text": [{"text": {"content": data['checked'] if data['checked'] else "Nothing reported"}}]}},
            {"object": "block", "type": "divider", "divider": {}},
            {"object": "block", "type": "paragraph",
             "paragraph": {"rich_text": [{"text": {"content": f"Original Request:\n{original_text}"}}]}}
        ]

        if image_url:
            blocks.append({
                "object": "block",
                "type": "image",
                "image": {"type": "external", "external": {"url": image_url}}
            })

        icon_url = "https://img.icons8.com/ios-filled/50/000000/factory.png"

        # Свойства (Properties)
        properties = {
            "Ticket Name": {"title": [{"text": {"content": data['problem']}}]},
            "Alarm (and description)": {"rich_text": [{"text": {"content": data['alarm']}}]},
            "Solution & Training Notes": {"rich_text": [{"text": {"content": data['checked']}}]},
            "Status": {"select": {"name": "🆕 New"}},
            "Level": {"select": {"name": data['severity']}},
            "Machine Module": {"select": {"name": data['machine']}},
            "Date Reported": {"date": {"start": datetime.now().isoformat()}},
        }

        if image_url:
            properties["Picture"] = {
                "files": [
                    {
                        "type": "external",
                        "name": "Report_Image.jpg",
                        "external": {"url": image_url}
                    }
                ]
            }

        response = await client.pages.create(
            parent={"database_id": database_id},
            icon={"type": "external", "external": {"url": icon_url}},
            properties=properties,
            children=blocks
        )
        return response["url"]

    except Exception as e:
        logging.error(f"Notion API Error: {e}")
        return None