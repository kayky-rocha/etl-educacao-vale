import requests
import json
import os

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

def salvar_json(dados, caminho):
    pasta = os.path.dirname(caminho)
    os.makedirs(pasta, exist_ok=True)
    with open(caminho, "w", encoding="utf-8") as arquivo:
        json.dump(dados, arquivo, ensure_ascii=False, indent=4)


if __name__ == "__main__":
    mesorregioes = listar_mesorregioes()
    municipios = listar_municipios(3103)
    salvar_json = salvar_json(municipios, "data/raw/municipios_jequitinhonha.json")
    print(len(municipios))