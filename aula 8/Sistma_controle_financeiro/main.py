import json
from datetime import datetime

bd = "transacoes.json"

def menu():
    print("===== Controle Financeiro =====")
    print("1. Adicionar receita")
    print("2. Adicionar Despesa")
    print("3. ver todas as transações")
    print("4. Ver Saldo")
    print("0. Sair")
    return input("escolha uma opção")

def salvar_dados(transacoes):
    with open(bd, "w", encoding = "utf-8")as arquivo:
        json.dump(transacoes,arquivo,indent=4,ensure_ascii=False)

def carregar_dados():
    with open(bd, "r", encoding = "utf-8")as arquivo:
        return json.load(arquivo)

def adicionar_transacao(transacoes,descricao,valor,tipo):
    transacao = {
        
       "descricao": descricao,
       "valor": valor,
       "tipo": tipo,
       "data": datetime.now().strftime("%d/%m/%Y %H:%M")
    }
    transacoes.append(transacao)
    salvar_dados(transacoes)
    print(f"{tipo} resgistrada: {descricao} - R$ {valor}")

def listar_transacoes(transacoes):
    print("transacoes:")
    for transacao in transacoes:
        print(f"{transacao['data']} - {transacao['tipo']} - {transacao['valor']} - {transacao['descricao']}")

def calcular_saldo(transacoes):
    saldo = 0
    for transacao in transacoes:
        if transacao["tipo"] == "receita":
            saldo += transacao["valor"]
        else:
            saldo -= transacao["valor"]

    return saldo
    
transacoes = carregar_dados()

while True:

    opcao = menu()
    if opcao == "1":
        descricao = input("descricao da receita: ")
        valor = float(input("Valor (R$):"))
        adicionar_transacao(transacoes,descricao,valor,"receita")

    elif opcao == "2":
        descricao = input("descricao da receita: ")
        valor = float(input("Valor (R$):"))
        adicionar_transacao(transacoes,descricao,valor,"despesa")

    elif opcao == "3":
        listar_transacoes(transacoes)


    elif opcao == "4":
        print(f"saldo atual: R${calcular_saldo(transacoes)}")


    elif opcao == "0":
        print("Até logo!")
        break 