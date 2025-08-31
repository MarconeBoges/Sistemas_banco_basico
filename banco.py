menu = """

[1] Depositar
[2] Sacar
[3] Extrato
[0] Sair 

=> """

saldo = 0
limite = 500
extrato = ""
numero_saques = 0 
LIMITES_SAQUES = 3

while True:

    opcao = input(menu)

    if opcao == "1":
        valor = float(input("Quanto gostaria de depósitar?"))

        if valor > 0:   
            saldo += valor 
            extrato += f"Depósito: R$ {valor:.2f}\n"

        else:
            print("Operação falhou! Por favor verificar valor informado.")
  


    elif opcao == "2":
        valor = float(input("Informe o valor do saque: "))

        excedeu_saldo = valor > saldo

        excedeu_limite = valor > limite

        excedeu_saques = numero_saques >= LIMITES_SAQUES

        if excedeu_saldo:
            print("Saldo insuficiente!")
            
        elif excedeu_limite:
            print("Limite insuficente para saque!")

        elif excedeu_saques:
            print("Número de saques exedidos!")

        elif valor > 0:
            saldo -= valor
            extrato += f"saque: R$ {valor:.2f}\2"
            numero_saques += 1
        
        else:
            print("Valor informado está invalido")


    elif opcao == "3":
        print("================Extrato================")
        print("Não foram realizadas movimentações." if not extrato else extrato)
        print(f"\nSaldo: R$ {saldo:.2f}")
        print("=======================================")


    elif opcao == "0":
        break
    

    else:
        print("Operação inválida, por favor selecione novamente")


