# 🖥️ Interface Gráfica com PyQt5

Projeto de estudo sobre criação de interfaces gráficas desktop com Python e PyQt5 — inclui telas de login, cadastro de usuários e formulário completo com validação de campos.

---

## 📁 Arquivos do projeto

| Arquivo | Descrição |
|---|---|
| `tela.py` | Primeira janela — label, botão e caixa de texto com mensagem |
| `telaLogin.py` | Tela de login com validação de usuário e senha + tela de cadastro |
| `telaCadastro.py` | Formulário completo de cadastro com validação de campos |
| `telinhaback.py` | Janela carregada a partir de um arquivo `.ui` (Qt Designer) |
| `janela1.ui` | Layout visual criado no Qt Designer |

---

## ⚙️ Como configurar e rodar

### 1. Pré-requisitos
- [Python 3](https://www.python.org/downloads/) instalado
- Biblioteca PyQt5

### 2. Clone o repositório
```bash
git clone https://github.com/LuizPauloSoares/interface-grafica-python.git
cd interface-grafica-python
```

### 3. Crie um ambiente virtual (recomendado)
```bash
python -m venv .venv
```

Ative o ambiente:
```bash
# Windows
.venv\Scripts\activate
```

### 4. Instale o PyQt5
```bash
pip install PyQt5
```

### 5. Rode os scripts

```bash
# Primeira janela (hello world com PyQt5)
python tela.py

# Tela de login com cadastro
python telaLogin.py

# Formulário de cadastro completo
python telaCadastro.py

# Janela carregada via arquivo .ui
python telinhaback.py
```

---

## 🖼️ O que cada tela faz

### `tela.py`
- Janela simples com label, botão e caixa de texto
- Ao clicar no botão ou pressionar Enter, exibe uma mensagem com o nome digitado

### `telaLogin.py`
- Tela de login com usuário e senha
- Validação de campos vazios
- Botão para abrir tela de cadastro
- Cadastro salvo em dicionário durante a execução

### `telaCadastro.py`
- Formulário completo com: nome, CPF, RG, data de nascimento, nome da mãe e endereço
- Validação de tamanho dos campos (CPF, RG, nome)
- Botão de limpar campos com foco automático no CPF

### `telinhaback.py`
- Carrega uma janela criada visualmente no **Qt Designer** via arquivo `.ui`
- Exibe mensagem personalizada com nome e idade digitados

---

## 🧠 Conceitos praticados

- Criação de janelas com `QWidget`
- Widgets: `QLabel`, `QPushButton`, `QLineEdit`, `QMessageBox`
- Conexão de eventos com `.clicked.connect()` e `.returnPressed.connect()`
- Validação de campos com condicionais
- Uso de `setFocus()`, `clear()` e `setEchoMode()`
- Carregamento de interface visual com `uic.loadUi()`
- Ambiente virtual com `venv`

---

## 👤 Autor

**Luiz Paulo** — estudante de programação e suporte de TI  
[![LinkedIn](https://img.shields.io/badge/LinkedIn-luiz--paulo--soares-blue?logo=linkedin)](https://www.linkedin.com/in/luiz-paulo-soares/)
[![Instagram](https://img.shields.io/badge/Instagram-@lu1z__st-E4405F?logo=instagram&logoColor=white)](https://instagram.com/lu1z_st)
