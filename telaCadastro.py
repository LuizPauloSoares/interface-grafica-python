#importação
import sys
from PyQt5.QtWidgets import QApplication , QWidget,QLabel,QPushButton,QLineEdit,QMessageBox


'''ciaçao das funçoes'''
def limpaCampos():
    #funçao para limpar campos e posicionar o cursor no campo cpf
    caixaTextoNome.clear()
    caixaTextoCpf.clear()
    caixaTextoRg.clear()
    caixaTextoNascimento.clear()#valida 
    caixaTextoMae.clear()
    caixaTextoLogradouro.clear()
    caixaTextoNumero.clear()
    caixaTextoComplemento.clear()
    caixaTextoBairro.clear()
    caixaTextoCidade.clear()
    caixaTextoUf.clear()
    caixaTextoCpf.setFocus()

def cadastro():
    usuario = caixaTextoNome.text()
    usuarios.append(usuario)
    QMessageBox.information(janela, "cadastrado", f"seja bem vindo {usuario}") 

def validaCampos():
    
    

    if len(caixaTextoCpf.text()) != 11:
         QMessageBox.critical(janela , "Atenção" , "CPF invalido")
         caixaTextoCpf.setFocus()

    elif len(caixaTextoNome.text()) <3:
         QMessageBox.critical(janela, "Atenção" , "nome invalido")
         caixaTextoNome.setFocus()

    elif len(caixaTextoRg.text()) <7 or len(caixaTextoRg.text()) >11:
        QMessageBox.critical(janela, "Atenção" , "Rg invalido")
        caixaTextoRg.setFocus()

    elif len(caixaTextoMae.text()) <3:
        QMessageBox.critical(janela, "Atenção" , "nome invalido")
        caixaTextoMae.setFocus()

    elif len(caixaTextoLogradouro.text()) <3:
        QMessageBox.critical(janela, "Atenção" , "logradouro invalido")
        caixaTextoLogradouro.setFocus()

    for i in dados:
        if i is None:
            QMessageBox.critical(janela, "Atenção" , "campo vazio")
            i.setFocus()


#criando a aplicaçao
app = QApplication(sys.argv)

#criaçao da tela 
janela = QWidget()

#titulo e dimençoes
janela.setWindowTitle("Cadastro")
janela.setGeometry(725,300,500,500)



'''criaçao das labels '''
#label nome 
textoRotuloNome = QLabel("Nome completo ", janela)
textoRotuloNome.move(40,30)

#label CPF
textoRotuloCpf = QLabel("Cpf" , janela)
textoRotuloCpf.move(40,70)

#label Rg
textoRotuloRg = QLabel("Rg" , janela)
textoRotuloRg.move(40,110)

#label data nascimento
textoRotuloNascimento = QLabel("Data  nascimento" ,janela)
textoRotuloNascimento.move(40,150)

#label nome mae 
textoRotuloMae = QLabel("nome da mae" ,janela)
textoRotuloMae.move(40,190)

#label endereço
textoRotuloEndereco = QLabel("Endereço" ,janela)
textoRotuloEndereco.move(40,230)

#label logradouro
textoRotuloLogradouro = QLabel("logradouro" ,janela)
textoRotuloLogradouro.move(40,270)

#label numero 
textoRotuloNumero = QLabel("Numero" ,janela)
textoRotuloNumero.move(40,310)

#label Complemento
textoRotuloComplemento = QLabel("Complemento" ,janela)
textoRotuloComplemento.move(40,350)

#label Bairro
textoRotuloBairro = QLabel("Bairro" ,janela)
textoRotuloBairro.move(40,390)

#label Cidade
textoRotuloCidade = QLabel("Cidade" ,janela)
textoRotuloCidade.move(250,390)

#label Uf
textoRotuloUf = QLabel("Uf" ,janela)
textoRotuloUf.move(430,390)




'''criaçao das caixas de texto'''
#nome
caixaTextoNome = QLineEdit(janela)
caixaTextoNome.move(160, 30)      
caixaTextoNome.resize(250, 25)# define exatamente o tamanho do componente na tela


#cpf
caixaTextoCpf = QLineEdit(janela)
caixaTextoCpf.move(160, 70)   
caixaTextoCpf.resize(150, 25)


#rg
caixaTextoRg = QLineEdit(janela)
caixaTextoRg.move(160, 110)       
caixaTextoRg.resize(150, 25)


#nascimento
#QLineEdit alterar para QDateEdit
caixaTextoNascimento = QLineEdit(janela)
caixaTextoNascimento.move(160, 150)   
caixaTextoNascimento.resize(120, 25)


#mae
caixaTextoMae = QLineEdit(janela)
caixaTextoMae.move(160, 190)
caixaTextoMae.resize(250, 25)


#logradouro
caixaTextoLogradouro = QLineEdit(janela)
caixaTextoLogradouro.move(160, 270)
caixaTextoLogradouro.resize(250, 25)


#numero
caixaTextoNumero = QLineEdit(janela)
caixaTextoNumero.move(160, 310)
caixaTextoNumero.resize(80, 25)


#complemento
caixaTextoComplemento = QLineEdit(janela)
caixaTextoComplemento.move(160, 350)
caixaTextoComplemento.resize(180, 25)


#bairro
caixaTextoBairro = QLineEdit(janela)
caixaTextoBairro.move(160, 390)
caixaTextoBairro.resize(150, 25)


#cidade
caixaTextoCidade = QLineEdit(janela)
caixaTextoCidade.move(250, 390)   
caixaTextoCidade.resize(150, 25)


#uf
caixaTextoUf = QLineEdit(janela)
caixaTextoUf.move(430, 390)      
caixaTextoUf.resize(40, 25)


'''criaçao dos botoes'''
#botao de cadastro 
btnCadastrar = QPushButton("Cadastrar" , janela)
btnCadastrar.move(160,440)
btnCadastrar.clicked.connect(validaCampos)

#botao limpar
btnLimpar = QPushButton("limpar" ,janela)
btnLimpar.move(260,440)
btnLimpar.clicked.connect(limpaCampos)


#exibindo a janela 
janela.show()

#iniciando o loop de eventos 
sys.exit(app.exec_())

''' 
e validar a entrada de dados '''

ufs_brasil = [
    "AC",  # Acre
    "AL",  # Alagoas
    "AP",  # Amapá
    "AM",  # Amazonas
    "BA",  # Bahia
    "CE",  # Ceará
    "DF",  # Distrito Federal
    "ES",  # Espírito Santo
    "GO",  # Goiás
    "MA",  # Maranhão
    "MT",  # Mato Grosso
    "MS",  # Mato Grosso do Sul
    "MG",  # Minas Gerais
    "PA",  # Pará
    "PB",  # Paraíba
    "PR",  # Paraná
    "PE",  # Pernambuco
    "PI",  # Piauí
    "RJ",  # Rio de Janeiro
    "RN",  # Rio Grande do Norte
    "RS",  # Rio Grande do Sul
    "RO",  # Rondônia
    "RR",  # Roraima
    "SC",  # Santa Catarina
    "SP",  # São Paulo
    "SE",  # Sergipe
    "TO",  # Tocantins
]

dados = [
    caixaTextoNome,
    caixaTextoCpf,
    caixaTextoRg,
    caixaTextoNascimento,
    caixaTextoMae,
    caixaTextoLogradouro,
    caixaTextoNumero,
    caixaTextoComplemento,
    caixaTextoBairro,
    caixaTextoCidade,
    caixaTextoUf
]

usuarios  = [

]