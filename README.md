#  TaskHub Enterprise

Sistema de Gestão Estratégica de Tarefas e Projetos desenvolvido em Python, com persistência relacional em banco de dados SQLite e interface analítica em Streamlit.

## Funcionalidades (CRUD Completo)

- **Create (Criar):** Cadastro de novas demandas com validações de título, categorias e níveis de prioridade (Baixa, Média, Alta, Urgente).
- **Read (Consultar/Listar):** Dashboard em tempo real com estatísticas completas e filtros de visualização por status.
- **Update (Editar):** Atualização simplificada do ciclo de vida da tarefa e mudança de parâmetros.
- **Delete (Excluir):** Remoção definitiva de registros do banco de dados relacional.



## 🛠️ Tecnologias Utilizadas

- **Python 3.x:** Linguagem base do projeto.
- **Streamlit:** Interface gráfica responsiva com customização CSS avançada.
- **SQLite3:** Engine de banco de dados SQL nativo para persistência de dados.
- **Pandas:** Estruturação, tratamento e exibição tabulares dos dados.



## 🔧 Como Executar o Projeto Localmente

1. **Clone o repositório:**
  git clone [https://github.com/Thales-ctr?tab=repositories](https://github.com/Thales-ctr?tab=repositories)

**Entre na pasta do projeto:**

```
cd taskhub-enterprise

```

**Instale as dependências:**

```
pip install -r requirements.txt

```

**Execute a aplicação:**

```
streamlit run app.py

```

👨‍💻 **Desenvolvido por Thales**