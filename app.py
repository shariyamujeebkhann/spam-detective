
import streamlit as st
import pandas as pd
from sklearn.feature_extraction.text import CountVectorizer
from sklearn.naive_bayes import MultinomialNB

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

@st.cache_resource
def load_model():
    old = pd.read_csv("SMSSpamCollection", sep="\t",
                      names=["label", "text"], quoting=3)
    indian = pd.read_csv("indian_messages.csv")
    df = pd.concat([old] + [indian] * 3)
    vectorizer = CountVectorizer()
    counts = vectorizer.fit_transform(df["text"])
    model = MultinomialNB()
    model.fit(counts, df["label"])
    return vectorizer, model

# MESSAGE INPUT
msg = st.text_area(
    "💌 Enter your message here:",
    placeholder="Example: Win a free prize today!",
    height=150
)

@st.cache_resource
def load_model():
    old = pd.read_csv("SMSSpamCollection", sep="\t",
                      names=["label", "text"], quoting=3)
    indian = pd.read_csv("indian_messages.csv")
    df = pd.concat([old] + [indian] * 3)
    vectorizer = CountVectorizer()
    counts = vectorizer.fit_transform(df["text"])
    model = MultinomialNB()
    model.fit(counts, df["label"])
    return vectorizer, model

vectorizer, model = load_model()

# SCAN BUTTON
if st.button("🔍 SCAN MY MESSAGE"):

    if not msg.strip():
        st.warning("Please enter a message first! 💗")

    else:
        counts = vectorizer.transform([msg])
        result = model.predict(counts)[0]
        chance = model.predict_proba(counts)[0][1] * 100

        words = [w.strip("!.,?") for w in msg.lower().split()]
        ask_words = ["send", "share", "tell", "give", "bhejo",
                     "bhejiye", "batao", "batayein"]
        safe_words = ["not", "never", "na", "mat"]

        asks = False
        safe = False
        for word in words:
            if word in ask_words:
                asks = True
            if word in safe_words:
                safe = True

        if "otp" in words and asks and not safe:
            result = "spam"

        if result == "spam":
            title = "🚨 SPAM DETECTED!"
            note = "❤️ Stay safe online!"
        else:
            title = "🌸 SAFE MESSAGE!"
            note = "💚 Looks like a normal message."

        st.markdown(f"""
        <div class="result-card">
            <h2>{title}</h2>
            <h3>{note}</h3>
        </div>
        """, unsafe_allow_html=True)

        st.metric("💗 Spam Probability", f"{chance:.1f}%")
        if "otp" in msg.lower():
            st.warning("⚠️ Never share your OTP with anyone!")
