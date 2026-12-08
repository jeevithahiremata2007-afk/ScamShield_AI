import streamlit as st
import re
from datetime import datetime

# =====================================================
# PAGE CONFIGURATION
# =====================================================

st.set_page_config(
    page_title="ScamShield AI",
    page_icon="🛡️",
    layout="wide"
)

# =====================================================
# LANGUAGE TRANSLATIONS
# =====================================================

translations = {
    "en": {
        "title": "SCAMSHIELD AI",
        "tagline": "Detect the Red Flags. Stop the Scam.",
        "select": "🌐 Select Your Language",
        "message": "Enter Your Suspicious Message",
        "placeholder": "Paste your SMS, WhatsApp message or email here...",
        "analyze": "🔎 Analyze Message",
        "result": "Analysis Result",
        "risk": "Risk Score",
        "low": "LOW RISK",
        "medium": "MEDIUM RISK",
        "high": "HIGH RISK",
        "warnings": "Detected Warning Signs",
        "no_warnings": "No known warning patterns detected.",
        "advice": "Safety Advice",
        "advice1": "Never share your OTP or PIN.",
        "advice2": "Do not click suspicious links.",
        "advice3": "Verify messages through official channels.",
        "advice4": "Never share your banking password.",
        "disclaimer": "This is a basic rule-based prototype. The risk score is an estimate, not a verified fraud verdict. A low score does not guarantee safety.",
        "empty": "Please enter a message before analyzing.",
        "history": "Analysis History",
        "analytics": "Analytics Dashboard",
        "total": "Total Messages Analyzed",
        "average": "Average Risk Score",
        "clear": "Clear History",
        "footer": "Built for Digital Safety Awareness | Prototype Version 3.0",
        "no_history": "No analysis history available yet.",
        "otp": "Requests for OTP or verification codes",
        "pin": "Requests for PIN or confidential details",
        "password": "Requests for passwords",
        "click": "Suspicious link instructions",
        "urgent": "Urgent or threatening language",
        "prize": "Fake prize or lottery claims",
        "bank": "Banking or payment-related requests",
        "kyc": "KYC or account suspension threats",
        "remote": "Requests to install remote access applications"
    },

    "kn": {
        "title": "SCAMSHIELD AI",
        "tagline": "ಮೋಸದ ಸೂಚನೆಗಳನ್ನು ಗುರುತಿಸಿ. ವಂಚನೆಯನ್ನು ತಡೆಯಿರಿ.",
        "select": "🌐 ನಿಮ್ಮ ಭಾಷೆಯನ್ನು ಆಯ್ಕೆಮಾಡಿ",
        "message": "ಅನುಮಾನಾಸ್ಪದ ಸಂದೇಶವನ್ನು ನಮೂದಿಸಿ",
        "placeholder": "ನಿಮ್ಮ SMS, WhatsApp ಅಥವಾ ಇಮೇಲ್ ಸಂದೇಶವನ್ನು ಇಲ್ಲಿ ಹಾಕಿ...",
        "analyze": "🔎 ಸಂದೇಶವನ್ನು ಪರಿಶೀಲಿಸಿ",
        "result": "ವಿಶ್ಲೇಷಣೆಯ ಫಲಿತಾಂಶ",
        "risk": "ಅಪಾಯದ ಅಂಕ",
        "low": "ಕಡಿಮೆ ಅಪಾಯ",
        "medium": "ಮಧ್ಯಮ ಅಪಾಯ",
        "high": "ಹೆಚ್ಚಿನ ಅಪಾಯ",
        "warnings": "ಗುರುತಿಸಲಾದ ಎಚ್ಚರಿಕೆಗಳು",
        "no_warnings": "ಯಾವುದೇ ಪರಿಚಿತ ಎಚ್ಚರಿಕೆಯ ಮಾದರಿ ಕಂಡುಬಂದಿಲ್ಲ.",
        "advice": "ಸುರಕ್ಷತಾ ಸಲಹೆಗಳು",
        "advice1": "ನಿಮ್ಮ OTP ಅಥವಾ PIN ಅನ್ನು ಯಾರೊಂದಿಗೂ ಹಂಚಿಕೊಳ್ಳಬೇಡಿ.",
        "advice2": "ಅನುಮಾನಾಸ್ಪದ ಲಿಂಕ್‌ಗಳನ್ನು ತೆರೆಯಬೇಡಿ.",
        "advice3": "ಅಧಿಕೃತ ಮಾರ್ಗಗಳ ಮೂಲಕ ಸಂದೇಶಗಳನ್ನು ಪರಿಶೀಲಿಸಿ.",
        "advice4": "ನಿಮ್ಮ ಬ್ಯಾಂಕಿಂಗ್ ಪಾಸ್‌ವರ್ಡ್ ಹಂಚಿಕೊಳ್ಳಬೇಡಿ.",
        "disclaimer": "ಇದು ನಿಯಮ ಆಧಾರಿತ ಪ್ರಾಥಮಿಕ ಮಾದರಿಯಾಗಿದೆ. ಅಪಾಯದ ಅಂಕವು ಅಂದಾಜು ಮಾತ್ರ. ಕಡಿಮೆ ಅಂಕವು ಸಂಪೂರ್ಣ ಸುರಕ್ಷತೆಯನ್ನು ಖಚಿತಪಡಿಸುವುದಿಲ್ಲ.",
        "empty": "ದಯವಿಟ್ಟು ಮೊದಲು ಸಂದೇಶವನ್ನು ನಮೂದಿಸಿ.",
        "history": "ವಿಶ್ಲೇಷಣೆಯ ಇತಿಹಾಸ",
        "analytics": "ವಿಶ್ಲೇಷಣಾ ಡ್ಯಾಶ್‌ಬೋರ್ಡ್",
        "total": "ವಿಶ್ಲೇಷಿಸಿದ ಒಟ್ಟು ಸಂದೇಶಗಳು",
        "average": "ಸರಾಸರಿ ಅಪಾಯದ ಅಂಕ",
        "clear": "ಇತಿಹಾಸವನ್ನು ಅಳಿಸಿ",
        "footer": "ಡಿಜಿಟಲ್ ಸುರಕ್ಷತೆ ಜಾಗೃತಿಗಾಗಿ ನಿರ್ಮಿಸಲಾಗಿದೆ | ಆವೃತ್ತಿ 3.0",
        "no_history": "ಇನ್ನೂ ಯಾವುದೇ ವಿಶ್ಲೇಷಣೆಯ ಇತಿಹಾಸವಿಲ್ಲ.",
        "otp": "OTP ಅಥವಾ ಪರಿಶೀಲನಾ ಕೋಡ್ ಕೇಳುವುದು",
        "pin": "PIN ಅಥವಾ ಗೌಪ್ಯ ಮಾಹಿತಿ ಕೇಳುವುದು",
        "password": "ಪಾಸ್‌ವರ್ಡ್ ಕೇಳುವುದು",
        "click": "ಅನುಮಾನಾಸ್ಪದ ಲಿಂಕ್ ತೆರೆಯಲು ಸೂಚಿಸುವುದು",
        "urgent": "ತುರ್ತು ಅಥವಾ ಬೆದರಿಕೆ ಭಾಷೆ",
        "prize": "ನಕಲಿ ಬಹುಮಾನ ಅಥವಾ ಲಾಟರಿ ಹೇಳಿಕೆಗಳು",
        "bank": "ಬ್ಯಾಂಕಿಂಗ್ ಅಥವಾ ಪಾವತಿ ಸಂಬಂಧಿತ ವಿನಂತಿಗಳು",
        "kyc": "KYC ಅಥವಾ ಖಾತೆ ಸ್ಥಗಿತದ ಬೆದರಿಕೆಗಳು",
        "remote": "ರಿಮೋಟ್ ಆಕ್ಸೆಸ್ ಅಪ್ಲಿಕೇಶನ್ ಸ್ಥಾಪಿಸಲು ಕೇಳುವುದು"
    },

    "hi": {
        "title": "SCAMSHIELD AI",
        "tagline": "खतरे पहचानें। धोखाधड़ी रोकें।",
        "select": "🌐 अपनी भाषा चुनें",
        "message": "संदिग्ध संदेश दर्ज करें",
        "placeholder": "अपना SMS, WhatsApp या ईमेल संदेश यहाँ डालें...",
        "analyze": "🔎 संदेश का विश्लेषण करें",
        "result": "विश्लेषण परिणाम",
        "risk": "जोखिम स्कोर",
        "low": "कम जोखिम",
        "medium": "मध्यम जोखिम",
        "high": "उच्च जोखिम",
        "warnings": "पहचाने गए चेतावनी संकेत",
        "no_warnings": "कोई ज्ञात चेतावनी पैटर्न नहीं मिला।",
        "advice": "सुरक्षा सलाह",
        "advice1": "अपना OTP या PIN किसी के साथ साझा न करें।",
        "advice2": "संदिग्ध लिंक पर क्लिक न करें।",
        "advice3": "आधिकारिक माध्यमों से संदेशों की पुष्टि करें।",
        "advice4": "अपना बैंकिंग पासवर्ड साझा न करें।",
        "disclaimer": "यह एक बुनियादी नियम-आधारित प्रोटोटाइप है। जोखिम स्कोर केवल अनुमान है। कम स्कोर सुरक्षा की गारंटी नहीं देता।",
        "empty": "कृपया विश्लेषण से पहले एक संदेश दर्ज करें।",
        "history": "विश्लेषण इतिहास",
        "analytics": "एनालिटिक्स डैशबोर्ड",
        "total": "विश्लेषित कुल संदेश",
        "average": "औसत जोखिम स्कोर",
        "clear": "इतिहास मिटाएँ",
        "footer": "डिजिटल सुरक्षा जागरूकता के लिए बनाया गया | प्रोटोटाइप संस्करण 3.0",
        "no_history": "अभी तक कोई विश्लेषण इतिहास उपलब्ध नहीं है।",
        "otp": "OTP या सत्यापन कोड माँगना",
        "pin": "PIN या गोपनीय जानकारी माँगना",
        "password": "पासवर्ड माँगना",
        "click": "संदिग्ध लिंक खोलने के निर्देश",
        "urgent": "तत्काल या धमकी भरी भाषा",
        "prize": "नकली पुरस्कार या लॉटरी के दावे",
        "bank": "बैंकिंग या भुगतान संबंधी अनुरोध",
        "kyc": "KYC या खाता बंद करने की धमकी",
        "remote": "रिमोट एक्सेस ऐप इंस्टॉल करने का अनुरोध"
    }
}

# =====================================================
# SESSION STATE
# =====================================================

if "history" not in st.session_state:
    st.session_state.history = []

if "last_result" not in st.session_state:
    st.session_state.last_result = None

# =====================================================
# CUSTOM CSS
# =====================================================

st.markdown("""
<style>

.stApp {
    background-color: #0b1020;
    color: white;
}

h1, h2, h3, p, label {
    color: white;
}

div[data-testid="stSegmentedControl"] button {
    transition: all 0.2s ease-in-out !important;
    border-radius: 8px !important;
}

/* GREEN SELECTED LANGUAGE BUTTON */

div[data-testid="stSegmentedControl"] button[aria-pressed="true"] {
    background-color: #16A34A !important;
    color: white !important;
    border: 2px solid #22C55E !important;
    font-weight: bold !important;
}

/* HOVER EFFECT */

div[data-testid="stSegmentedControl"] button:hover {
    border-color: #22C55E !important;
}

/* ANALYZE BUTTON */

.stButton > button {
    background-color: #2563EB;
    color: white;
    border-radius: 10px;
    height: 48px;
    width: 100%;
    border: none;
    font-weight: bold;
}

.stButton > button:hover {
    background-color: #16A34A;
    color: white;
    border: 1px solid #22C55E;
}

</style>
""", unsafe_allow_html=True)

# =====================================================
# HEADER
# =====================================================

st.title("🛡️ SCAMSHIELD AI")

# =====================================================
# LANGUAGE SELECTION
# =====================================================

st.subheader("🌐 Select Your Language")

selected_language = st.segmented_control(
    "Language",
    options=["English", "ಕನ್ನಡ", "हिन्दी"],
    default="English",
    key="language_selector",
    label_visibility="collapsed"
)

language_map = {
    "English": "en",
    "ಕನ್ನಡ": "kn",
    "हिन्दी": "hi"
}

language = language_map[selected_language]

# IMPORTANT: Define t BEFORE using it anywhere below.

t = translations[language]

st.markdown(f"### {t['tagline']}")

st.divider()

# =====================================================
# SCAM DETECTION ENGINE
# =====================================================

def analyze_message(message):

    text = message.lower()

    rules = [
        ("otp", [
            "share otp", "send otp", "enter otp",
            "verify otp", "otp साझा", "ओटीपी",
            "otp ಹಂಚಿಕೊಳ್ಳಿ", "ಒಟಿಪಿ"
        ], 20),

        ("pin", [
            "share pin", "send pin", "enter pin",
            "atm pin", "upi pin", "अपना पिन",
            "pin साझा", "ಪಿನ್ ಹಂಚಿಕೊಳ್ಳಿ"
        ], 20),

        ("password", [
            "share password", "send password",
            "bank password", "पासवर्ड भेजें",
            "पासवर्ड साझा", "ಪಾಸ್ವರ್ಡ್"
        ], 20),

        ("click", [
            "click this link", "click here",
            "open this link", "verify your account",
            "इस लिंक पर क्लिक", "लिंक खोलें",
            "ಈ ಲಿಂಕ್ ಕ್ಲಿಕ್", "ಲಿಂಕ್ ತೆರೆಯಿರಿ"
        ], 15),

        ("urgent", [
            "urgent", "immediately", "act now",
            "account blocked", "account suspended",
            "तुरंत", "अभी करें", "खाता बंद",
            "ತಕ್ಷಣ", "ಖಾತೆ ನಿರ್ಬಂಧ"
        ], 10),

        ("prize", [
            "you won", "lottery", "claim your prize",
            "free gift", "congratulations winner",
            "आप जीत गए", "इनाम", "लॉटरी",
            "ನೀವು ಗೆದ್ದಿದ್ದೀರಿ", "ಬಹುಮಾನ"
        ], 15),

        ("bank", [
            "bank details", "card details",
            "account number", "upi payment",
            "bank transfer", "बैंक विवरण",
            "बैंक खाता", "बैंक जानकारी",
            "ಬ್ಯಾಂಕ್ ವಿವರ", "ಖಾತೆ ಸಂಖ್ಯೆ"
        ], 15),

        ("kyc", [
            "update kyc", "kyc expired",
            "complete kyc", "kyc update",
            "केवाईसी अपडेट", "केवाईसी समाप्त",
            "ಕೆವೈಸಿ ಅಪ್‌ಡೇಟ್", "ಕೆವೈಸಿ"
        ], 15),

        ("remote", [
            "install anydesk", "install teamviewer",
            "remote access", "screen sharing app",
            "ऐप इंस्टॉल करें", "रिमोट एक्सेस",
            "ಆಪ್ ಇನ್‌ಸ್ಟಾಲ್", "ರಿಮೋಟ್ ಆಕ್ಸೆಸ್"
        ], 20)
    ]

    warnings = []
    score = 0

    for key, keywords, points in rules:

        if any(word in text for word in keywords):
            warnings.append(key)
            score += points

    # Detect requests for 4-6 digit verification codes
    if re.search(r'\b\d{4,6}\b', text):
        if "otp" not in warnings:
            warnings.append("otp")
            score += 10

    score = min(score, 100)

    if score >= 60:
        risk = "high"
    elif score >= 30:
        risk = "medium"
    else:
        risk = "low"

    return score, warnings, risk

# =====================================================
# MAIN APPLICATION TABS
# =====================================================

tab1, tab2, tab3 = st.tabs([
    "🔍 " + t["analyze"] ,
    "📜 " + t["history"],
    "📊 " + t["analytics"]
])

# =====================================================
# TAB 1: MESSAGE ANALYSIS
# =====================================================

with tab1:

    st.subheader(t["message"])

    user_message = st.text_area(
        t["placeholder"],
        height=160,
        key="message_input"
    )

    analyze_clicked = st.button(
        t["analyze"],
        use_container_width=True
    )

    if analyze_clicked:

        if not user_message.strip():
            st.warning(t["empty"])

        else:

            score, warnings, risk = analyze_message(
                user_message
            )

            result = {
                "score": score,
                "warnings": warnings,
                "risk": risk
            }

            st.session_state.last_result = result

            st.session_state.history.append({
                "Time": datetime.now().strftime(
                    "%d-%m-%Y %H:%M:%S"
                ),
                "Message": user_message[:80],
                "Risk Score": score,
                "Risk Level": risk.upper()
            })

    # DISPLAY RESULT

    if st.session_state.last_result is not None:

        result = st.session_state.last_result

        st.divider()

        st.header(t["result"])

        score = result["score"]
        risk = result["risk"]

        st.metric(t["risk"], f"{score}/100")

        st.progress(score)

        if risk == "high":
            st.error("🚨 " + t["high"])

        elif risk == "medium":
            st.warning("⚠️ " + t["medium"])

        else:
            st.success("✅ " + t["low"])

        # WARNING SIGNS

        st.subheader("⚠️ " + t["warnings"])

        if result["warnings"]:

            for warning in result["warnings"]:
                st.write("⚠️ " + t[warning])

        else:
            st.success(t["no_warnings"])

        # SAFETY ADVICE

        st.subheader("🛡️ " + t["advice"])

        for i in range(1, 5):
            st.write(f"**{i}.** {t[f'advice{i}']}")

        st.info(t["disclaimer"])

# =====================================================
# TAB 2: ANALYSIS HISTORY
# =====================================================

with tab2:

    st.header("📜 " + t["history"])

    if st.session_state.history:

        st.dataframe(
            st.session_state.history,
            use_container_width=True,
            hide_index=True
        )

        if st.button(t["clear"], key="clear_history"):

            st.session_state.history = []
            st.session_state.last_result = None

            st.rerun()

    else:
        st.info(t["no_history"])

# =====================================================
# TAB 3: ANALYTICS DASHBOARD
# =====================================================

with tab3:

    st.header("📊 " + t["analytics"])

    history = st.session_state.history

    if history:

        total = len(history)

        average = sum(
            item["Risk Score"] for item in history
        ) / total

        high_count = sum(
            item["Risk Level"] == "HIGH"
            for item in history
        )

        medium_count = sum(
            item["Risk Level"] == "MEDIUM"
            for item in history
        )

        low_count = sum(
            item["Risk Level"] == "LOW"
            for item in history
        )

        col1, col2 = st.columns(2)

        with col1:
            st.metric(t["total"], total)

        with col2:
            st.metric(t["average"], f"{average:.1f}/100")

        st.divider()

        st.subheader("Risk Distribution")

        st.write(f"🔴 High Risk: {high_count}")
        st.write(f"🟡 Medium Risk: {medium_count}")
        st.write(f"🟢 Low Risk: {low_count}")

        st.bar_chart({
            "Messages": [
                high_count,
                medium_count,
                low_count
            ]
        }, x_label="Risk Category",
           y_label="Number of Messages")

        st.subheader("Risk Score Trend")

        scores = [
            item["Risk Score"] for item in history
        ]

        st.line_chart(scores)

    else:
        st.info(t["no_history"])

# =====================================================
# FOOTER
# =====================================================

st.divider()

st.markdown(
    "<center>🛡️ <b>ScamShield AI</b> | MINEARENA 1.0</center>",
    unsafe_allow_html=True
)

st.caption(t["footer"])