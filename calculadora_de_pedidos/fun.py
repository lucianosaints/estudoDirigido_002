#calculadora de pedidos
#criar um programa que so aceite pedidos em 
#cartao se o valor for >20.
#pix qulaquer valor.
#dinheiro somente valor exato.
def verificar_pagamento(forma, valor):
    forma = forma.lower().strip() 
    if forma == "cartao" and valor > 20:
        return "Transação aceita!"
    elif forma == "pix":
        return "Transação aceita!"
    elif forma == "dinheiro" and valor == 10:
        return "Transação aceita!"
    else:
        return "Não aceita!"

# loop para 3 pedidos
for i in range(4):
    print(f"\nPedido {i}")
    forma = input("Forma de pagamento: ")
    valor = float(input("Valor: "))
    resultado = verificar_pagamento(forma, valor)
    print(resultado)
