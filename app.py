import streamlit as st
import pandas as pd
from datetime import datetime

# --- CONFIGURAÇÃO VISUAL ---
st.set_page_config(page_title="Elite Broker Hub", layout="wide", page_icon="🏢")

# CSS para deixar o app com cara de "Premium" (Dark Mode e Cards)
st.markdown("""
    <style>
    .main { background-color: #0e1117; }
    .stButton>button { width: 100%; border-radius: 5px; height: 3em; background-color: #gold; color: black; }
    .card {
        background-color: #1e1e1e;
        padding: 20px;
        border-radius: 10px;
        border-left: 5px solid #D4AF37;
        margin-bottom: 20px;
    }
    h1, h2, h3 { color: #D4AF37 !important; }
    </style>
    """, unsafe_allow_html=True)

# --- SISTEMA DE LOGS (CONTADOR DE ACESSOS) ---
def registrar_acesso():
    with open("log_acessos.txt", "a") as f:
        f.write(f"Acesso em: {datetime.now().strftime('%d/%m/%Y %H:%M:%S')}\n")

def ler_acessos():
    try:
        with open("log_acessos.txt", "r") as f:
            return len(f.readlines())
    except:
        return 0

# Registrar acesso toda vez que o app rodar
registrar_acesso()

# --- SIDEBAR (NAVEGAÇÃO) ---
st.sidebar.title("💎 Elite Hub")
menu = st.sidebar.radio("Navegação", ["🏢 Empreendimentos", "📸 Material de Vendas", "🎁 Campanha do Mês", "📍 Stands de Vendas", "🔐 Painel Admin"])

# --- CONTEÚDO ---

if menu == "🏢 Empreendimentos":
    st.title("Empreendimentos Disponíveis")
    
    # Exemplo de Card de Empreendimento
    col1, col2 = st.columns(2)
    
    with col1:
        st.markdown('<div class="card"><h3>Residencial Golden Tower</h3><p>Status: Lançamento<p></div>', unsafe_allow_html=True)
        st.image("https://via.placeholder.com/400x200") # Link da foto do prédio
        if st.button("Ver Tabela de Preços (PDF)", key="btn1"):
            st.info("Download do PDF Iniciado...")
            
    with col2:
        st.markdown('<div class="card"><h3>Loteamento Blue Garden</h3><p>Status: Pronto para construir<p></div>', unsafe_allow_html=True)
        st.image("https://via.placeholder.com/400x200")
        if st.button("Ver Tabela de Preços (PDF)", key="btn2"):
            st.info("Download do PDF Iniciado...")

elif menu == "📸 Material de Vendas":
    st.title("Fotos e Vídeos para Redes Sociais")
    aba_foto, aba_video = st.tabs(["📸 Fotos", "🎥 Vídeos"])
    
    with aba_foto:
        st.write("Baixe as fotos em alta resolução:")
        st.image(["https://via.placeholder.com/200", "https://via.placeholder.com/200"], width=200)
        
    with aba_video:
        st.write("Vídeos para Reels/Stories:")
        st.video("https://www.youtube.com/watch?v=dQw4w9WgXcQ") # Exemplo de link de vídeo

elif menu == "🎁 Campanha do Mês":
    st.title("Campanha de Incentivo - Maio")
    st.success("🎯 Venda 2 unidades e ganhe uma viagem para Gramado!")
    st.markdown("""
    - **Regra:** Válido para o Residencial Golden.
    - **Período:** 01/05 a 31/05.
    - **Premiação:** Viagem com acompanhante.
    """)

elif menu == "📍 Stands de Vendas":
    st.title("Localização dos Stands")
    st.info("Clique no link para abrir o Google Maps diretamente.")
    st.write("📍 **Stand Golden Tower:** Av. Principal, 1234 - [Abrir no Maps](https://google.com/maps)")
    st.write("📍 **Stand Blue Garden:** Rodovia Sul, Km 10 - [Abrir no Maps](https://google.com/maps)")

elif menu == "🔐 Painel Admin":
    st.title("Área do Gestor")
    senha = st.text_input("Digite a senha mestre", type="password")
    
    if senha == "1234": # Altere sua senha aqui
        st.subheader("📈 Estatísticas de Uso")
        total = ler_acessos()
        st.metric("Total de Acessos ao Sistema", total)
        
        st.subheader("🔄 Atualizar Informações")
        upload_pdf = st.file_uploader("Subir nova tabela", type="pdf")
        if st.button("Atualizar Sistema"):
            st.success("Sistema atualizado e corretores notificados!")
    elif senha != "":
        st.error("Senha incorreta.")
