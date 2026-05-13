def soma_impar(vetor):
    soma: int = 0
    for i in range(0, 50):
        if vetor[i] % 2 != 0:
            soma = soma + vetor[i]
    return soma


def media(vetor):
    n: int = 0
    w: int = 0
    for i in range(0, 50):
        if 10 < vetor[i] < 200:
            n = n + vetor[i]
            w+=1
    n = n / w
    return n
    

def main():
    vetor = [0] * 50
    for i in range(0, 50):
        vetor[i] = int(input(f"Digite o {i+1}º número:  "))
    resultado_soma = soma_impar(vetor)
    resultado_media = media(vetor)

    print(f"\nO resultado da média é de {resultado_media}")
    print(f"O resultado da soma dos ímpares é de {resultado_soma}")


if __name__ == "__main__":
    main()