#Montando as classes

class Personagem:
    def __init__(self, nome, poder):
        self.nome = nome
        self.poder = poder
     
    def apresentar (self):
        print(f"{self.nome} possui poder de nível {self.poder}.")
    
class Heroi(Personagem):
    def __init__(self, nome, poder):
        super().__init__(nome, poder)
        
    def atacar (self, nome):
        print(f"{self.nome}: O héroi chegou! Pela honra de Grayskull!")

class Vilao (Personagem):
    def __init__ (self, nome, poder):
        super().__init__(nome, poder)
            
    def atacar(self, nome):
        print(f"{self.nome}: Eternia será minha!")

class GuardiaoMagico (Personagem):
    def __init__(self, nome, poder):
        super().__init__(nome, poder)
        
    def atacar (self, nome):
        print(f"{self.nome}: A magia de Grayskull protegerá o reino!")
        
#montando o programa

entrada = input()
dic_dados = {}

while entrada != "Pelos poderes de Grayskull!":
    lista_entrada = entrada.split(" - ")
    tipo = lista_entrada[0]
    nome = lista_entrada[1]
    poder = lista_entrada[2]
    
    if tipo == "Heroi":
        dic_dados[nome] = Heroi(nome, poder)
    elif tipo == "Vilao":
        dic_dados[nome] = Vilao(nome, poder)
    else:
        dic_dados[nome] = GuardiaoMagico(nome, poder)
        
    entrada = input()
    
#percorrendo o dicionário para chamar os métodos

for objeto in dic_dados:
    dic_dados[objeto].apresentar()
    dic_dados[objeto].atacar(objeto)
    