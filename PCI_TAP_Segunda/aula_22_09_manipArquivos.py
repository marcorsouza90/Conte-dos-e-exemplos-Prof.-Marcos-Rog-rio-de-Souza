
######## manipulação de arquivos - continuação #####

# modo de abertura r+ -- permite ler e escrever no
# arquivo, mas não cria arquivos.

'''with open('lista_nomes.txt', 'r+', encoding='utf-8') as arquivo:
    print(arquivo.read())
    arquivo.write('Paulo')'''

## Manipulação do ponteiro

# .seek(pos) - move o ponteiro de escrita/leitura para a posição
# <pos> desejada.

'''with open('lista_nomes.txt', 'r+', encoding='utf-8') as arquivo:
    print(arquivo.read())
    arquivo.seek(0)
    print(arquivo.read())'''

'''with open('lista_nomes.txt', 'r+', encoding='utf-8') as arquivo:
    print(arquivo.read())
    arquivo.write('\nAmanda')
    arquivo.seek(0)
    print(arquivo.read())'''

'''with open('lista_nomes.txt', 'r+', encoding='utf-8') as arquivo:
    arquivo.seek(2)
    print(arquivo.read())'''

# .tell() - informa em que posição está o ponteiro de leitura/escrita.

'''with open('lista_nomes.txt', 'r+', encoding='utf-8') as arquivo:
    print(arquivo.tell())
    arquivo.seek(2)
    print(arquivo.tell())
    print(arquivo.read())
    print(arquivo.tell())'''


################ Criando arquivos em em subpastas

### Usando os.makedirs()

'''import os

diretorio = 'arquivos_aula_22_09'

os.makedirs(diretorio, exist_ok=True) # cria um pasta com o nome desejado dentro da pasta do projeto.

#texto = os.path.join(diretorio,'texto_na_pasta.txt')

with open(texto, 'w', encoding='utf-8') as arquivo:
    arquivo.write('Olá')

with open('arquivos_aula_22_09/texto_pasta_dois', 'w', encoding='utf-8') as arquivo:
    arquivo.write('Boa tarde!')'''

# Uma outra forma de fazer isso é usando o pacote pathlib.

########## Manipulção de arquivos.json
## no arquivo com formato json é possível salvar
# estruturas diretamente.

import json

#lista = [1,2,3,4]

# json.dump(conteúdo, destino) - coloca <conteúdo> desejado
# no arquivo <destino>

# json.load(arquivo) carrega o conteúdo do arquivo.

'''with open('lista_numeros.json','w', encoding='utf-8') as arquivo:
    json.dump(lista,arquivo)'''

'''with open('lista_numeros.json', 'r', encoding='utf-8') as arquivo:
    dados = json.load(arquivo)

print(dados)
print(type(dados))'''

'''dicionario = {"Nome": 'João', 'Idade': 25, "Cidade": "Guaratinguetá"}

with open('dicionario_alunos.json', 'w', encoding='utf-8') as arquivo:
    json.dump(dicionario,arquivo)'''

'''with open('dicionario_alunos.json', 'r', encoding='utf-8') as arquivo:
    informacao = json.load(arquivo)

print(informacao)
print(type(informacao))'''

#######Exercício

### Criar um programa que salve números em uma lista
# em um arquivo .json

numeros = [1,2,3,4,5]

with open('lista_numeros.json', 'w', encoding='utf-8') as arquivo:
    json.dump(numeros,arquivo)


## Programa que acrescenta um número à lista existente.

with open('lista_numeros.json', 'r', encoding='utf-8') as arquivo:
    lista = json.load(arquivo)

print(lista)

lista.append(6)

with open('lista_numeros.json', 'w', encoding='utf-8') as arquivo:
    json.dump(lista,arquivo)

########
## Caso seja de interesse, pesquise o seguinte:
# dataframes/planilhas com o pacote Pandas.
# formato pickle com o pacote pickle.




