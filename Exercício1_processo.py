import platform
import subprocess

def so():

    os = platform.system()

    return os

def ping():
    os = so()
    vetor = []
    linha = ''
    saida = ''

    if os == "Windows":
        processo: str = 'ping -4 -n 10 www.google.com.br'
        vetor = processo.split(' ')
        saida = subprocess.Popen(vetor, stdout=subprocess.PIPE)
        linha = saida.stdout.readline().decode('utf-8', errors = 'ignore')
        while linha != '':
            if ('Média' in linha):
                u_linha = linha.split('=')[-1].strip()
                print(f"Mdia = {u_linha}")
            linha = saida.stdout.readline().decode('utf-8', errors = 'ignore')

    elif os == "Linux":
        processo: str = 'ping -4 -c 10 www.google.com.br'
        vetor = processo.split(' ')
        saida = subprocess.Popen(vetor, stdout=subprocess.PIPE)
        linha = saida.stdout.readline().decode('utf-8', errors = 'ignore')
        while linha != '':
            if ('avg' in linha):
                valores = linha.split('=')[1].split()[0]
                avg = valores.split('/')[1]
                print(f"avg/{avg}ms")
            linha = saida.stdout.readline().decode('utf-8', errors = 'ignore')

def main():
    ping()


if __name__ == "__main__":
    main()