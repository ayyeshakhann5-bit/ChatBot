# import os
# from dotenv import load_dotenv

# load_dotenv()

# class Settings:
#     GEMINI_API_KEY = os.getenv("GEMINI_API_KEY")
#     DATABASE_URL = os.getenv("DATABASE_URL")
#     WORKDAY_API_KEY = os.getenv("WORKDAY_API_KEY")
#     WORKDAY_API_URL = os.getenv("WORKDAY_API_URL")
    
#     def validate(self):
#       required_settings={
#             "GEMINI_API_KEY": self.GEMINI_API_KEY,
#             "DATABASE_URL": self.DATABASE_URL,
#             "WORKDAY_API_KEY": self.WORKDAY_API_KEY,
#             "WORKDAY_API_URL": self.WORKDAY_API_URL,        
#       }
      
#       missing=[
#         name for name,value in required_settings.items()
#         if not value
#       ]
      
#       if missing:
#         raise RuntimeError(
#           f"Missing required environment variables:{','.join(missing)}"
#         )
      
      
    
# settings=Settings()    
# settings.validate()

from pydantic_settings import BaseSettings,SettingsConfigDict

class Settings(BaseSettings):
    GEMINI_API_KEY: str
    DATABASE_URL: str
    WORKDAY_API_KEY: str
    WORKDAY_API_URL: str
    JWT_SECRET_KEY:str
    JWT_ALGORITHM:str="HS256"
    ACCESS_TOKEN_EXPIRE_MINUTES:int=30
    
    
    model_config=SettingsConfigDict(
      env_file=".env",
      env_file_encoding="utf-8"
    )  
    
settings=Settings()    