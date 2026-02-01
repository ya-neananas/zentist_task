import os
from dotenv import load_dotenv

load_dotenv(override=True)


class Config:
    BASIC_LOCATOR_WAIT_TIMEOUT = 5000

    BASE_URL = os.getenv("BASE_URL")
    USERNAME = os.getenv("USERNAME")
    PASSWORD = os.getenv("PASSWORD")

    if not BASE_URL:
        raise ValueError("BASE_URL is not set")