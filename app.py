from flask import Flask, request, jsonify, render_template_string
import pandas as pd
from flask_cors import CORS

app = Flask(__name__)
CORS(app)

# Load hospital dataset
try:
    hospitals = pd.read_csv("india_hospitals.csv")
except:
    hospitals = pd.DataFrame(columns=["state", "city", "hospital"])

# ================= HTML + CSS + JS =================
html_code = """
<!DOCTYPE html>
<html lang="en">
<head>
<meta charset="UTF-8">
<title>AI Personal Chatbot</title>
<style>
body {
    margin:0;
    font-family:'Segoe UI',sans-serif;
    background:linear-gradient(135deg,#6a11cb,#2575fc);
    min-height:100vh;
    display:flex;
    justify-content:center;
    align-items:flex-start;
    padding-top:30px;
}
.container {
    background:#ffffffee;
    width:820px;
    max-width:95%;
    padding:25px 30px;
    border-radius:20px;
    box-shadow:0 10px 30px rgba(0,0,0,0.3);
}
h1 {
    text-align:center;
    margin-bottom:20px;
    font-size:2.2em;
    color:#333;
}
#chatbox {
    height:480px;
    border:2px solid #2575fc;
    border-radius:15px;
    padding:10px;
    overflow-y:auto;
    background:#f9f9f9;
    margin-bottom:15px;
}
.user-msg {
    background:#d1e7ff;
    padding:8px 12px;
    border-radius:10px;
    margin:6px 0;
    text-align:right;
}
.bot-msg {
    background:#ffe0b2;
    padding:8px 12px;
    border-radius:10px;
    margin:6px 0;
    text-align:left;
}
.input-area {
    display:flex;
}
input {
    flex:1;
    padding:10px;
    font-size:16px;
    border-radius:10px;
    border:1px solid #ccc;
}
button {
    margin-left:10px;
    padding:10px 15px;
    font-size:16px;
    border-radius:10px;
    border:none;
    cursor:pointer;
    background:#2575fc;
    color:white;
}
button:hover {
    background:#6a11cb;
}
table {
    width:100%;
    border-collapse:collapse;
    margin-top:10px;
}
table, th, td {
    border:1px solid #333;
}
th {
    background:#2575fc;
    color:white;
}
th, td {
    padding:8px;
    text-align:center;
}
</style>
</head>

<body>
<div class="container">
<h1>🤖 AI Personal Chatbot</h1>
<div id="chatbox"></div>

<div class="input-area">
<input id="userInput" placeholder="Talk to me..." onkeypress="if(event.key==='Enter') sendMessage()">
<button onclick="sendMessage()">Send</button>
</div>
</div>

<script>
const chatbox = document.getElementById("chatbox");

addBot("Hello 👋 You can ask me about studies, stress relief, yoga, health problems, diseases, or hospitals anywhere in India 🇮🇳");

function sendMessage(){
    const input = document.getElementById("userInput");
    const text = input.value.trim();
    if(!text) return;
    addUser(text);
    input.value = "";

    fetch('/chat?msg=' + encodeURIComponent(text))
    .then(r=>r.json())
    .then(d=>addBot(d.reply));
}

function addUser(text){
    chatbox.innerHTML += `<div class="user-msg"><b>You:</b> ${text}</div>`;
    chatbox.scrollTop = chatbox.scrollHeight;
}

function addBot(text){
    chatbox.innerHTML += `<div class="bot-msg"><b>Bot:</b> ${text}</div>`;
    chatbox.scrollTop = chatbox.scrollHeight;
}
</script>
</body>
</html>
"""

# ================= CHATBOT LOGIC =================
def generate_response(msg):
    m = msg.lower()

    if any(w in m for w in ["hi","hello","hey"]):
        return "Hello 😊 How are you feeling today?"

    if "thank" in m:
        return "No worries 😊 You’re always welcome 🌸"

    if any(w in m for w in ["study","timetable","schedule"]):
        return """
        <p><b>Personal Study Timetable:</b></p>
        <table>
        <tr><th>Time</th><th>Activity</th></tr>
        <tr><td>6–7 AM</td><td>Morning routine ☀️</td></tr>
        <tr><td>8–12 PM</td><td>College / Study 🏫</td></tr>
        <tr><td>1–3 PM</td><td>Practice & assignments 📝</td></tr>
        <tr><td>4–6 PM</td><td>Skill learning (Python / AI) 🧠</td></tr>
        <tr><td>10:30 PM–6 AM</td><td>Sleep 😴</td></tr>
        </table>
        """

    if any(w in m for w in ["stress","relax","anxiety","tension"]):
        return "🌿 Stress Relief Tips:<br>• Deep breathing 🫁<br>• Short walk 🚶<br>• Soft music 🎶<br>• Good sleep 😴"

    if "yoga" in m:
        return "🧘 Yoga for calm:<br>• Sukhasana<br>• Balasana<br>• Anulom Vilom"

    if any(w in m for w in ["health","body"]):
        return "💚 Health Tips:<br>• Drink water 💧<br>• Balanced diet 🥗<br>• Exercise 🏃<br>• Proper sleep 😴"

    if any(w in m for w in ["period","menstrual"]):
        return "🌸 Menstrual Care:<br>• Warm food 🍲<br>• Iron-rich diet 🥬<br>• Rest & gentle yoga 🧘‍♀️"

    if any(w in m for w in ["fever","cold","cough","pain","headache"]):
        return "🌿 General Care:<br>• Rest & fluids 💧<br>• Steam inhalation 🌬️<br>• Tulsi-ginger tea ☕<br><i>Consult doctor if symptoms persist</i>"

    if any(w in m for w in ["travel","trip","vacation"]):
        return "✈️ Travel Ideas:<br>• Family: Kerala, Switzerland<br>• Friends: Goa, Bali<br>• Couples: Maldives, Paris 💑<br>• Adventure: Ladakh, Iceland 🏔️"

    if "hospital" in m:
        if "in" in m:
            city = msg.split("in")[-1].strip()
            df = hospitals[hospitals['city'].str.lower().str.contains(city.lower(), na=False)]
            if not df.empty:
                names = "<br>".join("• " + h for h in df['hospital'].head(5))
                return f"🏥 Best hospitals in {city.title()}:<br>{names}"
            else:
                return f"Sorry 😔 No hospital data found for {city.title()} yet."
        else:
            return "Please mention a city or town (example: best hospital in Kadapa)."

    return "I'm listening 😊 Ask me anything anytime 💬"

# ================= ROUTES =================
@app.route("/")
def index():
    return render_template_string(html_code)

@app.route("/chat")
def chat():
    msg = request.args.get("msg","")
    reply = generate_response(msg)
    return jsonify({"reply": reply})

if __name__ == "__main__":
    app.run(debug=True)
