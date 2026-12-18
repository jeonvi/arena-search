import streamlit as st
from search_smart import search

st.set_page_config(page_title="The Search Games", page_icon="🔥", layout="centered")

st.markdown("""
<style>
    .stApp { background-color: #0e0e0e; color: #d4af37; }
    h1 { color: #ff4500; text-align: center; font-family: 'Courier New', monospace;
         text-transform: uppercase; letter-spacing: 3px; text-shadow: 2px 2px 8px #ff4500; }
    .stTextInput > div > div > input { background-color: #1a1a1a; color: #d4af37;
         border: 2px solid #ff4500; border-radius: 5px; }
    h3 { color: #d4af37; border-bottom: 1px solid #ff4500; padding-bottom: 5px;
         font-family: 'Courier New', monospace; }
    p { color: #cccccc; font-size: 16px; }
</style>
""", unsafe_allow_html=True)

st.markdown("<h1>Добро пожаловать на Арену Поиска</h1>", unsafe_allow_html=True)
st.markdown("<p style='text-align: center; color: #ff4500; font-weight: bold;'>Пусть удача всегда будет с тобой.</p>", unsafe_allow_html=True)

question = st.text_input("Введите ваш вопрос (на русском или английском):", "как открыть файл")

if question:
    with st.spinner('Судьба ищет ответ...'):
        results = search(question, top=5)
        st.write("---")
        st.markdown(f"**Результаты для запроса:** *{question}*")
        for i, r in enumerate(results, 1):
            st.markdown(f"<h3>{i}. {r['title']}</h3>", unsafe_allow_html=True)
            st.write(r["text"][:400] + "...")
            st.write("")