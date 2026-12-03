import hashlib
import os
import subprocess
import sys
import urllib.request

import py7zr

url = "ftp://ftp.mtps.gov.br/pdet/microdados/RAIS/2025/RAIS_VINC_PUB_NORTE.7z"
sha256_esperado = "c7deb880bf43db4e0250c1cba20a84a61dcedc6d1888a0687a18b01483ce2e29"

pasta = "dados_brasil"
arquivo_7z = os.path.join(pasta, "raw", "RAIS_VINC_PUB_NORTE.7z")
pasta_extraido = os.path.join(pasta, "raw", "extraido")
arquivo_comt = os.path.join(pasta_extraido, "RAIS_VINC_PUB_NORTE.COMT")

municipios = {
    "populacao.csv": "120040",
    "populacao_araguaina.csv": "170210",
}

os.makedirs(pasta_extraido, exist_ok=True)

if not os.path.exists(arquivo_7z):
    print("--- baixando a RAIS 2025 Norte (212 MB) ---")
    urllib.request.urlretrieve(url, arquivo_7z + ".parcial")
    os.replace(arquivo_7z + ".parcial", arquivo_7z)

h = hashlib.sha256()
with open(arquivo_7z, "rb") as f:
    for bloco in iter(lambda: f.read(1024 * 1024), b""):
        h.update(bloco)
if h.hexdigest() == sha256_esperado:
    print("SHA-256 ok")
else:
    print("ATENÇÃO: o SHA-256 é diferente do arquivo usado no trabalho")

if not os.path.exists(arquivo_comt):
    print("--- extraindo ---")
    with py7zr.SevenZipFile(arquivo_7z, mode="r") as z:
        z.extractall(path=pasta_extraido)

script = os.path.join(os.path.dirname(__file__), "construir_populacao.py")
for nome, codigo in municipios.items():
    saida = os.path.join(pasta, nome)
    if not os.path.exists(saida):
        print(f"--- montando {nome} ---")
        subprocess.run([sys.executable, script, arquivo_comt, saida, codigo], check=True)

print("pronto")
