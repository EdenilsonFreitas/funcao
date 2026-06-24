"""
Escreva um programa para calcular os juros compostos de investimentos,
onde diferentes parâmetros podem ser ajustados, como taxa de juros,
período de tempo e o valor inicial. O programa deve ter uma função
calcular_juros(valor_inicial, taxa_juros=0.05, anos=1) que calcula o
montante final após o período, com base nos parâmetros fornecidos.
■ Dicas:
■ Use parâmetros nomeados com valores padrão para taxa_juros e anos.
■ A função deve retornar o valor final do investimento.
■ Fórmula: M = P*(1+r)t

, onde ‘M’ é o montante, ‘P’ é o valor inicial, ‘r’ é a taxa de juros e ‘t’

é o tempo em anos.
■ Exemplo de chamada: calcular_juros(1000, taxa_juros=0.08, anos=5)
"""
#Questão 01.
def calcular_juros(valor_inicial, taxa_juros=0.05, anos=1):
    montante = valor_inicial * (1 + taxa_juros) ** anos
    return montante


# Exemplo de uso
resultado = calcular_juros(1000, taxa_juros=0.08, anos=5)
print(f"Montante final: R$ {resultado:.2f}")

"""
Escreva um programa para automatizar o cálculo das médias dos alunos.
O programa deve ter uma função que seja flexível para calcular a média
de diferentes quantidades de notas e também permitir que, em alguns
casos, um peso seja atribuído a cada nota. Desenvolva uma função
calcular_media() que aceita qualquer quantidade de notas como
argumentos empacotados. Adicionalmente, deve permitir que os pesos
das notas sejam passados como argumentos nomeados, onde o peso
padrão é 1.
■ Dicas:
■ Use *args para as notas e **kwargs para os pesos.
■ Se nenhum peso for fornecido, a média simples deve ser calculada.
■ Exemplo de chamada: calcular_media(7, 8, 9, peso1=0.5, peso2=1.5, peso3=2)
"""
#Questão 02.
def calcular_media(*notas, **pesos):
    soma = 0
    soma_pesos = 0

    for i in range(len(notas)):
        peso = pesos.get(f"peso{i+1}", 1)
        soma += notas[i] * peso
        soma_pesos += peso

    media = soma / soma_pesos
    return media


# Exemplo de uso
print(calcular_media(7, 8, 9))
print(calcular_media(7, 8, 9, peso1=0.5, peso2=1.5, peso3=2))

"""
Escreva um programa para um sistema para um restaurante que aceita
pedidos de diferentes tipos de pratos. O restaurante serve pizza, massa e
salada, e cada prato tem ingredientes diferentes. Crie uma função
fazer_pedido() que aceita um nome de prato como argumento
posicional e, opcionalmente, uma lista de ingredientes adicionais como
argumentos empacotados (packing). A função deve imprimir o prato
solicitado com os ingredientes adicionais, se houver. O programa deve
ter uma função exibir_menu() que apresente as opções de pratos e
ingredientes e solicite ao usuário o que ele deseja.
■ Dicas:
■ Use parâmetros empacotados (*args) para aceitar ingredientes adicionais.
■ Exemplo de chamada: fazer_pedido('Pizza', 'queijo extra', 'tomate', 'azeitona')
■ Se não houver ingredientes adicionais, apenas informe o nome do prato.
"""
#Questão 03.
def fazer_pedido(prato, *ingredientes):
    print("\nPedido realizado!")

    if len(ingredientes) == 0:
        print(f"Prato: {prato}")
    else:
        print(f"Prato: {prato}")
        print("Ingredientes adicionais:")
        for ingrediente in ingredientes:
            print("-", ingrediente)


def exibir_menu():
    print("===== MENU DO RESTAURANTE =====")
    print("1 - Pizza")
    print("2 - Massa")
    print("3 - Salada")

    opcao = int(input("Escolha um prato: "))

    if opcao == 1:
        prato = "Pizza"
    elif opcao == 2:
        prato = "Massa"
    elif opcao == 3:
        prato = "Salada"
    else:
        print("Opção inválida!")
        return

    adicionais = input(
        "Digite os ingredientes adicionais separados por vírgula (ou pressione Enter para nenhum): "
    )

    if adicionais == "":
        fazer_pedido(prato)
    else:
        ingredientes = adicionais.split(",")
        fazer_pedido(prato, *ingredientes)


# Programa principal
exibir_menu()