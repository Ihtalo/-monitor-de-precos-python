# -monitor-de-precos-python
# Monitor de Preços da Amazon com Python

Este é um script simples de web scraping desenvolvido em Python para monitorar o preço de um produto no site da Amazon Brasil.

## Funcionalidades

- Acessa a página de um produto específico.
- Extrai o título e o preço atual do produto.
- Compara o preço atual com um valor desejado.
- Exibe uma notificação se o preço estiver abaixo ou igual ao alvo.

## Tecnologias Utilizadas

- Python
- Biblioteca `requests` (para fazer requisições HTTP)
- Biblioteca `BeautifulSoup4` (para fazer o parsing do HTML)

## Como Usar

1. Clone este repositório.
2. Instale as dependências: `pip install requests beautifulsoup4`
3. Altere a variável `URL` e `PRECO_DESEJADO` no arquivo `monitor_preco.py`.
4. Execute o script: `python monitor_preco.py`
