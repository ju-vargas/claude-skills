#!/usr/bin/env python3
"""
Perfil rápido de uma tabela de resultados (CSV, TSV, TXT/DAT ou Excel).

Mostra: tamanho, colunas com tipo, únicos e faltantes; avisos de leitura (vírgula decimal, texto
no meio de números, infinitos); colunas constantes; duplicatas pela chave; frequência das
categorias; grafias diferentes do mesmo nome; linhas idênticas; casos sem uma das condições;
prováveis identificadores e escalas ordinais; valor repetido demais (código de faltante, limite do
aparelho, fim do teste); resumo numérico.
Procura candidatos a outlier de duas formas:
  - nível: distância à mediana em escore robusto (MAD), dentro de cada --grupo; em colunas
    assimétricas, diz quantos candidatos restam em escala log (o resto costuma ser a cauda);
  - vizinhos: com --fator, ponto isolado que foge dos vizinhos ao longo do fator. Pega o valor
    que está na faixa geral, mas é absurdo para a sua posição.
Só com --grupo, resume cada grupo (n, média, mediana, desvio e % das categorias).
Com --fator, mostra também buracos na grade, variação entre repetições e tendência, e avisa se ela
se inverte dentro dos grupos.

Uso:
    python3 perfil_dados.py tabela.csv [--chave a,b] [--grupo g,h] [--fator f] [--limiar 3.5]
                            [--sep ';'] [--aba nome]
"""
import argparse
import csv
import io
import re
import sys
import unicodedata

import numpy as np
import pandas as pd

MIN_GRUPO = 8
FRACAO_REGIME = 0.2
MAX_LISTA = 15
SERIE_LONGA = 200
MAX_NIVEIS = 12
MAX_GRUPOS = 20
MIN_LOG = 20
MIN_UNIDADES = 8
MAX_COPIAS = 5
NOME_ID = re.compile(r"^(id|c[oó]d(igo)?|cep|cpf|cnpj|matr[ií]cula|uuid)$|^(id|cod)_|_(id|cod)$",
                     re.IGNORECASE)
DECIMAL_VIRGULA = re.compile(r"^[+-]?(\d+|\d{1,3}(\.\d{3})+)(,\d+)?([eE][+-]?\d+)?$")
MILHAR_AMBIGUO = re.compile(r"^[+-]?[1-9]\d{0,2}(,\d{3})+$")


def detectar_separador(texto):
    linhas = [l for l in texto.splitlines() if l.strip()][:30]
    melhor, pontos = None, 1
    for sep in (";", "\t", ",", "|"):
        n = [len(r) for r in csv.reader(linhas, delimiter=sep)]
        if min(n) == max(n) and n[0] > pontos:
            melhor, pontos = sep, n[0]
    if melhor:
        return melhor
    n = [len(l.split()) for l in linhas]
    if min(n) == max(n) and n[0] > 1 and not any(s in linhas[0] for s in ",;\t|"):
        return r"\s+"
    contagem = {s: linhas[0].count(s) for s in (";", "\t", ",", "|")}
    sep = max(contagem, key=contagem.get)
    return sep if contagem[sep] else ","


def campos(linhas, sep):
    if sep == r"\s+":
        return [l.split() for l in linhas]
    return list(csv.reader(linhas, delimiter=sep))


def tirar_comentarios(texto, sep):
    """Trata linhas iniciais com '#': metadados saem; '# t v' antes de números vira cabeçalho."""
    linhas = texto.splitlines(keepends=True)
    k = 0
    while k < len(linhas) and (linhas[k].startswith("#") or not linhas[k].strip()):
        k += 1
    if not any(l.startswith("#") for l in linhas[:k]) or k == len(linhas):
        return texto, []
    resto = "".join(linhas[k:])
    s = sep or detectar_separador(resto)
    ultimo = [l for l in linhas[:k] if l.startswith("#")][-1].lstrip("#").strip()
    dados = campos([linhas[k]], s)[0]
    if (len(campos([ultimo], s)[0]) == len(dados)
            and all(re.match(r"^\s*[+-]?[\d.,]", c) for c in dados)):
        return ultimo + "\n" + resto, ["cabeçalho lido da linha iniciada por '#'"]
    return resto, [f"{k} linha(s) de comentário no início ignorada(s)"]


def conferir_campos(texto, sep, avisos):
    """Pandas descarta campos a mais em silêncio; aqui isso é erro."""
    linhas = [r for r in (campos(texto.splitlines(), sep) if sep == r"\s+"
                          else csv.reader(io.StringIO(texto), delimiter=sep)) if any(r)]
    n = len(linhas[0])
    curtas = 0
    for k, l in enumerate(linhas[1:], 2):
        if any(c.strip() for c in l[n:]):
            sys.exit(f"erro: o cabeçalho tem {n} coluna(s), mas a linha {k} tem {len(l)}:"
                     f" {'|'.join(l)[:80]}\n"
                     "causas comuns: vírgula decimal sem aspas num arquivo separado por vírgula;"
                     " título ou metadados antes do cabeçalho; separador errado (use --sep)."
                     " Corrija numa cópia do arquivo.")
        curtas += len(l) < n
    if curtas:
        avisos.append(f"{curtas} linha(s) com menos campos que o cabeçalho; o que falta virou"
                      " faltante")


def ler(caminho, sep=None, aba=None):
    avisos = []
    if caminho.lower().endswith((".xlsx", ".xls", ".xlsm")):
        abas = pd.ExcelFile(caminho).sheet_names
        if aba is None and len(abas) > 1:
            avisos.append(f"o arquivo tem {len(abas)} abas ({', '.join(abas)}); lida só a primeira"
                          " (use --aba)")
        return pd.read_excel(caminho, sheet_name=aba or abas[0]), None, avisos
    for cod in ("utf-8-sig", "latin-1"):
        try:
            with open(caminho, encoding=cod, newline="") as f:
                texto = f.read()
            break
        except UnicodeDecodeError:
            avisos.append("o arquivo não é UTF-8; lido como latin-1")
    if not texto.strip():
        sys.exit(f"erro: {caminho} está vazio")
    sep = {"\\t": "\t"}.get(sep, sep)
    texto, notas = tirar_comentarios(texto, sep)
    avisos += notas
    sep = sep or detectar_separador(texto)
    conferir_campos(texto, sep, avisos)
    df = pd.read_csv(io.StringIO(texto), sep=sep, dtype=str, skipinitialspace=True,
                     engine="python" if sep == r"\s+" else "c", index_col=False)
    return df, sep, avisos


def converter_numeros(df, sep):
    """Converte colunas de texto em números, avisando sobre tudo que não é óbvio."""
    avisos = []
    df = df.copy()
    df.columns = [str(c).strip() for c in df.columns]
    com_virgula, com_ponto = [], []
    for c in df.columns:
        if pd.api.types.is_numeric_dtype(df[c]) or pd.api.types.is_datetime64_any_dtype(df[c]):
            continue
        orig = df[c].astype("string").str.strip()
        val = orig.dropna()
        val = val[val != ""]
        if val.empty:
            df[c] = np.nan
            continue
        num = pd.to_numeric(val, errors="coerce")
        tem_virgula = val.str.contains(",", regex=False)
        if tem_virgula.any():
            casa = val.str.match(DECIMAL_VIRGULA)
            if casa.mean() >= 0.8:
                if sep == "," and val[tem_virgula].str.match(MILHAR_AMBIGUO).all():
                    avisos.append(f"'{c}': '{val[tem_virgula].iloc[0]}' pode ser milhar ou decimal;"
                                  " a coluna ficou como texto")
                    continue
                num = pd.to_numeric(val.where(casa).str.replace(".", "", regex=False)
                                    .str.replace(",", ".", regex=False), errors="coerce")
                com_virgula.append(c)
        elif val.str.match(r"^[+-]?\d{1,3}\.\d{3}$").all():
            com_ponto.append(c)
        ok = num.notna()
        if ok.mean() < 0.8:
            if ok.any():
                avisos.append(f"'{c}': {int(ok.sum())} de {len(val)} valores são números; ficou como"
                              " texto (unidade junto do valor?)")
            elif val.str.match(r"^[+-]?\d+([.,]\d+)?\s*[^\d\s.,:/-]+$").all():
                avisos.append(f"'{c}': número com unidade ('{val.iloc[0]}'); ficou como texto")
            continue
        if not ok.all():
            ruins = ", ".join(repr(str(v)) for v in val[~ok].unique()[:4])
            avisos.append(f"'{c}': {int((~ok).sum())} valor(es) não numérico(s) tratado(s) como"
                          f" faltante: {ruins}")
        df[c] = num.astype(float).reindex(df.index)
        if (df[c].dropna() % 1 == 0).all() and df[c].notna().all() and not com_virgula.count(c):
            if df[c].abs().max() < 2**53:
                df[c] = df[c].astype("int64")
    if com_virgula:
        avisos.append("vírgula decimal convertida em: " + ", ".join(com_virgula))
        if com_ponto:
            avisos.append("confira se o ponto é milhar (e não decimal) em: " + ", ".join(com_ponto))
    for c in df.select_dtypes("number").columns:
        inf = np.isinf(df[c].astype(float))
        if inf.any():
            avisos.append(f"'{c}': {int(inf.sum())} valor(es) infinito(s) tratado(s) como faltante")
            df[c] = df[c].where(~inf)
    return df, avisos


def escore_robusto(x):
    med = x.median()
    desvio = (x - med).abs()
    mad = desvio.median()
    if pd.isna(mad):
        return pd.Series(np.nan, index=x.index)
    if mad > 0:
        return desvio / (1.4826 * mad)
    # Mais da metade dos valores é igual: usa o desvio absoluto médio e ignora diferenças < 5 %.
    media = desvio.mean()
    if media == 0:
        return desvio * 0.0
    return (desvio / (1.2533 * media)).where(desvio > 0.05 * abs(med), 0.0)


def parece_identificador(s, nome):
    """Número que é nome, não quantidade: nome típico de id, ou 0, 1, 2... uma vez por linha."""
    if not pd.api.types.is_integer_dtype(s):
        return False
    return bool(NOME_ID.search(nome)) or (len(s) >= MIN_LOG and s.is_unique
                                          and bool((s.diff().dropna() == 1).all()))


def parece_ordinal(s):
    """Inteiros seguidos de 0 ou 1 até no máximo 10, bem repetidos: nota ou Likert."""
    s = s.dropna()  # um faltante deixa a coluna como float
    if s.empty or (s % 1 != 0).any():
        return False
    n = s.nunique()
    return bool(3 <= n and s.min() in (0, 1) and s.max() <= 10
                and n >= s.max() - s.min() and len(s) >= 5 * n)


def parece_binaria(s):
    s = s.dropna()
    return s.nunique() == 2 and bool(s.isin([0, 1]).all())


def frequencias(s, ordenado=False):
    """Texto com contagem e % dos níveis, ou None se quase todo valor é único."""
    cont = s.value_counts()
    if ordenado:
        cont = cont.sort_index()
    if cont.empty or len(cont) > max(MAX_NIVEIS, len(s) // 2):
        return None
    nome = (lambda k: f"{k:g}") if pd.api.types.is_numeric_dtype(s) else str
    texto = "; ".join(f"{nome(k)}: {v} ({v / len(s):.0%})" for k, v in cont.iloc[:MAX_NIVEIS].items())
    resto = len(cont) - MAX_NIVEIS
    return texto + (f"; ... mais {resto} nível(is)" if resto > 0 else "")


def nome_normalizado(texto):
    """Sem acento, maiúsculas, espaços nas pontas nem diferença entre espaço, '-' e '_' no meio."""
    sem_acento = "".join(ch for ch in unicodedata.normalize("NFKD", str(texto))
                         if not unicodedata.combining(ch))
    return re.sub(r"(?<=\w)[\s_-]+(?=\w)", " ", sem_acento.casefold().strip())


def grafias_do_mesmo_nome(s):
    """Listas de (grafia, contagem) que só diferem em maiúsculas, acentos ou espaços."""
    por_nome = {}
    for grafia, n in s.value_counts().items():
        por_nome.setdefault(nome_normalizado(grafia), []).append((grafia, n))
    return [g for g in por_nome.values() if len(g) > 1]


def valores_repetidos_demais(y):
    """Valores que se repetem muito numa coluna quase sem empates: (valor, posição, contagem)."""
    y = y.dropna()
    cont = y.value_counts()
    if len(cont) < 5:
        return []
    maximo, minimo, moda = cont.index.max(), cont.index.min(), cont.index[0]
    achados = []
    for v, posicao in dict([(moda, "no meio"), (maximo, "máximo"), (minimo, "mínimo")]).items():
        n = int(cont[v])
        resto = cont.index[cont.index != v]
        no_extremo = posicao != "no meio"
        isolado = no_extremo and np.abs(resto - v).min() > resto.max() - resto.min()
        outro_mais_comum = cont.iloc[1] if v == moda else cont.iloc[0]
        domina = n >= max(4, 3 * outro_mais_comum) and (no_extremo or n >= 0.05 * len(y))
        if domina or (isolado and n >= 3):
            achados.append((v, posicao, n))
    return achados


def rho_claro(x, y):
    """Correlação de Spearman, ou 0 se é fraca ou não se distingue do acaso (|rho| < 2/raiz(n))."""
    if len(x) < MIN_GRUPO or x.nunique() < 3 or y.nunique() < 2:
        return 0.0
    rho = x.rank().corr(y.rank())
    return rho if abs(rho) >= max(0.1, 2 / len(x) ** 0.5) else 0.0


def fora_em_log(y, limiar):
    """Escores dos valores longe da mediana em log; None se log não se aplica."""
    y = y.dropna()
    if len(y) < MIN_LOG or (y <= 0).any() or y.skew() <= 1:
        return None
    sc = escore_robusto(np.log(y))
    return sc[sc > limiar]


def fora_dos_vizinhos(y, limiar):
    """Índices de y (ordenado pelo fator) que fogem dos vizinhos: (esperado, motivo, escore).

    Valores entre os dois vizinhos nunca são marcados: curvas monótonas e degraus passam.
    """
    y = np.asarray(y, float)
    n = len(y)
    achados = {}
    if n < 5:
        return achados
    z, volta = y, lambda v: v
    if (y > 0).all() and y.max() / y.min() > 10:
        z, volta = np.log(y), np.exp
    dif = np.abs(np.diff(z))
    geral = np.median(dif)
    # Tirar um ponto muda no máximo dois passos: só séries quase monótonas passam daqui.
    quase_monotona = n >= 7 and abs(np.sign(np.diff(z)).sum()) >= n - 1 - 4
    lo, hi = np.minimum(z[:-2], z[2:]), np.maximum(z[:-2], z[2:])
    excessos = np.maximum(z[1:-1] - hi, lo - z[1:-1])
    for i in np.flatnonzero(excessos > 0) + 1:
        excesso = excessos[i - 1]
        esperado = volta((lo[i - 1] + hi[i - 1]) / 2)
        if abs(y[i] - esperado) <= 0.01 * abs(esperado):
            continue
        escala = geral if n > SERIE_LONGA else np.median(np.delete(dif, [i - 1, i]))
        escore = excesso / escala if escala > 0 else np.inf
        if escore > limiar:
            achados[int(i)] = (esperado, "pico isolado", escore)
        elif quase_monotona and abs(y[i] - esperado) > 0.1 * abs(esperado):
            passos = np.sign(np.diff(np.delete(z, i)))
            if abs(passos.sum()) == len(passos):
                achados[int(i)] = (esperado, "quebra a monotonia", escore)
    # O vizinho de um pico também parece fora da linha; fica só o maior desvio de cada par.
    for i in sorted(achados):
        if i in achados and i + 1 in achados:
            a, b = (abs(y[j] - achados[j][0]) for j in (i, i + 1))
            del achados[i if a < b else i + 1]
    return achados


def como_data(s):
    """A coluna como data, ou None se algum valor preenchido não é data ISO."""
    d = pd.to_datetime(s, errors="coerce", utc=True,
                       format=None if pd.api.types.is_datetime64_any_dtype(s) else "ISO8601")
    return d if d.notna().sum() == s.notna().sum() > 0 else None


def fator_numerico(df, fator):
    s = df[fator]
    if pd.api.types.is_numeric_dtype(s):
        return s.astype(float), None
    d = como_data(s)
    if d is not None:
        return (d - d.min()).dt.total_seconds(), "lido como data; tendência em segundos"
    return None, (f"'{fator}' é texto sem ordem conhecida: sem análise de vizinhos e tendência."
                  " Se há uma ordem, crie uma coluna numérica com ela.")


def lista(texto):
    return [c.strip() for c in texto.split(",") if c.strip()] if texto else []


def ler_argumentos(argv):
    ap = argparse.ArgumentParser(description="Perfil de uma tabela de resultados.")
    ap.add_argument("arquivo")
    ap.add_argument("--chave", type=lista, default=[],
                    help="colunas que identificam uma linha, separadas por vírgula")
    ap.add_argument("--grupo", type=lista, default=[], help="coluna(s) que definem grupos comparáveis")
    ap.add_argument("--fator",
                    help="coluna ordenada (tempo, dose, tamanho...) para vizinhos e tendência")
    ap.add_argument("--limiar", type=float, default=3.5)
    ap.add_argument("--sep", help="separador, se a detecção automática errar")
    ap.add_argument("--aba", help="aba do Excel")
    return ap.parse_args(argv)


def conferir_pedido(df, a):
    faltam = [c for c in a.chave + a.grupo + ([a.fator] if a.fator else []) if c not in df.columns]
    if faltam:
        sys.exit(f"erro: coluna(s) inexistente(s): {', '.join(faltam)}\n"
                 f"colunas disponíveis: {', '.join(df.columns)}")
    if a.fator in a.grupo:
        sys.exit("erro: a mesma coluna não pode ser --grupo e --fator")
    if df.empty:
        sys.exit("erro: a tabela não tem linhas de dados")


class Tabela:
    """Os dados e o papel de cada coluna, comuns a todas as seções do relatório."""

    def __init__(self, df, chave, grupos, fator):
        self.df, self.chave, self.grupos, self.fator = df, chave, grupos, fator
        self.constantes = [c for c in df.columns if df[c].nunique(dropna=True) <= 1]
        self.numericas = df.select_dtypes("number").columns.tolist()
        self.categorias = [c for c in df.columns if c not in self.numericas]
        self.com_papel = grupos + chave + self.constantes + [fator]
        livres = [c for c in self.numericas if c not in self.com_papel]
        self.ids = [c for c in livres if parece_identificador(df[c], c)]
        self.ordinais = [c for c in livres if c not in self.ids and parece_ordinal(df[c])]
        self.binarias = [c for c in livres if parece_binaria(df[c])]
        self.medidas = [c for c in livres if c not in self.ids]
        self.de_nivel = [c for c in self.medidas if c not in self.ordinais + self.binarias]
        self.por = grupos[0] if len(grupos) == 1 else grupos
        self.partes = list(df.groupby(self.por, dropna=False)) if grupos else [("todas", df)]
        self.x, self.nota_do_fator = fator_numerico(df, fator) if fator else (None, None)
        self._rotulos = list(dict.fromkeys(chave + grupos + ([fator] if fator else [])
                                           + self.categorias))[:6]

    def descrever_linha(self, i):
        return f"linha {i}: " + ", ".join(f"{r}={self.df.at[i, r]}" for r in self._rotulos)


def imprimir_colunas(t):
    df = t.df
    print("## Colunas")
    info = pd.DataFrame({"tipo": df.dtypes.astype(str), "unicos": df.nunique(dropna=True),
                         "faltantes": df.isna().sum(),
                         "exemplo": [df[c].dropna().iloc[0] if df[c].notna().any() else ""
                                     for c in df.columns]})
    print(info.to_string(), "\n")
    if t.constantes:
        print("## Colunas constantes (não distinguem linhas)\n ", ", ".join(t.constantes), "\n")


def imprimir_duplicatas(t):
    dup = t.df[t.df.duplicated(t.chave, keep=False)]
    print(f"## Duplicatas pela chave {t.chave}: {len(dup)} linhas")
    if len(dup):
        print(dup.sort_values(t.chave).head(MAX_LISTA).to_string())
        if len(dup) > MAX_LISTA:
            print(f"  ... mostradas as {MAX_LISTA} primeiras")
        vezes = t.df.groupby(t.chave, dropna=False).size()
        if vezes.nunique() == 1:
            print(f"  cada chave aparece {vezes.iloc[0]} vezes: se são repetições do mesmo caso, o n"
                  f" que vale é {len(vezes)}, não {len(t.df)}")
    print()


def imprimir_linhas_identicas(t):
    distintas = t.df.drop_duplicates()
    linha = pd.util.hash_pandas_object(t.df, index=False)
    copias = linha.map(linha.value_counts())
    # Muitas cópias da mesma linha são empates (peças paradas no fim do teste), não exportação dobrada.
    repetidas = t.df.index[t.df.duplicated() & (copias <= MAX_COPIAS)]
    # Sem uma coluna quase única, linhas iguais são esperadas (pesquisa só com região e sim/não).
    if t.df.shape[1] < 2 or not len(repetidas) or distintas.nunique().max() < max(5, 0.8 * len(distintas)):
        return
    quais = ", ".join(map(str, repetidas[:5])) + (", ..." if len(repetidas) > 5 else "")
    print(f"## Linhas idênticas: {len(repetidas)} repetem outra em todas as colunas (linha {quais})")
    print("  -> medida repetida de verdade ou exportação dobrada? Confira antes de contar n.\n")


def imprimir_grafias(t):
    achados = [(c, g) for c in t.categorias for g in grafias_do_mesmo_nome(t.df[c].dropna())]
    if not achados:
        return
    print("## Grafias diferentes do mesmo nome?")
    for c, grafias in achados[:MAX_LISTA]:
        print(f"  {c}: " + ", ".join(f"{g!r} ({n})" for g, n in grafias))
    if len(achados) > MAX_LISTA:
        print(f"  ... {len(achados)} no total")
    print("  -> cada grafia conta como um grupo; unifique numa cópia antes de usar --grupo.\n")


def imprimir_casos_incompletos(t):
    """Pessoas, peças ou lojas que aparecem em quase todas as condições, mas não em todas."""
    df = t.df
    unidades = [c for c in dict.fromkeys(t.categorias + t.ids + t.chave + t.grupos)
                if MIN_UNIDADES <= df[c].nunique() < len(df)]
    condicoes = [c for c in dict.fromkeys(t.categorias + t.grupos) if 2 <= df[c].nunique() <= 6]
    linhas = []
    for u in unidades:
        for f in condicoes:
            if u == f or len(df) > 10 * df[u].nunique() * df[f].nunique():
                continue
            unidade, condicao = df[u].astype("string"), df[f].astype("string")
            tem = pd.crosstab(unidade, condicao) > 0
            completo = tem.all(axis=1)
            if completo.all() or completo.mean() < 0.5:
                continue
            faltam = tem[~completo]
            quais = "; ".join(f"{k} sem {', '.join(tem.columns[~v])}"
                              for k, v in zip(faltam.index[:MAX_NIVEIS], faltam.values))
            linhas.append(f"  {len(faltam)} de {len(tem)} '{u}' não têm todos os níveis de '{f}':"
                          f" {quais}" + ("; ..." if len(faltam) > MAX_NIVEIS else ""))
            em_comum = df[condicao.isin(tem.columns[faltam.all(axis=0)]) & unidade.notna()]
            sem_par = unidade[em_comum.index].isin(faltam.index)
            for c in t.medidas if len(em_comum) else []:
                linhas.append(f"    {c}, mediana só onde todos foram medidos: incompletos"
                              f" {em_comum.loc[sem_par, c].median():.4g}, completos"
                              f" {em_comum.loc[~sem_par, c].median():.4g}")
    if linhas:
        print("## Casos incompletos\n" + "\n".join(linhas))
        print("  -> não compare as médias de todas as linhas: compare os casos completos e diga quem"
              " falta.\n")


def imprimir_fatores_candidatos(t):
    poucos = [c for c in t.numericas if 1 < t.df[c].nunique() <= max(2, min(12, len(t.df) // 2))]
    datas = [c for c in t.categorias if c not in t.constantes and como_data(t.df[c]) is not None]
    print("## Fatores candidatos")
    print("  para --grupo (categorias):",
          ", ".join(c for c in t.categorias if c not in t.constantes + datas) or "-")
    print("  para --fator (datas e números que se repetem):", ", ".join(datas + poucos) or "-")
    print("  -> confirme quais são fatores e rode de novo com --grupo (e --fator, se houver um"
          " parâmetro ordenado): sem eles,"
          " configurações diferentes se misturam na busca de outliers.\n")


def imprimir_categorias(t):
    niveis = [(c, frequencias(t.df[c].dropna())) for c in t.categorias if c not in t.constantes]
    if any(texto for _, texto in niveis):
        print("## Categorias (contagem e % das respostas)")
        print("\n".join(f"  {c}: {texto}" for c, texto in niveis if texto), "\n")


def imprimir_numeros_que_nao_sao_quantidades(t):
    if not (t.ids or t.ordinais or t.binarias):
        return
    print("## Números que podem não ser quantidades")
    if t.ids:
        print("  identificador ou índice, fora da busca de outliers:", ", ".join(t.ids))
    for c in t.binarias:
        print(f"  {c}: sim/não (0 e 1); a média é a proporção -> "
              f"{frequencias(t.df[c].dropna(), ordenado=True)}")
    for c in t.ordinais:
        print(f"  {c}: pode ser escala ordinal ou contagem pequena; veja a distribuição, não só a"
              f" média -> {frequencias(t.df[c].dropna(), ordenado=True)}")
    print()


def imprimir_resumo_numerico(t):
    if t.numericas:
        print("## Resumo numérico")
        print(t.df[t.numericas].describe().T[["count", "min", "25%", "50%", "75%", "max"]]
              .to_string(), "\n")


def imprimir_resumo_por_grupo(t):
    print(f"## Resumo por grupo ({', '.join(t.grupos)})")
    if len(t.partes) > MAX_GRUPOS:
        print(f"  {len(t.partes)} grupos; mostrados os {MAX_GRUPOS} primeiros")
    for c in t.medidas:
        q = t.df.groupby(t.por, dropna=False)[c].describe().head(MAX_GRUPOS)
        q = q[["count", "mean", "std", "25%", "50%", "75%"]]
        print(f"  {c}\n" + q.rename(columns={"count": "n", "mean": "média", "std": "desvio"})
              .to_string(float_format="{:.4g}".format))
    for c in t.categorias:
        if c not in t.com_papel and 2 <= t.df[c].nunique() <= 6:
            contagem = pd.crosstab([t.df[g] for g in t.grupos], t.df[c]).head(MAX_GRUPOS)
            pct = (100 * contagem.div(contagem.sum(axis=1), axis=0)).round(1)
            pct.insert(0, "n", contagem.sum(axis=1))
            print(f"  {c} (% dentro do grupo)\n" + pct.to_string())
    print("  -> desvio é a dispersão dos casos, não a incerteza da média. Para comparar grupos,"
          " calcule o intervalo da diferença.\n")


class ValoresRepetidos:
    """Valor repetido demais em cada medida, na tabela toda ou dentro de um grupo."""

    def __init__(self, t):
        self.achados = []  # (coluna, valor, posição, grupo ou None, contagem, total)
        self.linhas = {c: pd.Index([]) for c in t.de_nivel}
        for c in t.de_nivel:
            y = t.df[c]
            repetidos = valores_repetidos_demais(y)
            if t.grupos:  # o que está no meio da tabela pode ser o extremo de um grupo
                repetidos = [a for a in repetidos if a[1] != "no meio"]
            self._registrar(c, y, None, repetidos)
            for g, sub in t.partes if t.grupos else []:
                do_grupo = y.loc[sub.index.difference(self.linhas[c])]
                self._registrar(c, do_grupo, g, valores_repetidos_demais(do_grupo))

    def _registrar(self, c, y, grupo, repetidos):
        for v, posicao, n in repetidos:
            self.achados.append((c, v, posicao, grupo, n, int(y.notna().sum())))
            self.linhas[c] = self.linhas[c].union(y.index[y == v])


def imprimir_valores_repetidos(t, repetidos):
    if not repetidos.achados:
        return
    print("## Valor repetido demais")
    for c, v, posicao, grupo, n, total in repetidos.achados[:MAX_LISTA]:
        onde = f" de {grupo}" if grupo is not None else ""
        if grupo is None and t.grupos:
            por_grupo = [(g, int((sub[c] == v).sum()), len(sub)) for g, sub in t.partes]
            com_valor = [f"{g}: {k} de {m}" for g, k, m in por_grupo if k]
            onde = f" ({', '.join(com_valor[:MAX_NIVEIS])})"
        print(f"  {c} = {v:g} ({posicao}) em {n} de {total} linhas{onde}")
    if len(repetidos.achados) > MAX_LISTA:
        print(f"  ... {len(repetidos.achados)} no total")
    print("  -> código de faltante (999, -99), limite do aparelho, fim do teste (o valor real é"
          " maior), preenchimento automático ou zero real? A média muda em cada caso. Fora da busca de"
          " outliers abaixo.\n")


class OutliersDeNivel:
    """Valores longe da mediana do seu grupo, separados do que só parece outlier."""

    def __init__(self, t, limiar, ignorar):
        self.candidatos = []  # (coluna, linha, valor, escore, observação)
        self.regimes = {}     # coluna -> fração de linhas longe da mediana, por grupo
        self.com_tendencia = set()
        self.em_log = {}      # coluna -> (candidatos, os que restam em log, os que só surgem em log)
        for _, sub in t.partes:
            for c in t.de_nivel:
                self._procurar(t.x, sub.drop(sub.index.intersection(ignorar[c])), c, limiar)

    def _procurar(self, x, sub, c, limiar):
        y = sub[c].astype(float)
        escores = escore_robusto(y)
        fora = escores[escores > limiar]
        resta = fora_em_log(y, limiar)
        so_log = [] if resta is None else [i for i in resta.index if i not in fora.index]
        if fora.empty and not so_log:
            return
        tende = (x is not None and x.loc[sub.index].nunique() > 2
                 and abs(x.loc[sub.index].rank().corr(sub[c].rank())) >= 0.8)
        if len(fora) > max(1, FRACAO_REGIME * sub[c].notna().sum()):
            if tende:
                self.com_tendencia.add(c)
            else:
                self.regimes.setdefault(c, []).append(len(fora) / len(sub))
            return
        if resta is not None:
            antes, depois, baixos = self.em_log.get(c, (0, [], []))
            self.em_log[c] = (antes + len(fora),
                              depois + [i for i in fora.index if i in resta.index],
                              baixos + so_log)
        obs = "; a série tem tendência, pode ser só a ponta dela" if tende else ""
        self.candidatos += [(c, i, sub.at[i, c], s, obs) for i, s in fora.items()]

    def vazio(self):
        return not (self.candidatos or self.regimes or self.com_tendencia or self.em_log)


def imprimir_outliers_de_nivel(t, achados, limiar):
    print(f"## Candidatos a outlier por nível (escore robusto > {limiar:g}"
          + (f", dentro de {t.grupos}" if t.grupos else "") + ")")
    for c, i, v, s, obs in sorted(achados.candidatos, key=lambda a: -a[3])[:MAX_LISTA]:
        print(f"  {c} = {v:g} (escore {s:.1f}{obs}) | {t.descrever_linha(i)}")
    if len(achados.candidatos) > MAX_LISTA:
        print(f"  ... {len(achados.candidatos)} no total; mostrados os {MAX_LISTA} maiores")
    for c, (antes, depois, baixos) in achados.em_log.items():
        if len(depois) < antes:
            quais = f" (linha {', '.join(map(str, depois[:5]))})" if depois else ""
            print(f"  {c}: distribuição assimétrica; em escala log restam {len(depois)} de {antes}"
                  f" candidato(s){quais}. Os outros podem ser só a cauda.")
        for i in baixos[:5]:
            print(f"  {c} = {t.df.at[i, c]:g} (só destoa em escala log: pequeno demais?)"
                  f" | {t.descrever_linha(i)}")
        if len(baixos) > 5:
            print(f"  ... {len(baixos)} valores de {c} só destoam em escala log")
    for c, fr in achados.regimes.items():
        onde = f" em {len(fr)} de {len(t.partes)} grupo(s)" if t.grupos else ""
        print(f"  {c}: até {max(fr):.0%} das linhas longe da mediana{onde}. Parece outro regime ou"
              " mistura de configurações, não outlier.")
    if achados.com_tendencia:
        print(f"  (variam por ordens de grandeza com {t.fator}, veja a tendência: "
              + ", ".join(sorted(achados.com_tendencia)) + ")")
    if achados.vazio():
        print("  nenhum")
    pequenos = [g for g, sub in t.partes if len(sub) < MIN_GRUPO]
    if pequenos:
        print(f"  ! {len(pequenos)} de {len(t.partes)} grupo(s) com menos de {MIN_GRUPO} linhas:"
              " 'nenhum' aqui não garante ausência de outlier. Compare com os vizinhos e com o"
              " valor esperado.")
    print()


def imprimir_buracos_na_grade(t):
    if not t.grupos:
        return
    cruzada = pd.crosstab([t.df[g] for g in t.grupos], t.df[t.fator])
    vazios = [(g, f) for g in cruzada.index for f in cruzada.columns if cruzada.at[g, f] == 0]
    if not vazios:
        return
    print(f"## Buracos na grade ({t.fator} x {t.grupos}): {len(vazios)}")
    for g, f in vazios[:15]:
        print(f"  falta {g}, {t.fator}={f}")
    print("  ...\n" if len(vazios) > 15 else "")


def imprimir_fora_dos_vizinhos(t, limiar):
    print(f"## Fora da linha dos vizinhos ao longo de {t.fator}")
    achados, curtos = [], 0
    for _, sub in t.partes:
        xs = t.x.loc[sub.index]
        if xs.nunique() < 5:
            curtos += 1
            continue
        for c in t.medidas:
            m = pd.DataFrame({"x": xs, "y": sub[c].astype(float)}).dropna()
            med = m.groupby("x")["y"].median()
            for k, (esp, motivo, escore) in fora_dos_vizinhos(med.values, limiar).items():
                alvo = m.index[m["x"] == med.index[k]]
                quem = t.descrever_linha(alvo[0]) + (
                    f" (mediana de {len(alvo)} linhas)" if len(alvo) > 1 else "")
                achados.append((escore, f"  {c} = {med.iloc[k]:g} (vizinhos sugerem ~{esp:.3g};"
                                        f" {motivo}) | {quem}"))
    for _, texto in sorted(achados, key=lambda v: -v[0])[:MAX_LISTA]:
        print(texto)
    if len(achados) > MAX_LISTA:
        print(f"  ... {len(achados)} no total; mostrados os {MAX_LISTA} maiores. Em séries longas,"
              " parte deles é só ruído.")
    if not achados:
        print("  nenhum")
    if curtos:
        print(f"  ! {curtos} de {len(t.partes)} grupo(s) com menos de 5 valores de {t.fator}:"
              " não analisado(s)")
    print("  (o primeiro e o último ponto de cada série não são testados)\n")


def imprimir_variacao_entre_repeticoes(t):
    if not any(t.x.loc[sub.index].dropna().duplicated().any() for _, sub in t.partes):
        return
    print(f"## Variação entre linhas com o mesmo {t.fator}"
          + (f" e {t.grupos}" if t.grupos else ""))
    for c in t.medidas:
        q = t.df.assign(_x=t.x).groupby(t.grupos + ["_x"], dropna=False)[c]
        dp = q.std()[q.count() > 1]
        if dp.notna().any():
            print(f"  {c}: desvio padrão mediano = {dp.median():.3g}, máximo = {dp.max():.3g}")
    print("  -> se são repetições, este é o ruído; se são configurações diferentes, ponha o"
          " outro fator em --grupo.\n")


def imprimir_tendencia(t):
    print(f"## Tendência com {t.fator} (rho de Spearman; perto de 1 ou -1 = monotônica)")
    if t.nota_do_fator:
        print("  !", t.nota_do_fator)
    if t.x is None:
        return
    paradas = []
    for c in t.medidas:
        for g, sub in t.partes:
            m = pd.DataFrame({"x": t.x.loc[sub.index], "y": sub[c].astype(float)}).dropna()
            nome = f"{c} | {g}" if t.grupos else c
            if m["x"].nunique() < 3:
                continue
            if m["y"].nunique() < 2:
                paradas.append(nome)
                continue
            rho = m["x"].rank().corr(m["y"].rank())
            med = m.groupby("x")["y"].median()
            ini, fim = med.iloc[0], med.iloc[-1]
            razao = f", razão {fim / ini:.3g}" if ini * fim > 0 else ""
            print(f"  {nome}: rho = {rho:+.2f} (n = {len(m)}); de {ini:.4g} a {fim:.4g}{razao}")
    if paradas:
        print("  constantes:", "; ".join(paradas))
    imprimir_inversao_nos_grupos(t)


def imprimir_inversao_nos_grupos(t):
    """Avisa quando a tendência geral tem sinal oposto ao de dentro dos grupos (Simpson)."""
    separacoes = [t.grupos] if t.grupos else [[c] for c in t.categorias if c != t.fator
                                              and 2 <= t.df[c].nunique() <= MAX_NIVEIS]
    for c in t.medidas:
        m = t.df.assign(_x=t.x, _y=t.df[c].astype(float)).dropna(subset=["_x", "_y"])
        geral = rho_claro(m["_x"], m["_y"])
        for por in separacoes if geral else []:
            rhos = [(rho_claro(g["_x"], g["_y"]), len(g)) for _, g in m.groupby(por, dropna=False)]
            contra = [(r, n) for r, n in rhos if r * geral < 0]
            if any(r * geral > 0 for r, _ in rhos) or sum(n for _, n in contra) < 0.5 * len(m):
                continue
            valores = [r for r, _ in contra]
            print(f"  ! {c}: a tendência se inverte (paradoxo de Simpson). Tudo junto, rho ="
                  f" {geral:+.2f}; dentro de {', '.join(por)}, de {min(valores):+.2f} a"
                  f" {max(valores):+.2f}. Compare dentro dos grupos.")


def main(argv=None):
    a = ler_argumentos(argv)
    try:
        df, sep, avisos = ler(a.arquivo, a.sep, a.aba)
    except (OSError, ValueError) as e:
        sys.exit(f"erro ao ler {a.arquivo}: {e}")
    df, mais = converter_numeros(df, sep)
    avisos += mais
    conferir_pedido(df, a)
    t = Tabela(df, a.chave, a.grupo, a.fator)

    pd.set_option("display.width", 160, "display.max_columns", 50, "display.max_colwidth", 40)
    print(f"# {a.arquivo}: {len(df)} linhas x {df.shape[1]} colunas\n")
    if avisos:
        print("## Avisos de leitura")
        print("\n".join(f"  - {v}" for v in avisos), "\n")
    imprimir_colunas(t)
    if t.chave:
        imprimir_duplicatas(t)
    imprimir_linhas_identicas(t)
    imprimir_grafias(t)
    imprimir_casos_incompletos(t)
    if not (t.grupos and t.fator):
        imprimir_fatores_candidatos(t)
    imprimir_categorias(t)
    imprimir_numeros_que_nao_sao_quantidades(t)
    imprimir_resumo_numerico(t)
    if t.grupos and not t.fator:
        imprimir_resumo_por_grupo(t)
    repetidos = ValoresRepetidos(t)
    imprimir_valores_repetidos(t, repetidos)
    outliers = OutliersDeNivel(t, a.limiar, repetidos.linhas)
    imprimir_outliers_de_nivel(t, outliers, a.limiar)
    if t.x is not None:
        imprimir_buracos_na_grade(t)
        imprimir_fora_dos_vizinhos(t, a.limiar)
        imprimir_variacao_entre_repeticoes(t)
    if outliers.candidatos or t.x is not None:
        print("-> candidatos, não conclusões: volte ao dado bruto antes de afirmar.\n")
    if t.fator:
        imprimir_tendencia(t)


if __name__ == "__main__":
    main()
