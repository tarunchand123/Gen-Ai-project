"""Streamlit entry point. Run: streamlit run main.py"""
import os

import streamlit as st
from dotenv import load_dotenv

from styles import CSS, coins_html, tile
from tools import CURRENCIES, convert, get_conversion_factor

load_dotenv()

st.set_page_config(page_title="Currency Converter 3D", page_icon="💱", layout="wide")


@st.cache_data(ttl=3600, show_spinner=False)
def fetch_rate(base: str, target: str, api_key: str) -> float:
    return get_conversion_factor.invoke(
        {"Base_currency": base, "target_currency": target, "api_key": api_key}
    )


def swap_currencies():
    st.session_state.from_cur, st.session_state.to_cur = (
        st.session_state.to_cur,
        st.session_state.from_cur,
    )


# ----------------------------------------------------------------------------
# Page
# ----------------------------------------------------------------------------
st.markdown(CSS, unsafe_allow_html=True)
st.markdown(coins_html(), unsafe_allow_html=True)

st.session_state.setdefault("from_cur", "USD")
st.session_state.setdefault("to_cur", "INR")

with st.sidebar:
    st.markdown("### Settings")
    typed_key = st.text_input(
        "exchangerate-api key",
        value="",
        type="password",
        placeholder="Optional if EXCHANGE_API_KEY is in .env",
    )
    api_key = typed_key.strip() or os.getenv("EXCHANGE_API_KEY", "")
    st.caption("Rates are cached for 1 hour to save your API quota.")
    if st.button("Refresh rates now", use_container_width=True):
        fetch_rate.clear()
        st.rerun()

st.markdown(
    "<div class='hero'><div class='title'>Currency Converter</div>"
    "<div class='sub'>Live exchange rates, powered by your two LangChain tools</div></div>",
    unsafe_allow_html=True,
)

c_amount, c_from, c_swap, c_to = st.columns([1.2, 1.5, 0.5, 1.5], vertical_alignment="bottom")
with c_amount:
    amount = st.number_input("Amount", min_value=0.0, value=9.0, step=1.0, format="%.2f")
with c_from:
    from_cur = st.selectbox(
        "From", list(CURRENCIES), key="from_cur", format_func=lambda c: f"{c} - {CURRENCIES[c]}"
    )
with c_swap:
    st.button("⇄", on_click=swap_currencies, help="Swap currencies", use_container_width=True)
with c_to:
    to_cur = st.selectbox(
        "To", list(CURRENCIES), key="to_cur", format_func=lambda c: f"{c} - {CURRENCIES[c]}"
    )

if not api_key:
    st.markdown(
        "<div class='card3d'><b>API key needed</b><br>"
        "Add <code>EXCHANGE_API_KEY=your_key</code> to your <code>.env</code> file and restart, "
        "or paste the key in the sidebar.</div>",
        unsafe_allow_html=True,
    )
    st.stop()

try:
    rate = fetch_rate(from_cur, to_cur, api_key)
    result = convert.invoke({"base_currency_value": amount, "conversion_rate": rate})
except Exception as e:
    st.error(f"Could not fetch the rate: {e}")
    st.stop()

st.markdown(
    f"<div class='result'><div class='eq'>{amount:,.2f} {from_cur} =</div>"
    f"<div class='big'>{result:,.2f} {to_cur}</div>"
    f"<div class='rate'>1 {from_cur} = {rate:,.4f} {to_cur}</div></div>",
    unsafe_allow_html=True,
)

reverse = (1 / rate) if rate else 0
st.markdown(
    "<div class='tiles'>"
    + tile(f"1 {from_cur} in {to_cur}", f"{rate:,.4f}")
    + tile(f"1 {to_cur} in {from_cur}", f"{reverse:,.4f}")
    + tile("Converted amount", f"{result:,.4f}")
    + "</div>",
    unsafe_allow_html=True,
)

with st.expander("Tool calls behind this result"):
    st.code(
        f'get_conversion_factor(Base_currency="{from_cur}", target_currency="{to_cur}")  ->  {rate}\n'
        f"convert(base_currency_value={amount}, conversion_rate={rate})  ->  {result}",
        language="python",
    )
