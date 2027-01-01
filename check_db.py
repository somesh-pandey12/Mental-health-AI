"""Check the MySQL connection configured in MYSQL_URL."""
import asyncio
import os
import sys
from pathlib import Path

from dotenv import load_dotenv
from sqlalchemy.engine import make_url
from sqlalchemy.ext.asyncio import create_async_engine

ROOT = Path(__file__).resolve().parent


async def check_mysql() -> bool:
    # Variables already set in the shell take priority over both files
    load_dotenv(ROOT / "backend" / ".env")
    load_dotenv(ROOT / ".env")
    mysql_url = os.getenv("MYSQL_URL")
    if not mysql_url:
        print("❌ MYSQL_URL is not set. Add it to .env (see .env.example).")
        return False

    engine = None
    try:
        safe = make_url(mysql_url).render_as_string(hide_password=True)
        print(f"Attempting to connect to: {safe}")
        engine = create_async_engine(mysql_url)
        async with engine.connect():
            print("✅ MySQL Connection Successful!")
            return True
    except Exception as e:
        print(f"❌ MySQL Connection Failed: {e}")
        return False
    finally:
        if engine:
            await engine.dispose()


if __name__ == "__main__":
    sys.exit(0 if asyncio.run(check_mysql()) else 1)
