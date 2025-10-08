####### FUNÇÕES ######

## Definindo uma função:

# def funcao(parâmetros):
#   <bloco de código>
#   return <retorno> (opcional)

def quadrado(numero):
    resultado = numero ** 2
    return resultado

def printm(texto):
    texto_maiuscula = texto.upper()
    print(texto_maiuscula)

def cubo(num):
    return num ** 3

def divisao_inteira(dividendo, divisor):
    quociente = dividendo // divisor
    resto = dividendo % divisor
    return quociente, resto

def opbasicas(a,b):
    soma = a + b
    sub = a - b
    produto = a * b
    divisao = a / b
    return [soma, sub, produto, divisao]



'''r = quadrado(4)
print(r)
print(quadrado(4))'''

'''printm("Olá, tudo bem, como vai?")
printm("Hoje é segunda!")'''

#print(cubo(2))

### Retorno múltiplo
# Funções podem retornar mais de um valor, como tuplas,
# listas ou dicionário.

'''resultado = divisao_inteira(7,3)
print(resultado)
print(type(resultado))'''

'''resultados = opbasicas(20, 5)
print(resultados)'''

### Parâmetros: posicionais, nomeados e padrão

# Parâmetros posicionais: quando os parâmetros
# são passados na ordem em que são definidos
# na função, como funcao(valor1, valor2...)

'''print(divisao_inteira(7,3))
print(divisao_inteira(3,7))'''

## Parâmetros nomeados
# chamamos a função como funcao(parametro1 = valor1, parametro2 =valor 2...)
# de modo que, ao mencionar o nome do parâmetro explicitamente, o valor é atribuido a esse
# parâmetro independente da ordem.

'''print(divisao_inteira(dividendo = 7, divisor = 3))
print(divisao_inteira(divisor = 3, dividendo = 7))'''

## Parâmetros opcionais
# Ao definir uma função na forma
# funcao(parametro1, parametro2,...parOpcional1 = valor1, parOpcinal2 = valor2...)
# os parâmetros opcionais receberão o valor padrão pré definido caso não sejam
# passados na chamada da função.

def cumprimento(frase, cump="Bom dia"):
    print(f'{frase} {cump}')

#cumprimento("Olá, como vai?")

def potencia(numero, potencia = 2):
    resultado = numero ** potencia
    return resultado

'''conta = potencia(2)
print(conta)'''

########## Exercício

### Programa em que o usuário digita uma operação
# simples (como 2 + 2, 3 - 1, 7 * 8, etc.) e imprime
# na tela o resultado dessa operação.

# Separar os termos da expressão (split)
# Modificar os números em string para variáveis numéricas
# identificar a operação operação entre eles
# efetuar a operação
# imprimir o resultado.

def transformaNum(lista):
    lista_convertida =[]
    for elemento in lista:
        if elemento.isnumeric():
            elemento = float(elemento)
        lista_convertida.append(elemento)
    return lista_convertida

expressao = '2 + 2 '

termos = expressao.split()

termos_convertidos = transformaNum(termos)
print(termos_convertidos)












