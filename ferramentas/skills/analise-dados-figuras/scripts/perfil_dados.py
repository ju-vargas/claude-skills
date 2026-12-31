#!/usr/bin/env python3
"""
Perfil rápido de uma tabela de resultados (CSV, TSV ou Excel).

Mostra: tamanho, colunas com tipo, únicos e faltantes; colunas constantes; duplicatas pela
chave; resumo das colunas numéricas; candidatos a outlier por escore robusto
(|x - mediana| / (1.4826 * MAD)), dentro de cada grupo se --grupo for dado; e, com
--fator, a correlação de Spearman de cada medida com o fator (direção da tendência).

Uso:
    python perfil_dados.py tabela.csv [--chave a,b] [--grupo g] [--fator f] [--limiar 3.5]
"""
import argparse
import sys

import numpy as np
import pandas as pd


def ler(caminho):
    if caminho.endswith((".xlsx", ".xls")):
        return pd.read_excel(caminho)
    sep = "\t" if caminho.endswith(".tsv") else None
    return pd.read_csv(caminho, sep=sep, engine="python")


def escore_robusto(x):
    med = x.median()
    mad = (x - med).abs().median()
    if not np.isfinite(mad) or mad == 0:
        return pd.Series(np.nan, index=x.index)
    return (x - med).abs() / (1.4826 * mad)


def main():
    ap = argparse.ArgumentParser()
    ap.add_argument("arquivo")
    ap.add_argument("--chave", help="colunas que identificam uma linha, separadas por vírgula")
    ap.add_argument("--grupo", help="coluna(s) que definem grupos comparáveis para outliers")
    ap.add_argument("--fator", help="coluna ordenada para medir tendência (Spearman)")
    ap.add_argument("--limiar", type=float, default=3.5)
    a = ap.parse_args()

    df = ler(a.arquivo)
    pd.set_option("display.width", 160, "display.max_columns", 50, "display.max_colwidth", 40)
    print(f"# {a.arquivo}: {len(df)} linhas x {df.shape[1]} colunas\n")

    print("## Colunas")
    info = pd.DataFrame({"tipo": df.dtypes.astype(str), "unicos": df.nunique(dropna=True),
                         "faltantes": df.isna().sum(),
                         "exemplo": [df[c].dropna().iloc[0] if df[c].notna().any() else ""
                                     for c in df.columns]})
    print(info.to_string(), "\n")

    const = [c for c in df.columns if df[c].nunique(dropna=True) <= 1]
    if const:
        print("## Colunas constantes (não distinguem linhas)\n", ", ".join(const), "\n")

    num = df.select_dtypes("number").columns.tolist()
    cat = [c for c in df.columns if c not in num]
    if a.chave:
        chave = [c.strip() for c in a.chave.split(",")]
        dup = df[df.duplicated(chave, keep=False)]
        print(f"## Duplicatas pela chave {chave}: {len(dup)} linhas")
        if len(dup):
            print(dup.sort_values(chave).to_string())
        print()
    else:
        print("## Fatores candidatos (não numéricos ou com poucos valores)")
        poucos = [c for c in num if df[c].nunique() <= 12]
        print("  categóricas:", ", ".join(cat) or "-")
        print("  numéricas com <= 12 valores:", ", ".join(poucos) or "-", "\n")

    if num:
        print("## Resumo numérico")
        print(df[num].describe().T[["count", "min", "50%", "max"]].to_string(), "\n")

    grupos = [c.strip() for c in a.grupo.split(",")] if a.grupo else None
    por = (grupos[0] if grupos and len(grupos) == 1 else grupos)
    medidas = [c for c in num if not grupos or c not in grupos]
    linhas = []
    for c in medidas:
        sc = (df.groupby(por)[c].transform(escore_robusto) if grupos
              else escore_robusto(df[c]))
        for i in sc[sc > a.limiar].index:
            linhas.append((c, i, df.at[i, c], round(sc[i], 1)))
    print(f"## Candidatos a outlier (escore robusto > {a.limiar}"
          + (f", dentro de {grupos}" if grupos else "") + ")")
    if not linhas:
        print("  nenhum\n")
    else:
        chave = [c.strip() for c in a.chave.split(",")] if a.chave else []
        rot = chave + (grupos or []) + ([a.fator] if a.fator else []) + cat
        rot = list(dict.fromkeys(rot))[:6]
        for c, i, v, s in sorted(linhas, key=lambda t: -t[3]):
            ident = ", ".join(f"{r}={df.at[i, r]}" for r in rot)
            print(f"  {c} = {v:g} (escore {s}) | linha {i}: {ident}")
        print("  -> candidatos, não conclusões: volte ao dado bruto antes de afirmar.\n")

    if a.fator:
        print(f"## Tendência com {a.fator} (Spearman; |rho| perto de 1 = monotônica)")
        for c in medidas:
            if c == a.fator:
                continue
            if grupos:
                for g, sub in df.groupby(por):
                    if sub[a.fator].nunique() > 2:
                        rho = sub[[a.fator, c]].corr("spearman").iloc[0, 1]
                        print(f"  {c} | {g}: rho = {rho:+.2f} (n = {len(sub)})")
            elif df[a.fator].nunique() > 2:
                rho = df[[a.fator, c]].corr("spearman").iloc[0, 1]
                print(f"  {c}: rho = {rho:+.2f} (n = {len(df)})")


if __name__ == "__main__":
    sys.exit(main())
