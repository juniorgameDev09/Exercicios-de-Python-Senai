while True:
    print("=" * 40)
    print("Calculadora")
    print("=" * 40)
    print(" ")
    print("1 - Somar")
    print("2 - Subtração")
    print("3 - Multiplição")
    print("4 - Divisão ")
    print("5 - Sair Do Programa")

    op = int(input("Digite a opção que quer: "))

    print(" ")
    if op == 1:
        n1 = int(input("Digite um numero: "))
        n2 = int(input("Digite outro numero: "))
        S = n1 + n2
        print(f"A soma de {n1}+{n2} e = {S}")

    elif op == 2:
        n1 = int(input("Digite um numero: "))
        n2 = int(input("Digite outro numero: "))
        s = n1 - n2
        print(f"A subtração de {n1}-{n2} e = {s}")
    elif op == 3:
        n1 = int(input("Digite um numero: "))
        n2 = int(input("Digite outro numero: "))
        m = n1 * n2
        print(f"A Multiplicação de {n1}X{n2} e = {m}")
    elif op == 4:
        n1 = int(input("Digite um numero: "))
        n2 = int(input("Digite outro numero: "))
        if n2 == 0:
            print("O numero 0 nao e divisivel")
        else:
            d = n1 / n2
            print(f"A divisão de {n1}/{n2} e = {d}")
    elif op == 5:
        print("Fim do programa volte sempre")
        break
    else:
        print("Numero invali0do digite o das opções que exitem")
    print(" ")