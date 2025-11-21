# Simulador de Caixa (mercado simples)

# Cadastro do cliente
nome = input("Digite o nome do cliente: ")
saldo = float(input("Digite o saldo do cliente: "))

# Itens disponíveis
itens = {
    1: ("Arroz", 15.50),
    2: ("Feijão", 12.30),
    3: ("Macarrão", 8.90),
    4: ("Rosquinha Mabel", 6.90)
}

# Lista para registrar movimentações
movimentacoes = []

def extrato(saldo_final):
    print("\n======= RECIBO DE COMPRAS =======")
    print(f"Cliente: {nome}")
    if not movimentacoes:
        print("Nenhuma compra realizada.")
    else:
        for m in movimentacoes:
            print(m)
    print(f"\nSaldo final: R$ {saldo_final:.2f}")
    print("=================================")

print(f"\nBem-vindo, {nome}! Seu saldo inicial é R$ {saldo:.2f}\n")

# Loop de compras
while True:
    print("\n--- Lista de Opções ---")
    for codigo, (produto, preco) in itens.items():
        print(f"{codigo} - {produto} - R$ {preco:.2f}")
    print("9 - Ver extrato parcial")
    print("0 - Finalizar compras e imprimir recibo")

    escolha = int(input("\nEscolha a opção: "))

    if escolha == 0:
        extrato(saldo)  # Mostra recibo final
        print(f"\nObrigado pelas compras, {nome}!")
        break

    elif escolha == 9:
        extrato(saldo)

    elif escolha in itens:
        produto, preco = itens[escolha]
        if saldo >= preco:
            saldo -= preco
            movimentacoes.append(f"{produto} - R$ {preco:.2f}")
            print(f"\n{nome} comprou {produto} por R$ {preco:.2f}.")
            print(f"Saldo restante: R$ {saldo:.2f}")
        else:
            print(f"\nSaldo insuficiente para comprar {produto}.")
    else:
        print("\nOpção inválida! Tente novamente.")
