# 🦷 SmileCare AI Dental Chatbot — Setup Guide
## VS Code + Python 3.14 + OpenRouter API

---

## 📁 Project Structure

```
dental_chatbot/
├── backend/
│   ├── app.py              ← Flask API server
│   └── requirements.txt    ← Python dependencies
└── frontend/
    └── index.html          ← Chat UI (open in browser)
```

---

## STEP 1 — VS Code Setup

1. Download & install **VS Code**: https://code.visualstudio.com
2. Install **Python 3.14**: https://python.org/downloads
3. Open VS Code → `File → Open Folder` → select `dental_chatbot` folder
4. Install VS Code extensions:
   - Python (Microsoft)
   - Prettier (optional)

---

## STEP 2 — OpenRouter API Key Lena

1. Jayen: https://openrouter.ai
2. Sign Up / Login karen
3. **Dashboard → Keys → Create Key**
4. Key copy karen (shuru hoti hai `sk-or-...`)
5. `backend/app.py` mein line 12 pe paste karen:
   ```python
   OPENROUTER_API_KEY = "sk-or-xxxxxxxxxxxx"
   ```

**Free Models (cost $0):**
- `mistralai/mistral-7b-instruct` ← default (recommended)
- `google/gemma-3-4b-it:free`
- `meta-llama/llama-3.1-8b-instruct:free`

---

## STEP 3 — Python Dependencies Install

VS Code mein **Terminal → New Terminal** open karen, phir:

```bash
# backend folder mein jayen
cd backend

# Virtual environment banayein (recommended)
python -m venv venv

# Activate karen
# Windows:
venv\Scripts\activate
# Mac/Linux:
source venv/bin/activate

# Dependencies install karen
pip install -r requirements.txt
```

---

## STEP 4 — Backend Chalayein

```bash
# backend folder mein (venv active hona chahiye)
python app.py
```

Aapko yeh dikhega:
```
==================================================
  SmileCare Dental Chatbot Backend
  Running on http://localhost:5000
==================================================
```

---

## STEP 5 — Frontend Open Karen

1. `frontend/index.html` file par **right-click** karen
2. **"Open with Live Server"** select karen
   (Ya simply browser mein drag & drop karen)

---

## STEP 6 — Test Karen! ✅

Chatbot mein yeh type karen:
- "I want to book an appointment"
- "What services do you offer?"
- "مجھے دانت کا درد ہے" (Urdu works too!)
- Click "Check Available Slots" button

---

## 🔧 API Endpoints

| Endpoint | Method | Description |
|----------|--------|-------------|
| `/api/chat` | POST | AI chat response |
| `/api/slots` | GET | Available time slots |
| `/api/book` | POST | Book appointment |
| `/api/clinic-info` | GET | Clinic details |
| `/api/reminder` | POST | Send reminder |

---

## 💡 Customization Tips

### Clinic Info Change Karen (app.py)
```python
CLINIC_INFO = {
    "name": "Apni Clinic Ka Naam",
    "address": "Apna Address",
    "phone": "Apna Phone",
    ...
}
```

### Token Limit Adjust Karen
```python
"max_tokens": 250,   # Response lambi ya choti karen
```

### Model Change Karen
```python
MODEL = "google/gemma-3-4b-it:free"  # Free alternative
```

---

## ❗ Common Errors & Fix

| Error | Fix |
|-------|-----|
| `ModuleNotFoundError: flask` | Run: `pip install flask flask-cors requests` |
| `Connection refused` | Make sure `python app.py` is running |
| `401 Unauthorized` | Check your OpenRouter API key |
| `CORS error` | flask-cors already installed — restart server |

---

## 🚀 Production Deploy (Later)

- Backend: **Railway.app** ya **Render.com** (free)
- Frontend: **Vercel** ya **Netlify** (free)
- Database: **SQLite** (local) ya **Supabase** (cloud)

---

**Made with ❤️ for SmileCare Dental Clinic**
