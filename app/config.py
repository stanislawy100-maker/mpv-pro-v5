from pydantic import Field
from pydantic_settings import BaseSettings, SettingsConfigDict


class Settings(BaseSettings):
    app_name: str = "MPV PRO V5"
    environment: str = "development"
    tradingview_webhook_secret: str = ""
    finnhub_api_key: str = ""
    twelve_data_api_key: str = ""
    # Project planning limit is 2%. This setting governs the legacy paper-risk
    # estimate only (realized paper P&L vs request equity). It is not a durable
    # portfolio-wide UTC start-of-day drawdown halt, does not include
    # fees/funding/unrealized P&L, and does not authorize live trading.
    # Live broker/exchange order execution remains unimplemented/disabled.
    max_daily_loss_percent: float = Field(default=2.0, gt=0, le=2.0)
    max_consecutive_losses: int = 3
    emergency_halt: bool = False
    database_url: str = "sqlite:///./mpv_pro_v5.db"
    model_config = SettingsConfigDict(env_file=".env", extra="ignore")


settings = Settings()
