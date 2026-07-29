#variaveis iniciais
Saldo = 100000.000
Transacoes = []



#definindo a função de entrada(depositar)
def Realizar_Entrada(saldo_atual, valor, Tipo = 'Entrada'):
    saldo_atual += valor
    Transacoes.append({'Tipo': 'Entrada', 'Valor': valor, 'Tipo': Tipo})
    print(f"Entrada registrada: R${valor} | Saldo atual: R${saldo_atual}")
    return saldo_atual



#definindo a função de saida
def Realizar_Saida(saldo_atual, valor, Tipo = 'Saida'):
    if saldo_atual < valor:
        print('Saldo insuficiente')
        return saldo_atual
    else:
        Transacoes.append({'Tipo': 'Saida', 'Valor': valor, 'Tipo': Tipo})
        print(f"Saida registrada: R${valor} | Saldo atual: R${saldo_atual - valor}")
        return saldo_atual - valor
  


#definindo a exibição do extrato
def Exibir_extrato(saldo_atual, Transacoes):
    print("\n================ EXTRATO ================")
    if not Transacoes:
        print('nenhuma transação realizada recentemente') 
    else:
        for t in Transacoes:
            print(f"[{t['Tipo']}] R$ {t['Valor']:.2f}")

    print("----------------------------------------")
    print(f"Saldo atual: R$ {saldo_atual:.2f}")
    print("========================================\n")   

#chamando a função
Exibir_extrato(Saldo, Transacoes)         

#criando o menu
while True:
    print("=== FINPY - MENU PRINCIPAL ===")
    print('[1] Depositar entrada')
    print('[2] Depositar saida')
    print('[3] Exibir extrato')
    print('[4] Finalizar operação')

    opcao = int (input('Selecione uma opção\n'))

    if opcao == 1:
        valor = float(input('Digite um valor de entrada\n'))
        Saldo = Realizar_Entrada(Saldo, valor)

    elif opcao == 2:
        valor = float(input('Digite o valor de saída:\n'))
        Saldo = Realizar_Saida(Saldo, valor)

    elif opcao == 3:
        Exibir_extrato(Saldo, Transacoes)

    elif opcao == 4:
        print("Obrigado por usar o FinPy! Até logo.")
        break  # Encerra o loop e finaliza o programa

    else:
        print("Opção inválida! Tente novamente. blal\n")
