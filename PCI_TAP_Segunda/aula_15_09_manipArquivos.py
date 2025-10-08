############ MANIPULAÇÃO DE ARQUIVOS #######

### Para abrirmos um arquivo .txt podemos usar o
# ambiente/comando with, das seguinte forma:
# with open('<nome do arquivo>', '<modo de abertura>',
# encoding = "<codificação>") as <nome desejado>.

#### Modos
# 'w' - escrita
# 'a' - append (acréscimo)
# 'r' - leitura
# 'r+' - escrita e leitura

### Codificação
# É a codificação do texto. Geralmente, se usa utf-8.

# write - escreve/sobrescreve no arquivo
'''with open('texto_um.txt','w', encoding='utf-8') as arquivo:
    arquivo.write("Olá, tudo bem? Como vai?")'''

'''with open('texto_um.txt', 'a',encoding='utf-8') as texto:
    texto.write("\nHoje é segunda-feira!")'''

'''with open('texto_um.txt', 'w', encoding='utf-8') as arquivo:
    arquivo.write("Olá, tudo bem")

# read() - lê o arquivo todo
with open('texto_um.txt', 'r', encoding='utf-8') as arquivo:
    #print(arquivo.read())
    texto = arquivo.read()

#print(texto)

texto = texto.upper()

with open('texto_um.txt', 'w', encoding='utf-8') as arquivo:
    arquivo.write(texto)'''

'''with open('texto_em_linhas.txt','a',encoding='utf-8') as arquivo:
    for linha in range(1,11):
        arquivo.write(f'Esta é a linha {linha}\n')'''

# readline() - lê a próxima linha
'''with open('texto_em_linhas.txt', 'r', encoding='utf-8') as arquivo:
    print(arquivo.readline())
    print(arquivo.readline())'''

# readlines()
'''with open('texto_em_linhas.txt', 'r', encoding='utf-8') as arquivo:
    #print(arquivo.readlines())
    lista = arquivo.readlines()'''

'''print(lista)

lista_limpa = []

for linha in lista:
    lista_limpa.append(linha.rstrip('\n'))

print(lista_limpa)'''
'''with open('texto_dois.txt', 'w', encoding='utf-8') as arquivo:
    arquivo.write("Olá")

# o modo r+ escreve e lê mas não cria arquivo.

with open('texto_dois.txt', 'r+', encoding='utf-8') as arquivo:
    arquivo.write("Olá, boa tarde, tudo bem?")

with open('texto_dois.txt', 'r+', encoding='utf-8') as arquivo:
    print(arquivo.read())'''

#### EXERCÍCIO

##Programa que peça para o usuário digitar nomes e salve-os em um arquivo de texto

'''lista =[]

while True:
    print('1 - Digitar um nome')
    print('2 - Sair')
    opcao = input('Digite sua opção: ')

    if opcao == '1':
        nome = input("Digite um nome: ")
        lista.append(nome)
    elif opcao == '2':
        break
    else:
        print("Opção inválida.")

print(lista)

with open('lista_nomes.txt', 'a', encoding='utf-8') as arquivo:
    for nome in lista:
        arquivo.write(f'{nome}\n')'''














