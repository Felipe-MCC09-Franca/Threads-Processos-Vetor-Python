import multiprocessing
import platform
import subprocess
import random

def so():
    return platform.system()


def thread(id, site):
    os = so()
    
    nomes = {
        "www.uol.com.br": "UOL",
        "www.terra.com.br": "Terra",
        "www.google.com.br": "Google"
    }
    exibicao = nomes.get(site, "Desconhecido")
    
    if os == "Windows":
        processo = f"ping -4 -n 10 {site}"
        chave_tempo = "tempo="
        chave_media = "Média"
    elif os == "Linux":
        processo = f"ping -4 -c 10 {site}"
        chave_tempo = "time="
        chave_media = "avg"
    else:
        return

    vetor_comando = processo.split(' ')

    saida = subprocess.Popen(vetor_comando, stdout=subprocess.PIPE, errors='ignore')

    for linha in saida.stdout:
        linha_limpa = linha.strip()
        
        if chave_tempo in linha_limpa.lower():
            partes = linha_limpa.lower().split(chave_tempo)
            if len(partes) > 1:
                tempo_valor = partes[1].split(' ')[0].replace('ms', '')
                print(f"Site: {exibicao}, Tempo = {tempo_valor}ms")
        
        if chave_media in linha_limpa:
            if os == "Windows":
                resultado_media = linha_limpa.split('=')[-1].strip()
            else:
                resultado_media = linha_limpa.split('=')[1].split('/')[1].strip() + "ms"
            
            print(f"\nSite: {exibicao}, Média = {resultado_media}")

    saida.wait()

def main():
    sites = ["www.uol.com.br", "www.terra.com.br", "www.google.com.br"]
    id = 0
    par = [(0, 0)] * 3
    vetor = [0] * 3

    for i in range(3):
        id = i
        vetor = random.choice(sites)
        par[i] = (id, vetor)

    with multiprocessing.Pool(processes=3) as pool:
        pool.starmap(thread, par)


if __name__ == "__main__":
    main()