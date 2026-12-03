# Risco de reidentificação na RAIS

**Dados usados**

- RAIS 2025, vínculos da Região Norte (arquivo `RAIS_VINC_PUB_NORTE.7z`, 212 MB): `ftp://ftp.mtps.gov.br/pdet/microdados/RAIS/2025/`
- Página oficial dos microdados RAIS e CAGED (MTE): https://www.gov.br/trabalho-e-emprego/pt-br/acesso-a-informacao/acoes-e-programas/programas-projetos-acoes-obras-e-atividades/estatisticas-trabalho/microdados-rais-e-caged
- Base ADULT (UCI), usada na reprodução do artigo: https://archive.ics.uci.edu/dataset/2/adult

**Artigo e código original**

- Rocher, Hendrickx e de Montjoye (2019): https://www.nature.com/articles/s41467-019-10933-3
- CorrectMatch.jl: https://github.com/imperial-aisp/CorrectMatch.jl
- pycorrectmatch: https://github.com/imperial-aisp/pycorrectmatch

Obs: navegadores atuais não abrem links `ftp://`. Dá para acessar pelo Windows Explorer (colando o endereço na barra), por um cliente FTP como o FileZilla ou com `curl -O ftp://ftp.mtps.gov.br/pdet/microdados/RAIS/2025/RAIS_VINC_PUB_NORTE.7z`.

---

Reprodução do artigo de Rocher, Hendrickx e de Montjoye (2019), *Estimating the success of re-identifications in incomplete datasets using generative models* (Nature Communications 10, 3069), e replicação com os microdados públicos da RAIS 2025.

O experimento está em `experimento_reidentificacao_rais.ipynb` e as figuras em `figuras/`.

## Dados

Os microdados da RAIS não estão no repositório. Para baixar e montar a base, rode na raiz do repositório:

```
pip install -r requirements.txt
python scripts/baixar_dados.py
```

O script baixa o arquivo da Região Norte do FTP do MTE (212 MB), confere o SHA-256, extrai (cerca de 1,5 GB) e monta `dados_brasil/populacao.csv` (Rio Branco/AC, 137.398 vínculos ativos em 31/12/2025) e `dados_brasil/populacao_araguaina.csv` (Araguaína/TO, 47.573). Se os arquivos já existirem, ele pula o passo. Leva uns 5 minutos.

O notebook do laboratório respondido está em `lab-0312/`.

## Uso de IA

Usei IA (Claude, da Anthropic) como apoio durante o trabalho, para pesquisar a base de dados, escrever e simplificar o código do notebook e revisar o texto. Conferi os resultados e as escolhas do trabalho (base, quase-identificador e análises).

## Licença

GPL-3.0, porque o projeto se baseia no método e no código do CorrectMatch.jl e do pycorrectmatch, ambos GPL-3.0.
