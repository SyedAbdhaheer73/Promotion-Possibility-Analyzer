import streamlit as st

from parser import parse_conversation, conversation_stats
from signals import score_phrases
from scorer import career_momentum

st.set_page_config(page_title="Manager Tone Analyzer", layout="centered")

st.title("🏅 Promotion Possibility Analyzer")

st.write("")  # spacing
st.write("")  # spacing

st.subheader(
    "Paste your conversation with your manager. "
    "We'll estimate promotion signals based on tone and intent."
)

conversation = st.text_area(
    "Conversation (use 'Manager:' and 'You:')",
    height=250
)

if st.button("Analyze"):
    messages = parse_conversation(conversation)
    signals = score_phrases(messages)
    stats = conversation_stats(messages)

    momentum = career_momentum(signals, stats)

    st.metric("Career Momentum Score", f"{momentum} / 100")

    st.write("### Signal Breakdown")
    st.write(signals)
    st.write(stats)
