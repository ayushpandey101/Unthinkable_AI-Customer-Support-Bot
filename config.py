import os
from dotenv import load_dotenv

load_dotenv()

class Config:
    # AI Configuration
    GEMINI_API_KEY = os.getenv('GEMINI_API_KEY')
    
    # Database Configuration
    MAX_CONTEXT_MESSAGES = 10
    DATABASE_NAME = 'customer_support.db'