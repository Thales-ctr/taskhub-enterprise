import streamlit as st
import sqlite3
import pandas as pd
from datetime import datetime

# 1. Configuração da Página
st.set_page_config(page_title="Enterprise Task Manager", page_icon="⚡", layout="wide")

# 2. DESIGN & ESTILIZAÇÃO CSS AVANÇADA (SaaS Premium)
st.markdown("""
<style>
    /* Fundo Gradiente Elegante */
    .stApp {
        background: radial-gradient(circle at 50% 0%, #1e1b4b 0%, #0f172a 60%, #020617 100%);
        color: #f8fafc;
        font-family: 'Inter', system-ui, -apple-system, sans-serif;
    }

    #MainMenu {visibility: hidden;}
    footer {visibility: hidden;}

    /* Topbar & Cabeçalhos */
    .title-gradient {
        background: linear-gradient(135deg, #38bdf8 0%, #818cf8 50%, #c084fc 100%);
        -webkit-background-clip: text;
        -webkit-text-fill-color: transparent;
        font-size: 2.6rem;
        font-weight: 800;
        letter-spacing: -0.02em;
    }
    
    .subtitle-text {
        color: #94a3b8;
        font-size: 1.1rem;
        font-weight: 400;
        margin-bottom: 15px;
    }

    /* Cards Estilizados (Glassmorphism) */
    .glass-card {
        background: rgba(15, 23, 42, 0.65);
        backdrop-filter: blur(16px);
        -webkit-backdrop-filter: blur(16px);
        border: 1px solid rgba(255, 255, 255, 0.08);
        border-radius: 16px;
        padding: 24px;
        box-shadow: 0 20px 25px -5px rgba(0, 0, 0, 0.4), 0 8px 10px -6px rgba(0, 0, 0, 0.4);
        margin-bottom: 1.5rem;
    }

    /* Container de Métricas Customizado */
    [data-testid="stMetricValue"] {
        font-size: 2.2rem !important;
        font-weight: 800 !important;
        color: #f8fafc !important;
    }

    [data-testid="stMetricLabel"] {
        font-size: 0.9rem !important;
        color: #94a3b8 !important;
        font-weight: 600 !important;
        text-transform: uppercase;
        letter-spacing: 0.05em;
    }

    div[data-testid="stMetric"] {
        background: rgba(30, 41, 59, 0.5);
        border: 1px solid rgba(255, 255, 255, 0.05);
        border-radius: 12px;
        padding: 16px 20px;
        box-shadow: 0 4px 6px -1px rgba(0, 0, 0, 0.2);
    }

    /* Botão Principal Estilizado */
    .stButton>button {
        width: 100%;
        background: linear-gradient(135deg, #4f46e5 0%, #3b82f6 100%);
        color: #ffffff;
        border: none;
        border-radius: 10px;
        padding: 12px 24px;
        font-weight: 600;
        font-size: 0.95rem;
        letter-spacing: 0.025em;
        transition: all 0.2s ease-in-out;
        box-shadow: 0 4px 14px 0 rgba(79, 70, 229, 0.4);
    }

    .stButton>button:hover {
        transform: translateY(-2px);
        box-shadow: 0 6px 20px 0 rgba(79, 70, 229, 0.6);
        background: linear-gradient(135deg, #4338ca 0%, #2563eb 100%);
    }

    /* Inputs e Selects */
    .stTextInput input, .stSelectbox div[data-baseweb="select"] {
        border-radius: 8px !important;
        border: 1px solid rgba(255, 255, 255, 0.12) !important;
        background-color: rgba(15, 23, 42, 0.8) !important;
        color: #f8fafc !important;
    }
    
    .stTextInput input:focus {
        border-color: #6366f1 !important;
        box-shadow: 0 0 0 2px rgba(99, 102, 241, 0.2) !important;
    }

    /* Sidebar Customizada */
    section[data-testid="stSidebar"] {
        background-color: #090d16;
        border-right: 1px solid rgba(255, 255, 255, 0.05);
    }
</style>
""", unsafe_allow_html=True)

# 3. CONEXÃO E CRIAÇÃO DO BANCO DE DADOS SQLITE
def init_db():
    conn = sqlite3.connect("tarefas.db")
    cursor = conn.cursor()
    cursor.execute("""
        CREATE TABLE IF NOT EXISTS tarefas (
            id INTEGER PRIMARY KEY AUTOINCREMENT,
            titulo TEXT NOT NULL,
            categoria TEXT NOT NULL,
            prioridade TEXT NOT NULL,
            status TEXT NOT NULL,
            data_criacao TEXT NOT NULL
        )
    """)
    conn.commit()
    conn.close()

init_db()

def executar_query(query, params=(), fetch=False):
    conn = sqlite3.connect("tarefas.db")
    cursor = conn.cursor()
    cursor.execute(query, params)
    dados = cursor.fetchall() if fetch else None
    conn.commit()
    conn.close()
    return dados

# --- CABEÇALHO DA APLICAÇÃO (PRINCIPAL / DIREITA) ---
st.markdown('<h1 class="title-gradient">⚡ TaskHub Enterprise</h1>', unsafe_allow_html=True)
st.markdown('<p class="subtitle-text">Sistema de Gestão Estratégica & Persistência SQL (CRUD)</p>', unsafe_allow_html=True)
st.markdown("---")

# --- MENU LATERAL (NAVEGAÇÃO / ESQUERDA) ---
st.sidebar.markdown("### ⚙️ Navegação")
opcao_menu = st.sidebar.radio(
    "Selecione o módulo:",
    ["📊 Dashboard / Listar (READ)", "➕ Nova Tarefa (CREATE)", "✏️ Editar Tarefa (UPDATE)", "❌ Excluir Tarefa (DELETE)"]
)

st.sidebar.markdown("---")
st.sidebar.info("👨‍💻 **Desenvolvido por:** Thales Câmara")

# -----------------------------------------------------------------------------
# C = CREATE (Criar Nova Tarefa)
# -----------------------------------------------------------------------------
if opcao_menu == "➕ Nova Tarefa (CREATE)":
    st.markdown("### ➕ Cadastrar Novo Registro")
    
    with st.form("form_criar"):
        titulo = st.text_input("Título do Projeto / Tarefa:", placeholder="Ex: Implementar módulo de pagamento")
        col1, col2 = st.columns(2)
        categoria = col1.selectbox("Categoria:", ["Desenvolvimento", "Estudos", "Infraestrutura", "Design", "Gestão"])
        prioridade = col2.selectbox("Prioridade:", ["Baixa", "Média", "Alta", "Urgente"])
        
        st.markdown("<br>", unsafe_allow_html=True)
        btn_salvar = st.form_submit_button("Salvar no Banco de Dados 💾")
        
        if btn_salvar:
            if titulo.strip() == "":
                st.error("⚠️ O título da tarefa não pode estar vazio.")
            else:
                data_atual = datetime.now().strftime("%d/%m/%Y %H:%M")
                executar_query(
                    "INSERT INTO tarefas (titulo, categoria, prioridade, status, data_criacao) VALUES (?, ?, ?, ?, ?)",
                    (titulo, categoria, prioridade, "Pendente", data_atual)
                )
                st.success(f"✅ Tarefa '{titulo}' registrada no SQLite!")

# -----------------------------------------------------------------------------
# R = READ (Visualizar e Filtrar Tarefas)
# -----------------------------------------------------------------------------
elif opcao_menu == "📊 Dashboard / Listar (READ)":
    dados = executar_query("SELECT * FROM tarefas", fetch=True)
    
    if not dados:
        st.info("ℹ️ Nenhuma tarefa cadastrada. Acesse o módulo 'Nova Tarefa' para iniciar.")
    else:
        df = pd.DataFrame(dados, columns=["ID", "Título", "Categoria", "Prioridade", "Status", "Data de Criação"])
        
        # Painel de Métricas Superior
        col1, col2, col3, col4 = st.columns(4)
        col1.metric("Total Registrado", len(df))
        col2.metric("Pendentes", len(df[df["Status"] == "Pendente"]))
        col3.metric("Em Andamento", len(df[df["Status"] == "Em Andamento"]))
        col4.metric("Concluídas", len(df[df["Status"] == "Concluída"]))
        
        st.markdown("<br>", unsafe_allow_html=True)
        
        # Filtros e Tabela
        st.markdown("### 🔍 Consulta de Registros")
        filtro_status = st.multiselect("Filtrar por Status:", options=["Pendente", "Em Andamento", "Concluída"], default=["Pendente", "Em Andamento", "Concluída"])
        df_filtrado = df[df["Status"].isin(filtro_status)]
        
        st.dataframe(df_filtrado, use_container_width=True, hide_index=True)

# -----------------------------------------------------------------------------
# U = UPDATE (Atualizar / Editar Tarefa)
# -----------------------------------------------------------------------------
elif opcao_menu == "✏️ Editar Tarefa (UPDATE)":
    st.markdown("### ✏️ Editar Registro")
    
    dados = executar_query("SELECT id, titulo FROM tarefas", fetch=True)
    
    if not dados:
        st.warning("⚠️ Não há tarefas cadastradas para edição.")
    else:
        opcoes_tarefas = {f"ID {item[0]} - {item[1]}": item[0] for item in dados}
        tarefa_selecionada = st.selectbox("Selecione a tarefa para atualizar:", list(opcoes_tarefas.keys()))
        id_tarefa = opcoes_tarefas[tarefa_selecionada]
        
        dados_atuais = executar_query("SELECT titulo, categoria, prioridade, status FROM tarefas WHERE id = ?", (id_tarefa,), fetch=True)[0]
        
        with st.form("form_editar"):
            novo_titulo = st.text_input("Título:", value=dados_atuais[0])
            col1, col2, col3 = st.columns(3)
            
            lista_cats = ["Desenvolvimento", "Estudos", "Infraestrutura", "Design", "Gestão"]
            nova_cat = col1.selectbox("Categoria:", lista_cats, index=lista_cats.index(dados_atuais[1]) if dados_atuais[1] in lista_cats else 0)
            
            lista_prio = ["Baixa", "Média", "Alta", "Urgente"]
            nova_prio = col2.selectbox("Prioridade:", lista_prio, index=lista_prio.index(dados_atuais[2]) if dados_atuais[2] in lista_prio else 0)
            
            lista_status = ["Pendente", "Em Andamento", "Concluída"]
            novo_status = col3.selectbox("Status:", lista_status, index=lista_status.index(dados_atuais[3]) if dados_atuais[3] in lista_status else 0)
            
            st.markdown("<br>", unsafe_allow_html=True)
            btn_atualizar = st.form_submit_button("Atualizar Registro 🔄")
            
            if btn_atualizar:
                executar_query(
                    "UPDATE tarefas SET titulo = ?, categoria = ?, prioridade = ?, status = ? WHERE id = ?",
                    (novo_titulo, nova_cat, nova_prio, novo_status, id_tarefa)
                )
                st.success("✅ Registro atualizado no banco de dados!")

# -----------------------------------------------------------------------------
# D = DELETE (Remover Tarefa)
# -----------------------------------------------------------------------------
elif opcao_menu == "❌ Excluir Tarefa (DELETE)":
    st.markdown("### ❌ Remover Registro")
    
    dados = executar_query("SELECT id, titulo, categoria FROM tarefas", fetch=True)
    
    if not dados:
        st.warning("⚠️ Não há tarefas cadastradas para exclusão.")
    else:
        opcoes_tarefas = {f"ID {item[0]} - {item[1]} ({item[2]})": item[0] for item in dados}
        tarefa_selecionada = st.selectbox("Selecione a tarefa para EXCLUIR permanentemente:", list(opcoes_tarefas.keys()))
        id_tarefa = opcoes_tarefas[tarefa_selecionada]
        
        st.markdown("<br>", unsafe_allow_html=True)
        if st.button("Confirmar Exclusão 🗑️"):
            executar_query("DELETE FROM tarefas WHERE id = ?", (id_tarefa,))
            st.success("🗑️ Tarefa removida com sucesso!")