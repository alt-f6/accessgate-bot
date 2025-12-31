import os
from dataclasses import dataclass
from dotenv import load_dotenv

load_dotenv()

def _parse_admin_ids(raw: str) -> set[int]:
    if not raw:
        return set()
    return {int(x.strip()) for x in raw.split(",") if x.strip()} 

@dataclass(frozen=True)
class Config:
    bot_token: str
    admin_ids: set[int]
    gsheet_id: str
    google_credentials_file: str

def load_config() -> Config:
    token = os.getenv("BOT_TOKEN", "").strip()
    if not token:
        raise RuntimeError("BOT_TOKEN is empty in .env")
    
    return Config(
        bot_token=token,
        admin_ids=_parse_admin_ids(os.getenv("ADMIN_IDS", "")),
        gsheet_id=os.getenv("GSHEET_ID", "").strip(),
        google_credentials_file=os.getenv("GOOGLE_CREDENTIALS_FILE", "service_account.json").strip(),
    )