import streamlit as st
import requests
import pandas as pd

API_URL = "http://127.0.0.1:8000"

st.set_page_config(page_title="AI Comment Analyzer", layout="wide")

# -------------------------
# CUSTOM CSS (🔥 PREMIUM UI)
# -------------------------
st.markdown("""
<style>
body {
    background-color: #0e1117;
}

.title {
    font-size: 42px;
    font-weight: bold;
    background: linear-gradient(90deg, #00FF7F, #00CFFF);
    -webkit-background-clip: text;
    -webkit-text-fill-color: transparent;
}

.card {
    padding: 15px;
    border-radius: 15px;
    margin-bottom: 10px;
    background: rgba(255,255,255,0.05);
    backdrop-filter: blur(10px);
    transition: 0.3s;
}

.card:hover {
    transform: scale(1.02);
    background: rgba(255,255,255,0.08);
}

.positive {
    border-left: 5px solid #00FF7F;
}

.negative {
    border-left: 5px solid #FF4B4B;
}

.neutral {
    border-left: 5px solid #AAAAAA;
}

.section-title {
    font-size: 22px;
    font-weight: bold;
    margin-top: 20px;
}
</style>
""", unsafe_allow_html=True)

# -------------------------
# HEADER
# -------------------------
st.markdown("<div class='title'>💬 AI Comment Analyzer</div>", unsafe_allow_html=True)
st.caption("Analyze comments with AI — fast, smart, beautiful 🚀")

# -------------------------
# INPUT
# -------------------------
st.markdown("### 📥 Input")

col1, col2 = st.columns(2)

with col1:
    comments_input = st.text_area("Write comments (one per line)")

with col2:
    youtube_url = st.text_input("🎥 YouTube URL")

# -------------------------
# BUTTON
# -------------------------
if st.button("🚀 Analyze Comments"):

    # Fetch comments
    if youtube_url:
        try:
            with st.spinner("Fetching YouTube comments..."):
                res = requests.get(f"{API_URL}/youtube-comments", params={"url": youtube_url})
                comments = res.json().get("comments", [])
        except:
            st.error("⚠️ Failed to fetch YouTube comments")
            st.stop()
    else:
        comments = [c.strip() for c in comments_input.split("\n") if c.strip()]

    if not comments:
        st.warning("No comments provided")
        st.stop()

    # Analyze
    try:
        with st.spinner("Analyzing with AI... ⏳"):
            response = requests.post(
                f"{API_URL}/analyze",
                json={"comments": comments}
            )
            results = response.json()["results"]
    except:
        st.error("⚠️ Backend not running")
        st.stop()

    st.success("✅ Analysis Complete!")

    # Separate
    positive, negative, neutral = [], [], []

    for r in results:
        if r["sentiment"] == "positive":
            positive.append(r["comment"])
        elif r["sentiment"] == "negative":
            negative.append(r["comment"])
        else:
            neutral.append(r["comment"])

    # -------------------------
    # DISPLAY
    # -------------------------
    st.markdown("## 📊 Results")

    col1, col2, col3 = st.columns(3)

    # POSITIVE
    with col1:
        st.markdown("<div class='section-title'>🟢 Positive</div>", unsafe_allow_html=True)
        for c in positive:
            st.markdown(f"<div class='card positive'>💬 {c}</div>", unsafe_allow_html=True)

    # NEGATIVE
    with col2:
        st.markdown("<div class='section-title'>🔴 Negative</div>", unsafe_allow_html=True)
        for c in negative:
            st.markdown(f"<div class='card negative'>💬 {c}</div>", unsafe_allow_html=True)

    # NEUTRAL
    with col3:
        st.markdown("<div class='section-title'>⚪ Neutral</div>", unsafe_allow_html=True)
        for c in neutral:
            st.markdown(f"<div class='card neutral'>💬 {c}</div>", unsafe_allow_html=True)

    # -------------------------
    # CHART
    # -------------------------
    st.markdown("## 📈 Sentiment Overview")

    data = {
        "positive": len(positive),
        "negative": len(negative),
        "neutral": len(neutral)
    }

    st.bar_chart(data)

    # -------------------------
    # DOWNLOAD
    # -------------------------
    st.markdown("## 📥 Export")

    df = pd.DataFrame(results)
    csv = df.to_csv(index=False)

    st.download_button(
        label="⬇️ Download Results CSV",
        data=csv,
        file_name="sentiment_results.csv",
        mime="text/csv"
    )