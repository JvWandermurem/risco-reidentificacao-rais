import sys

import numpy as np
import pandas as pd

arquivo = sys.argv[1]
saida = sys.argv[2]
municipio = sys.argv[3]
ano = 2025

colunas = {
    "Idade": "idade",
    "Sexo - Código": "sexo",
    "Raça Cor - Código": "raca_cor",
    "Escolaridade Após 2005 - Código": "escolaridade",
    "Nacionalidade - Código": "nacionalidade",
    "Ind Portador Defic - Código": "ind_defic",
    "CBO 2002 Ocupação - Código": "cbo2002",
    "CNAE 2.0 Subclasse - Codigo": "cnae_subclasse",
    "Natureza Jurídica - Código": "natureza_juridica",
    "Tamanho Estabelecimento - Código": "tamanho_estab",
    "Tipo Vínculo - Código": "tipo_vinculo",
    "Qtd Hora Contr": "horas_contratuais",
    "Mês Admissão - Código": "mes_admissao",
    "Tempo Emprego": "tempo_emprego_meses",
    "Vl Rem Dezembro Nom": "rem_dezembro_nom",
    "Vl Rem Média Nom": "rem_media_nom",
    "Vl Rem Média (SM)": "rem_media_sm",
}
filtro = ["Município - Código", "Ind Vínculo Ativo 31/12 - Código"]

partes = []
for bloco in pd.read_csv(arquivo, encoding="latin-1", usecols=list(colunas) + filtro, dtype=str, chunksize=1_000_000):
    manter = (bloco["Município - Código"].str.strip() == municipio) & (bloco["Ind Vínculo Ativo 31/12 - Código"].str.strip() == "1")
    partes.append(bloco.loc[manter, list(colunas)])

df = pd.concat(partes, ignore_index=True).rename(columns=colunas)
for c in df.columns:
    df[c] = df[c].str.strip()

inteiros = ["idade", "sexo", "raca_cor", "escolaridade", "nacionalidade", "ind_defic", "cbo2002",
            "cnae_subclasse", "natureza_juridica", "tamanho_estab", "tipo_vinculo",
            "horas_contratuais", "mes_admissao"]
for c in inteiros:
    df[c] = pd.to_numeric(df[c], errors="coerce").astype("Int64")
for c in ["tempo_emprego_meses", "rem_dezembro_nom", "rem_media_nom", "rem_media_sm"]:
    df[c] = pd.to_numeric(df[c], errors="coerce")

df["cbo_familia"] = (df["cbo2002"] // 100).astype("Int64")
df["cbo_grande_grupo"] = (df["cbo2002"] // 100000).astype("Int64")
df["cnae_divisao"] = (df["cnae_subclasse"] // 100000).astype("Int64")

meses = (ano * 12 + 12) - np.ceil(df["tempo_emprego_meses"].fillna(0))
df["ano_admissao"] = (meses // 12).astype("Int64")
df.loc[df["mes_admissao"].fillna(0) > 0, "ano_admissao"] = ano
df["ano_admissao"] = df["ano_admissao"].clip(upper=ano)

ordem = ["idade", "sexo", "raca_cor", "escolaridade", "nacionalidade", "ind_defic",
         "cbo2002", "cbo_familia", "cbo_grande_grupo", "cnae_subclasse", "cnae_divisao",
         "natureza_juridica", "tamanho_estab", "tipo_vinculo", "horas_contratuais",
         "mes_admissao", "ano_admissao", "tempo_emprego_meses",
         "rem_dezembro_nom", "rem_media_nom", "rem_media_sm"]
df = df[ordem].dropna(subset=["idade", "sexo", "raca_cor", "escolaridade", "cbo2002", "cnae_subclasse"])
df.to_csv(saida, index=False, encoding="utf-8")
print(f"{len(df)} vínculos salvos em {saida}")
