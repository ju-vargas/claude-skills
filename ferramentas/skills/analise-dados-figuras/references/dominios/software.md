# Desempenho de software

Para tempo de execução, vazão, memória, latência de serviço e escalabilidade.

**Medida.**
- Tempo de execução tem cauda para cima (sistema operacional, cache, coletor de lixo). Resuma com a
  mediana e percentis; o mínimo serve para microbenchmark. Média sozinha engana.
- Descarte o aquecimento (JIT, cache frio) ou mostre-o separado. Diga quantas repetições.
- Latência de serviço: p50, p95 e p99. Percentis não se somam, e a média de percentis de janelas
  diferentes não é um percentil.
- Mesma máquina, compilador, opções, versão e entrada. Uma linha de outra máquina é artefato.
- Tempo de parede, de CPU ou só do trecho medido? Inclui leitura e transferência de dados?

**Comparação.**
- Speedup = tempo da referência / tempo do caso. Diga qual é a referência: contra a melhor versão
  sequencial, e não contra a versão paralela com 1 thread.
- Média de razões entre programas: geométrica. De tempos: aritmética.
- "50 % mais rápido" é ambíguo; escreva "o tempo caiu de 12 para 8 s (1,5×)".
- Vazão maior pode custar latência maior: mostre as duas.

**Escala.**
- Eficiência paralela = speedup / número de unidades. Forte: problema fixo; fraca: problema cresce
  com as unidades. Diga qual.
- Lei de Amdahl: com fração sequencial s, o speedup não passa de 1/s. Ajuste s e compare.
- Tempo × tamanho em log-log: a inclinação estima o expoente da complexidade. Mudanças de inclinação
  costumam ser limites de cache ou de memória.

**Gráficos típicos.** Barras horizontais ou pontos com intervalo por versão; speedup × unidades com
a linha ideal; tempo × tamanho em log-log; distribuição acumulada para latência.
