import json
import requests
from municipios import salvar_json


URL_BASE = "https://servicodados.ibge.gov.br/api/v3/agregados"

##ler_ids_municipios: abre o data/raw/municipios_jequitinhonha.json com json.load e devolve uma lista só com os id de cada município.

def ler_ids_municipios(caminho):
    with open(caminho, "r", encoding="utf-8") as arquivo:
        dados = json.load(arquivo)
    ids = []
    for municipio in dados:
        ids.append(municipio["id"])
    return ids

##baixar_populacao: junta os ids com ",".join(...), monta a URL com f-string, faz o get,
#checa o status e devolve o .json(). Atenção: join só junta texto, então converta cada id com str(...).

def baixar_populacao(ids, periodos):
    ids_texto = ",".join(str(cod) for cod in ids)
    url = f"{URL_BASE}/6579/periodos/{periodos}/variaveis/9324?localidades=N6[{ids_texto}]"
    resposta = requests.get(url)
    if resposta.status_code != 200:
        raise Exception(f"Erro: {resposta.status_code} em {url}")
    dados = resposta.json()
    return dados

if __name__ == "__main__":
    ids = ler_ids_municipios("data/raw/municipios_jequitinhonha.json")
    anos = range(2015, 2026)
    periodos = "|".join(str(ano) for ano in anos)
    dados = baixar_populacao(ids, periodos)
    salvar_json(dados, "data/raw/ibge_populacao.json")
