#importando a biblioteca sys
import sys
from PyQt5.QtWidgets import QApplication, QWidget ,QLabel, QPushButton, QLineEdit , QMessageBox

#funçao de ola
def botaoclicado():
    print('Bom Dia Senhores ')
    QMessageBox.information(janelinha, "Texto Digitado " ,f"bom dia  : {caixaTexto.text()}")
    
#criando a aplicaçao
app = QApplication(sys.argv)

#criando a janela principal
janelinha = QWidget()

#titulo
janelinha.setWindowTitle('Salve 1 aula de front')
janelinha.setGeometry(725,300,500,500)

#criando um rotulo (label)
textoRotulo = QLabel ('Digite seu nome' , janelinha)
textoRotulo.move(190,225)

#criando botao 
botao = QPushButton('Salvar' , janelinha)
botao.move(205,255)

#conectando o clique do botao com a tela  
botao.clicked.connect(botaoclicado)

#criando uma caixa de texto
caixaTexto = QLineEdit(janelinha)
caixaTexto.move(180,300)

#quando vc clicar enter ele a vai fazer a funçao
caixaTexto.returnPressed.connect(botaoclicado)

#exibindo janela 
janelinha.show()

#iniciando o loop de eventos  
sys.exit(app.exec_())



