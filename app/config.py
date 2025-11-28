import os
from dataclasses import dataclass
from dotenv import load_dotenv

load_dotenv()

@dataclass
class Config:
    tg_token: str
    notion_token: str
    database_id: str
    imgbb_key: str
    admin_id: int

def load_config() -> Config:
    return Config(
        tg_token=os.getenv("TG_TOKEN"),
        notion_token=os.getenv("NOTION_TOKEN"),
        database_id=os.getenv("DATABASE_ID"),
        imgbb_key=os.getenv("IMGBB_KEY"),
        admin_id=int(os.getenv("ADMIN_ID", 0))
    )