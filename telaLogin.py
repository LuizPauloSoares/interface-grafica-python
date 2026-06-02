import sys
from PyQt5.QtWidgets import QApplication, QWidget, QLabel, QPushButton, QLineEdit, QMessageBox

usuarios = {"lu1z":"12345"}

def realizarCadastro():
    usuario = caixaCadastroUsuario.text()
    senha = caixaCadastroSenha.text()
    if usuario == "" or senha == "":
         QMessageBox.critical(telaCadastro, "Atenção" , "Para Validação Os Dois Campos Precisam Ser Informados.")
         caixaCadastroUsuario.clear()
         caixaCadastroSenha.clear()
         caixaCadastroUsuario.setFocus()

    if usuario in usuarios:
        QMessageBox.critical(telaCadastro, "Atenção" , "nome de usuario ja cadastrado")
    else: 
         usuarios[usuario] = senha

         QMessageBox.information(telaCadastro, "cadastrado", f"seja bem vindo {usuario}") 

         print("\n=== Percorrendo apenas os valores ===")
         for chave,valor in usuarios.items():
            print(f"{chave}:{valor}")


def cadastraUsuario():
    telaCadastro.show()
        

def validaCampos():
    usuario = caixaTextoUsuario.text()
    senha = caixaTextoSenha.text()

    #verificaçao do usuario e senha 
    if usuario == "" or senha == "":
        QMessageBox.critical(telaLogin, "Atenção" , "Para Validação Os Dois Campos Precisam Ser Informados.")
        limpaCampos()
    else:
        login(usuario,senha)

def limpaCampos():
    #funçao para limpar campos e posicionar o cursor 
    #verificaçao de usuario e senha 
    caixaTextoUsuario.clear()
    caixaTextoSenha.clear()
    caixaTextoUsuario.setFocus()        

def login(usuario,senha):

    #função para validar usuario e senha 
    status = False

    if usuario in usuarios.values() and senha in usuarios.values():
        QMessageBox.information(telaLogin, "sucesso" , f"bem-vindo {usuario}!")  
    else:    
        limpaCampos()
        QMessageBox.warning(telaLogin , "falha no login " , "usuario ou senha invalidos." )



#desenhando a tela de login
#criando a aplicaçao
app = QApplication(sys.argv)

#janela
telaLogin = QWidget()
telaLogin.setWindowTitle("login")
telaLogin.setGeometry(100,100,300,200)

#janela2
telaCadastro = QWidget()
telaCadastro.setWindowTitle("cadastro" ,)
telaCadastro.setGeometry(100,100,300,200)

#criando um rotulo(label) tela login
#usuario
textoRotuloUsuario = QLabel("usuario" ,telaLogin)
textoRotuloUsuario.move(80,30)
#senha
textoRotuloSenha = QLabel("senha" ,telaLogin)
textoRotuloSenha.move(80,80)

#criando um rotulo(label) tela cadastro
#usuario
textoCadastroUsuario = QLabel("digite seu nome de usuario", telaCadastro)
textoCadastroUsuario.move(80,30)
#senha
textoCadastroSenha = QLabel("digite sua senha ", telaCadastro)
textoCadastroSenha.move(80,80)

#criando uma caixa de texto tela login
#usuario
caixaTextoUsuario = QLineEdit(telaLogin)
caixaTextoUsuario.move(80,50)
#senha
caixaTextoSenha = QLineEdit(telaLogin)
caixaTextoSenha.setEchoMode(QLineEdit.Password)
caixaTextoSenha.move(80,100)

#criando uma caixa de texto tela login
#usuario
caixaCadastroUsuario = QLineEdit(telaCadastro)
caixaCadastroUsuario.move(80,50)
#senha 
caixaCadastroSenha = QLineEdit(telaCadastro)
caixaCadastroSenha.setEchoMode(QLineEdit.Password)
caixaCadastroSenha.move(80,100)

#criaçao do botao 
botao = QPushButton("entrar" , telaLogin)
botao.move(102,140)

#conectando a funçao ao botao
botao.clicked.connect(validaCampos)

#criando botao 2
botao2 = QPushButton("cadastrar" , telaLogin)
botao2.move(102,170)

#criando botao 3
botao3 = QPushButton("salvar" , telaCadastro)
botao3.move(102,170)

#conectando a funçao ao botao2
botao2.clicked.connect(cadastraUsuario)

#conectando a funçao ao botao2
botao3.clicked.connect(realizarCadastro)

#exibindo a janela 
telaLogin.show()

#iniciando o loop de eventos 
sys.exit(app.exec_())