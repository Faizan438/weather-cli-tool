from dotenv import load_dotenv
import os

load_dotenv()   # yeh .env file ko load karta hai

secret = os.getenv("MY_SECRET_KEY")
print("Mera secret hai:", secret)