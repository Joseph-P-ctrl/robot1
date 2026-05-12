from pathlib import Path

from pydantic_settings import BaseSettings, SettingsConfigDict


class Settings(BaseSettings):
    model_config = SettingsConfigDict(env_file=".env", env_file_encoding="utf-8", extra="ignore")

    openai_api_key: str = ""
    assistant_default_name: str = "Flor de Maria"
    data_dir: str = "./data"
    database_url: str = "sqlite:///./data/flor_de_maria.db"
    allow_dangerous_system_actions: bool = False


settings = Settings()


PROJECT_ROOT = Path(__file__).resolve().parents[3]
DATA_PATH = (PROJECT_ROOT / settings.data_dir).resolve()
DATA_PATH.mkdir(parents=True, exist_ok=True)
PROFILES_PATH = DATA_PATH / "profiles"
PROFILES_PATH.mkdir(parents=True, exist_ok=True)
