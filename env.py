import os
from dotenv import load_dotenv

load_dotenv()

# Port
port = int(os.getenv("PORT") or 8000)
