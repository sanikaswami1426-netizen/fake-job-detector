import streamlit as st

st.set_page_config(page_title="Fake Job Detector", page_icon="🕵️", layout="centered")

st.markdown("""
<style>
    .main { background-color: #FFF7FB; }
    .big-title {
        text-align: center;
        font-size: 42px;
        font-weight: 800;
        background: -webkit-linear-gradient(#FF4B8B, #7B61FF);
        -webkit-background-clip: text;
        -webkit-text-fill-color: transparent;
    }
    .subtitle { text-align: center; color: #666; font-size: 16px; margin-bottom: 20px; }
    .stButton>button {
        width: 100%;
        background: linear-gradient(90deg, #FF4B8B, #7B61FF);
        color: white;
        font-size: 20px;
        font-weight: 700;
        border-radius: 15px;
        padding: 12px;
        border: none;
    }
    .result-box {
        padding: 20px;
        border-radius: 15px;
        text-align: center;
        font-size: 22px;
        font-weight: 700;
        margin-top: 15px;
    }
    .fake { background-color: #FFE0E0; color: #D60000; border: 2px solid #FF6B6B; }
    .doubt { background-color: #FFF3CD; color: #856404; border: 2px solid #FFC107; }
    .safe { background-color: #D4EDDA; color: #155724; border: 2px solid #28A745; }
</style>
""", unsafe_allow_html=True)

st.markdown('<div class="big-title">🕵️ Fake Job Detector</div>', unsafe_allow_html=True)
st.markdown('<div class="subtitle">Job scam se bacho! Pehle check karo, phir apply karo ✨</div>', unsafe_allow_html=True)

col1, col2, col3 = st.columns(3)
with col1:
    st.info("💰 Paise maange? = FAKE")
with col2:
    st.info("📱 WhatsApp Job? = FAKE")
with col3:
    st.info("⚡ Urgent Hiring? = Doubt")

st.write("---")

job_text = st.text_area("📋 Job Description Yaha Paste Karo 👇", height=180, placeholder="Example: Urgent hiring! Work from home... Earn 50000... Whatsapp karo...")

if st.button("🔍 CHECK KARO - Fake hai ya Real?"):
    if job_text.strip() == "":
        st.warning("⚠️ Pehle kuch paste toh karo!")
    else:
        text = job_text.lower()
        score = 0
        reasons = []

        money_words = ["fee", "fees", "charges", "deposit", "payment", "pay ", "investment", "registration", "security money", "refundable", "₹", "rs.", "rupees"]
        if any(w in text for w in money_words):
            score += 50
            reasons.append("💸 Paise / Fee / Deposit maang raha hai")

        if "whatsapp" in text or "telegram" in text:
            score += 30
            reasons.append("📱 Whatsapp / Telegram pe bula raha hai")

        if "no experience" in text or "without interview" in text or "no interview" in text:
            score += 20
            reasons.append("🎓 Bina experience / Bina interview ke job")

        if "50000" in text or "60000" in text or "80000" in text or "per day" in text:
            score += 20
            reasons.append("🤑 Bahut zyada salary ka lalach")

        if "urgent" in text or "immediate" in text or "today only" in text or "limited seats" in text:
            score += 15
            reasons.append("⚡ Urgent / Limited seats bolke pressure daal raha hai")

        if "work from home" in text and ("copy paste" in text or "easy work" in text or "simple work" in text):
            score += 20
            reasons.append("💻 Copy-paste / Easy Work From Home")

        st.write("---")
        st.subheader(f"📊 Risk Score: {score}%")
        st.progress(min(score, 100) / 100)

        if score >= 40:
            st.markdown(f'<div class="result-box fake">🚨 FAKE HAI! BILKUL APPLY MAT KARNA!</div>', unsafe_allow_html=True)
        elif score >= 20:
            st.markdown(f'<div class="result-box doubt">🟡 DOUBTFUL HAI! Soch samajh ke apply karo</div>', unsafe_allow_html=True)
        else:
            st.markdown(f'<div class="result-box safe">✅ SAFE LAG RAHA HAI! Apply kar sakti ho</div>', unsafe_allow_html=True)

        if reasons:
            st.write("### 👀 Kyu laga Fake?")
            for r in reasons:
                st.write(f"- {r}")

st.write("---")
st.markdown("<p style='text-align:center; color: grey; font-size:12px;'>Made with 💖 by Sanika | Stay Safe from Scams</p>", unsafe_allow_html=True)
