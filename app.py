from flask import Flask, request
from datetime import datetime
import requests

app = Flask(__name__)

# ⚠️ Replace with your actual token
TOKEN = "your_access_token_here"
PHONE_ID = "974956949042650"
VERIFY_TOKEN = "medibot123"

def get_time_greeting():
    hour = datetime.now().hour
    if hour < 12:
        return "Good Morning 🌅"
    elif hour < 17:
        return "Good Afternoon ☀️"
    else:
        return "Good Evening 🌙"

def get_reply(msg):
    msg = msg.lower()
    greet = get_time_greeting()

    if any(w in msg for w in ["hi", "hey", "hello", "hii", "helo", "start", "help"]):
        return (
            f"👋 {greet}! Welcome to *S20 Medibot* 💊\n\n"
            "I'm Medi, your personal AI health assistant! 🤖\n"
            "I'm here to help you 24/7 with health queries! 🌟\n\n"
            "━━━━━━━━━━━━━━━━\n"
            "🏥 *What I can help with:*\n"
            "━━━━━━━━━━━━━━━━\n\n"
            "🌡 Fever & Temperature\n"
            "🤕 Headache & Migraine\n"
            "🤧 Cold, Cough & Sneezing\n"
            "🤢 Stomach Issues & Nausea\n"
            "💪 Body Pain & Muscle Ache\n"
            "😴 Stress, Anxiety & Sleep\n"
            "🩸 Diabetes & Blood Sugar\n"
            "❤️ Blood Pressure\n"
            "🌿 Allergies & Skin Issues\n\n"
            "━━━━━━━━━━━━━━━━\n"
            "💬 *Just tell me your symptoms like:*\n"
            "➡️ I have fever\n"
            "➡️ I have headache\n"
            "➡️ I have cold\n\n"
            "I'm always here for you! 😊❤️\n\n"
            "⚠️ _I provide general health info only._\n"
            "_Always consult a doctor for serious issues!_"
        )

    elif any(w in msg for w in ["thank", "thanks", "thanku", "thank you"]):
        return (
            "😊 You're welcome! Stay healthy and take care! 💪\n\n"
            "Remember:\n"
            "💧 Drink plenty of water\n"
            "🥗 Eat healthy food\n"
            "🏃 Exercise daily\n"
            "😴 Sleep 7-8 hours\n\n"
            "Feel free to message me anytime! 🌟\n"
            "Type *Hi* to see all options again! 👋"
        )

    elif any(w in msg for w in ["bye", "goodbye", "see you", "cya"]):
        return (
            "👋 Goodbye! Take care of yourself! 💊\n\n"
            "Stay healthy, stay happy! 😊🌟\n"
            "I'm always here whenever you need me!\n\n"
            "⚠️ _Remember to consult a doctor for serious issues!_"
        )

    elif any(w in msg for w in ["fever", "temperature", "hot", "chills"]):
        return (
            f"🌡️ {greet}!\n\n"
            "*Fever Remedies:*\n"
            "━━━━━━━━━━━━━━━━\n"
            "💊 Paracetamol 500mg every 6 hours\n"
            "💧 Drink plenty of water & fluids\n"
            "🛏️ Take proper rest\n"
            "🧊 Use a cold compress on forehead\n"
            "👕 Wear light clothing\n\n"
            "⚠️ *See a doctor immediately if:*\n"
            "• Temperature above 103°F / 39.4°C\n"
            "• Fever lasts more than 3 days\n"
            "• Difficulty breathing\n\n"
            "_I'm not a doctor. Please consult one for serious issues!_ 🏥"
        )

    elif any(w in msg for w in ["headache", "head pain", "migraine", "head ache"]):
        return (
            f"🤕 {greet}!\n\n"
            "*Headache Remedies:*\n"
            "━━━━━━━━━━━━━━━━\n"
            "💊 Paracetamol or Ibuprofen\n"
            "💧 Drink water — dehydration causes headaches!\n"
            "😴 Rest in a dark, quiet room\n"
            "🧊 Apply cold/warm compress\n"
            "📵 Reduce screen time\n"
            "🧘 Try deep breathing exercises\n\n"
            "⚠️ *See a doctor immediately if:*\n"
            "• Sudden severe headache\n"
            "• Headache with fever & stiff neck\n"
            "• Headache after head injury\n\n"
            "_I'm not a doctor. Please consult one for serious issues!_ 🏥"
        )

    elif any(w in msg for w in ["cold", "cough", "sneezing", "runny", "sore throat", "throat"]):
        return (
            f"🤧 {greet}!\n\n"
            "*Cold & Cough Remedies:*\n"
            "━━━━━━━━━━━━━━━━\n"
            "💊 Cetirizine for cold & sneezing\n"
            "🍯 Honey + ginger + warm water for cough\n"
            "☕ Drink warm fluids — tea, soup, broth\n"
            "🧂 Gargle with warm salt water\n"
            "😴 Rest well and sleep properly\n"
            "💧 Stay hydrated throughout the day\n\n"
            "⚠️ *See a doctor immediately if:*\n"
            "• Symptoms last more than 7 days\n"
            "• High fever with cold\n"
            "• Difficulty breathing\n\n"
            "_I'm not a doctor. Please consult one for serious issues!_ 🏥"
        )

    elif any(w in msg for w in ["stomach", "nausea", "vomit", "acidity", "gas", "diarrhea", "loose motion", "stomach pain"]):
        return (
            f"🤢 {greet}!\n\n"
            "*Stomach Issue Remedies:*\n"
            "━━━━━━━━━━━━━━━━\n"
            "💊 Antacid for acidity & gas\n"
            "💊 ORS powder for vomiting & diarrhea\n"
            "🍚 Eat light food — rice, curd, banana\n"
            "💧 Stay hydrated — sip water slowly\n"
            "🚫 Avoid spicy, oily & heavy food\n"
            "😴 Rest and avoid stress\n\n"
            "⚠️ *See a doctor immediately if:*\n"
            "• Severe stomach pain\n"
            "• Blood in stool or vomit\n"
            "• Symptoms over 2 days\n\n"
            "_I'm not a doctor. Please consult one for serious issues!_ 🏥"
        )

    elif any(w in msg for w in ["body pain", "muscle", "joint", "back pain", "leg pain", "pain"]):
        return (
            f"💪 {greet}!\n\n"
            "*Body Pain Remedies:*\n"
            "━━━━━━━━━━━━━━━━\n"
            "💊 Ibuprofen 400mg for pain relief\n"
            "🛁 Warm water bath or hot compress\n"
            "🧘 Light stretching and gentle movement\n"
            "😴 Proper rest is very important\n"
            "💆 Gentle massage on affected area\n\n"
            "⚠️ *See a doctor immediately if:*\n"
            "• Pain is severe or unbearable\n"
            "• Pain persists over 3 days\n"
            "• Swelling or redness in joints\n\n"
            "_I'm not a doctor. Please consult one for serious issues!_ 🏥"
        )

    elif any(w in msg for w in ["stress", "anxiety", "sleep", "insomnia", "tired", "depression", "sad", "mental"]):
        return (
            f"😴 {greet}!\n\n"
            "*Stress & Sleep Remedies:*\n"
            "━━━━━━━━━━━━━━━━\n"
            "🧘 Practice meditation — 10 mins daily\n"
            "📵 No screens 1 hour before bed\n"
            "🍵 Chamomile or ashwagandha tea\n"
            "🚶 Walk outside for 20-30 mins daily\n"
            "📝 Write down your worries in a journal\n"
            "👥 Talk to a friend or loved one\n"
            "😴 Maintain a fixed sleep schedule\n\n"
            "⚠️ *Please see a doctor if:*\n"
            "• Feeling hopeless or very low\n"
            "• Not able to sleep for days\n"
            "• Anxiety affecting daily life\n\n"
            "_Your mental health matters! 💚_\n"
            "_I'm not a doctor. Please consult one for serious issues!_ 🏥"
        )

    elif any(w in msg for w in ["diabetes", "sugar", "blood sugar"]):
        return (
            f"🩸 {greet}!\n\n"
            "*Diabetes Management Tips:*\n"
            "━━━━━━━━━━━━━━━━\n"
            "🥗 Avoid sugary & processed foods\n"
            "🚶 Exercise daily for 30 minutes\n"
            "💊 Take prescribed medicines on time\n"
            "🩺 Monitor blood sugar regularly\n"
            "💧 Stay well hydrated\n"
            "🥦 Eat more vegetables & fiber\n\n"
            "⚠️ *See a doctor immediately if:*\n"
            "• Very high or low blood sugar\n"
            "• Blurred vision or dizziness\n"
            "• Numbness in hands or feet\n\n"
            "_Always consult your doctor for diabetes management!_ 🏥"
        )

    elif any(w in msg for w in ["bp", "blood pressure", "hypertension", "pressure"]):
        return (
            f"❤️ {greet}!\n\n"
            "*Blood Pressure Tips:*\n"
            "━━━━━━━━━━━━━━━━\n"
            "🧂 Reduce salt intake significantly\n"
            "🚶 Walk daily for 30 minutes\n"
            "😌 Manage stress through meditation\n"
            "🚫 Avoid smoking & alcohol\n"
            "💊 Take prescribed medicines regularly\n"
            "🥗 Eat potassium-rich foods — banana, spinach\n\n"
            "⚠️ *See a doctor immediately if:*\n"
            "• Severe headache with high BP\n"
            "• Chest pain or shortness of breath\n"
            "• BP above 180/120\n\n"
            "_Always consult your doctor for BP management!_ 🏥"
        )

    elif any(w in msg for w in ["allergy", "rash", "skin", "itching", "itch"]):
        return (
            f"🌿 {greet}!\n\n"
            "*Allergy & Skin Remedies:*\n"
            "━━━━━━━━━━━━━━━━\n"
            "💊 Cetirizine for allergic reactions\n"
            "🧴 Calamine lotion for rashes & itching\n"
            "💧 Keep skin moisturized\n"
            "🚫 Avoid known allergens\n"
            "🧼 Use mild, fragrance-free soap\n"
            "👕 Wear loose cotton clothing\n\n"
            "⚠️ *See a doctor immediately if:*\n"
            "• Rash spreads rapidly\n"
            "• Difficulty breathing\n"
            "• Severe swelling of face or throat\n\n"
            "_I'm not a doctor. Please consult one for serious issues!_ 🏥"
        )

    else:
        return (
            f"🤔 {greet}!\n\n"
            "I didn't quite understand that! 😊\n\n"
            "━━━━━━━━━━━━━━━━\n"
            "💬 *Try typing something like:*\n"
            "━━━━━━━━━━━━━━━━\n"
            "➡️ I have fever\n"
            "➡️ I have headache\n"
            "➡️ I have cold\n"
            "➡️ I have stomach pain\n"
            "➡️ I have body pain\n"
            "➡️ I have stress\n\n"
            "Or type *Hi* to see all options! 👋\n\n"
            "⚠️ _I provide general health info only._\n"
            "_Always consult a doctor for serious issues!_ 🏥"
        )

def send_message(to, text):
    url = f"https://graph.facebook.com/v18.0/{PHONE_ID}/messages"
    headers = {
        "Authorization": f"Bearer {TOKEN}",
        "Content-Type": "application/json"
    }
    data = {
        "messaging_product": "whatsapp",
        "to": to,
        "type": "text",
        "text": {"body": text}
    }
    requests.post(url, headers=headers, json=data)

@app.route("/webhook", methods=["GET"])
def verify():
    if request.args.get("hub.verify_token") == VERIFY_TOKEN:
        return request.args.get("hub.challenge")
    return "Error", 403

@app.route("/webhook", methods=["POST"])
def webhook():
    data = request.json
    try:
        msg = data["entry"][0]["changes"][0]["value"]["messages"][0]
        text = msg["text"]["body"]
        sender = msg["from"]
        reply = get_reply(text)
        send_message(sender, reply)
    except:
        pass
    return "OK", 200

if __name__ == "__main__":
    app.run(port=5000, debug=True)