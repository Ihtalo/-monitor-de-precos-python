import requests
from bs4 import BeautifulSoup
import re
import webbrowser # Importe esta biblioteca para abrir o arquivo automaticamente
import os # Importe para lidar com o caminho do arquivo


URL = 'https://www.amazon.com.br/dp/B0G1CPG1KT'
HEADERS = {
    'User-Agent': 'Mozilla/5.0 (Windows NT 10.0; Win64; x64 ) AppleWebKit/537.36 (KHTML, like Gecko) Chrome/91.0.4472.124 Safari/537.36'
}
PRECO_DESEJADO = 1200.00

def verificar_preco():
    try:
        pagina = requests.get(URL, headers=HEADERS)
        pagina.raise_for_status()

        soup = BeautifulSoup(pagina.content, 'html.parser')

        
        with open("pagina_recebida.html", "w", encoding="utf-8") as f:
            f.write(str(soup))
        
        # Abre o arquivo no navegador para vermos o que o script viu
        webbrowser.open("file://" + os.path.realpath("pagina_recebida.html"))
        # ------------------------------------

        
        titulo_tag = soup.find(id='productTitle')
        titulo = titulo_tag.get_text(strip=True) if titulo_tag else "Título não encontrado"

        preco_tag = soup.find('span', class_='a-offscreen')
        preco_texto = preco_tag.get_text(strip=True) if preco_tag else "0"
        
        
        
        preco_numerico_str = re.sub(r'[^\d,]', '', preco_texto).replace(',', '.')
        preco_atual = float(preco_numerico_str) if preco_numerico_str else 0.0

        print("-" * 40)
        print(f"Produto: {titulo}")
        print(f"Preço Atual: R$ {preco_atual:.2f}")
        print(f"Preço Desejado: R$ {PRECO_DESEJADO:.2f}")
        print("-" * 40)

        if preco_atual > 0 and preco_atual <= PRECO_DESEJADO:
            print("\n🎉 ÓTIMA NOTÍCIA! O preço está igual ou abaixo do desejado!")
        else:
            print("\n😕 O preço ainda está acima do valor desejado.")

    except requests.exceptions.HTTPError as http_err:
        print(f"Erro HTTP: {http_err}" )
    except requests.exceptions.RequestException as e:
        print(f"Erro de conexão: {e}")
    except Exception as e:
        print(f"Ocorreu um erro inesperado: {e}")

if __name__ == '__main__':
    verificar_preco()
