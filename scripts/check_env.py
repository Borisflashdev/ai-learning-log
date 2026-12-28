import os

from dotenv import load_dotenv

load_dotenv()

key = os.getenv("ANTHROPIC_API_KEY")
print("Ključ je učitan" if key else "Ključ nije pronađen")