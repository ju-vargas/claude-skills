# Séries temporais

Para sensores, logs, monitoramento e qualquer medida indexada pelo tempo.

**Antes de analisar.**
- O passo é regular? Procure buracos, horários duplicados, fuso e horário de verão. O relógio de cada
  fonte está sincronizado?
- Buraco não é zero, e não deve ser ligado por uma linha: interrompa a curva.
- Valor constante por muito tempo pode ser sensor travado ou o último valor repetido.
- Agregação: soma, média ou máximo na janela? Um pico curto some na média.
- O primeiro e o último período estão completos? O total de um mês com 12 dias "cai" sem ter caído.
  Compare a média por dia, nos mesmos dias da semana, ou deixe o período incompleto fora do gráfico, com
  aviso.

**Interpretação.**
- Pontos vizinhos no tempo são parecidos (autocorrelação): mil amostras seguidas não valem mil
  amostras independentes. Intervalos calculados como se fossem ficam estreitos demais.
- Separe tendência, ciclo (dia, semana) e resto. Compare com o mesmo período do ciclo anterior, não
  só com o ponto anterior.
- Outlier depende do contexto: 30 °C é normal ao meio-dia e estranho às 3 h. Compare com a mediana
  móvel ou com a mesma hora de outros dias.
- Mudança de nível que permanece não é outlier, é mudança de regime: procure o evento.
- Para dizer que um evento causou a mudança, compare com a tendência que já existia, não com a média de
  antes (`outliers-e-tendencias.md`, seção 3).
- Duas séries que crescem têm correlação alta sem relação alguma. Compare as variações, ou retire a
  tendência antes.
- Previsão se avalia em dados posteriores ao treino, contra a referência de repetir o último valor
  ou o último ciclo.

**Gráficos típicos.** Linha com o tempo no x e buracos visíveis; mediana móvel sobre os dados em
cinza; painéis empilhados com o mesmo x para grandezas diferentes; mapa de calor hora × dia para
ciclos; eventos como linhas verticais rotuladas.
