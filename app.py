
from flask import Flask, request, render_template_string
from markupsafe import escape
from urllib.parse import urlparse

import sqlite3 

app = Flask(__name__)

def init_db():
    conn = sqlite3.connect("cybershield.db")
    cursor = conn.cursor()

    cursor.execute("""
        CREATE TABLE IF NOT EXISTS scan_history (
            id INTEGER PRIMARY KEY AUTOINCREMENT,
            module TEXT,
            result TEXT,
            scan_time TIMESTAMP DEFAULT CURRENT_TIMESTAMP
        )
    """)

    conn.commit()
    conn.close()

init_db()

HTML = """
<!DOCTYPE html>
<html>
<head>
    <title>CYBERSHIELD AI</title>
    <style>
        body {
            margin: 0;
            font-family: Arial, sans-serif;
            background: #0b1120;
            color: white;
        }
        header {
            background: #111c35;
            padding: 25px;
            text-align: center;
            border-bottom: 2px solid #168cff;
        }
        header h1 { color: #36a3ff; }
        .container {
            max-width: 1050px;
            margin: 35px auto;
            padding: 15px;
        }
        .cards {
            display: grid;
            grid-template-columns: repeat(auto-fit, minmax(250px, 1fr));
            gap: 20px;
        }
        .card {
            background: #17243d;
            padding: 25px;
            border-radius: 12px;
            border: 1px solid #28466d;
        }
        .card h2 { color: #45b1ff; }
        a, button {
            display: inline-block;
            background: #087ce5;
            color: white;
            padding: 11px 18px;
            border: none;
            border-radius: 6px;
            text-decoration: none;
            cursor: pointer;
        }
        input, textarea {
            width: 95%;
            padding: 12px;
            margin: 12px 0;
            border-radius: 6px;
            border: 1px solid #456;
        }
        .result {
            background: #203653;
            padding: 15px;
            border-radius: 8px;
            margin-top: 20px;
        }
        .back { margin-top: 25px; }
        footer {
            text-align: center;
            padding: 20px;
            color: #9aabc4;
        }
    </style>
</head>
<body>
<header>
    <h1>🛡️ CYBERSHIELD AI</h1>
    <h3>Your Smart Cyber Security Assistant</h3>
    <p>Protect Yourself from Online Threats!</p>
</header>
<div class="container">
    {{ content|safe }}
</div>
<footer>CYBERSHIELD AI | Cyber Safety Platform</footer>
</body>
</html>
"""

def page(content):
    return render_template_string(HTML, content=content)


@app.route("/")
def home():
    return page("""
    <h2>Welcome to CYBERSHIELD AI</h2>
    <p>Choose a security module to get started.</p>
    <p><a href="/history">📋 View Scan History</a></p>
    <div class="cards">
        <div class="card">
            <h2>🔍 ScamLens</h2>
            <p>Check suspicious messages for scam indicators.</p>
            <a href="/scamlens">Open ScamLens</a>
        </div>
        <div class="card">
            <h2>🔐 PrivacyGuard</h2>
            <p>Learn how to protect your personal information.</p>
            <a href="/privacyguard">Open PrivacyGuard</a>
        </div>
        <div class="card">
            <h2>🛒 ShopSafe</h2>
            <p>Check shopping links for suspicious signs.</p>
            <a href="/shopsafe">Open ShopSafe</a>
        </div>
        <div class="card">
            <h2>🤖 CyberBuddy</h2>
            <p>Get basic cybersecurity guidance.</p>
            <a href="/cyberbuddy">Chat with CyberBuddy</a>
        </div>
        <div class="card">
            <h2>🆘 CyberHelp</h2>
            <p>Find guidance for reporting cybercrime.</p>
            <a href="/cyberhelp">Open CyberHelp</a>
        </div>
    </div>
    """)





@app.route("/scamlens", methods=["GET", "POST"])
def scamlens():
    result = ""

    if request.method == "POST":
        message = request.form.get("message", "").lower()

        high_keywords = [
            "share otp",
            "send otp",
            "account blocked",
            "bank account suspended",
            "password expired",
            "send money immediately",
            "verify your bank",
            "claim your prize",
            "urgent payment"
        ]

        medium_keywords = [
            "urgent",
            "lottery",
            "free gift",
            "click here",
            "registration fee",
            "verify account",
            "limited time",
            "won 10 lakh"
        ]

        high_found = [
            word for word in high_keywords if word in message
        ]

        medium_found = [
            word for word in medium_keywords if word in message
        ]

        if high_found:
            risk = "HIGH"
            scan_result = "HIGH Risk"
        elif len(medium_found) >= 2:
            risk = "MEDIUM"
            scan_result = "MEDIUM Risk"
        elif medium_found:
            risk = "LOW"
            scan_result = "LOW Risk"
        else:
            risk = "LOW"
            scan_result = "LOW Risk"

        conn = sqlite3.connect("cybershield.db")
        cursor = conn.cursor()

        cursor.execute(
            "INSERT INTO scan_history (module, result) VALUES (?, ?)",
            ("ScamLens", scan_result)
        )

        conn.commit()
        conn.close()

        result = (
            "<div class='result'>"
            "<h3>ScamLens Risk Level: "
            + risk +
            "</h3>"
            "<p>High indicators: "
            + str(escape(", ".join(high_found) or "None"))
            + "</p><p>Other indicators: "
            + str(escape(", ".join(medium_found) or "None"))
            + "</p>"
            "<p>Automated result only. Verify suspicious messages "
            "independently.</p></div>"
        )

    return page("""
    <h2>🔍 ScamLens - Risk Detection</h2>
    <p>Enter a message to check its risk indicators.</p>

    <form method="POST">
        <textarea name="message" rows="5"
        placeholder="Enter message..." required></textarea>
        <br>
        <button type="submit">Check Risk</button>
    </form>
    """ + result + "<p class='back'><a href='/'>Back Home</a></p>")



@app.route("/privacyguard")
def privacyguard():
    return page("""
    <h2>🔐 PrivacyGuard</h2>
    <p>Follow these steps to protect your personal information.</p>
    <div class="result">
        <p>✅ Use strong and unique passwords.</p>
        <p>✅ Enable two-factor authentication.</p>
        <p>✅ Never share OTP with anyone.</p>
        <p>✅ Check app permissions regularly.</p>
        <p>✅ Avoid unknown links and attachments.</p>
        <p>✅ Keep your devices updated.</p>
    </div>
    <p class="back"><a href="/">Back Home</a></p>
    """)


@app.route("/shopsafe", methods=["GET", "POST"])
def shopsafe():
    result = ""

    if request.method == "POST":
        address = request.form.get("url", "").strip()

        parsed = urlparse(
            address if "://" in address else "https://" + address
        )

        hostname = parsed.hostname or ""

        if not hostname or "." not in hostname:
            result = "<div class='result'>Invalid website address.</div>"

        elif parsed.scheme != "https":
            result = "<div class='result'>Warning: Website does not use HTTPS.</div>"

        elif "xn--" in hostname.lower():
            result = "<div class='result'>Warning: Unusual domain format.</div>"

        else:
            result = (
                "<div class='result'>"
                "<h3>No Basic Warning Found</h3>"
                "This does not guarantee that the website is safe."
                "</div>"
            )

    return page("""
    <h2>🛒 ShopSafe - Shopping URL Checker</h2>
    <form method="POST">
        <input type="text" name="url"
        placeholder="https://example.com" required>
        <br><button type="submit">Check Website</button>
    </form>
    """ + result + "<p class='back'><a href='/'>Back Home</a></p>")


@app.route("/cyberbuddy", methods=["GET", "POST"])
def cyberbuddy():
    answer = ""

    if request.method == "POST":
        question = request.form.get("question", "").lower()

        if "phishing" in question:
            reply = "Phishing is a fake message or website used to steal information."
        elif "password" in question:
            reply = "Use long, unique passwords and enable two-factor authentication."
        elif "otp" in question:
            reply = "Never share your OTP with anyone, even if they claim to be from a bank."
        elif "hacking" in question:
            reply = "Ethical hacking means testing systems with proper permission."
        elif "malware" in question:
            reply = "Malware is harmful software that can damage or access a device."
        else:
            reply = "Stay alert online. Avoid unknown links and never share personal details."

        answer = "<div class='result'><b>CyberBuddy:</b> " + str(escape(reply)) + "</div>"

    return page("""
    <h2>🤖 CyberBuddy - Cyber Assistant</h2>
    <form method="POST">
        <input type="text" name="question"
        placeholder="Ask a cyber safety question..." required>
        <br><button type="submit">Ask CyberBuddy</button>
    </form>
    """ + answer + "<p class='back'><a href='/'>Back Home</a></p>")

@app.route("/history")
def history():
    conn = sqlite3.connect("cybershield.db")
    cursor = conn.cursor()

    cursor.execute("SELECT * FROM scan_history ORDER BY id DESC")
    records = cursor.fetchall()

    conn.close()

    content = "<h2>📋 Scan History</h2>"

    if records:
        for record in records:
            content += f"""
            <div class='result'>
                <b>Module:</b> {escape(record[1])}<br>
                <b>Result:</b> {escape(record[2])}<br>
                <b>Time:</b> {escape(record[3])}
            </div>
            """
    else:
        content += "<p>No scan history available.</p>"

    content += "<p><a href='/'>Back Home</a></p>"

    return page(content)

@app.route("/cyberhelp")
def cyberhelp():
    return page("""
    <h2>🆘 CyberHelp - Cybercrime Support</h2>
    <div class="result">
        <h3>What to do if you face cybercrime?</h3>
        <p>1. Save screenshots and transaction details as evidence.</p>
        <p>2. Contact your bank immediately if money is involved.</p>
        <p>3. For financial cyber fraud in India, call 1930 immediately.</p>
        <p>4. Report cybercrime through the official government portal.</p>
        <a href="https://cybercrime.gov.in" target="_blank">
            Visit Cyber Crime Portal
        </a>
    </div>
    <p class="back"><a href="/">Back Home</a></p>
    """)


import os

if __name__ == "__main__":
    port = int(os.environ.get("PORT", 10000))
    app.run(host="0.0.0.0", port=port)
