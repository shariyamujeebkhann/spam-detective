import streamlit as st

st.set_page_config(
    page_title="Spam Detective 💗",
    page_icon="💌"
)

st.title("💌 Spam Detective")
st.subheader("Your cute little message detective 🔍")

msg = st.text_area("Enter your message here ✨")

spam_words = ["win", "free", "prize"]

if st.button("🔍 Scan Message"):
    words = msg.lower().split()
    score = 0

    for word in words:
        word = word.strip("!.,?")
        if word in spam_words:
            score += 1

    if score == 0:
        st.success("🌸 Safe Message!")
    elif score == 1:
        st.warning("🔍 Suspicious Message!")
    else:
        st.error("🚨 Spam Detected!")

    st.metric("Spam Score", score)
