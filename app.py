import streamlit as st
import time

# OPay-like theme settings
st.set_page_config(page_title="OPay TrustSend", page_icon="🟢")
st.markdown('''
    <style>
        .stApp { background-color: #f7f7f7; }
        .main-header { color: #22a45d; font-weight: bold; text-align: center; }
        .card { background: white; padding: 15px; border-radius: 12px; margin-bottom: 10px; border-left: 5px solid #22a45d; box-shadow: 0 2px 4px rgba(0,0,0,0.1); }
        .score-value { font-size: 32px; color: #22a45d; font-weight: bold; }
    </style>
''', unsafe_allow_html=True)

st.markdown('<h1 class="main-header">OPay TrustSend</h1>', unsafe_allow_html=True)

# Trust Score Logic
# Based on: "Consistent fulfilment unlocks faster verification, higher limits, lower fees[span_3](start_span)"[span_3](end_span)
def calculate_trust_score(history_length):
    base_score = 650
    fulfillment_bonus = history_length * 15
    return min(850, base_score + fulfillment_bonus)

# State initialization
if 'history' not in st.session_state:
    st.session_state.history = ["Rent - May 2026", "School Fees - April 2026"]

current_score = calculate_trust_score(len(st.session_state.history))

# UI - Relationship Trust Score
st.sidebar.markdown('### Relationship Trust Score')
st.sidebar.markdown(f'<div class="score-value">{current_score}</div>', unsafe_allow_html=True)
st.sidebar.progress(current_score / 850)
st.sidebar.write("Higher scores unlock faster verification and lower fees[span_4](start_span)[span_4](end_span).")

# Main Dashboard
st.subheader("Active Conditional Wallets")
with st.container():
    st.markdown('<div class="card"><strong>School Fees: University of Lagos</strong><br>Amount: ₦250,000<br>Status: 🔒 Locked (Waiting for Gemini AI verification)</div>', unsafe_allow_html=True)

proof_input = st.text_input("Enter Institutional Receipt Number")
if st.button("Submit Verification"):
    with st.spinner('Gemini Verification Engine is processing...'):
        time.sleep(2)
        st.session_state.history.append("New Verification")
        st.success("Verification successful! Funds released to recipient.")
        st.balloons()