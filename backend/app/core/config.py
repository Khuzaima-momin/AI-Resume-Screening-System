from urllib.parse import quote_plus

from pydantic import EmailStr
from pydantic_settings import BaseSettings, SettingsConfigDict


class Settings(BaseSettings):

    # ==========================================
    # Application
    # ==========================================

    APP_NAME: str
    APP_VERSION: str
    DEBUG: bool

    HOST: str
    PORT: int

    # ==========================================
    # Database
    # ==========================================

    DATABASE_HOST: str
    DATABASE_PORT: int
    DATABASE_NAME: str
    DATABASE_USER: str
    DATABASE_PASSWORD: str

    # ==========================================
    # JWT
    # ==========================================

    SECRET_KEY: str
    ALGORITHM: str
    ACCESS_TOKEN_EXPIRE_MINUTES: int

    # ==========================================
    # Email (SMTP)
    # ==========================================

    MAIL_USERNAME: EmailStr
    MAIL_PASSWORD: str
    MAIL_FROM: EmailStr
    MAIL_SERVER: str
    MAIL_PORT: int
    MAIL_STARTTLS: bool = True
    MAIL_SSL_TLS: bool = False
    MAIL_FROM_NAME: str = "AI Resume Screening System"

    # ==========================================
    # Frontend URL
    # ==========================================

    FRONTEND_URL: str

    model_config = SettingsConfigDict(
        env_file=".env",
        extra="ignore"
    )

    @property
    def DATABASE_URL(self):

        password = quote_plus(self.DATABASE_PASSWORD)

        return (
            f"postgresql+psycopg2://"
            f"{self.DATABASE_USER}:{password}"
            f"@{self.DATABASE_HOST}:{self.DATABASE_PORT}"
            f"/{self.DATABASE_NAME}"
        )


settings = Settings()

# ==========================================
# DEBUG EMAIL SETTINGS
# ==========================================

print("\n" + "=" * 60)
print("EMAIL CONFIGURATION")
print("=" * 60)

print("MAIL_USERNAME :", settings.MAIL_USERNAME)

print(
    "MAIL_PASSWORD :",
    "Loaded"
    if settings.MAIL_PASSWORD
    else "EMPTY"
)

print(
    "PASSWORD LENGTH :",
    len(settings.MAIL_PASSWORD)
)

print("MAIL_FROM     :", settings.MAIL_FROM)
print("MAIL_SERVER   :", settings.MAIL_SERVER)
print("MAIL_PORT     :", settings.MAIL_PORT)
print("MAIL_STARTTLS :", settings.MAIL_STARTTLS)
print("MAIL_SSL_TLS  :", settings.MAIL_SSL_TLS)

print("=" * 60 + "\n")