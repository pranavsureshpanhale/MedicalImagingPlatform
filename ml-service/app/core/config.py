from pydantic import ConfigDict
from pydantic_settings import BaseSettings


class Settings(BaseSettings):
    model_config = ConfigDict(
        env_file=".env",
        env_prefix="",
        protected_namespaces=("settings_",),
    )

    service_name: str = "ai-prediction-service"
    model_version: str = "covid-cnn-demo-v1"
    model_path: str | None = None
    max_history: int = 100


settings = Settings()
