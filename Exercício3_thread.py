import multiprocessing
import time
import random

def thread(sapo, pulo):
    d = 100
    soma = 0
    while True:
        time.sleep(0.1)
        print(f"O {sapo+1}º sapo deu um pulo de {pulo}cm")
        soma+=pulo
        if soma > 100:
            print(f"O {sapo+1}º chegou ao final da corrida")
            break



def main():
    par = [(0, 0)] * 5
    id = 0
    p = 0

    for i in range(5):
        id = i
        p = random.randint(1 ,5)
        par[i] = (id, p)


    with multiprocessing.Pool(processes=5) as pool:
        pool.starmap(thread, par)

if __name__ == "__main__":
    main()