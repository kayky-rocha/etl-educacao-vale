import os
from dotenv import load_dotenv
from sqlalchemy import create_engine, text

load_dotenv()

usuario = os.getenv("POSTGRES_USER")
senha = os.getenv("POSTGRES_PASSWORD")
banco = os.getenv("POSTGRES_DB")
host = os.getenv("POSTGRES_HOST")
porta = os.getenv("POSTGRES_PORT")

url = f"postgresql+psycopg2://{usuario}:{senha}@{host}:{porta}/{banco}"
engine = create_engine(url)

with engine.begin() as conn:
    conn.execute(text("CREATE TABLE IF NOT EXISTS teste(id SERIAL PRIMARY KEY, mensagem TEXT)"))
    conn.execute(text("INSERT INTO teste (mensagem) VALUES ('Ola, banco!')"))
    resultado = conn.execute(text("SELECT * FROM teste"))
    for linha in resultado:
        print(linha)