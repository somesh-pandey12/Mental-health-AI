# VS Code me locally kaise chalayein

## Install karo
- VS Code (Python extension ke saath)
- Python 3.11 ya 3.12 (Windows par "Add to PATH" tick karo)
- Node.js 22 LTS
- Internet: pehli baar packages aur AI models download honge (kai GB space rakho)
- MySQL optional hai (default SQLite)

## Terminal 1: backend
Project folder VS Code me kholo, phir Terminal > New Terminal.

Windows (PowerShell):

    copy .env.example .env
    cd backend
    py -m venv mindfulai-env
    mindfulai-env\Scripts\python -m pip install -r requirements.txt
    mindfulai-env\Scripts\python -m uvicorn main:app --port 8000

Mac / Linux:

    cp .env.example .env
    cd backend
    python3 -m venv mindfulai-env
    mindfulai-env/bin/python -m pip install -r requirements.txt
    mindfulai-env/bin/python -m uvicorn main:app --port 8000

## Terminal 2: frontend

    cd frontend
    copy .env.local.example .env.local     (Mac/Linux: cp)
    npm ci
    npm run dev

App: http://localhost:3000  |  API docs: http://localhost:8000/api/docs

Agli baar sirf uvicorn wali command aur `npm run dev` chalani hai.

## .env me kya bharna hai
- JWT_SECRET_KEY: koi lambi random string (zaroori)
- MYSQL_URL: SQLite wali line chalegi; MySQL ho to pehle `mindful_ai` database banao
- OTP_DEBUG: OTP login locally test karna ho to true (OTP backend terminal me dikhega)
- Baaki optional: GROQ (cloud AI), ElevenLabs (voice), SMTP (email OTP), Twilio (SMS OTP), MongoDB
