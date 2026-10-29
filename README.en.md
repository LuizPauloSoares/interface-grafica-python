# 🖥️ Graphical Interface with PyQt5

Study project on building desktop graphical interfaces with Python and PyQt5 — includes login screens, user registration, and a complete form with field validation.

---

## 📁 Project Files

| File | Description |
|---|---|
| `tela.py` | First window — label, button, and text box with message |
| `telaLogin.py` | Login screen with username and password validation + registration screen |
| `telaCadastro.py` | Complete registration form with field validation |
| `telinhaback.py` | Window loaded from a `.ui` file (Qt Designer) |
| `janela1.ui` | Visual layout created in Qt Designer |

---

## ⚙️ How to Set Up and Run

### 1. Prerequisites
- [Python 3](https://www.python.org/downloads/) installed
- PyQt5 library

### 2. Clone the repository
```bash
git clone https://github.com/LuizPauloSoares/interface-grafica-python.git
cd interface-grafica-python
```

### 3. Create a virtual environment (recommended)
```bash
python -m venv .venv
```

Activate the environment:
```bash
# Windows
.venv\Scripts\activate
```

### 4. Install PyQt5
```bash
pip install PyQt5
```

### 5. Run the scripts

```bash
# First window (PyQt5 hello world)
python tela.py

# Login screen with registration
python telaLogin.py

# Complete registration form
python telaCadastro.py

# Window loaded from a .ui file
python telinhaback.py
```

---

## 🖼️ What Each Screen Does

### `tela.py`
- Simple window with a label, button, and text box
- When the button is clicked or Enter is pressed, it displays a message with the typed name

### `telaLogin.py`
- Login screen with username and password
- Empty field validation
- Button to open the registration screen
- Registration data stored in a dictionary during runtime

### `telaCadastro.py`
- Complete form with: name, CPF, RG, date of birth, mother's name, and address
- Field length validation (CPF, RG, name)
- Clear fields button with automatic focus on CPF

### `telinhaback.py`
- Loads a window created visually in **Qt Designer** via a `.ui` file
- Displays a custom message with the typed name and age

---

## 🧠 Concepts Practiced

- Creating windows with `QWidget`
- Widgets: `QLabel`, `QPushButton`, `QLineEdit`, `QMessageBox`
- Connecting events with `.clicked.connect()` and `.returnPressed.connect()`
- Field validation with conditionals
- Using `setFocus()`, `clear()`, and `setEchoMode()`
- Loading a visual interface with `uic.loadUi()`
- Virtual environment with `venv`

---

## 👤 Author

**Luiz Paulo** — programming student and IT support  
[![LinkedIn](https://img.shields.io/badge/LinkedIn-luiz--paulo--soares-blue?logo=linkedin)](https://www.linkedin.com/in/luiz-paulo-soares/)
[![Instagram](https://img.shields.io/badge/Instagram-@lu1z__st-E4405F?logo=instagram&logoColor=white)](https://instagram.com/lu1z_st)
