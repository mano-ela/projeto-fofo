import streamlit as st
import random

# Configurações da página (título que aparece na aba do navegador)
st.set_page_config(page_title="Para o meu Bobby Hobbit ❤️", page_icon="💖")

# Estilização básica para deixar mais "fofo"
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

st.title("💖 Razões pelas quais eu amo você")
st.write("Sempre que bater a saudade ou quiser um sorriso, clique no botão abaixo.")

# Sua lista personalizada de motivos
motivos = [
    "Suas covinhas fofas.",
    "Suas mãozinhas de bebê",
    "Pela forma como você consegue me fazer rir mesmo nos dias difíceis.",
    "Pelas nossas conversas que parecem durar apenas minutos, de tão boas.",
    "Pelo simples fato de você ser quem você é.",
    # Adicione quantos motivos você quiser aqui!
]

# Botão interativo
if st.button('Gerar um motivo especial'):
    escolha = random.choice(motivos)
    
    # Efeito visual de balões subindo na tela
    st.balloons()
    
    # Exibe o motivo em um destaque bonito
    st.info(f"✨ {escolha}")

# Rodapé carinhoso
st.markdown("---")
st.caption("Feito com ❤️ e Python especialmente para você.")