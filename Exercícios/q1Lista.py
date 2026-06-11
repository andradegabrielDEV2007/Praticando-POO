class Personagem:
    
    def __init__(self, nome, reino, vidas):
        self.nome = nome
        self.reino = reino
        self.vidas = vidas    
    
    def apresentar (self):
        print(f"Eu sou {self.nome}, vivo em {self.reino} e tenho {self.vidas} vidas.")
        return 

n = int(input())

dic = {}

for i in range (n):
    nome = input()
    reino = input()
    vidas = input()
    
    chave = "nome " + str(i)
    nome = Personagem(nome, reino, vidas)
    dic[chave] = nome

    
for j in dic:
   objeto = dic[j]
   objeto.apresentar()