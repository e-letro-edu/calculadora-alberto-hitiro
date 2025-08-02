import math

def soma(x, y):
    return x + y

def subtracao(x, y):
    return x - y

def multiplicacao(x, y):
    return x * y

def divisao(x, y):
    try:
        return x / y
    except:
        print('Não é possível dividir por zero \'0\'')    

tentativa = 0
while True:
    operacao = input('Selecione a operação:\n1 - Soma\n2 - Subtração\n3 - Multiplicação\n4 - Divisão\n\'Q\' - Sair\n')
    
    if operacao.upper() == 'Q': break
    try:
        if int(operacao) in range(0,5):
            x = float(input('Digite o primeiro número: '))
            y = float(input('Digite o segundo número: '))
    except Exception as e: 
        print(e)

    match operacao:
        case '1':
            print('\nResultado: ', soma(x, y))
            tentativa = 0
        case '2':
            print('\nResultado: ', subtracao(x, y))
            tentativa = 0
        case '3':
            print('\nResultado: ', multiplicacao(x, y))
            tentativa = 0
        case '4':
            print('\nResultado: ', divisao(x, y))
            tentativa = 0
        case _: #Default / Opção inválida.
            tentativa += 1
            print('Tentativa inválida: ', tentativa)
            if(tentativa == 3): 
                print('Excesso de tentativa inválida\nSaindo da aplicação ...')
                break
