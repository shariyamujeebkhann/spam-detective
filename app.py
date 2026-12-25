
import streamlit as st
import re

# PAGE CONFIG
st.set_page_config(
    page_title="Spam Detective 💌",
    page_icon="🔍",
    layout="centered"
)

# CUTE PINK THEME
st.markdown("""
<style>
.stApp {
    background: linear-gradient(135deg, #fff0f7, #f3e5ff);
}

h1 {
    color: #b03080 !important;
    text-align: center;
    font-size: 45px !important;
}

h2, h3 {
    color: #9b4d96 !important;
}

.stTextArea textarea {
    background-color: #ffffff;
    color: #63345e;
    border: 2px solid #e6a8d7;
    border-radius: 15px;
    font-size: 18px;
}

.stButton button {
    background-color: #f04dab;
    color: white;
    border-radius: 20px;
    height: 55px;
    font-size: 20px;
    font-weight: bold;
    border: none;
    width: 100%;
}

.stButton button:hover {
    background-color: #d92f91;
    color: white;
}

.result-card {
    background-color: white;
    padding: 25px;
    border-radius: 25px;
    text-align: center;
    border: 3px solid #e8b7f5;
    margin-top: 20px;
}

.footer {
    text-align: center;
    color: #b17ab2;
    margin-top: 35px;
}
</style>
""", unsafe_allow_html=True)

# TITLE
st.markdown("# 💌 Spam Detective")

st.markdown(
    "<h3 style='text-align:center;'>"
    "Your cute little message detective 🔍"
    "</h3>",
    unsafe_allow_html=True
)

st.markdown(
    "<p style='text-align:center;font-size:50px;'>"
    "🕵️‍♀️ 🐱 💕"
    "</p>",
    unsafe_allow_html=True
)

st.write("")

# SPAM KEYWORDS
spam_words = ["win", "free", "prize"]

# MESSAGE INPUT
msg = st.text_area(
    "💌 Enter your message here:",
    placeholder="Example: Win a free prize today!",
    height=150
)

st.markdown("### 🎀 Spam Keywords")
st.write("🔍 win   |   free   |   prize")

# SCAN BUTTON
if st.button("🔍 SCAN MY MESSAGE"):

    if not msg.strip():

        st.warning("Please enter a message first! 💗")

    else:

        words = re.findall(r"\b[a-zA-Z]+\b", msg.lower())

        score = 0

        for word in words:

            if word in spam_words:
                score += 1

        st.markdown("<br>", unsafe_allow_html=True)

        if score == 0:

            st.markdown("""
            <div class="result-card">
                <h2>🌸 SAFE MESSAGE!</h2>
                <p>Your message looks clean.</p>
                <h3>💚 No spam keywords found!</h3>
            </div>
            """, unsafe_allow_html=True)

        elif score == 1:

            st.markdown("""
            <div class="result-card">
                <h2>🔍 SUSPICIOUS MESSAGE!</h2>
                <p>One spam keyword was detected.</p>
                <h3>⚠️ Please be careful!</h3>
            </div>
            """, unsafe_allow_html=True)

        else:

            st.markdown("""
            <div class="result-card">
                <h2>🚨 SPAM DETECTED!</h2>
                <p>Multiple spam keywords were detected.</p>
                <h3>❤️ Stay safe online!</h3>
            </div>
            """, unsafe_allow_html=True)

        st.metric("💗 Spam Score", score)

        if score > 0:

            detected = [
                word for word in words
                if word in spam_words
            ]

            st.write(
                "Detected Keywords:",
                ", ".join(detected)
            )

# FOOTER
st.markdown("""
<div class="footer">
    💕 Made with Python & lots of love 💕<br>
    Spam Detective © 2026
</div>
""", unsafe_allow_html=True)
