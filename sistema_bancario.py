# Desafio DIO Sistema Bancario 

def sistema_bancario():
    saldo = 0           #saldo inicial
    limite = 500        #limite de saque
    extrato = ""        #extrato inicial (Deposito e Saques)
    numero_saque = 0    #cotandor de saques realizados
    LIMITE_SAQUES = 3    #limite de saques permitidos por dia

    while True:
        print("""
        ============================
            Bem vindo ao Banco DIO
        ============================
        [1] Depositar
        [2] Sacar
        [3] Extrato
        [4] Sair
        ============================
        """)

        opcao = input("Escolha uma opçao de 1 a 4: ")   #o usuario escolhe a opcao

        #opcao 1 - DEPOSITO
        if opcao == "1":
            try:
                valor = float(input("Informe o valor do deposito: R$ "))
                if valor > 0:       #permite apenas valores positivos
                    saldo += valor
                    extrato += (f"Deposito: R$ {valor:.2f}\n")
                    print("Deposito realizado com sucesso!")
                else:
                    print("O valor informado é invalido!")
            except ValueError:
                print("O valor informado é invalido! Digite apenas números.")

        #opcao 2 - SAQUE
        elif opcao == "2":
            try:
                valor = float(input("Informe o valor do saque: R$ "))
                excedeu_saldo = valor > saldo                   #saque > que saldo
                excedeu_limite = valor > limite                 #saque > que limite
                excedeu_saque = numero_saque >= LIMITE_SAQUES   #numero de saques > que limite de saques (3)

                if excedeu_saldo:
                    print("Saldo Insuficiente, tente outro valor!")
                elif excedeu_limite:
                    print("O valor do saque excede o limite permitido que é de R$ 500,00!")
                elif excedeu_saque:
                    print("Numero de saques diários excedido, Permitido somente 3 Saques Diarios!")
                elif valor > 0:
                    saldo -= valor
                    extrato += (f"Saque: R$ {valor:.2f}\n")
                    numero_saque += 1
                    print("Saque realizado com sucesso!")
                else:
                    print("O valor informado é invalido!")
            except ValueError:
                print("O valor informado é invalido! Digite apenas números.")

        #opcao 3 - EXTRATO
        elif opcao == "3":
            print("\n================ EXTRATO ================")
            if extrato == "":
                print("Não foram realizadas movimentações.")
            else:
                print(extrato)
            print(f"\nSaldo Atual: R$ {saldo:.2f}")
            print("=========================================")

        #opcao 4 - SAIR
        elif opcao == "4":
            print("Obrigado por usar o Banco DIO. Volte sempre!")
            break   #Sai do loop e ecerra o sistema!
        else:
            print("Opção invalida! Por favor, escolha uma opção de 1 a 4.")

#Executa o Sistema Bancario
sistema_bancario()


                

                
