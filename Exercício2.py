import math

def maior_menor(vetor):
    i: int = 0
    maior = -math.inf
    menor = math.inf

    for i in range(100):
        n = vetor[i]
        if n > maior:
            maior = n
        if n < menor:
            menor = n
    print(f"O maior valor é de {maior} e o menor valor é de {menor}")

def media(vetor):
    i: int = 0
    media: float = 0
    for i in range(100):
        media+= vetor[i]
    media = media / 100

    return media

def main():
    vetor = [0] * 100
    i: int = 0
    for i in range(100):
        vetor[i] = int(input(f"Digite o {i+1}º número do vetor: "))

    resultado = media(vetor)

    print(f"\nA media dos números é de {resultado}")
    maior_menor(vetor)
    print("\n")

if __name__ == "__main__":
    main()