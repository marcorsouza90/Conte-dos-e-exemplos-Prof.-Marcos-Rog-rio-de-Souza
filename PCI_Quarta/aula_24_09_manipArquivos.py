########### MANIPULAÇÃO DE ARQUIVOS - CONTINUAÇÃO #####

import os

## os.makedirs(<nome da pasta>, exist_ok=True) -> cria
#  uma pasta com o nome <nome da pasta> no diretório onde
# o script é executado.
## os.path.join(<nome da pasta>, <nome do arquivo>) -> une o nome
# da pasta e do arquivo em uma string que é um caminho relativo
# válido no sistema operacional onde o script é rodado.

'''os.makedirs('Textos', exist_ok=True)

with open("Textos/texto_na_pasta_um.txt",'w', encoding='utf-8') as textinho:
    textinho.write("Olá.")
    

caminho = "Textos/texto_na_pasta_dois.txt"

with open(caminho, 'w', encoding='utf-8') as arquivo:
    arquivo.write("Boa noite!")

nome_arquivo = os.path.join("Textos",'texto_na_pasta_tres.txt')

with open(nome_arquivo, 'w', encoding='utf-8') as arquivo:
    arquivo.write("Como você está?")

print(nome_arquivo)'''

######## Arquivo .json
## arquivos .json armazenam dados em forma estruturada
## como listas, tuplas e dicionário.
# json.dump(<variável>, <arquivo>) - salva a variável no arquivo desejado.
# variavel = json.load(arquivo) - armazena o conteúdo do arquivo json na variável.
import json

'''numeros = [1,2,5,4,5]

with open('numeros.json','w', encoding='utf-8') as arquivo:
    json.dump(numeros,arquivo)'''

'''with open('numeros.json','r', encoding='utf-8') as backup:
    lista_numeros = json.load(backup)

print(lista_numeros)

print(type(lista_numeros))'''

'''dicionario = {"Nome":"Zé", "Idade": 65, "Cidade": "Taubaté"}

with open('dados_ze.json', 'w', encoding='utf-8') as arquivo:
    json.dump(dicionario,arquivo)'''

'''with open('dados_ze.json', 'r', encoding='utf-8') as arquivo:
    dados = json.load(arquivo)

print(dados)
print(type(dados))'''



