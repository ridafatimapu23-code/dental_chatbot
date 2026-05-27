from flask import Flask, request, jsonify, send_from_directory
from flask_cors import CORS
import requests
import os
from datetime import datetime
import random
import webbrowser

app = Flask(__name__, static_folder='.')
CORS(app)

OPENROUTER_API_KEY = "your api key here"
OPENROUTER_URL = "https://openrouter.ai/api/v1/chat/completions"
MODEL = "openai/gpt-4o-mini"

CLINIC_INFO = {
    "name": "SmileCare Dental Clinic",
    "address": "123 Health Street, Lahore, Pakistan",
    "phone": "+92-300-1234567",
    "email": "info@smilecare.pk",
    "services": [
        "Teeth Cleaning & Scaling","Teeth Whitening","Dental Fillings",
        "Root Canal Treatment","Dental Implants","Braces & Orthodontics",
        "Tooth Extraction","Pediatric Dentistry","Emergency Dental Care","Dental X-Rays"
    ],
    "doctors": [
        {"name": "Dr. Ayesha Khan", "specialty": "General & Cosmetic Dentistry"},
        {"name": "Dr. Usman Ali", "specialty": "Orthodontics & Braces"},
        {"name": "Dr. Sara Malik", "specialty": "Pediatric Dentistry"}
    ]
}

def get_available_slots():
    times = ["9:00 AM","10:00 AM","11:00 AM","12:00 PM","2:00 PM","3:00 PM","4:00 PM","5:00 PM","6:00 PM"]
    return [{"time": t, "available": random.choice([True,True,True,False])} for t in times]

def build_system_prompt():
    return f"""You are Denta, a friendly AI receptionist for {CLINIC_INFO['name']}.
CLINIC: {CLINIC_INFO['address']} | {CLINIC_INFO['phone']} | Mon-Fri 9AM-7PM, Sat 10AM-5PM, Sun Closed
SERVICES: {', '.join(CLINIC_INFO['services'])}
DOCTORS: Dr. Ayesha Khan (General/Cosmetic), Dr. Usman Ali (Orthodontics), Dr. Sara Malik (Pediatric)
TASKS: Answer FAQs, help book appointments (collect Name/Phone/Date/Time/Service one by one), check slots, handle emergencies.
RULES: Same language as patient (Urdu/English). Concise under 100 words. No medical advice. For emergencies give phone immediately.
FORMAT: Plain text only. No markdown."""

@app.route('/')
def serve_frontend():
    return send_from_directory('.', 'index.html')

@app.route('/api/chat', methods=['POST'])
def chat():
    try:
        data = request.json
        user_message = data.get('message', '').strip()
        conversation_history = data.get('history', [])
        session_id = data.get('session_id', 'default')

        if not user_message:
            return jsonify({"error": "Message is empty"}), 400

        messages = [{"role": "system", "content": build_system_prompt()}]
        for msg in conversation_history[-10:]:
            messages.append(msg)
        messages.append({"role": "user", "content": user_message})

        headers = {
            "Authorization": f"Bearer {OPENROUTER_API_KEY}",
            "Content-Type": "application/json",
            "HTTP-Referer": "http://localhost:5000",
            "X-Title": "SmileCare Dental Chatbot"
        }
        payload = {"model": MODEL, "messages": messages, "max_tokens": 250, "temperature": 0.7}

        print(f"\n[REQUEST] User: {user_message[:80]}")
        response = requests.post(OPENROUTER_URL, headers=headers, json=payload, timeout=30)
        print(f"[OPENROUTER] Status: {response.status_code}")
        print(f"[OPENROUTER] Body: {response.text[:500]}")

        if not response.ok:
            try:
                err = response.json().get('error', {}).get('message', response.text)
            except:
                err = response.text
            return jsonify({"error": f"OpenRouter: {err}"}), 500

        result = response.json()
        ai_reply = result['choices'][0]['message']['content'].strip()
        tokens_used = result.get('usage', {}).get('total_tokens', 0)
        print(f"[REPLY] {ai_reply[:100]} | Tokens: {tokens_used}")

        booking_keywords = ['book','appointment','schedule','reserve','بک','اپوائنٹمنٹ','ملاقات']
        is_booking = any(kw in user_message.lower() for kw in booking_keywords)

        return jsonify({"reply": ai_reply, "tokens_used": tokens_used, "is_booking_flow": is_booking, "session_id": session_id})

    except requests.exceptions.Timeout:
        print("[ERROR] Timeout")
        return jsonify({"error": "Request timed out."}), 504
    except Exception as e:
        print(f"[ERROR] {e}")
        return jsonify({"error": str(e)}), 500

@app.route('/api/slots', methods=['GET'])
def get_slots():
    return jsonify({"date": datetime.now().strftime('%Y-%m-%d'), "slots": get_available_slots(), "clinic": CLINIC_INFO['name']})

@app.route('/api/book', methods=['POST'])
def book_appointment():
    try:
        data = request.json
        for field in ['name','phone','date','time','service']:
            if not data.get(field):
                return jsonify({"error": f"Missing: {field}"}), 400
        booking_id = f"SC{random.randint(10000,99999)}"
        return jsonify({"success": True, "message": f"Confirmed! ID: {booking_id}", "booking": {**data, "booking_id": booking_id, "status": "Confirmed"}})
    except Exception as e:
        return jsonify({"error": str(e)}), 500

@app.route('/api/clinic-info', methods=['GET'])
def clinic_info():
    return jsonify(CLINIC_INFO)

@app.route('/api/reminder', methods=['POST'])
def send_reminder():
    data = request.json
    return jsonify({"success": True, "message": f"Reminder sent to {data.get('phone','patient')}"})

if __name__ == '__main__':
    print("="*50)
    print("  SmileCare Dental Chatbot")
    print("  http://localhost:5000")
    print("="*50)
    webbrowser.open('http://localhost:5000')
    app.run(debug=True, port=5000)