
from flask import Flask, request, render_template_string, session, redirect
from markupsafe import escape
from urllib.parse import urlparse
import sqlite3
import ipaddress
import os

app = Flask(__name__)
app.secret_key = os.environ.get("SECRET_KEY", "change-this-secret-key")

# 1. SUPPORTED LANGUAGES
LANGUAGES = {
    "en": "English",
    "ta": "தமிழ்",
    "hi": "हिन्दी",
    "te": "తెలుగు",
    "ml": "മലയാളം",
    "kn": "ಕನ್ನಡ",
    "bn": "বাংলা",
    "mr": "मराठी",
    "gu": "ગુજરાતી",
    "pa": "ਪੰਜਾਬੀ",
    "es": "Español",
    "fr": "Français",
    "de": "Deutsch",
    "ar": "العربية",
    "zh": "中文",
    "ja": "日本語",
    "ko": "한국어",
    "pt": "Português",
    "ru": "Русский",
    "it": "Italiano"
}

# 2. TRANSLATIONS
# Keys are kept consistent across all languages.

ENGLISH = {
    "welcome": "Welcome to CYBERSHIELD AI",
    "choose": "Choose a security module",
    "language": "Select Language",
    "back": "Back Home",
    "history": "Scan History",
    "scamlens": "ScamLens",
    "privacy": "PrivacyGuard",
    "shopsafe": "ShopSafe",
    "buddy": "CyberBuddy",
    "help": "CyberHelp",
    "scan": "Scan",
    "message": "Enter your message",
    "url": "Enter website URL",
    "check": "Check Now",
    "ask": "Ask CyberBuddy",
    "risk": "Risk Level",
    "invalid": "Invalid website address",
    "warning": "Warning",
    "no_warning": "No Basic Warning Found",
    "question": "Ask a cyber security question",
    "description": "Your Smart Cyber Security Assistant"
}

TAMIL = {
    "welcome": "CYBERSHIELD AI-க்கு வரவேற்கிறோம்",
    "choose": "பாதுகாப்பு வசதியைத் தேர்ந்தெடுக்கவும்",
    "language": "மொழியைத் தேர்ந்தெடுக்கவும்",
    "back": "முகப்புக்குத் திரும்பு",
    "history": "ஸ்கேன் வரலாறு",
    "scamlens": "மோசடி கண்டறிதல்",
    "privacy": "தனியுரிமை பாதுகாப்பு",
    "shopsafe": "ஷாப் சேஃப்",
    "buddy": "சைபர் நண்பன்",
    "help": "சைபர் உதவி",
    "scan": "ஸ்கேன்",
    "message": "உங்கள் செய்தியை உள்ளிடவும்",
    "url": "வலைத்தள முகவரியை உள்ளிடவும்",
    "check": "இப்போது சரிபார்க்கவும்",
    "ask": "CyberBuddy-யிடம் கேளுங்கள்",
    "risk": "ஆபத்து நிலை",
    "invalid": "தவறான இணைய முகவரி",
    "warning": "எச்சரிக்கை",
    "no_warning": "அடிப்படை எச்சரிக்கை எதுவும் இல்லை",
    "question": "சைபர் பாதுகாப்பு கேள்வியைக் கேளுங்கள்",
    "description": "உங்கள் ஸ்மார்ட் சைபர் பாதுகாப்பு உதவியாளர்"
}

# Translations for the remaining 18 languages.
# Missing detailed phrases safely fall back to English.

TRANSLATIONS = {
    "en": ENGLISH,
    "ta": TAMIL,

    "hi": {
        "welcome": "CYBERSHIELD AI में आपका स्वागत है",
        "choose": "सुरक्षा मॉड्यूल चुनें",
        "language": "भाषा चुनें",
        "back": "होम पर वापस जाएं",
        "history": "स्कैन इतिहास",
        "scamlens": "स्कैम पहचान",
        "privacy": "गोपनीयता सुरक्षा",
        "shopsafe": "शॉप सेफ",
        "buddy": "साइबर मित्र",
        "help": "साइबर सहायता",
        "scan": "स्कैन",
        "check": "अभी जांचें"
    },
    "te": {
        "welcome": "CYBERSHIELD AI కి స్వాగతం",
        "choose": "భద్రతా మాడ్యూల్ ఎంచుకోండి",
        "language": "భాషను ఎంచుకోండి",
        "back": "హోమ్‌కు తిరిగి వెళ్లండి",
        "history": "స్కాన్ చరిత్ర",
        "scamlens": "స్కామ్ గుర్తింపు",
        "privacy": "గోప్యత రక్షణ",
        "shopsafe": "షాప్ సేఫ్",
        "buddy": "సైబర్ బడ్డీ",
        "help": "సైబర్ సహాయం",
        "scan": "స్కాన్",
        "check": "ఇప్పుడే తనిఖీ చేయండి"
    },
    "ml": {
        "welcome": "CYBERSHIELD AI-യിലേക്ക് സ്വാഗതം",
        "choose": "സുരക്ഷാ മോഡ്യൂൾ തിരഞ്ഞെടുക്കുക",
        "language": "ഭാഷ തിരഞ്ഞെടുക്കുക",
        "back": "ഹോമിലേക്ക് മടങ്ങുക",
        "history": "സ്കാൻ ചരിത്രം",
        "scamlens": "തട്ടിപ്പ് കണ്ടെത്തൽ",
        "privacy": "സ്വകാര്യതാ സംരക്ഷണം",
        "shopsafe": "ഷോപ്പ് സേഫ്",
        "buddy": "സൈബർ ബഡി",
        "help": "സൈബർ സഹായം",
        "scan": "സ്കാൻ",
        "check": "ഇപ്പോൾ പരിശോധിക്കുക"
    },
    "kn": {
        "welcome": "CYBERSHIELD AI ಗೆ ಸ್ವಾಗತ",
        "choose": "ಭದ್ರತಾ ವಿಭಾಗವನ್ನು ಆಯ್ಕೆಮಾಡಿ",
        "language": "ಭಾಷೆಯನ್ನು ಆಯ್ಕೆಮಾಡಿ",
        "back": "ಮುಖಪುಟಕ್ಕೆ ಹಿಂತಿರುಗಿ",
        "history": "ಸ್ಕ್ಯಾನ್ ಇತಿಹಾಸ",
        "scamlens": "ವಂಚನೆ ಪತ್ತೆ",
        "privacy": "ಗೌಪ್ಯತೆ ರಕ್ಷಣೆ",
        "shopsafe": "ಶಾಪ್ ಸೇಫ್",
        "buddy": "ಸೈಬರ್ ಬಡ್ಡಿ",
        "help": "ಸೈಬರ್ ಸಹಾಯ",
        "scan": "ಸ್ಕ್ಯಾನ್",
        "check": "ಈಗ ಪರಿಶೀಲಿಸಿ"
    },
    "bn": {
        "welcome": "CYBERSHIELD AI-তে স্বাগতম",
        "choose": "নিরাপত্তা মডিউল নির্বাচন করুন",
        "language": "ভাষা নির্বাচন করুন",
        "back": "হোমে ফিরে যান",
        "history": "স্ক্যান ইতিহাস",
        "scamlens": "প্রতারণা শনাক্তকরণ",
        "privacy": "গোপনীয়তা সুরক্ষা",
        "shopsafe": "শপ সেফ",
        "buddy": "সাইবার বন্ধু",
        "help": "সাইবার সহায়তা",
        "scan": "স্ক্যান",
        "check": "এখন পরীক্ষা করুন"
    },
    "mr": {
        "welcome": "CYBERSHIELD AI मध्ये स्वागत आहे",
        "choose": "सुरक्षा मॉड्यूल निवडा",
        "language": "भाषा निवडा",
        "back": "मुख्यपृष्ठावर परत जा",
        "history": "स्कॅन इतिहास",
        "scamlens": "फसवणूक शोध",
        "privacy": "गोपनीयता संरक्षण",
        "shopsafe": "शॉप सेफ",
        "buddy": "सायबर मित्र",
        "help": "सायबर मदत",
        "scan": "स्कॅन",
        "check": "आता तपासा"
    },
    "gu": {
        "welcome": "CYBERSHIELD AI માં આપનું સ્વાગત છે",
        "choose": "સુરક્ષા મોડ્યુલ પસંદ કરો",
        "language": "ભાષા પસંદ કરો",
        "back": "હોમ પર પાછા જાઓ",
        "history": "સ્કેન ઇતિહાસ",
        "scamlens": "છેતરપિંડી શોધ",
        "privacy": "ગોપનીયતા સુરક્ષા",
        "shopsafe": "શોપ સેફ",
        "buddy": "સાયબર બડી",
        "help": "સાયબર સહાય",
        "scan": "સ્કેન",
        "check": "હમણાં તપાસો"
    },
    "pa": {
        "welcome": "CYBERSHIELD AI ਵਿੱਚ ਤੁਹਾਡਾ ਸੁਆਗਤ ਹੈ",
        "choose": "ਸੁਰੱਖਿਆ ਮੋਡੀਊਲ ਚੁਣੋ",
        "language": "ਭਾਸ਼ਾ ਚੁਣੋ",
        "back": "ਮੁੱਖ ਪੰਨੇ ਤੇ ਵਾਪਸ ਜਾਓ",
        "history": "ਸਕੈਨ ਇਤਿਹਾਸ",
        "scamlens": "ਧੋਖਾਧੜੀ ਦੀ ਪਛਾਣ",
        "privacy": "ਗੋਪਨੀਯਤਾ ਸੁਰੱਖਿਆ",
        "shopsafe": "ਸ਼ਾਪ ਸੇਫ",
        "buddy": "ਸਾਈਬਰ ਦੋਸਤ",
        "help": "ਸਾਈਬਰ ਮਦਦ",
        "scan": "ਸਕੈਨ",
        "check": "ਹੁਣੇ ਜਾਂਚੋ"
    },
    "es": {
        "welcome": "Bienvenido a CYBERSHIELD AI",
        "choose": "Elige un módulo de seguridad",
        "language": "Seleccionar idioma",
        "back": "Volver al inicio",
        "history": "Historial de análisis",
        "scamlens": "Detección de estafas",
        "privacy": "Protección de privacidad",
        "shopsafe": "Compra segura",
        "buddy": "Amigo cibernético",
        "help": "Ayuda cibernética",
        "scan": "Analizar",
        "check": "Comprobar ahora"
    },
    "fr": {
        "welcome": "Bienvenue sur CYBERSHIELD AI",
        "choose": "Choisissez un module de sécurité",
        "language": "Choisir la langue",
        "back": "Retour à l'accueil",
        "history": "Historique des analyses",
        "scamlens": "Détection des arnaques",
        "privacy": "Protection de la vie privée",
        "shopsafe": "Achats sécurisés",
        "buddy": "Assistant cyber",
        "help": "Aide cyber",
        "scan": "Analyser",
        "check": "Vérifier maintenant"
    },
    "de": {
        "welcome": "Willkommen bei CYBERSHIELD AI",
        "choose": "Sicherheitsmodul auswählen",
        "language": "Sprache auswählen",
        "back": "Zurück zur Startseite",
        "history": "Scan-Verlauf",
        "scamlens": "Betrugserkennung",
        "privacy": "Datenschutz",
        "shopsafe": "Sicher einkaufen",
        "buddy": "Cyber-Assistent",
        "help": "Cyber-Hilfe",
        "scan": "Scannen",
        "check": "Jetzt prüfen"
    },
    "ar": {
        "welcome": "مرحبًا بك في CYBERSHIELD AI",
        "choose": "اختر وحدة الأمان",
        "language": "اختر اللغة",
        "back": "العودة إلى الصفحة الرئيسية",
        "history": "سجل الفحص",
        "scamlens": "كشف الاحتيال",
        "privacy": "حماية الخصوصية",
        "shopsafe": "التسوق الآمن",
        "buddy": "مساعد الأمن السيبراني",
        "help": "المساعدة السيبرانية",
        "scan": "فحص",
        "check": "تحقق الآن"
    },
    "zh": {
        "welcome": "欢迎使用 CYBERSHIELD AI",
        "choose": "选择安全模块",
        "language": "选择语言",
        "back": "返回主页",
        "history": "扫描历史",
        "scamlens": "诈骗检测",
        "privacy": "隐私保护",
        "shopsafe": "安全购物",
        "buddy": "网络助手",
        "help": "网络安全帮助",
        "scan": "扫描",
        "check": "立即检查"
    },
    "ja": {
        "welcome": "CYBERSHIELD AIへようこそ",
        "choose": "セキュリティモジュールを選択",
        "language": "言語を選択",
        "back": "ホームに戻る",
        "history": "スキャン履歴",
        "scamlens": "詐欺検出",
        "privacy": "プライバシー保護",
        "shopsafe": "安全なショッピング",
        "buddy": "サイバーアシスタント",
        "help": "サイバーサポート",
        "scan": "スキャン",
        "check": "今すぐ確認"
    },
    "ko": {
        "welcome": "CYBERSHIELD AI에 오신 것을 환영합니다",
        "choose": "보안 모듈을 선택하세요",
        "language": "언어 선택",
        "back": "홈으로 돌아가기",
        "history": "검사 기록",
        "scamlens": "사기 탐지",
        "privacy": "개인정보 보호",
        "shopsafe": "안전한 쇼핑",
        "buddy": "사이버 도우미",
        "help": "사이버 도움말",
        "scan": "검사",
        "check": "지금 확인"
    },
    "pt": {
        "welcome": "Bem-vindo ao CYBERSHIELD AI",
        "choose": "Escolha um módulo de segurança",
        "language": "Selecionar idioma",
        "back": "Voltar ao início",
        "history": "Histórico de verificações",
        "scamlens": "Detecção de golpes",
        "privacy": "Proteção de privacidade",
        "shopsafe": "Compras seguras",
        "buddy": "Assistente cibernético",
        "help": "Ajuda cibernética",
        "scan": "Verificar",
        "check": "Verificar agora"
    },
    "ru": {
        "welcome": "Добро пожаловать в CYBERSHIELD AI",
        "choose": "Выберите модуль безопасности",
        "language": "Выберите язык",
        "back": "Вернуться на главную",
        "history": "История сканирования",
        "scamlens": "Обнаружение мошенничества",
        "privacy": "Защита конфиденциальности",
        "shopsafe": "Безопасные покупки",
        "buddy": "Кибер-помощник",
        "help": "Кибер-помощь",
        "scan": "Сканировать",
        "check": "Проверить сейчас"
    },
    "it": {
        "welcome": "Benvenuto in CYBERSHIELD AI",
        "choose": "Scegli un modulo di sicurezza",
        "language": "Seleziona la lingua",
        "back": "Torna alla home",
        "history": "Cronologia scansioni",
        "scamlens": "Rilevamento truffe",
        "privacy": "Protezione della privacy",
        "shopsafe": "Acquisti sicuri",
        "buddy": "Assistente informatico",
        "help": "Aiuto informatico",
        "scan": "Scansiona",
        "check": "Controlla ora"
    }
}

def t(key):
    lang = session.get("language", "en")
    return TRANSLATIONS.get(lang, ENGLISH).get(
        key, ENGLISH.get(key, key)
    )


# 3. DATABASE

def init_db():
    conn = sqlite3.connect("cybershield.db")
    conn.execute("""
        CREATE TABLE IF NOT EXISTS scan_history (
            id INTEGER PRIMARY KEY AUTOINCREMENT,
            module TEXT,
            result TEXT,
            scan_time TIMESTAMP DEFAULT CURRENT_TIMESTAMP
        )
    """)
    conn.commit()
    conn.close()

def save_history(module, result):
    conn = sqlite3.connect("cybershield.db")
    conn.execute(
        "INSERT INTO scan_history (module, result) VALUES (?, ?)",
        (module, result)
    )
    conn.commit()
    conn.close()

init_db()


# 4. MAIN HTML

HTML = """
<!DOCTYPE html>
<html lang="{{ selected_language }}">
<head>
    <meta charset="UTF-8">
    <meta name="viewport" content="width=device-width, initial-scale=1.0">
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
        input, textarea, select {
            max-width: 95%;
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
        .language-box {
            margin-top: 15px;
        }
    </style>
</head>

<body>

<header>
    <h1>🛡️ CYBERSHIELD AI</h1>
    <h3>{{ description }}</h3>

    <div class="language-box">
        <form action="/set-language" method="POST">
            <label>{{ language_label }}:</label>
            <select name="language" onchange="this.form.submit()">
                {% for code, name in languages.items() %}
                    <option value="{{ code }}"
                    {% if selected_language == code %}selected{% endif %}>
                        {{ name }}
                    </option>
                {% endfor %}
            </select>
        </form>
    </div>
</header>

<div class="container">
    {{ content|safe }}
</div>

<footer>CYBERSHIELD AI | Cyber Safety Platform</footer>

</body>
</html>
"""


# 5. PAGE FUNCTION

def page(content):
    lang = session.get("language", "en")

    return render_template_string(
        HTML,
        content=content,
        languages=LANGUAGES,
        selected_language=lang,
        language_label=t("language"),
        description=t("description")
    )


# 6. LANGUAGE SELECTION

@app.route("/set-language", methods=["POST"])
def set_language():
    language = request.form.get("language", "en")

    if language in LANGUAGES:
        session["language"] = language

    return redirect("/")


# 7. HOME PAGE

@app.route("/")
def home():
    return page(f"""
    <h2>{escape(t("welcome"))}</h2>
    <p>{escape(t("choose"))}</p>

    <p><a href="/history">📋 {escape(t("history"))}</a></p>

    <div class="cards">

        <div class="card">
            <h2>🔍 {escape(t("scamlens"))}</h2>
            <p>Check suspicious messages for scam indicators.</p>
            <a href="/scamlens">Open</a>
        </div>

        <div class="card">
            <h2>🔐 {escape(t("privacy"))}</h2>
            <p>Learn how to protect your personal information.</p>
            <a href="/privacyguard">Open</a>
        </div>

        <div class="card">
            <h2>🛒 {escape(t("shopsafe"))}</h2>
            <p>Check shopping links for suspicious signs.</p>
            <a href="/shopsafe">Open</a>
        </div>

        <div class="card">
            <h2>🤖 {escape(t("buddy"))}</h2>
            <p>Get basic cybersecurity guidance.</p>
            <a href="/cyberbuddy">Open</a>
        </div>

        <div class="card">
            <h2>🆘 {escape(t("help"))}</h2>
            <p>Find guidance for reporting cybercrime.</p>
            <a href="/cyberhelp">Open</a>
        </div>

    </div>
    """)


# 8. SCAMLENS

@app.route("/scamlens", methods=["GET", "POST"])
def scamlens():
    result = ""

    if request.method == "POST":
        message = request.form.get("message", "").lower()

        high_keywords = [
            "share otp", "send otp", "account blocked",
            "bank account suspended", "password expired",
            "send money immediately", "verify your bank",
            "claim your prize", "urgent payment"
        ]

        medium_keywords = [
            "urgent", "lottery", "free gift", "click here",
            "registration fee", "verify account",
            "limited time", "won 10 lakh"
        ]

        high_found = [
            word for word in high_keywords if word in message
        ]

        medium_found = [
            word for word in medium_keywords if word in message
        ]

        if high_found:
            risk = "HIGH"
        elif len(medium_found) >= 2:
            risk = "MEDIUM"
        elif medium_found:
            risk = "LOW"
        else:
            risk = "LOW"

        save_history("ScamLens", risk + " Risk")

        result = f"""
        <div class='result'>
            <h3>{escape(t("risk"))}: {risk}</h3>
            <p>High indicators:
            {escape(", ".join(high_found) or "None")}</p>
            <p>Other indicators:
            {escape(", ".join(medium_found) or "None")}</p>
            <p>Automated result only. Verify suspicious messages
            independently.</p>
        </div>
        """

    return page(f"""
    <h2>🔍 {escape(t("scamlens"))}</h2>

    <form method="POST">
        <textarea name="message" rows="5"
        placeholder="{escape(t('message'))}" required></textarea>
        <br>
        <button type="submit">{escape(t("check"))}</button>
    </form>

    {result}
    <p class="back"><a href="/">{escape(t("back"))}</a></p>
    """)


# 9. PRIVACYGUARD

@app.route("/privacyguard")
def privacyguard():
    return page(f"""
    <h2>🔐 {escape(t("privacy"))}</h2>

    <div class="result">
        <p>✅ Use strong and unique passwords.</p>
        <p>✅ Enable two-factor authentication.</p>
        <p>✅ Never share OTP with anyone.</p>
        <p>✅ Check app permissions regularly.</p>
        <p>✅ Avoid unknown links and attachments.</p>
        <p>✅ Keep your devices updated.</p>
    </div>

    <p class="back"><a href="/">{escape(t("back"))}</a></p>
    """)


# 10. SHOPSAFE

@app.route("/shopsafe", methods=["GET", "POST"])
def shopsafe():
    result = ""

    if request.method == "POST":
        address = request.form.get("url", "").strip()

        try:
            parsed = urlparse(
                address if "://" in address else "https://" + address
            )

            hostname = parsed.hostname or ""
            warnings = []

            if parsed.scheme not in ["http", "https"]:
                warnings.append("Invalid URL protocol")

            if not hostname or "." not in hostname:
                warnings.append("Invalid website address")

            if hostname:
                if "xn--" in hostname.lower():
                    warnings.append("Unusual domain format")

                try:
                    ipaddress.ip_address(hostname)
                    warnings.append("Website uses an IP address")
                except ValueError:
                    pass

                keywords = [
                    "login", "verify", "account", "password",
                    "bank", "wallet", "secure", "update",
                    "free-gift", "bonus", "payment"
                ]

                check_text = (
                    hostname + parsed.path + parsed.query
                ).lower()

                for word in keywords:
                    if word in check_text:
                        warnings.append(
                            "Suspicious keyword: " + word
                        )

            if parsed.scheme == "http":
                warnings.append("Website does not use HTTPS")

            if warnings:
                scan_result = "Suspicious Indicators Found"

                result = (
                    "<div class='result'><h3>⚠️ "
                    + escape(t("warning"))
                    + "</h3><ul>"
                    + "".join(
                        "<li>" + str(escape(w)) + "</li>"
                        for w in warnings
                    )
                    + "</ul><p>Verify the website independently.</p></div>"
                )
            else:
                scan_result = "No Basic Warning Found"

                result = (
                    "<div class='result'><h3>"
                    + escape(t("no_warning"))
                    + "</h3>"
                    "This does not guarantee that the website is safe."
                    "</div>"
                )

        except ValueError:
            scan_result = "Invalid URL"
            result = (
                "<div class='result'>"
                + escape(t("invalid"))
                + "</div>"
            )

        save_history("ShopSafe", scan_result)

    return page(f"""
    <h2>🛒 {escape(t("shopsafe"))}</h2>

    <form method="POST">
        <input type="text" name="url"
        placeholder="{escape(t('url'))}" required>
        <br>
        <button type="submit">{escape(t("check"))}</button>
    </form>

    {result}
    <p class="back"><a href="/">{escape(t("back"))}</a></p>
    """)


# 11. CYBERBUDDY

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
            reply = "Never share your OTP with anyone."
        elif "hacking" in question:
            reply = "Ethical hacking requires proper permission."
        elif "malware" in question:
            reply = "Malware is harmful software."
        else:
            reply = "Stay alert online. Avoid unknown links."

        answer = (
            "<div class='result'><b>CyberBuddy:</b> "
            + str(escape(reply))
            + "</div>"
        )

    return page(f"""
    <h2>🤖 {escape(t("buddy"))}</h2>

    <form method="POST">
        <input type="text" name="question"
        placeholder="{escape(t('question'))}" required>
        <br>
        <button type="submit">{escape(t("ask"))}</button>
    </form>

    {answer}
    <p class="back"><a href="/">{escape(t("back"))}</a></p>
    """)


# 12. SCAN HISTORY

@app.route("/history")
def history():
    conn = sqlite3.connect("cybershield.db")
    cursor = conn.cursor()

    cursor.execute(
        "SELECT * FROM scan_history ORDER BY id DESC"
    )

    records = cursor.fetchall()
    conn.close()

    content = f"<h2>📋 {escape(t('history'))}</h2>"

    if records:
        for record in records:
            content += f"""
            <div class='result'>
                <b>Module:</b> {escape(str(record[1]))}<br>
                <b>Result:</b> {escape(str(record[2]))}<br>
                <b>Time:</b> {escape(str(record[3]))}
            </div>
            """
    else:
        content += "<p>No scan history available.</p>"

    content += (
        f"<p><a href='/'>{escape(t('back'))}</a></p>"
    )

    return page(content)


# 13. CYBERHELP

@app.route("/cyberhelp")
def cyberhelp():
    return page(f"""
    <h2>🆘 {escape(t("help"))}</h2>

    <div class="result">
        <h3>What to do if you face cybercrime?</h3>
        <p>1. Save screenshots and transaction details as evidence.</p>
        <p>2. Contact your bank immediately if money is involved.</p>
        <p>3. For financial cyber fraud in India, call 1930.</p>
        <p>4. Report cybercrime through the official government portal.</p>

        <a href="https://cybercrime.gov.in" target="_blank"
        rel="noopener noreferrer">
            Visit Cyber Crime Portal
        </a>
    </div>

    <p class="back"><a href="/">{escape(t("back"))}</a></p>
    """)


# 14. RUN APPLICATION

if __name__ == "__main__":
    port = int(os.environ.get("PORT", 10000))
    app.run(host="0.0.0.0", port=port)
