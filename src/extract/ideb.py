import os
import zipfile 
import ssl
import urllib.request

URLS = {
    "anos_iniciais": "https://download.inep.gov.br/ideb/resultados/divulgacao_anos_iniciais_municipios_2025.zip",
    "anos_finais": "https://download.inep.gov.br/ideb/resultados/divulgacao_anos_finais_municipios_2025.zip",
}

PASTA = "data/raw/ideb"

# O servidor do INEP só aceita até TLS 1.2
CONTEXTO_TLS = ssl.create_default_context()
CONTEXTO_TLS.maximum_version = ssl.TLSVersion.TLSv1_2

def baixar_arquivo(url, caminho):
    resposta = urllib.request.urlopen(url, context=CONTEXTO_TLS)
    if resposta.status != 200:
        raise Exception(f"Erro {resposta.status} em {url}")
    pasta = os.path.dirname(caminho)
    os.makedirs(pasta, exist_ok=True)
    with open(caminho, "wb") as arquivo:
        arquivo.write(resposta.read())

def extrair_arquivo(caminho_zip, pasta_destino):
    with zipfile.ZipFile(caminho_zip) as z:
        z.extractall(pasta_destino)
        
if __name__ == "__main__":
    for nome,url in URLS.items():
        caminho_zip = f"{PASTA}/{nome}.zip"
        baixar_arquivo(url, caminho_zip)
        extrair_arquivo(caminho_zip, PASTA)

