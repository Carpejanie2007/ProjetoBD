import sys
from PyQt5.QtWidgets import QApplication, QMainWindow, QLineEdit

class Janela (QMainWindow):
    def __init__ (self, cor):
        super().__init__()

        self.topo = 100
        self.esquerda = 100
        self.largura = 800
        self.altura = 600
        self.titulo = "Primeira Janela"
        self.cor = cor
        self.estilo = f"background-color:{self.cor};"
        self.carregar_janela()


    def carregar_janela(self):
        self.setGeometry(self.esquerda, self.topo, self.largura, self.altura)
        self.setStyleSheet(self.estilo)
        self.setWindowTitle(self.titulo)
        self.show()

    def campo_texto(self):
        self.campo = QLineEdit("Insira seu nome: ")
        
    


app = QApplication(sys.argv)
j = Janela("lightblue")
sys.exit(app.exec_())


