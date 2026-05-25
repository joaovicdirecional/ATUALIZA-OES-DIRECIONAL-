import streamlit as st
import pandas as pd
from datetime import datetime

# --- CONFIGURAÇÃO VISUAL ---
st.set_page_config(page_title="Elite Broker Hub", layout="wide", page_icon="🏢")

# Estilização Premium
st.markdown("""
    <style>
    .main { background-color: #0e1117; }
    .stButton>button { width: 100%; border-radius: 5px; background-color: #D4AF37; color: black; font-weight: bold; }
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

# --- FUNÇÃO PARA CARREGAR DADOS ---
@st.cache_data
def carregar_dados():
    try:
        # Lê o arquivo CSV que está no seu repositório
        df = pd.read_csv("tabela.csv")
        return df
    except Exception as e:
        st.error(f"Erro ao carregar tabela.csv: {e}")
        return pd.DataFrame(columns=["Empreendimento", "Link_PDF"])

# --- SISTEMA DE ACESSOS ---
def registrar_acesso():
    with open("log_acessos.txt", "a") as f:
        f.write(f"Acesso: {datetime.now().strftime('%d/%m/%Y %H:%M:%S')}\n")

def ler_acessos():
    try:
        with open("log_acessos.txt", "r") as f:
            return len(f.readlines())
    except: return 0

registrar_acesso()
df_tabela = carregar_dados()

# --- SIDEBAR ---
st.sidebar.title("💎 Elite Hub")
menu = st.sidebar.radio("Navegação", ["🏢 Empreendimentos", "📸 Material de Vendas", "🎁 Campanha do Mês", "📍 Stands", "🔐 Admin"])

# --- CONTEÚDO ---

if menu == "🏢 Empreendimentos":
    st.title("Tabelas de Vendas")
    st.markdown("Selecione o empreendimento para visualizar a tabela atualizada.")

    if not df_tabela.empty:
        # Menu de seleção puxando os nomes da coluna 'Empreendimento'
        opcao = st.selectbox(
            "Escolha o Empreendimento:",
            df_tabela["Empreendimento"].unique()
        )

        # Filtra os dados da linha selecionada
        dados_selecionados = df_tabela[df_tabela["Empreendimento"] == opcao].iloc[0]

        # Interface do item selecionado
        st.markdown(f"""
            <div class="card">
                <h2>{dados_selecionados['Empreendimento']}</h2>
                <p>Clique no botão abaixo para abrir a tabela oficial em PDF.</p>
            </div>
        """, unsafe_allow_html=True)

        # Botão de Link que abre o PDF
        st.link_button(f"🚀 Abrir Tabela: {opcao}", dados_selecionados["Link_PDF"])
    else:
        st.warning("Nenhum dado encontrado no arquivo tabela.csv.")

elif menu == "📸 Material de Vendas":
    st.title("Material de Apoio")
    st.write("Fotos, vídeos e artes para redes sociais.")
    # Aqui você pode adicionar lógica similar para fotos/vídeos se quiser

elif menu == "🎁 Campanha do Mês":
    st.title("Campanha Ativa")
    st.success("🎯 Campanha de Maio: Venda e Ganhe!")

elif menu == "📍 Stands":
    st.title("Localização dos Stands")
    st.write("📍 Stand Central: Av. Brasil, 500")

elif menu == "🔐 Admin":
    st.title("Painel de Controle")
    senha = st.text_input("Senha", type="password")
    if senha == "1234":
        st.metric("Total de Acessos", ler_acessos())
        st.write("Dados Atuais da Tabela:", df_tabela)
