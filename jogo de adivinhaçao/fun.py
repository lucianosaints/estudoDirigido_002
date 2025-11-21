#jogo de adivinhaçao

segredo=7
tentativa=0

while True:
    chute=int(input("Adivinhe o numero (0-10) :"))
    tentativa += 1
    
    if chute == segredo:
     print("acertou")
     break

    elif chute < segredo:
     print("muito baixo !")
    else:
       print("muito alto !")

