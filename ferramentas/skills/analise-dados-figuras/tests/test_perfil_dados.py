"""Rodar: python3 -m unittest discover -s tests   (na pasta da skill)"""
import contextlib
import io
import os
import sys
import tempfile
import unittest
from datetime import datetime, time

import pandas as pd

AQUI = os.path.dirname(os.path.abspath(__file__))
sys.path.insert(0, os.path.join(AQUI, "..", "scripts"))
import perfil_dados as p  # noqa: E402

EVALS = os.path.join(AQUI, "..", "evals")


class Perfil(unittest.TestCase):
    def rodar(self, conteudo, *args, nome="t.csv", cod="utf-8"):
        with tempfile.TemporaryDirectory() as d:
            arq = os.path.join(d, nome)
            with open(arq, "w", encoding=cod) as f:
                f.write(conteudo)
            return self.rodar_arquivo(arq, *args)

    def rodar_arquivo(self, arq, *args):
        out = io.StringIO()
        with contextlib.redirect_stdout(out):
            p.main([arq, *args])
        return out.getvalue()

    def secao(self, saida, titulo):
        return saida.split("## " + titulo, 1)[1].split("\n## ", 1)[0]

    # hardware
    def test_fpga_acha_linha_vectorless(self):
        s = self.rodar_arquivo(os.path.join(EVALS, "potencia-fpga-baixo-consumo", "files",
                                            "fir_potencia.csv"),
                               "--grupo", "arquitetura", "--fator", "W")
        viz = self.secao(s, "Fora da linha")
        achados = [l for l in viz.splitlines() if "| linha" in l]
        self.assertEqual(len(achados), 3)
        self.assertTrue(all("sistolica, W=24" in l for l in achados))

    def test_degrau_nao_e_outlier(self):
        s = self.rodar("w,dsp\n8,1\n10,1\n12,1\n18,2\n20,2\n24,2\n", "--fator", "w")
        self.assertIn("nenhum", self.secao(s, "Fora da linha"))

    # Monte Carlo
    def test_ber_monotona_sem_falso_alarme_e_com_inversao(self):
        ber = [1e-1, 3e-2, 1e-2, 3e-3, 1e-3, 3e-4, 1e-4]
        texto = lambda v: "snr,ber\n" + "\n".join(f"{i},{b}" for i, b in enumerate(v))
        self.assertIn("nenhum", self.secao(self.rodar(texto(ber), "--fator", "snr"), "Fora da linha"))
        ber[3] = 2e-2
        self.assertIn("ber = 0.02", self.secao(self.rodar(texto(ber), "--fator", "snr"),
                                               "Fora da linha"))

    # software: repetições por tamanho de entrada
    def test_benchmark_com_repeticoes(self):
        linhas = ["n,tempo_ms"] + [f"{n},{n / 100 + r}" for n in (100, 200, 400, 800, 1600)
                                   for r in (0.0, 0.1, 0.2)]
        s = self.rodar("\n".join(linhas), "--fator", "n")
        self.assertIn("tempo_ms: desvio padrão mediano = 0.1", s)
        self.assertIn("rho = +", s)

    # aprendizado de máquina: sementes por modelo, uma rodada que não convergiu
    def test_ml_semente_que_falhou(self):
        acc = [0.91, 0.92, 0.90, 0.915, 0.905, 0.912, 0.908, 0.50]
        s = self.rodar("modelo,semente,acc\n" + "\n".join(f"cnn,{i},{a}" for i, a in enumerate(acc)),
                       "--grupo", "modelo")
        self.assertIn("acc = 0.5 ", self.secao(s, "Candidatos a outlier por nível"))

    # série temporal de laboratório, formato brasileiro
    def test_serie_temporal_ptbr(self):
        t = ["20,1", "20,3", "20,2", "35,9", "20,4", "20,5", "20,6"]
        s = self.rodar("data;temp\n" + "\n".join(f"2026-01-0{i + 1};{v}" for i, v in enumerate(t)),
                       "--fator", "data")
        self.assertIn("vírgula decimal convertida em: temp", s)
        self.assertIn("lido como data", s)
        self.assertIn("temp = 35.9", self.secao(s, "Fora da linha"))

    def test_grupo_pequeno_mostra_o_outlier(self):
        for ys in ((10.1, 10.2, 10.0, 50), (10.1, 10.2, 50)):
            s = self.rodar("trat,y\n" + "\n".join(f"A,{y}" for y in ys), "--grupo", "trat")
            self.assertIn("y = 50", self.secao(s, "Candidatos a outlier por nível"))
            self.assertNotIn("não outlier", s)
        s = self.rodar("f,y\n1,10\n2,11\n3,12\n4,90\n", "--fator", "f")
        self.assertIn("y = 90", self.secao(s, "Candidatos a outlier por nível"))

    def test_serie_longa_rapida_e_resumida(self):
        import random
        import time
        r = random.Random(1)
        v = [r.gauss(20, 1) for _ in range(50000)]
        v[25000] = 90
        t0 = time.time()
        s = self.rodar("t,v\n" + "\n".join(f"{i},{x}" for i, x in enumerate(v)), "--fator", "t")
        self.assertLess(time.time() - t0, 10)
        viz = self.secao(s, "Fora da linha").splitlines()
        self.assertIn("v = 90", viz[1])
        self.assertLess(len(viz), 25)

    # valores repetidos (MAD = 0)
    def test_mad_zero(self):
        s = self.rodar("pot\n5\n5\n5\n5\n5\n5\n500\n")
        self.assertIn("pot = 500", s)
        self.assertNotIn("escore", self.rodar("i,pot\na,100\nb,100\nc,100\nd,100\ne,101\n")
                         .split("por nível", 1)[1].split("\n", 1)[1])

    def test_mistura_de_regimes_nao_lista_linhas(self):
        s = self.rodar("a,v\n" + "x,1\n" * 4 + "x,2\n" * 4 + "y,900\ny,901\ny,902\n")
        self.assertIn("outro regime", s)

    # leitura
    def test_milhar_e_decimal_brasileiros(self):
        s = self.rodar("a;b\nx;1.234,5\ny;2.000,0\nz;999,9\n")
        self.assertIn("1234.5", s)

    def test_campos_a_mais_sao_erro(self):
        for conteudo in ("arq,pot\nA,1,5\nB,2,7\n", "lote 3\na,b,c\n1,2,3\n", "a,b\n1,2\n3,4,5\n"):
            with self.assertRaises(SystemExit) as e:
                self.rodar(conteudo)
            self.assertIn("vírgula decimal", str(e.exception))
        self.assertIn("2 linhas x 2 colunas", self.rodar("a,b\n1,2,\n3,4,\n"))
        self.assertIn("menos campos", self.rodar("a,b,c\n1,2,3\n4,5\n"))

    def test_linhas_de_comentario(self):
        s = self.rodar("# lote 3\na,b,c\n1,2,3\n4,5,6\n")
        self.assertIn("2 linhas x 3 colunas", s)
        self.assertIn("comentário", s)
        s = self.rodar("# t v\n0 1.5\n1 2.5\n", nome="g.dat")
        self.assertIn("2 linhas x 2 colunas", s)
        self.assertIn("cabeçalho lido", s)

    def test_milhar_ambiguo_fica_texto(self):
        self.assertIn("pode ser milhar ou decimal", self.rodar('a,b\nx,"1,234"\ny,"5,678"\n'))

    def test_texto_no_meio_de_numeros(self):
        s = self.rodar("a,b\n" + "".join(f"{i},{i}.5\n" for i in range(9)) + "9,erro\n")
        self.assertIn("'erro'", s)
        self.assertIn("float64", s)

    def test_numero_com_unidade(self):
        self.assertIn("número com unidade", self.rodar("a,p\nx,12mW\ny,15mW\n"))

    def test_infinito(self):
        self.assertIn("infinito", self.rodar("a,b\n1,2\n2,inf\n3,4\n"))

    def test_espacos_latin1_uma_coluna_bom(self):
        self.assertIn("3 linhas x 2 colunas", self.rodar("t   v\n0   1.0\n1   2.0\n2   3.0\n",
                                                         nome="t.dat"))
        self.assertIn("latin-1", self.rodar("tensão,v\n1,2\n", cod="latin-1"))
        self.assertIn("3 linhas x 1 colunas", self.rodar("só\n1\n2\n3\n"))
        self.assertIn("## Colunas", self.rodar("a;b\n1;2\n", cod="utf-8-sig"))

    def test_excel_com_abas(self):
        with tempfile.TemporaryDirectory() as d:
            arq = os.path.join(d, "t.xlsx")
            with pd.ExcelWriter(arq) as w:
                pd.DataFrame({"a": [1, 2]}).to_excel(w, sheet_name="um", index=False)
                pd.DataFrame({"b": [1, 2, 3]}).to_excel(w, sheet_name="dois", index=False)
            self.assertIn("2 abas", self.rodar_arquivo(arq))
            self.assertIn("3 linhas", self.rodar_arquivo(arq, "--aba", "dois"))
            with self.assertRaises(SystemExit):
                self.rodar_arquivo(arq, "--aba", "nada")

    # pesquisa: categorias, identificador, escala ordinal e renda com cauda
    def pesquisa(self, erro=None, fator=1000):
        import random
        r = random.Random(3)
        linhas = ["id,regiao,satisfacao,renda"]
        for i in range(200):
            renda = r.lognormvariate(8, 1) if i != erro else r.lognormvariate(8, 1) * fator
            linhas.append(f"{1000 + 7 * i},{'Norte' if i < 150 else 'Sul'},{r.randint(1, 5)},{renda:.5f}")
        return self.rodar("\n".join(linhas))

    def test_pesquisa_conta_categorias(self):
        self.assertIn("regiao: Norte: 150 (75%); Sul: 50 (25%)",
                      self.secao(self.pesquisa(), "Categorias"))

    def test_pesquisa_id_e_ordinal(self):
        s = self.secao(self.pesquisa(), "Números que podem não ser quantidades")
        self.assertIn("outliers: id\n", s)
        self.assertRegex(s, r"satisfacao: pode ser escala ordinal.*-> 1: .*; 2: .*; 5: ")
        self.assertNotIn("renda", s)

    def test_nome_parecido_com_id_ou_decimal_continua_medida(self):
        s = self.rodar("idade,id\n" + "".join(f"{20 + i % 9},{i / 7}\n" for i in range(40)))
        self.assertNotIn("identificador", s)

    def test_cauda_longa_nao_vira_outlier_em_log(self):
        s = self.secao(self.pesquisa(), "Candidatos a outlier por nível")
        self.assertRegex(s, r"renda: distribuição assimétrica; em escala log restam 0 de \d+")

    def test_erro_de_unidade_sobrevive_ao_log(self):
        s = self.secao(self.pesquisa(erro=60), "Candidatos a outlier por nível")
        self.assertRegex(s, r"em escala log restam 1 de \d+ candidato\(s\) \(linha 60\)")

    def test_binaria_e_ordinal_nao_viram_outlier(self):
        s = self.rodar("comprou,nota\n" + "".join(
            f"{int(i % 10 == 0)},{'' if i == 3 else 1 if i % 25 == 0 else 4 + (i % 8 > 0)}\n"
            for i in range(200)).replace(",4\n", ",3\n", 5))
        self.assertIn("nenhum", self.secao(s, "Candidatos a outlier por nível"))
        s = self.secao(s, "Números que podem não ser quantidades")
        self.assertIn("comprou: sim/não (0 e 1); a média é a proporção -> 0: 180 (90%); 1: 20 (10%)", s)
        self.assertRegex(s, r"nota: pode ser escala ordinal.*-> 1: 8 ")

    def test_valor_pequeno_demais_aparece_em_log(self):
        s = self.secao(self.pesquisa(erro=60, fator=1e-5), "Candidatos a outlier por nível")
        self.assertRegex(s, r"só destoa em escala log.*linha 60")

    def test_resumo_so_com_grupo(self):
        s = self.secao(self.rodar("g,y,ok\n" + "A,1,sim\nA,3,não\nB,5,sim\nB,7,sim\n", "--grupo", "g"),
                       "Resumo por grupo")
        self.assertRegex(s, r"A +2 +2 ")
        self.assertRegex(s, r"B +2 +0\.0 +100\.0")

    def test_texto_livre_nao_e_listado(self):
        s = self.rodar("nota,comentario\n" + "".join(f"{i % 5},frase {i}\n" for i in range(40)))
        self.assertNotIn("## Categorias", s)

    # armadilhas: o valor parece bom, mas não é o que diz ser
    def pesos(self):
        import random
        r = random.Random(5)
        linhas = [f"{i},{'Lagoa' if i % 2 else 'Rio'},"
                  f"{999 if i % 8 == 1 else round(r.gauss(330, 60))},"
                  f"{-99 if i % 30 == 0 else round(r.gauss(24, 2), 1)}" for i in range(120)]
        return ["peixe,local,peso,temp"] + linhas

    def test_codigo_de_faltante_nao_vira_cauda(self):
        s = self.rodar("\n".join(self.pesos()), "--grupo", "local")
        rep = self.secao(s, "Valor repetido demais")
        self.assertIn("peso = 999 (máximo) em 15 de 120 linhas (Lagoa: 15 de 60)", rep)
        self.assertIn("temp = -99 (mínimo) em 4 de 120", rep)
        nivel = self.secao(s, "Candidatos a outlier por nível")
        self.assertNotIn("999", nivel)
        self.assertNotIn("cauda", nivel)

    def test_fim_do_teste_e_valor_repetido_e_nao_gera_outlier(self):
        falhas = [448, 756, 776, 889, 910, 930, 945]
        horas = [("X", h) for h in falhas + [1000] * 53] + [("Y", 150 + 47 * i) for i in range(60)]
        texto = "modelo,horas\n" + "".join(f"{m},{h}\n" for m, h in horas)
        s = self.rodar(texto, "--grupo", "modelo")
        self.assertIn("horas = 1000 (máximo) em 53 de 60 linhas de X",
                      self.secao(s, "Valor repetido demais"))
        self.assertNotIn("horas = 889", s)
        self.assertIn("horas = 1000 (no meio) em 53", self.rodar(texto))

    def test_empates_comuns_nao_sao_valor_repetido(self):
        import random
        r = random.Random(2)
        s = self.rodar("y,k\n" + "".join(f"{round(r.gauss(20, 3))},{r.randint(100, 140)}\n"
                                         for _ in range(300)))
        self.assertNotIn("Valor repetido demais", s)

    def test_linhas_identicas_sem_chave(self):
        linhas = self.pesos()
        s = self.rodar("\n".join(linhas + linhas[1:19]))
        self.assertIn("18 repetem outra", self.secao(s, "Linhas idênticas"))
        s = self.rodar("regiao,problema\n" + "Norte,sim\nSul,não\nSul,sim\n" * 20)
        self.assertNotIn("Linhas idênticas", s)
        self.assertNotIn("Linhas idênticas", self.rodar("nota\n" + "1\n2\n3\n4\n5\n" * 3))
        empates = "".join(f"X,{h}\n" for h in list(range(100, 160)) + [1000] * 40)
        self.assertNotIn("Linhas idênticas", self.rodar("modelo,horas\n" + empates))

    def test_grafias_do_mesmo_nome(self):
        s = self.rodar("local,sangue,y\n" + "".join(
            f"{loc},{sg},{i}\n" for i, (loc, sg) in enumerate(zip(
                ["Rio", "rio", "RIO ", "Reprêsa", "Represa", "São-Luís", "sao luis", "Mar"],
                ["A+", "A-", "B+", "B-", "O+", "O-", "AB+", "AB-"]))))
        g = self.secao(s, "Grafias diferentes")
        self.assertRegex(g, r"'Rio' \(1\), 'rio' \(1\), 'RIO ' \(1\)")
        self.assertIn("'Reprêsa' (1), 'Represa' (1)", g)
        self.assertIn("'São-Luís' (1), 'sao luis' (1)", g)
        self.assertNotIn("sangue", g)
        self.assertNotIn("Mar", g)

    def leituras(self, ausentes):
        linhas = ["paciente,fase,leitura,pressao"]
        for i in range(12):
            for fase in ("antes", "depois"):
                if fase == "antes" or i not in ausentes:
                    linhas += [f"P{i:02d},{fase},{k},{(175 if i in ausentes else 140) + i % 5 + k}"
                               for k in (1, 2, 3)]
        return "\n".join(linhas)

    def test_casos_sem_uma_das_condicoes(self):
        s = self.secao(self.rodar(self.leituras({3, 7})), "Casos incompletos")
        self.assertIn("2 de 12 'paciente' não têm todos os níveis de 'fase': P03 sem depois;"
                      " P07 sem depois", s)
        self.assertRegex(s, r"pressao.*incompletos 17\d.*, completos 14\d")
        self.assertNotIn("Casos incompletos", self.rodar(self.leituras(set())))

    def test_chave_repetida_diz_o_n_e_nao_lista_tudo(self):
        s = self.secao(self.rodar(self.leituras(set()), "--chave", "paciente,fase"), "Duplicatas")
        self.assertIn("cada chave aparece 3 vezes", s)
        self.assertIn("é 24, não 72", s)
        self.assertLess(len(s.splitlines()), 25)

    def test_tendencia_que_se_inverte_nos_grupos(self):
        texto = "canal,desconto,valor\n" + "".join(
            f"{c},{d0 + d},{v0 - 2 * d + (d * 7 + k * 3) % 5}\n"
            for c, d0, v0 in (("app", 0, 70), ("site", 10, 140), ("loja", 20, 210))
            for d in range(10) for k in range(4))
        for args in (["--grupo", "canal"], []):
            s = self.secao(self.rodar(texto, "--fator", "desconto", *args), "Tendência")
            self.assertRegex(s, r"valor: a tendência se inverte.*rho = \+0\.\d+; dentro de canal, de -")
        mesma = texto.replace("app,", "x,").replace("site,", "x,").replace("loja,", "x,")
        self.assertNotIn("se inverte", self.rodar(mesma, "--fator", "desconto"))

    def test_data_e_sugerida_como_fator(self):
        s = self.rodar("data,loja,y\n" + "".join(f"2026-01-{i + 1:02d},{'ab'[i % 2]},{i}\n"
                                                 for i in range(20)))
        s = self.secao(s, "Fatores candidatos")
        self.assertRegex(s, r"--grupo \(categorias\): loja\n")
        self.assertRegex(s, r"--fator .*: data\n")

    def test_excel_com_tipos_misturados_na_mesma_coluna(self):
        with tempfile.TemporaryDirectory() as d:
            arq = os.path.join(d, "t.xlsx")
            pd.DataFrame({"quando": pd.date_range("2026-01-01", periods=40),
                          "hora": [time(i % 20) for i in range(40)],
                          "ok": [True, False] * 20,
                          "misto": [1, "a", datetime(2026, 1, 1), None] * 10,
                          "y": range(100, 140)}).to_excel(arq, index=False)
            self.assertRegex(self.rodar_arquivo(arq), r"--fator .*: quando\n")

    def test_datas_com_fusos_diferentes(self):
        fusos = ["+00:00", "-03:00"]
        s = self.rodar("q,y\n" + "".join(f"2026-01-{i:02d}T00:00:00{fusos[i % 2]},{i * i}\n"
                                         for i in range(1, 21)), "--fator", "q")
        self.assertIn("rho = +1.00", self.secao(s, "Tendência"))

    # grade e erros de uso
    def test_buraco_na_grade(self):
        s = self.rodar("g,f,y\nA,1,1\nA,2,2\nB,1,1\n", "--grupo", "g", "--fator", "f")
        self.assertIn("falta B, f=2", s)

    def test_dois_grupos(self):
        s = self.rodar("g,h,f,y\n" + "".join(f"{g},{h},{f},{f * 2}\n" for g in "AB" for h in "xy"
                                             for f in range(5)), "--grupo", "g,h", "--fator", "f")
        self.assertIn("rho = +1.00", s)

    def test_fator_textual_avisa(self):
        self.assertIn("texto sem ordem", self.rodar("f,y\nalto,3\nbaixo,1\nmedio,2\n",
                                                    "--fator", "f"))

    def test_erros_claros(self):
        for conteudo, args in (("a,b\n1,2\n", ["--grupo", "zz"]), ("", []), ("a,b\n", [])):
            with self.assertRaises(SystemExit) as e:
                self.rodar(conteudo, *args)
            self.assertIn("erro", str(e.exception))
        with self.assertRaises(SystemExit):
            p.main(["/nao/existe.csv"])


if __name__ == "__main__":
    unittest.main()
