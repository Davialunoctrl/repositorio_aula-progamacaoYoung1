


def andar(self):
    print("personagem andou")

def pular(self):
    print("personagem pulou")

def curar(self):
    print("personagem curou")

def __init__(self,nome,vida,ataque,defesa,habilidade,velocidade,idade):
    self.nome = nome
    self.vida = vida
    self.ataque = ataque
    self.defesa = defesa
    self.habilidade = habilidade
    self.velocidade = velocidade
    self.idade = idade



def atacar(self):
    print(f"{self.nome} atacou e causou {self.ataque}")



def defender(self):
    print(f"{self.nome} defendeu com {self.defesa} pontos de defesa")

def andar(self):
    print(f"{self.nome}ando a {self.velocidade}metros por minuto")

def pular(self):
    print("personagem pulou")

def curar(self):
    print("personagem curou")

mago = personagem("mago", 100,19,10,["fogo", "gelo"],15,25)

mago.atacar()
mago.defender()
mago.andar()

print(mago.nome)
print(mago.vida)
print(mago.habilidade)