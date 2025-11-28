import streamlit as st
import pandas as pd
from datetime import datetime
import os

# Konfiguracja strony
st.set_page_config(page_title="Dziennik HALT", page_icon="🛑")

# Tytuł i nagłówek
st.title("🛑 Dziennik HALT")
st.subheader("Zatrzymaj się, zanim zjesz.")

# Plik do zapisu historii
DATA_FILE = "historia_halt.csv"

# Funkcja do ładowania danych
def load_data():
    if os.path.exists(DATA_FILE):
        return pd.read_csv(DATA_FILE)
    return pd.DataFrame(columns=["Data", "Godzina", "Głodny", "Zły", "Samotny", "Zmęczony", "Decyzja"])

# Funkcja do zapisu danych
def save_data(new_entry):
    df = load_data()
    df = pd.concat([df, pd.DataFrame([new_entry])], ignore_index=True)
    df.to_csv(DATA_FILE, index=False)

# --- INTERFEJS GŁÓWNY ---

st.write("---")
st.info("Czujesz chęć jedzenia? Zaznacz szczerze, co teraz czujesz:")

col1, col2 = st.columns(2)

with col1:
    h = st.checkbox("Hungry (Głodny fizycznie?)")
    a = st.checkbox("Angry (Zły / Zestresowany?)")

with col2:
    l = st.checkbox("Lonely (Samotny / Znudzony?)")
    t = st.checkbox("Tired (Zmęczony?)")

btn = st.button("Sprawdź wynik")

if btn:
    now = datetime.now()
    date_str = now.strftime("%Y-%m-%d")
    time_str = now.strftime("%H:%M")
    
    advice = ""
    status = ""

    # Logika aplikacji
    if h and not (a or l or t):
        status = "JEDZ"
        advice = "✅ To głód fizyczny. Smacznego! Pamiętaj o białku."
        st.success(advice)
    elif h and (a or l or t):
        status = "UWAGA"
        advice = "⚠️ Jesteś głodny, ale też emocjonalny. Zjedz, ale powoli i bez telefonu."
        st.warning(advice)
    elif not h and (a or l or t):
        status = "STOP"
        st.error("⛔ To nie jest głód!")
        if a: st.write("- Jesteś Zły/Stres? -> Zrób 10 głębokich wdechów lub idź na spacer.")
        if l: st.write("- Jesteś Samotny/Nuda? -> Zadzwoń do kogoś lub włącz muzykę.")
        if t: st.write("- Jesteś Zmęczony? -> Wypij wodę i połóż się na 15 min.")
    elif not (h or a or l or t):
         status = "NAWYK"
         st.info("🤔 Nie zaznaczyłeś niczego. To może być po prostu nawyk. Wypij szklankę wody.")

    # Zapis do bazy
    entry = {
        "Data": date_str,
        "Godzina": time_str,
        "Głodny": "Tak" if h else "Nie",
        "Zły": "Tak" if a else "Nie",
        "Samotny": "Tak" if l else "Nie",
        "Zmęczony": "Tak" if t else "Nie",
        "Decyzja": status
    }
    save_data(entry)

# --- HISTORIA ---
st.write("---")
with st.expander("📜 Zobacz historię wpisów"):
    df = load_data()
    if not df.empty:
        # Sortowanie od najnowszych
        st.dataframe(df.iloc[::-1]) 
    else:
        st.write("Brak wpisów.")
