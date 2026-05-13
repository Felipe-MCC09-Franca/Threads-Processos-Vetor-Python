import platform
import subprocess

def executar_comando(comando):
    if platform.system() == "Windows":
        subprocess.run(comando, shell=True)
    else:
        if isinstance(comando, list):
            subprocess.run(comando)
        else:
            subprocess.run(comando, shell=True)

def gt(n, pid , nome):
    os = so()
    vetor = []
    linha = ''
    saida = ''
    if os == "Windows":
        if n == 1:
            processo = 'TASKLIST /FO TABLE'
            vetor = processo.split(' ')
            saida = subprocess.Popen(vetor, stdout=subprocess.PIPE)
            linha = saida.stdout.readline().decode('utf-8', errors = 'ignore')
            while linha != "":
                print(linha)
                linha = saida.stdout.readline().decode('utf-8', errors = 'ignore')
        if n == 2:
            processo = f'TASKKILL /F /PID {pid}'
            executar_comando(processo)
        if n == 3:
            processo = f'TASKKILL /F /IM {nome}'
            executar_comando(processo)
    elif os == "Linux":
        if n == 1:
            processo = 'ps -ef'
            vetor = processo.split(' ')
            saida = subprocess.Popen(vetor, stdout=subprocess.PIPE)
            linha = saida.stdout.readline().decode('utf-8', errors = 'ignore')
            while linha != "":
                print(linha)
                linha = saida.stdout.readline().decode('utf-8', errors = 'ignore')
        if n == 2:
            processo = f'kill -9 {pid}'
            executar_comando(processo)
        if n == 3:
            processo = f'pkill -f {nome}'
            executar_comando(processo)

def so():
    os = platform.system()
    return os

def main():
    n = 0
    pid = 0
    nome = ''
    while n != 9:
        print("\n1 - Listar processos")
        print("2 - Matar processos por PID")
        print("3 - Matar processos por Nome")
        print("9 - Encerrar a aplicação")
        n = int(input("\nDigite uma das opções: "))
        if n == 2:
            pid = int(input("\nDigite o PID do processo: "))
        if n == 3:
            nome = input("\nDigite o nome do processo: ")
        gt(n, pid, nome)


if __name__ == "__main__":
    main()