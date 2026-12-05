class gato:
    def __init__(self,nome):
        self.nome = nome

    def brincar(self):
        print("ele brincou com um graveto")

    def comer(self):
         print("ele comeu")

    def correr(self):
         print("ele correu")


class gatoPreto(gato):

    def __init__(self, nome):
        super().__init__(nome)

    def camuflar(self):

        print("ele se escondeu")


    def arranhar(self):
        print("ele se arranhou")

    def brincar(self):
         print("ele brincou com a linha")



gato("dante")
gatoPreto("vergil")

gato.brincar("dante")

gatoPreto.brincar("vergil")


