import os
from dotenv import load_dotenv

load_dotenv()

# Port
port = int(os.getenv("PORT") or 8000)


# Database
db_url_from_env = os.getenv("DATABASE_URL")

if not db_url_from_env:
    raise RuntimeError("DATABASE_URL is not defined in your .env file.")

DATABASE_URL = db_url_from_env