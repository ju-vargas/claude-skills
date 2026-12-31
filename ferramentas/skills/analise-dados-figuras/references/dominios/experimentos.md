# Medidas e experimentos

Para dados de laboratório, bancada ou campo: valores medidos, com réplicas, sensores ou
participantes. Para questionários e taxas, veja `pesquisas-e-contagens.md`.

**Antes de comparar.**
- O que é uma repetição? Medir a mesma amostra três vezes (réplica técnica) mede o instrumento;
  medir três amostras (réplica independente) mede o fenômeno. Só a segunda sustenta uma conclusão
  geral. O n que vale é o de unidades independentes.
- Unidade, resolução e faixa do instrumento. Valores repetidos no máximo ou no mínimo indicam
  saturação; degraus iguais indicam a resolução. Diferença menor que a resolução não é diferença.
- Ordem e lote. Se todos os casos A foram medidos antes dos B, aquecimento, deriva ou operador podem
  explicar a diferença. Procure tendência com a ordem de medição.
- Controle ou referência: compare com ele, e não só entre os tratamentos. Antes/depois sem controle
  mostra que mudou, não por quê: quem foi escolhido por estar alto tende a baixar sozinho (regressão à
  média).
- Quem faltou? Se alguns casos não têm todas as medidas (abandono, quebra, perda), compare o ponto de
  partida deles com o dos outros. Se eram diferentes, a média de todas as linhas mistura mudança com
  troca de pessoas. Use os casos completos, diga quantos faltam e a quem o resultado não se aplica, e
  teste uma hipótese desfavorável para os ausentes (por exemplo, que não mudaram).

**Tempo até um evento (falha, cura, cancelamento).**
- Quem chegou ao fim sem o evento está **censurado**: o tempo anotado é um mínimo. A média da coluna
  favorece quem foi observado por mais tempo, e descartar os censurados joga fora justamente quem durou
  mais.
- Confira a duração do teste em cada grupo. Compare só até onde os dois foram observados.
- Use a curva de sobrevivência (Kaplan-Meier): fração que resiste até um tempo comum, com o intervalo da
  diferença; mediana, se a curva chega a 50 %; teste log-rank. Não prolongue a curva além do teste.
- Sem censura antes do tempo comum, a conta é uma proporção simples: quantos ainda funcionam em 1000 h.

**Dispersão e incerteza.**
- Desvio padrão descreve a variação dos dados; erro padrão e intervalo de confiança descrevem a
  incerteza da média. Diga sempre qual está na barra de erro, e o n.
- Com n < ~10, mostre os pontos. A média com barra esconde a forma dos dados.
- Intervalos de 95 % que se sobrepõem um pouco não provam igualdade. Para concluir, use o intervalo
  da diferença.

**Comparações.**
- Mesmo sujeito, peça ou amostra em duas condições: analise as diferenças pareadas.
- Dê o tamanho do efeito com intervalo, na unidade da medida. O valor-p sozinho não diz se importa.
- "Não significativo" não quer dizer "igual": pode ser falta de amostras.
- Muitas comparações geram achados por acaso. Diga quantas foram feitas, e corrija (Holm,
  Benjamini-Hochberg) se afirmar significância.
- Dados assimétricos (tempo, concentração): mediana e quartis, ou escala log. Escala ordinal (Likert):
  contagens por nível, não só a média.
- Correlação não é causa: verifique se um terceiro fator explica as duas medidas.

**Gráficos típicos.** Pontos individuais com mediana ou média e intervalo; linhas ligando pares
antes/depois, com os incompletos marcados; curva de sobrevivência; dispersão com a reta e a faixa de
confiança; barras divergentes para Likert.
