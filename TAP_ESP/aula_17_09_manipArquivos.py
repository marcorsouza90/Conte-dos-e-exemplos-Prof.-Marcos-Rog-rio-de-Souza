###### MANIPULAÇAO DE ARQUIVOS ######

### ARQUIVOS .txt ###

## with open(<'nome do arquivo'>, <'modo de abertura'>, encoding=<'codificação'>)

# Modos de abertura:
# 'w' - escrita/sobrescrita
# 'a' - escrita adicional/anexação/append
    # use o método .write() para escrever no arquivo.
# 'r' - modo para executar a leitura do arquivo.
    # método read() lê o arquivo inteiro.
    # método readline() lê a próxima linha
    # método readlines() retorna uma lista com as linhas do arquivo.

    # método seek(posição) retorno o ponto de leitura para a posição desejada.
    # método tell() mostra a posição atual do ponteiro no arquivo.
# 'r+' - leitura e escrita
        # Utiliza os mesmos comandos dos modos w e r, mas não cria arquivos.


'''with open('texto_um.txt','w',encoding='utf-8') as arquivo:
    arquivo.write("Olá, boa noite!")'''

'''with open('texto_um.txt', 'a', encoding='utf-8') as texto:
    texto.write('Tudo bem?')'''

'''with open('texto_um.txt', 'r', encoding='utf-8') as arquivo:
    texto_lido = arquivo.read()'''

'''with open('texto_em_linhas', 'w', encoding='utf-8') as arquivo:
    for linha in range(1,11):
        arquivo.write(f'Essa é a linha {linha}\n')'''

'''with open('texto_em_linhas', 'r', encoding='utf-8') as arquivo:
    print(arquivo.readline())
    print(arquivo.readline())'''

'''with open('texto_em_linhas', 'r', encoding='utf-8') as arquivo:
    print(arquivo.read())
    print(arquivo.tell())
    arquivo.seek(0)
    print(arquivo.read())'''

'''with open('texto_em_linhas', 'r', encoding='utf-8') as arquivo:
    lista = arquivo.readlines()

print(lista)'''

'''with open('leitura_e_escrita', 'r+', encoding='utf-8') as arquivo:
    arquivo.write("Boa noite, como vai você?")
    arquivo.seek(0)
    print(arquivo.read())'''

'''with open('texto_leitura_escrita.txt', 'r+', encoding='utf-8') as arquivo:
    arquivo.write("Olá, tudo bem? Como você está?")
    arquivo.seek(0)
    print(arquivo.read())
    arquivo.write("Boa noite")'''












