# Aprendizado de máquina

Para tabelas de métricas por modelo, conjunto de dados, semente ou hiperparâmetro, e curvas de
treino.

**Validade.**
- De que conjunto é a métrica: treino, validação ou teste? A escolha do modelo se faz na validação;
  o teste entra uma vez, no fim. Escolher pelo teste infla o resultado.
- Vazamento: resultado bom demais pede conferir duplicatas entre treino e teste, normalização feita
  antes da divisão e divisão aleatória em dados temporais ou por sujeito.
- Existe uma referência simples (classe majoritária, regressão linear, modelo anterior)?
- Todos os modelos tiveram o mesmo esforço de ajuste, dados e épocas?

**Métricas.**
- Classes desbalanceadas: acurácia engana. Use precisão, revocação, F1 por classe ou área sob a
  curva precisão-revocação. Diga se a média é macro, micro ou ponderada.
- Regressão: MAE e RMSE na unidade do alvo; RMSE pesa mais os erros grandes.
- O tamanho do teste limita a resolução: com 200 exemplos, 1 acerto vale 0,5 ponto percentual.

**Ruído.**
- Uma semente não basta. Mostre média e desvio, ou todos os pontos, de várias sementes, e compare na
  mesma semente ou partição (pareado).
- Para dizer que um modelo é melhor, use o intervalo da diferença média entre sementes, não o desvio
  padrão de cada um. Com 3 a 5 sementes ele é largo: diga isso.
- Uma semente muito pior costuma ser treino que divergiu: é resultado sobre estabilidade, não lixo a
  remover em silêncio.
- Partições de validação cruzada compartilham dados: o desvio entre elas subestima a incerteza.

**Curvas de treino.** Treino cai e validação sobe: sobreajuste. As duas altas e juntas: subajuste.
Se suavizar, diga como e mantenha a curva original ao fundo.

**Gráficos típicos.** Pontos por semente e por modelo; métrica × custo (parâmetros, tempo, energia)
com a fronteira de Pareto; curvas de treino e validação com faixa entre sementes; matriz de confusão
normalizada por classe real com o número na célula.
