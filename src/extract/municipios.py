import requests

URL_BASE = "https://servicodados.ibge.gov.br/api/v1/localidades"

def listar_mesorregioes():
    url = f"{URL_BASE}/estados/31/mesorregioes"
    resposta = requests.get(url)
    if resposta.status_code != 200:
        raise Exception(f"Erro: {resposta.status_code} em {url}")
    dados = resposta.json()
    return dados

def listar_municipios(id_messorigoes):
    url = f"{URL_BASE}/mesorregioes/{3103}/municipios"
    resposta = requests.get(url)
    if resposta.status_code != 200:
        raise Exception(f"Erro: {resposta.status_code} em {url}")
    dados = resposta.json()
    return dados

if __name__ == "__main__":
    mesorregioes = listar_mesorregioes()
    municipios = listar_municipios(3103)
    print(len(municipios))