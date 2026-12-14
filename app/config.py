from dotenv import load_dotenv
import os

load_dotenv()

class Settings:

    AI_PROVIDER = os.getenv("AI_PROVIDER")

    GROQ_API_KEY = os.getenv("GROQ_API_KEY")
    OPENAI_API_KEY = os.getenv("OPENAI_API_KEY")

    WHATSAPP_PROVIDER = os.getenv("WHATSAPP_PROVIDER")

    COMPANY_NAME = os.getenv("COMPANY_NAME")

    # WhatsApp Cloud API
    WHATSAPP_TOKEN = os.getenv("WHATSAPP_TOKEN")
    PHONE_NUMBER_ID = os.getenv("PHONE_NUMBER_ID")
    VERIFY_TOKEN = os.getenv("VERIFY_TOKEN")


settings = Settings()