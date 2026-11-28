class Pet:
    def __init__(self,nome,especie):
        self.nome = nome 
        self.especie = especie
        self.fome = 50
        self.felicidade = 50
        self.energia = 50

    def alimentar(self):
        self.fome -= 10
        self.felicidade+= 5
        self.fome= max(self.fome, 0)
        self.felicidade = min(self.felicidade, 100)
        print(f"{self.nome} comeu!")

    def dormir(self):
        self.energia += 30
        self.fome += 5
        self.energia = min(self.energia, 100) 
        self.fome = min(self.fome, 100) 
        print(f"{self.nome} dormiu!")

    def brincar(self):
        if self.energia <= 0:
            print(f"{self.nome} está cansado!")
            return
        self.felicidade += 10 
        self.energia -= 10 
        self.fome += 10 
        self.felicidade = min(self.felicidade, 100) 
        self.energia = max(self.energia, 0) 
        self.fome = min(self.fome, 100) 
        print(f"{self.nome} brincou!")


    def verificar_status(self):

        if self.fome >= 100:
            print(f"{self.nome} morreu de fome!")
            return False

        if self.felicidade <= 0:
            print(f"{self.nome} morreu de tristeza!")
            return False

        if self.energia <= 0:
            print(f"{self.nome}morreu de cansaço!")
            return False

        return True

    def mostrar_status(self):
        print("----------STATUS----------")
        print(f"nome: {self.nome}")
        print(f"especie: {self.especie}")
        print(f"fome: {self.fome}/100")
        print(f"energia: {self.energia}/100")
        print(f"felicidade: {self.felicidade}/100")
        print("------------------------------")
        print()


pet = Pet("bobão","gato")
while True:
    print("=" * 30)
    print("PET VIRTUAL - PyPet!")
    print("=" * 30)


    print("1 - Alimentar")
    print("2 - Brincar")
    print("3 - Dormir")
    print("4 - Ver status")
    print("5 - Sair")


    opcao = input("Escolha uma opção: ")


    if opcao == "1":
        alimentar()


    elif opcao == "2":
        brincar()


    elif opcao == "3":
        dormir()


    elif opcao == "4":
        mostrar_status()


    elif opcao == "5":
        print("Até a proxima!")
        break


    if not pet.verificar_estado():
        print("O Pet morreu :/")
        break

