import os


def get_database_url() -> str:
    # Беремо параметри зі змінних середовища; дефолти підходять для локального запуску поза мережею Docker
    user = os.getenv("POSTGRES_USER", "app_user")
    password = os.getenv("POSTGRES_PASSWORD", "app_password")
    host = os.getenv("POSTGRES_HOST", "localhost")
    port = os.getenv("POSTGRES_PORT", "5432")
    db = os.getenv("POSTGRES_DB", "app_db")
    return f"postgresql+psycopg2://{user}:{password}@{host}:{port}/{db}"