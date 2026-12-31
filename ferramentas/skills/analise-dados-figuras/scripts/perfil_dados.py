#!/usr/bin/env python3
"""
Perfil rápido de uma tabela de resultados (CSV, TSV, TXT/DAT ou Excel).

Mostra: tamanho, colunas com tipo, únicos e faltantes; avisos de leitura (vírgula decimal, texto
no meio de números, infinitos); colunas constantes; duplicatas pela chave; frequência das
categorias; prováveis identificadores e escalas ordinais; resumo numérico.
Procura candidatos a outlier de duas formas:
  - nível: distância à mediana em escore robusto (MAD), dentro de cada --grupo; em colunas
    assimétricas, diz quantos candidatos restam em escala log (o resto costuma ser a cauda);
  - vizinhos: com --fator, ponto isolado que foge dos vizinhos ao longo do fator. Pega o valor
    que está na faixa geral, mas é absurdo para a sua posição.
Só com --grupo, resume cada grupo (n, média, mediana, desvio e % das categorias).
Com --fator, mostra também buracos na grade, variação entre repetições e tendência.

Uso:
    python3 perfil_dados.py tabela.csv [--chave a,b] [--grupo g,h] [--fator f] [--limiar 3.5]
                            [--sep ';'] [--aba nome]
"""
import argparse
import csv
import io
import re
import sys

import numpy as np
import pandas as pd

MIN_GRUPO = 8
FRACAO_REGIME = 0.2
MAX_LISTA = 15
SERIE_LONGA = 200
MAX_NIVEIS = 12
MAX_GRUPOS = 20
MIN_LOG = 20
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


def fator_numerico(df, fator):
    s = df[fator]
    if pd.api.types.is_numeric_dtype(s):
        return s.astype(float), None
    d = pd.to_datetime(s, errors="coerce", format=None if pd.api.types.is_datetime64_any_dtype(s)
                       else "ISO8601")
    if d.notna().sum() == s.notna().sum() > 0:
        return (d - d.min()).dt.total_seconds(), "lido como data; tendência em segundos"
    return None, (f"'{fator}' é texto sem ordem conhecida: sem análise de vizinhos e tendência."
                  " Se há uma ordem, crie uma coluna numérica com ela.")


def lista(texto):
    return [c.strip() for c in texto.split(",") if c.strip()] if texto else []


def main(argv=None):
    ap = argparse.ArgumentParser(description="Perfil de uma tabela de resultados.")
    ap.add_argument("arquivo")
    ap.add_argument("--chave", help="colunas que identificam uma linha, separadas por vírgula")
    ap.add_argument("--grupo", help="coluna(s) que definem grupos comparáveis")
    ap.add_argument("--fator", help="coluna ordenada (tempo, dose, tamanho...) para vizinhos e tendência")
    ap.add_argument("--limiar", type=float, default=3.5)
    ap.add_argument("--sep", help="separador, se a detecção automática errar")
    ap.add_argument("--aba", help="aba do Excel")
    a = ap.parse_args(argv)

    try:
        df, sep, avisos = ler(a.arquivo, a.sep, a.aba)
    except (OSError, ValueError) as e:
        sys.exit(f"erro ao ler {a.arquivo}: {e}")
    df, mais = converter_numeros(df, sep)
    avisos += mais
    chave, grupos = lista(a.chave), lista(a.grupo)
    pedidas = chave + grupos + ([a.fator] if a.fator else [])
    faltam = [c for c in pedidas if c not in df.columns]
    if faltam:
        sys.exit(f"erro: coluna(s) inexistente(s): {', '.join(faltam)}\n"
                 f"colunas disponíveis: {', '.join(df.columns)}")
    if a.fator in grupos:
        sys.exit("erro: a mesma coluna não pode ser --grupo e --fator")
    if df.empty:
        sys.exit("erro: a tabela não tem linhas de dados")

    pd.set_option("display.width", 160, "display.max_columns", 50, "display.max_colwidth", 40)
    print(f"# {a.arquivo}: {len(df)} linhas x {df.shape[1]} colunas\n")
    if avisos:
        print("## Avisos de leitura")
        print("\n".join(f"  - {v}" for v in avisos), "\n")

    print("## Colunas")
    info = pd.DataFrame({"tipo": df.dtypes.astype(str), "unicos": df.nunique(dropna=True),
                         "faltantes": df.isna().sum(),
                         "exemplo": [df[c].dropna().iloc[0] if df[c].notna().any() else ""
                                     for c in df.columns]})
    print(info.to_string(), "\n")

    const = [c for c in df.columns if df[c].nunique(dropna=True) <= 1]
    if const:
        print("## Colunas constantes (não distinguem linhas)\n ", ", ".join(const), "\n")

    num = df.select_dtypes("number").columns.tolist()
    cat = [c for c in df.columns if c not in num]
    if chave:
        dup = df[df.duplicated(chave, keep=False)]
        print(f"## Duplicatas pela chave {chave}: {len(dup)} linhas")
        if len(dup):
            print(dup.sort_values(chave).to_string())
        print()
    if not (grupos and a.fator):
        poucos = [c for c in num if 1 < df[c].nunique() <= max(2, min(12, len(df) // 2))]
        print("## Fatores candidatos")
        print("  para --grupo (categorias):", ", ".join(c for c in cat if c not in const) or "-")
        print("  para --fator (números que se repetem):", ", ".join(poucos) or "-")
        print("  -> confirme quais são fatores e rode de novo com --grupo (e --fator, se houver um"
              " parâmetro ordenado): sem eles,"
              " configurações diferentes se misturam na busca de outliers.\n")

    niveis = [(c, frequencias(df[c].dropna())) for c in cat if c not in const]
    if any(t for _, t in niveis):
        print("## Categorias (contagem e % das respostas)")
        print("\n".join(f"  {c}: {t}" for c, t in niveis if t), "\n")

    papel = grupos + chave + const + [a.fator]
    ids = [c for c in num if c not in papel and parece_identificador(df[c], c)]
    ordinais = [c for c in num if c not in papel + ids and parece_ordinal(df[c])]
    binarias = [c for c in num if c not in papel and parece_binaria(df[c])]
    if ids or ordinais or binarias:
        print("## Números que podem não ser quantidades")
        if ids:
            print("  identificador ou índice, fora da busca de outliers:", ", ".join(ids))
        for c in binarias:
            print(f"  {c}: sim/não (0 e 1); a média é a proporção -> "
                  f"{frequencias(df[c].dropna(), ordenado=True)}")
        for c in ordinais:
            print(f"  {c}: pode ser escala ordinal ou contagem pequena; veja a distribuição, não só a"
                  f" média -> {frequencias(df[c].dropna(), ordenado=True)}")
        print()

    if num:
        print("## Resumo numérico")
        print(df[num].describe().T[["count", "min", "25%", "50%", "75%", "max"]].to_string(), "\n")

    medidas = [c for c in num if c not in papel + ids]
    de_nivel = [c for c in medidas if c not in ordinais + binarias]
    por = grupos[0] if len(grupos) == 1 else grupos
    partes = list(df.groupby(por, dropna=False)) if grupos else [("todas", df)]
    rot = list(dict.fromkeys(chave + grupos + ([a.fator] if a.fator else []) + cat))[:6]

    def ident(i):
        return ", ".join(f"{r}={df.at[i, r]}" for r in rot)

    x, nota = fator_numerico(df, a.fator) if a.fator else (None, None)

    if grupos and not a.fator:
        print(f"## Resumo por grupo ({', '.join(grupos)})")
        if len(partes) > MAX_GRUPOS:
            print(f"  {len(partes)} grupos; mostrados os {MAX_GRUPOS} primeiros")
        for c in medidas:
            q = df.groupby(por, dropna=False)[c].describe().head(MAX_GRUPOS)
            q = q[["count", "mean", "std", "25%", "50%", "75%"]]
            print(f"  {c}\n" + q.rename(columns={"count": "n", "mean": "média", "std": "desvio"})
                  .to_string(float_format="{:.4g}".format))
        for c in cat:
            if c not in papel and 2 <= df[c].nunique() <= 6:
                t = pd.crosstab([df[g] for g in grupos], df[c]).head(MAX_GRUPOS)
                pct = (100 * t.div(t.sum(axis=1), axis=0)).round(1)
                pct.insert(0, "n", t.sum(axis=1))
                print(f"  {c} (% dentro do grupo)\n" + pct.to_string())
        print("  -> desvio é a dispersão dos casos, não a incerteza da média. Para comparar grupos,"
              " calcule o intervalo da diferença.\n")

    print(f"## Candidatos a outlier por nível (escore robusto > {a.limiar:g}"
          + (f", dentro de {grupos}" if grupos else "") + ")")
    linhas, regimes, seguem, em_log = [], {}, set(), {}
    for g, sub in partes:
        for c in de_nivel:
            sc = escore_robusto(sub[c].astype(float))
            fora = sc[sc > a.limiar]
            resta = fora_em_log(sub[c].astype(float), a.limiar)
            so_log = [] if resta is None else [i for i in resta.index if i not in fora.index]
            if fora.empty and not so_log:
                continue
            tende = (x is not None and x.loc[sub.index].nunique() > 2
                     and abs(x.loc[sub.index].rank().corr(sub[c].rank())) >= 0.8)
            if len(fora) > max(1, FRACAO_REGIME * sub[c].notna().sum()):
                if tende:
                    seguem.add(c)
                    continue
                regimes.setdefault(c, []).append(len(fora) / len(sub))
                continue
            if resta is not None:
                antes, depois, baixos = em_log.get(c, (0, [], []))
                em_log[c] = (antes + len(fora), depois + [i for i in fora.index if i in resta.index],
                             baixos + so_log)
            obs = "; a série tem tendência, pode ser só a ponta dela" if tende else ""
            linhas += [(c, i, sub.at[i, c], s, obs) for i, s in fora.items()]
    for c, i, v, s, obs in sorted(linhas, key=lambda t: -t[3])[:MAX_LISTA]:
        print(f"  {c} = {v:g} (escore {s:.1f}{obs}) | linha {i}: {ident(i)}")
    if len(linhas) > MAX_LISTA:
        print(f"  ... {len(linhas)} no total; mostrados os {MAX_LISTA} maiores")
    for c, (antes, depois, baixos) in em_log.items():
        if len(depois) < antes:
            quais = f" (linha {', '.join(map(str, depois[:5]))})" if depois else ""
            print(f"  {c}: distribuição assimétrica; em escala log restam {len(depois)} de {antes}"
                  f" candidato(s){quais}. Os outros podem ser só a cauda.")
        for i in baixos[:5]:
            print(f"  {c} = {df.at[i, c]:g} (só destoa em escala log: pequeno demais?)"
                  f" | linha {i}: {ident(i)}")
        if len(baixos) > 5:
            print(f"  ... {len(baixos)} valores de {c} só destoam em escala log")
    for c, fr in regimes.items():
        onde = f" em {len(fr)} de {len(partes)} grupo(s)" if grupos else ""
        print(f"  {c}: até {max(fr):.0%} das linhas longe da mediana{onde}. Parece outro regime ou"
              " mistura de configurações, não outlier.")
    if seguem:
        print(f"  (variam por ordens de grandeza com {a.fator}, veja a tendência: "
              + ", ".join(sorted(seguem)) + ")")
    if not linhas and not regimes and not seguem and not em_log:
        print("  nenhum")
    pequenos = [str(g) for g, sub in partes if len(sub) < MIN_GRUPO]
    if pequenos:
        print(f"  ! {len(pequenos)} de {len(partes)} grupo(s) com menos de {MIN_GRUPO} linhas:"
              " 'nenhum' aqui não garante ausência de outlier. Compare com os vizinhos e com o"
              " valor esperado.")
    print()

    if x is not None:
        cruzada = pd.crosstab([df[g] for g in grupos], df[a.fator]) if grupos else None
        if cruzada is not None and (cruzada == 0).any().any():
            vazios = [(g, f) for g in cruzada.index for f in cruzada.columns
                      if cruzada.at[g, f] == 0]
            print(f"## Buracos na grade ({a.fator} x {grupos}): {len(vazios)}")
            for g, f in vazios[:15]:
                print(f"  falta {g}, {a.fator}={f}")
            print("  ...\n" if len(vazios) > 15 else "")

        print(f"## Fora da linha dos vizinhos ao longo de {a.fator}")
        viz, repete, curtos = [], False, 0
        for g, sub in partes:
            xs = x.loc[sub.index]
            repete |= bool(xs.dropna().duplicated().any())
            if xs.nunique() < 5:
                curtos += 1
                continue
            for c in medidas:
                m = pd.DataFrame({"x": xs, "y": sub[c].astype(float)}).dropna()
                med = m.groupby("x")["y"].median()
                for k, (esp, motivo, escore) in fora_dos_vizinhos(med.values, a.limiar).items():
                    alvo = m.index[m["x"] == med.index[k]]
                    quem = f"linha {alvo[0]}: {ident(alvo[0])}" + (
                        f" (mediana de {len(alvo)} linhas)" if len(alvo) > 1 else "")
                    viz.append((escore, f"  {c} = {med.iloc[k]:g} (vizinhos sugerem ~{esp:.3g};"
                                        f" {motivo}) | {quem}"))
        for _, texto in sorted(viz, key=lambda v: -v[0])[:MAX_LISTA]:
            print(texto)
        if len(viz) > MAX_LISTA:
            print(f"  ... {len(viz)} no total; mostrados os {MAX_LISTA} maiores. Em séries longas,"
                  " parte deles é só ruído.")
        if not viz:
            print("  nenhum")
        if curtos:
            print(f"  ! {curtos} de {len(partes)} grupo(s) com menos de 5 valores de {a.fator}:"
                  " não analisado(s)")
        print("  (o primeiro e o último ponto de cada série não são testados)\n")

        if repete:
            print(f"## Variação entre linhas com o mesmo {a.fator}"
                  + (f" e {grupos}" if grupos else ""))
            for c in medidas:
                q = df.assign(_x=x).groupby(grupos + ["_x"], dropna=False)[c]
                dp = q.std()[q.count() > 1]
                if dp.notna().any():
                    print(f"  {c}: desvio padrão mediano = {dp.median():.3g},"
                          f" máximo = {dp.max():.3g}")
            print("  -> se são repetições, este é o ruído; se são configurações diferentes, ponha o"
                  " outro fator em --grupo.\n")
    if linhas or x is not None:
        print("-> candidatos, não conclusões: volte ao dado bruto antes de afirmar.\n")

    if a.fator:
        print(f"## Tendência com {a.fator} (rho de Spearman; perto de 1 ou -1 = monotônica)")
        if nota:
            print("  !", nota)
        if x is not None:
            paradas = []
            for c in medidas:
                for g, sub in partes:
                    m = pd.DataFrame({"x": x.loc[sub.index], "y": sub[c].astype(float)}).dropna()
                    nome = f"{c} | {g}" if grupos else c
                    if m["x"].nunique() < 3:
                        continue
                    if m["y"].nunique() < 2:
                        paradas.append(nome)
                        continue
                    rho = m["x"].rank().corr(m["y"].rank())
                    med = m.groupby("x")["y"].median()
                    ini, fim = med.iloc[0], med.iloc[-1]
                    razao = f", razão {fim / ini:.3g}" if ini * fim > 0 else ""
                    print(f"  {nome}: rho = {rho:+.2f} (n = {len(m)}); de {ini:.4g} a {fim:.4g}"
                          f"{razao}")
            if paradas:
                print("  constantes:", "; ".join(paradas))


if __name__ == "__main__":
    main()
