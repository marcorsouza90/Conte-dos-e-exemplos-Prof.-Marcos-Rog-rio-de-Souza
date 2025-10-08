######### FUNÇÕES #########

## Uma função é um trecho reutilizável de código.
# pode ser criada usando def <nome da função>(Parâmetros)
# para executar uma função f(x), basta chamá-la usando f(x)


def imprimeNumeros(numero_inicial, numero_final):
    for num in range(numero_inicial, numero_final + 1):
        print(num)

def somaDoisNumeros(a, b):
    soma = a + b
    return soma

#imprimeNumeros(5,30)


#resultado = somaDoisNumeros(2, 7)

#print(resultado)

## Exemplo: função que resolve equação de primeiro grau
# da forma ax+b = 0

def calcEquacaoLin(a, b):
    x = -(b/a)
    return x

#y = calcEquacaoLin(2,3)
#print(y)

### Retornos múltiplos
# É possível que uma função retorne uma tupla, lista
# ou dicionário.

##Exemplo: função que retorna o quociente e o resto
# de uma divisão inteira.

def divInteira(dividendo, divisor):
    quociente = dividendo // divisor
    resto = dividendo % divisor
    return quociente, resto

#resultado = divInteira(7,2)
#print(resultado)

### Pârametros Posicionais, Nomeados e Padrão/Opcionais

## Parâmetros posicionais são usados na função na posição em que foram colocados.
'''print(divInteira(8,3))
print(divInteira(3,8))'''
## Parâmetros nomeados são usados na função de acordo com o nome indicado.
'''print(divInteira(dividendo = 8, divisor = 3))
print(divInteira(divisor = 3, dividendo =8))'''
## Parâmetros padrão/opcionais: um valor padrão é atribuído na função caso não seja
# inserido na chamada da função.
'''def numerosComPasso(numero_inicial, numero_final, passo=1):
    for num in range(numero_inicial, numero_final+1, passo):
        print(num)

numerosComPasso(numero_inicial=7, numero_final=30)'''

### Argumentos Variádicos: *args e **kwargs

# *args: ao criar um parâmetro com "*" antes do nome,
# é possível chamar quantos parâmetros quisermos na função,.
# e todos serão colocadosno parâmetro com "*" como uma tupla.
'''def somaNumeros(*numeros):
    soma = sum(numeros)
    return soma

resultado = somaNumeros(1,5,9,12,15)
print(resultado)'''

# **kwargs: semelhante ao *args, mas ao definir na função
# um parâmetro com "**", ao chamar a função com parâmetros na forma nominal,
# eles formarão um dicionário no parâmetro definido na função.

def imprimeDados(**dados):
    for chave, valor in dados.items():
        print(f'{chave}: {valor}')

imprimeDados(nome="Kawan",idade=19,cidade_natal="Taubaté")




















