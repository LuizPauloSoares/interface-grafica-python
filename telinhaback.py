import sys 
from PyQt5 import uic 
from PyQt5.QtWidgets import QApplication

app = QApplication(sys.argv)

frame = uic.loadUi("janela1.ui")

def enviaNome():
    nome = frame.lnNome.text()
    idade = frame.lnIdade.text()

    frame.lblMensagem.setText(f"ola, {nome} vc tem {idade} anos ")

frame.btnCadastro.clicked.connect(enviaNome)

frame.show()

sys.exit(app.exec_())