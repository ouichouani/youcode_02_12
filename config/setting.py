import os
from dotenv import load_dotenv 
from sqlalchemy import URL

class Setting_Class : 
    load_dotenv()

    JWT_HASH_ALGORITHM :str = os.getenv("JWT_HASH_ALGORITHM")
    JWT_SECRET_KEY :str = os.getenv("JWT_SECRET_KEY")
    JWT_EXPIRE_MINUTES : int = 30

    DATABASE_NAME :str = os.getenv("DATABASE_NAME")
    DATABASE_PORT :int = os.getenv("DATABASE_PORT")
    DATABASE_USERNAME :str = os.getenv("DATABASE_USERNAME")
    DATABASE_PASSWORD :str = os.getenv("DATABASE_PASSWORD")
    DATABASE_HOST  :str = os.getenv("DATABASE_HOST")

    @property
    def DATABASE_URL(self) -> URL:
        return URL.create(
            drivername="postgresql+psycopg",
            username=self.DATABASE_USERNAME,
            password=self.DATABASE_PASSWORD,
            host=self.DATABASE_HOST,
            port=self.DATABASE_PORT,
            database=self.DATABASE_NAME,
        )

Setting = Setting_Class()