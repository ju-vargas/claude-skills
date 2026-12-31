# Simulação Monte Carlo

- Uma taxa de erro estimada com n tentativas e k erros tem incerteza que depende de k. Com poucos
  erros (k < ~10), o valor é pouco confiável; uma regra prática comum é observar ao menos ~100
  erros por ponto para curvas suaves.
- Zero erros não quer dizer taxa zero: o limite superior aproximado (95 %) é 3/n ("regra de
  três"). Num gráfico log, um ponto com zero erros não pode ser plotado: omita e diga, ou marque
  o limite superior.
- Intervalo de confiança para proporção: Wilson é melhor que a aproximação normal quando k é
  pequeno. Use-o para as barras de erro. Para dizer se duas curvas diferem, calcule o
  intervalo da **diferença**; para uma grandeza lida das curvas (cruzamento, perda em dB), repita o
  cálculo com contagens sorteadas (bootstrap). Combinar os extremos dos dois intervalos exagera a
  incerteza.
- Mesma semente em dois sistemas = comparação pareada: os dois veem o mesmo ruído e o mesmo canal,
  então diferenças pequenas são mais confiáveis. Diga se foi assim.
- Variação entre condições (canais, cenários) costuma ser maior que o ruído de Monte Carlo:
  mostre faixas (mín–máx ou percentis) entre condições, não só a média.
- Piso de erro: a curva para de cair com a SNR. Pode ser real (limite do algoritmo, precisão) ou
  falta de amostras; confira k nos pontos do piso.
