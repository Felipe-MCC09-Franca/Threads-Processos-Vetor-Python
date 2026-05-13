import multiprocessing
import random
import time

def thread(id, valor):
    soma = 0
    
    for v in valor:
        soma += v
        time.sleep(0.2)

    print (f"Linha #{id} - resultado da soma: {soma}")
    

def main():
    par = [(0, 0)] * 5
    vetor = [0] *5
    id = 0

    for i in range(5):
        id = i
        vetor = [random.randint(1, 100) for i in range(5)]
        par[i] = (id, vetor)

    with multiprocessing.Pool(processes=3) as pool:
        pool.starmap(thread, par)

if __name__ == "__main__":
    main()