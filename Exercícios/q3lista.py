class Vestido:
    def __init__(self, nome, estilista, nivel_sigilo):
        self.nome = nome
        self.estilista = estilista
        self.__nivel_sigilo = nivel_sigilo
        
    def promover_sigilo (self, valor):
       
       if self.__nivel_sigilo == 10:
           print("Isso já está sigiloso o suficiente até para Miranda.")
           
       else:
           self.__nivel_sigilo += valor
           print("Sigilo atualizado. Miranda aprovaria a discrição.")
       if self.__nivel_sigilo > 10:
           self.__nivel_sigilo = 10
           
        
    def consultar (self):
        if self.__nivel_sigilo < 7: 
            print(f"Vestido: {self.nome} | Estilista: {self.estilista}")
        elif self.__nivel_sigilo >= 7:
            print("Acesso negado. Miranda não aprovaria isso.")
        
        
entrada = input()
catalogo = {}

while entrada != "Fim do cadastro":
    lista_entrada = entrada.split(" - ")
    vestido = lista_entrada[0]
    estilista = lista_entrada[1]
    nivel = int(lista_entrada[2])
    
    catalogo[vestido] = Vestido (vestido, estilista, nivel)
    entrada = input()


entrada = input()
while entrada != "That's all.":
    lista_entrada = entrada.split(" - ")
    comando = lista_entrada[0]
    
    if comando == "promover":
        nome = lista_entrada[1]
        nivel = int(lista_entrada[2])
        if nome in catalogo:
            catalogo[nome].promover_sigilo(nivel)
    
    else:
        nome = lista_entrada[1]
        if nome == "Harry Potter Season 1":
            print("Miranda pediu a primeira temporada de Harry Potter antes do lançamento... encerrando expediente.")
            break
              
        catalogo[nome].consultar()

    entrada = input()
    

    