def f_media(vetor):
    media: float = 0.0
    i: int = 0
    for i in range(30):
        media+= vetor[i]
    media = media / 30
    return media

def acima_media(vetor):
    q: int = 0
    i: int = 0
    n: int = 0
    media = f_media(vetor)
    for i in range(30):
        n = vetor[i]
        if n > media:
            q+=1
    return q
        

def p_abaixo_media(vetor):
    i: int = 0
    n: float = 0.0 
    media: float = 0.0
    media = f_media(vetor)
    for i in range(30):
        n = vetor[i]
        if n < media:
            print(f"A posição {i} é abaixo da média")


def main():
    vetor = [0] * 30
    i: int = 0
    for i in range(30):
        vetor[i] = int(input(f"Digite o {i+1}º número do vetor: "))
    resultado_media = f_media(vetor)
    resultado_acima = acima_media(vetor)
    
    print(f"\nA média é de {resultado_media}")
    print(f"A quantidade de notas acima da média é de {resultado_acima}")
    p_abaixo_media(vetor)
    print("\n")

if __name__ == "__main__":
    main()