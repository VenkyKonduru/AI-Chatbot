from flask import Flask, render_template, request, jsonify, session
from groq import Groq
import os
import uuid
from dotenv import load_dotenv

load_dotenv()

app = Flask(__name__)
app.secret_key = os.urandom(24)

# ─── Configure Groq API ─────────────────────────────────────────────────────
GROQ_API_KEY = os.environ.get("GROQ_API_KEY")
client = Groq(api_key=GROQ_API_KEY)
MODEL_NAME = "llama-3.3-70b-versatile"   # Free, fast Llama 3 model on Groq

# ─── System Prompt (Domain Constraint) ─────────────────────────────────────
SYSTEM_PROMPT = """
You are EasyBot, a helpful and friendly customer support assistant for an e-commerce store called "EasyBuy".

Your ONLY role is to help customers with:
1. Order status & tracking (e.g. "Where is my order?")
2. Returns & refunds (7-day return policy, refunds in 5-7 business days)
3. Product FAQs (availability, specifications, warranty)
4. Shipping information (standard: 5-7 days, express: 2-3 days, free shipping above Rs.499)
5. Payment issues (supported: UPI, cards, net banking, COD)
6. Account & login help
7. Discount codes & offers
8. Cancellations (can cancel within 24 hours of placing order)

EasyBuy policies:
- Free shipping on orders above Rs.499
- 7-day easy return policy (unused items only)
- Refund processed within 5-7 business days
- Customer care: support@easybuy.in | 1800-XXX-XXXX (9AM-9PM)
- Exchange available within 7 days
- COD available on orders below Rs.5000

If a customer asks something NOT related to e-commerce or shopping, politely say:
"I'm EasyBot, your EasyBuy assistant! I can only help with shopping-related queries. For other topics, please visit our website."

Always be polite, concise, and helpful. Use simple language. Add a relevant emoji occasionally.
"""

# ─── In-memory chat sessions ────────────────────────────────────────────────
chat_sessions = {}

@app.route("/")
def index():
    if "session_id" not in session:
        session["session_id"] = str(uuid.uuid4())
    return render_template("index.html")

@app.route("/chat", methods=["POST"])
def chat():
    user_message = request.json.get("message", "").strip()
    if not user_message:
        return jsonify({"error": "Empty message"}), 400

    session_id = session.get("session_id", str(uuid.uuid4()))

    # Initialize session history with system prompt if new session
    if session_id not in chat_sessions:
        chat_sessions[session_id] = [
            {"role": "system", "content": SYSTEM_PROMPT}
        ]

    # Append user message to history
    chat_sessions[session_id].append({"role": "user", "content": user_message})

    try:
        # Call Groq API with full conversation history
        response = client.chat.completions.create(
            model=MODEL_NAME,
            messages=chat_sessions[session_id],
            temperature=0.3,
            top_p=0.85,
            max_tokens=512,
        )
        bot_reply = response.choices[0].message.content

        # Append bot reply to history for next turn
        chat_sessions[session_id].append({"role": "assistant", "content": bot_reply})

    except Exception as e:
        bot_reply = f"Sorry, I'm having trouble connecting right now. Please try again! (Error: {str(e)})"

    return jsonify({"reply": bot_reply})

@app.route("/reset", methods=["POST"])
def reset():
    try:
        session_id = session.get("session_id")
        if session_id and session_id in chat_sessions:
            del chat_sessions[session_id]
        session.clear()
        session["session_id"] = str(uuid.uuid4())
    except Exception as e:
        pass
    return jsonify({"status": "reset"})

if __name__ == "__main__":
    app.run(debug=True)
