import streamlit as st
import random

# Configurações da página
st.set_page_config(page_title="Para o meu Bobby Hobbit ❤️", page_icon="💖")

# Estilização
st.markdown("""
    <style>
    .main {
        background-color: #fff5f5;
    }
    .stButton>button {
        background-color: #ff4b4b;
        color: white;
        border-radius: 20px;
        border: none;
        padding: 10px 24px;
    }
    </style>
    """, unsafe_allow_html=True)

st.title("💖 Razões pelas quais eu amo meu Bebezinho Bobby Hobbit")
st.write("Sempre que bater a saudade ou quiser um sorriso, clique no botão abaixo.")

# 1. Sua lista de motivos
motivos = [
    "Suas covinhas fofas.",
    "Suas mãozinhas de bebê",
    "Pela forma como você consegue me fazer rir mesmo nos dias difíceis.",
    "Pela forma que você acha que pode conquistar tudo (e vai)",
    "Pelas nossas conversas que parecem durar apenas minutos, de tão boas.",
    "Pelo simples fato de você ser quem você é.",
]

# 2. Inicializar a memória do site (Session State) para não repetir
if 'lista_misturada' not in st.session_state or len(st.session_state.lista_misturada) == 0:
    st.session_state.lista_misturada = motivos.copy()
    random.shuffle(st.session_state.lista_misturada)

# 3. Botão único que retira um item sem repetir
if st.button('Gerar um motivo especial'):
    # Pega o último item e remove da lista temporária
    escolha = st.session_state.lista_misturada.pop()
    
    st.balloons()
    st.info(f"✨ {escolha}")
    
    # Aviso caso os motivos acabem (para ele saber que vai recomeçar)
    if len(st.session_state.lista_misturada) == 0:
        st.write("Você viu todos os motivos! Clique novamente para recomeçar. 🥰")

# Rodapé
st.markdown("---")
st.caption("Feito com ❤️ e Python especialmente para você.")