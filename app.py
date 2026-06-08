import streamlit as st
import pandas as pd
from datetime import datetime

# Admin uchun kod
ADMIN_CODE = "7084"

# Ma'lumotlarni saqlash uchun (session_state)
if 'db' not in st.session_state:
    st.session_state.db = pd.DataFrame(columns=["Ism", "Jins", "Tanlov", "Vaqt"])

# Sahifa konfiguratsiyasi
st.set_page_config(page_title="Sirli Xabar", page_icon="❤️")

# 1. Kirish oynasi
if 'logged_in' not in st.session_state:
    st.title("🔐 Xush kelibsiz!")
    kod = st.text_input("Kod kiriting:", type="password")
    
    if kod == ADMIN_CODE:
        st.session_state.admin = True
        st.session_state.logged_in = True
    elif kod == "2013":
        st.session_state.admin = False
        st.session_state.logged_in = True
        st.session_state.user_info = st.text_input("Ismingizni kiriting:")
        st.session_state.gender = st.selectbox("Jinsingiz:", ["Girl", "Boy"])
    else:
        if kod: st.error("Noto'g'ri kod!")

# 2. Asosiy dastur
if 'logged_in' in st.session_state:
    if st.session_state.get('admin'):
        st.header("👑 Admin Panel")
        st.write("Foydalanuvchilar statistikasi:")
        st.table(st.session_state.db)
    else:
        st.title("❤️ I love you")
        st.subheader("You love me?")
        
        col1, col2 = st.columns(2)
        
        if col1.button("a) Yes"):
            st.balloons()
            st.success("Men ham seni sevaman! 🎉")
            # Ma'lumotni saqlash
            new_data = {"Ism": st.session_state.user_info, "Jins": st.session_state.gender, "Tanlov": "Yes", "Vaqt": datetime.now().strftime("%H:%M:%S")}
            st.session_state.db = pd.concat([st.session_state.db, pd.DataFrame([new_data])], ignore_index=True)
            
        if col2.button("b) No"):
            st.warning("Bro, sen adashib bosib yubormadingmi? 🤔")
            # Ma'lumotni saqlash
            new_data = {"Ism": st.session_state.user_info, "Jins": st.session_state.gender, "Tanlov": "No", "Vaqt": datetime.now().strftime("%H:%M:%S")}
            st.session_state.db = pd.concat([st.session_state.db, pd.DataFrame([new_data])], ignore_index=True)
