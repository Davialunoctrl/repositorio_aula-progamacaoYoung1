import json

config={

   "nome": "sistema escolar",
   "tema": "escuro",
   "volume": 75,
   "atualizado": True
}

with open("config.json", "w", encoding= "utf-8") as arquivo:
    json.dump(config,arquivo,indent=4)

with open("config.json", "r", encoding= "utf-8") as arquivo:
    config = json.load(arquivo)

print("config", config)
print("tema", config["tema"])
print("config", config["volume"])



