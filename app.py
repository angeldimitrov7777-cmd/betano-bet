import streamlit as st
import pandas as pd

# Твоят ID на таблицата
sheet_id = "1kD5pzXbdSIOKkw18mP82pndfbm3KPl328e6Cu3kubVQ"
url = f"https://docs.google.com/spreadsheets/d/{sheet_id}/gviz/tq?tqx=out:csv"

st.set_page_config(page_title="Betano-Bet Pro", layout="wide")
st.title("⚽ Betano Pro: Команден Център")

try:
    df = pd.read_csv(url)
    if df.empty:
        st.info("🔄 Очаквам данни за мачовете на 6-ти януари...")
    else:
        st.subheader("📊 Актуални Прогнози (Betano)")
        st.dataframe(df, use_container_width=True, hide_index=True, height=500)
except:
    st.error("Връзката е прекъсната. Провери 'Publish to web' в Google Sheets.")

st.markdown("---")
st.subheader("💬 Анализ и Бележки")
st.success("✅ Системата е онлайн. Всичко е изчистено!")
