class Musica:
    
    def __init__ (self, titulo, energia, danca):
        self.titulo = titulo
        self.energia = energia
        self.danca = danca
    
    def cantar_refrao (self):
        print(f"Ensaiando o refrão de {self.titulo}!")
        
    def ensaiar_coreografia (self):
        print(f"Coreografia de {self.titulo} em preparação!")
    
    def avaliar_hit (self):
        if (self.energia >= 9) and (self.danca >=9):
            print("Beat it, Prince! Esse hit não pode esperar.")
        else:
            print("Talvez Prince grave algo primeiro...")
            
entrada = ''
objetos = {}
contador = 1
entrada = input()
while entrada != "Michael foi dormir":
    entrada = entrada.split(" - ")
    
    titulo = entrada[0]
    energia = int(entrada[1])
    danca = int(entrada[2]) 
    
    hit = Musica(titulo, energia, danca)
    
    chave = "musica " + str(contador)
    objetos[chave] = hit
    contador += 1
    
    entrada = input()

for i in objetos.values():
    if i.titulo.lower() == "purple rain":
        print("Purple Rain?! Prince chegou primeiro... encerrando sessão.")
        break
    
    i.cantar_refrao()
    i.ensaiar_coreografia()
    i.avaliar_hit()
        
    