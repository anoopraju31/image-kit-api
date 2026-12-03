import os
from dotenv import load_dotenv

load_dotenv()

# Port
PORT = int(os.getenv("PORT") or 8000)


# Database
db_url_from_env = os.getenv("DATABASE_URL")

if not db_url_from_env:
    raise RuntimeError("DATABASE_URL is not defined in your .env file.")

DATABASE_URL = db_url_from_env


# Image Kit - public key
imagekit_public_key_from_env = os.getenv("IMAGEKIT_PUBLIC_KEY")

if not imagekit_public_key_from_env:
    raise RuntimeError("IMAGEKIT_PUBLIC_KEY is not defined in your .env file.")

IMAGEKIT_PUBLIC_KEY = imagekit_public_key_from_env

# Image Kit - private key
imagekit_private_key_from_env = os.getenv("IMAGEKIT_PRIVATE_KEY")

if not imagekit_private_key_from_env:
    raise RuntimeError("IMAGEKIT_PRIVATE_KEY is not defined in your .env file.")

IMAGEKIT_PRIVATE_KEY = imagekit_private_key_from_env

# Image Kit - url
imagekit_url_from_env = os.getenv("IMAGEKIT_URL_ENDPOINT")

if not imagekit_url_from_env:
    raise RuntimeError("IMAGEKIT_URL_ENDPOINT is not defined in your .env file.")
    
IMAGEKIT_URL_ENDPOINT = imagekit_url_from_env

# AUTH
auth_secret_from_env = os.getenv("AUTH_SECRET")

if not auth_secret_from_env:
    raise RuntimeError("AUTH_SECRET is not defined in your .env file.")

AUTH_SECRET = auth_secret_from_env