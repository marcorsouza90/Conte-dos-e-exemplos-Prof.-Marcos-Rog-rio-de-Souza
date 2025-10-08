############ MANIPULAÇÃO DE ARQUIVOS - CONTINUAÇÃO ######

import os

## os.makedirs(<nome da pasta>, exist_ok = True) -> cria uma pasta
# com o nome <nome da pasta> dentro do diretório onde o script é rodado.
# exist_ok=True impede de dar erro caso o arquivo já exista.
## os.path.join(<nome da pasta>,<nome do arquivo>) -> cria uma string com
# um endereço de diretório de acordo com o Sistema Operacional.
## os.path.exists(<nome do arquivo>) -> retorna True caso o arquivo
# <nome do arquivo> exista. Deve ser fornecido o endereço relativo caso esteja
# dentro de um diretório

'''nome_pasta = 'textos'

os.makedirs(nome_pasta, exist_ok= True)

with open('textos/texto_na_pasta.txt', 'w', encoding='utf-8') as arquivo:
    arquivo.write('Olá')

caminho = os.path.join(nome_pasta,'texto_pasta_dois.txt')

print(caminho)

with open(caminho,'w', encoding='utf-8') as arquivo:
    arquivo.write("Boa noite")'''

'''existe = os.path.exists('textos/texto_na_pastas.txt')

print(existe)'''

######### ARQUIVOS .JSON

## Arquivos .json salvam uma estrutura em sua forma origial,
## ou seja: listas são salvas como listas e dicionário como dicionários.
import json

lista = [1,2,4,5,5]

'''with open('lista_numeros.json', 'w', encoding='utf-8') as arquivo:
    json.dump(lista,arquivo)'''

'''with open('lista_numeros.json','r',encoding='utf-8') as arquivo:
    lista_recuperada = json.load(arquivo)'''

'''print(lista_recuperada)
print(type(lista_recuperada))'''

dicionario = {'Nome': 'João', 'Idade': 45, 'Cidade': 'Taubaté'}

with open('dicio_nome.json','w',encoding='utf-8') as arquivo:
    json.dump(dicionario,arquivo)

with open('dicio_nome.json', 'r', encoding='utf-8') as arquivo:
    dicionario_recuperado = json.load(arquivo)

print(dicionario_recuperado)
print(type(dicionario_recuperado))


