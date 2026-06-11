class Brinquedo:
    def __init__(self, nome, dono, energia):
        self.nome = nome
        self.dono = dono
        self.__energia = energia
        
    def brincar (self):
        if self.__energia >= 2:
            self.__energia -= 2
            print(f"{self.nome} brincou e mostrou que ainda é especial!")
        elif self.__energia < 2:
            print(f"{self.nome} está sem energia para brincar.")
    
    def falar (self):
        if isinstance (self, Cowboy):
            print (f"{self.nome}: Tem um amigo em mim!")
        elif isinstance(self, Astronauta):
            print(f"{self.nome}: Ao infinito e além!")
        elif isinstance(self, Boneca):
            print(f"{self.nome}: Vamos salvar os brinquedos esquecidos!")
    
    def mover (self):
        if self.__energia >=1:
            self.__energia -= 1
            print(f"{self.nome} se moveu para fugir do tablet!")
        elif self.__energia < 1:
            print(f"{self.nome} está cansado demais para se mover.")

class Cowboy (Brinquedo):
    def __init__(self, nome, dono, energia):
        super().__init__(nome, dono, energia)

class Astronauta (Brinquedo):
    def __init__(self, nome, dono, energia):
        super().__init__(nome, dono, energia)

class Boneca (Brinquedo):
    def __init__(self, nome, dono, energia):
        super().__init__(nome, dono, energia)
        
        
#montando o programa

entrada = input()
dic_dados = {}

while entrada != "Fim da caixa":
    lista_entrada = entrada.split(" - ")
    
    tipo = lista_entrada[0]
    nome = lista_entrada[1]
    dono = lista_entrada[2]
    energia = int(lista_entrada[3])
    
    if tipo == "Cowboy":
        dic_dados[nome] = Cowboy(nome, dono, energia)
    elif tipo == "Astronauta":
        dic_dados[nome] = Astronauta(nome, dono, energia)
    else:
        dic_dados[nome] = Boneca(nome, dono, energia)
    
    entrada = input()
    
entrada = input()

while entrada != "Até o infinito e além!":
    lista_entrada = entrada.split(" - ")
    acao = lista_entrada[0]
    nome = lista_entrada[1]
    
    if acao == "brincar":
       dic_dados[nome].brincar()
    
    elif acao == "falar":
        dic_dados[nome].falar()
    else:
        dic_dados[nome].mover()
        
    entrada = input()