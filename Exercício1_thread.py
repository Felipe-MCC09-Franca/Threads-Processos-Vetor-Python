import multiprocessing
import time

def thread(id):
    time.sleep(0.5)
    print(f"Thread #{id}")


def main():
    n = 0
    par = [0] * 5

    for n in range(5):
        par[n] = n

    with multiprocessing.Pool(processes=5) as pool:
        pool.map(thread, par)



if __name__ == "__main__":
    main()