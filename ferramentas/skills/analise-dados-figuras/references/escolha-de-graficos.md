# Escolha de gráficos

## Índice
1. Tabela de decisão
2. Escalas
3. Painéis e comparação
4. Anti-padrões
5. Tabela em vez de gráfico

## 1. Tabela de decisão

| Pergunta | Primeira escolha | Quando trocar |
|---|---|---|
| Magnitude por categoria (poucas, < ~12) | barras horizontais ordenadas pelo valor | gráfico de pontos (dot plot) se o zero não importa ou os valores são próximos |
| Magnitude por 2 fatores (categoria × variante) | barras agrupadas ou dot plot com uma cor por variante | pequenos múltiplos se houver > 3 variantes |
| Tendência com parâmetro ordenado (bits, clock, SNR) | linha com marcadores (pontos são as medidas) | escala log no y se a medida varia por ordens de grandeza |
| Compromisso entre duas medidas | dispersão com a fronteira de Pareto destacada e rótulos nos pontos | se houver um terceiro fator, ele vai no marcador ou na cor |
| Parte de um todo, poucas partes | barra empilhada única por caso, com as partes rotuladas | se o leitor precisa comparar uma parte que não é a base, barras lado a lado |
| Parte de um todo entre muitos casos | barras empilhadas em 100 % só se a proporção é a mensagem | caso contrário, barras absolutas lado a lado |
| Desvio de uma referência | barras ou pontos a partir da linha da referência (zero) | linha de referência + pontos quando há muitas categorias |
| Distribuição entre repetições/condições | pontos individuais (strip) com mediana; faixa mín–máx | boxplot só com > ~15 valores por grupo |
| Matriz fator × fator, valor contínuo | mapa de calor com o número escrito na célula | se o valor exato importa, tabela |
| Limiar / decisão (menor que cumpre o limite) | linha ou pontos + linha horizontal do limite, com o ponto escolhido marcado | mapa de calor com as células que cumprem o limite destacadas |
| Curvas de taxa de erro × SNR | linhas com marcadores, y em log, linha horizontal na taxa-alvo | faixas (mín–máx entre condições) para várias condições no mesmo painel |

Critério de desempate entre candidatos:
1. Responde à pergunta com o valor em **posição** numa escala comum?
2. Quantas idas à legenda o leitor precisa? Menos é melhor (rotule direto).
3. Funciona em preto e branco e para daltônicos (cor nunca sozinha)?
4. Cabe na largura da página sem fonte menor que ~7 pt?
5. Mostra os dados (pontos) ou só um resumo deles? Com poucos dados, mostre os pontos.

## 2. Escalas

- **Barras começam no zero.** O comprimento é a grandeza; cortar o eixo exagera diferenças. Se
  o zero esmaga as diferenças que importam, troque para pontos (dot plot), que não exigem zero.
- **Log quando os dados cobrem ordens de grandeza** ou quando a razão importa mais que a
  diferença (taxa de erro, consumo que dobra por passo). Barras em escala log não têm zero:
  prefira pontos.
- **Log-log para leis de potência:** a inclinação é o expoente.
- **dB já é log:** não ponha uma grandeza em dB num eixo log.
- **Mesmo eixo nos painéis que se comparam** (sharey/sharex). Se as escalas precisam ser
  diferentes, diga isso no título do painel.
- **Duas escalas y no mesmo painel (eixo duplo): evite.** O cruzamento das curvas depende de
  uma escolha arbitrária de escala. Use dois painéis empilhados com o mesmo x.
- **Marcas legíveis:** valores redondos (1, 2, 5 × 10ⁿ), unidade no rótulo do eixo entre
  colchetes ou parênteses, conforme o manual.

## 3. Painéis e comparação

- O que o leitor deve comparar fica **no mesmo painel** ou alinhado no mesmo eixo.
- Pequenos múltiplos: mesma escala, mesma ordem das categorias, um fator por linha/coluna.
- Ordem das categorias: pela grandeza (ranking) ou pela ordem natural do fator (bits, clock).
  Ordem alfabética só para nomes sem ordem natural.
- Destaque: uma série ou um ponto escolhido em cor forte; o contexto em cinza.
- A cor segue a entidade, não a posição: se uma série sai, as outras mantêm a cor.

## 4. Anti-padrões

| Anti-padrão | Problema | Troque por |
|---|---|---|
| Pizza/rosca com > 3 fatias | ângulo e área são lidos mal | barra empilhada única ou barras |
| 3D (barras, superfícies decorativas) | distorce posição e esconde pontos | 2D, mapa de calor |
| Eixo y duplo | correlação aparente arbitrária | dois painéis com x comum |
| Colormap arco-íris (jet) | brilho não monotônico, cria fronteiras falsas | sequencial de um matiz; divergente se há centro |
| Barras empilhadas para comparar segmentos do meio | segmentos sem base comum | barras lado a lado |
| Linha ligando categorias sem ordem | sugere tendência que não existe | barras ou pontos |
| Legenda longe e com muitas entradas | vai e volta do olho | rótulo direto, pequenos múltiplos |
| Média sem dispersão em dados ruidosos | esconde variação e outliers | pontos + mediana, ou faixa |
| Média de valores em dB | média geométrica disfarçada | média no linear e depois dB (se for potência) |

## 5. Tabela em vez de gráfico

Prefira tabela quando: há poucos números e o valor exato importa (formatos escolhidos,
recursos de 3 arquiteturas); o leitor vai procurar um valor específico; não há tendência nem
comparação visual a mostrar. Uma figura e uma tabela podem conviver: a figura mostra a forma, a
tabela dá os números.
