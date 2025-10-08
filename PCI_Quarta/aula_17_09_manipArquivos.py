##### MANIPULAÇÃO DE ARQUIVOS #####

## Arquivos .txt

## with open(<'nome do arquivo'>, <'modo de abertura'>, encoding=<'codificação'>) as <nome desejado/variável local>
## Modos de abertura:
# 'w' - escrita/sobrescrita do arquivo.
    # .write(<string>) - método utilizado para escrever o texto no arquivo.
# 'a' - escrita adicional/anexação/append.
    # .write() também é usado aqui, mas acrescenta sem sobrescrever.
# 'r' - modo de leitura do arquivo: apenas lê o conteúdo.
    # .read() - lê todo o conteúdo do arquivo.
    # .readline() - lê apenas uma linha do arquivo.
    # .readlines() - lê todo o arquivo e retorna uma lista onde cada linha é um elemento dessa lista.
    # .seek(posição) = leva o ponteiro para a posição desejada.
    # .tell() retorna a posição do cursor.
# 'r+' - pode ser usado para escrever e ler o arquivo na mesma abertura.
    # nesse modo não é possível criar arquivos.

'''with open('texto_um.txt', 'w', encoding='utf-8') as arquivo:
    arquivo.write("Olá, boa noite! Tudo bem?")'''

'''with open('texto_um.txt', 'a', encoding='utf-8') as texto:
    texto.write("Como vai a vida?")'''

'''with open('texto_um.txt', 'r', encoding='utf-8') as arquivo:
    #print(arquivo.read())
    texto_lido = arquivo.read()

print(texto_lido)'''

'''with open('texto_em_linhas.txt', 'w', encoding='utf-8') as arquivo:
    for linha in range(1,11):
        arquivo.write(f"Essa é a linha {linha}\n")'''

'''with open('texto_em_linhas.txt','r', encoding='utf-8') as arquivo:
    print(arquivo.readline())
    print(arquivo.readline())'''

'''with open('texto_em_linhas.txt', 'r', encoding='utf-8') as arquivo:
    print(arquivo.readlines())'''

'''with open('texto_em_linhas.txt', 'r', encoding='utf-8') as arquivo:
    print(arquivo.read())
    print(arquivo.tell())
    arquivo.seek(0)
    print(arquivo.read())'''


'''with open('texto_dois.txt','a', encoding='utf-8') as arquivo:
    arquivo.seek(9)
    arquivo.write('Olá, como vai você?')'''

with open('texto_dois.txt','r+', encoding='utf-8') as arquivo:
    arquivo.write('Escrita no modo r+')
    arquivo.seek(6)
    arquivo.write("Outro texto")
    arquivo.seek(0)
    print(arquivo.read())



