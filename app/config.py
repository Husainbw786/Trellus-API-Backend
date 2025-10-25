import os
from typing import Optional

class Settings:
    TRELLUS_BASE_URL: str = "https://api.trellus.ai"
    TRELLUS_API_KEY: Optional[str] = os.getenv("TRELLUS_API_KEY")
    
    # Request timeout in seconds
    REQUEST_TIMEOUT: int = 30
    
    # Default team ID if not provided
    DEFAULT_TEAM_ID: Optional[str] = os.getenv("DEFAULT_TEAM_ID")

settings = Settings()
