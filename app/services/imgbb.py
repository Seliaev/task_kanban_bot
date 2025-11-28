import aiohttp
from typing import Optional

async def upload_to_imgbb(file_bytes: bytes, api_key: str) -> Optional[str]:
    """
    Загружает изображение на хостинг ImgBB.

    Args:
        file_bytes: Байты изображения.
        api_key: API ключ ImgBB.

    Returns:
        URL загруженного изображения или None в случае ошибки.
    """
    url = "https://api.imgbb.com/1/upload"
    data = aiohttp.FormData()
    data.add_field('key', api_key)
    data.add_field('image', file_bytes)
    data.add_field('expiration', '0')  # Хранить вечно

    async with aiohttp.ClientSession() as session:
        try:
            async with session.post(url, data=data) as response:
                result = await response.json()
                if result.get("success"):
                    return result["data"]["url"]
                return None
        except Exception as e:
            print(f"ImgBB Upload Error: {e}")
            return None