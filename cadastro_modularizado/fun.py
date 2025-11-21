

def ler_dados():
    nome = input("Digite seu nome: ")
    idade = int(input("Digite sua idade: "))
    return nome, idade

def verificar_idade(idade):
    if idade >= 18:
        return "maior de idade"
    else:
        return "menor de idade"

def exibir_resultado(nome, resultado):
    print(f"{nome} é {resultado}")

# nova função para salvar resultados
def salvar_resultado(lista, nome, resultado):
    lista.append((nome, resultado))  # salva como tupla (nome, resultado)

# programa principal
resultados = []  # lista vazia para armazenar tudo

for _ in range(2):
    nome, idade = ler_dados()
    resultado = verificar_idade(idade)
    exibir_resultado(nome, resultado)
    salvar_resultado(resultados, nome, resultado)  # adiciona à lista
    print("-" * 30)

# exibe todos os resultados no final
print("\n📋 Resultados finais:")
for nome, resultado in resultados:
    print(f"{nome} é {resultado}")
