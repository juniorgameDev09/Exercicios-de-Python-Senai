lista = []


while True:
    print("=" * 40)
    print("Sistema de notas do senai")
    print("=" * 40)
    print(" ")
    print("1 - Cadastrar notas")
    print("2 - Exibir todas as notas")
    print("3 - Calcular média")
    print("4 - Exibir apenas a maior nota")
    print("5 - Exibir a menor nota")
    print("6 - Exibir a quantidade de reprovados")
    print("7 - Excluir notas")
    print("0 - Sair do sistema")
    print(" ")
    print("=" * 40)
    op = int(input("Digite a opcao que deseja: "))


    if op == 0:
        print("Sistema Finalizado")
        break
    elif op == 1:
     for n in range (1,6):
        nota = float(input("Digite o valor da nota: "))
        if nota < 0 or nota > 10:
            print("Valor invalido digite a nota novamente")
        else:
            print("Nota Adcionada Com Sucesso")
            lista.append(nota)
    elif op == 2:
        print(lista)
    elif op == 3:
        soma = 0
        quantidade = 0

        for nota in lista:
            soma = soma + nota
            quantidade = quantidade + 1

        if quantidade > 0:
            media = soma / quantidade
            print(media)
        else:
            print("Nenhuma nota cadastrada!")

    elif op == 4:
        maior = max(lista)
        print(maior)
    elif op == 5:
        menor = min(lista)
        print(menor)
    elif op == 6:
        reprovados = 0
        for nota in lista:
            if nota < 7:
                reprovados = reprovados + 1

        print(f"a quantidade de reprovados foi de {reprovados}")
    elif op == 7:
       lista.clear()
       print("Notas removidas com sucesso")
    else:
        print("Opcao invalida!")