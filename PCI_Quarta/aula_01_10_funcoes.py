###### FUNÇÕES #####

## São trechos de código com entradas e saídas. De modo
# geral, funções são códigos reutilizáveis.
# em Python, criamos uma função com def nomeFuncao(<parâmetros>)
# usamos return para retornar o resultado de uma função
'''def quadrado(numero):
    resultado = numero ** 2
    print(resultado)

quadrado(2)
quadrado(3)
quadrado(4)
quadrado(2)'''

def quadrado(numero):
    resultado = numero ** 2
    return resultado

#r = quadrado(3)
#print(r)

# uma função pode ter mais de um parâmetro:
#Exemplo: programa que recebe dois numeros e retorna
# a soma.
def somaDoisNumeros(a, b):
    soma = a + b
    return soma

#r = somaDoisNumeros(2,3)
#print(r)
#print(somaDoisNumeros(8,9))

## qualquer tipo de variável pode ser entrada ou saída
# de uma função

# Exemplo: função que recebe dois números e retorna
# o quociente e o resto da divisão inteira.
def divInteira(dividendo, divisor):
    quociente = dividendo // divisor
    resto = dividendo % divisor
    #return quociente, divisor
    #return [quociente, divisor]
    return {"Quociente": quociente, "Resto": resto}

#print(divInteira(7,5))

## Parâmetros Posicionais, Nomeados e Padrão/Opcionais

# Parâmetros posicionais são usados na função na
# ordem em que foram chamados.
'''r = divInteira(7,3)
print(r)
s = divInteira(3,7)
print(s)'''
# Parâmetros nomeados são usados de acordo com o nome
# atribuído na chamada
'''r = divInteira(dividendo = 7, divisor = 3)
print(r)
s = divInteira(divisor = 3, dividendo = 7)
print(s)'''
# Parâmetro padrão/opcional é um parâmetro que recebe um
# valor padrão ao definir a função: se esse parâmetro não
# for informado na chamada da função, o valor padrão
# é utilizado.
# IMPORTANTE: sempre defina parâmetros opcionais após os obrigatórios.
def potencia(numero, potencia=2):
    resultado = numero ** potencia
    return resultado

#conta = potencia(2)
#print(conta)

'''for i in range(1,10):
    print(i)'''
'''print("Olá!", end=' ')
print("Tudo bem?")'''

#### Argumentos Variádicos: *args e **kwargs
# *args: são parâmetros que recebem um conjunto de valores
# de quantidade arbitrária na chamada da função e armazenan no parâmetreo
# *arg na forma de uma tupla.
def somaNumeros(*numeros):
    return sum(numeros)

'''r = somaNumeros(2,3,17,39,8)
print(r)'''
# **kwargs: semelhantes aos *args, mas armazenam parâmetros
# nomeados na forma de dicionário.

def imprimeDados(**dados):
    for chave, valor in dados.items():
        print(f"{chave} --- {valor}")


imprimeDados(nome="Zé", idade = 60, profissao="oceanógrafo", cidade = "Pinda")













