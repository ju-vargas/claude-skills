# Escolha de gráficos

Escolha primeiro pela **mensagem** (seção 1) e use o **tipo de dado** (seção 2) para cortar opções.
Base: Wilke, *Fundamentals of Data Visualization* (2019), e Cleveland e McGill (1984).

## Índice
1. Tabelas por mensagem
2. O que o tipo de dado permite
3. Escalas e base do eixo
4. Pontos e séries sobrepostos
5. Incerteza
6. Cor
7. Painéis, ordem e destaque
8. Anti-padrões
9. Tabela em vez de gráfico

## 1. Tabelas por mensagem

### Quantidades e comparações
| Situação | Primeira escolha | Quando trocar |
|---|---|---|
| Um valor por categoria | barras horizontais ordenadas pelo valor | pontos, se o zero não importa ou os valores são próximos |
| Categoria × variante | um painel por variante, ou barras agrupadas | pontos com uma cor por variante, se forem 2 ou 3 |
| Categoria × categoria, muitos valores | mapa de calor, linhas ordenadas pelo que importa | número na célula se houver poucas; tabela se o valor exato importa |
| Desvio de uma referência (diferença) | barras ou pontos a partir do zero | |
| Razão a uma referência ("2×", "metade") | pontos ou barras em eixo log a partir de 1 | |
| Decisão: menor caso que cumpre um limite | pontos ou linha + linha do limite, com o escolhido marcado | mapa de calor com as células que cumprem destacadas |

### Distribuições
| Situação | Primeira escolha | Quando trocar |
|---|---|---|
| Uma distribuição | histograma, testando várias larguras de classe | densidade, com muitos dados; corte a cauda em valores impossíveis |
| Percentis, cortes, "quantos passam de x" | distribuição acumulada (ECDF) | histograma para público leigo |
| Muito assimétrica (renda, população, latência) | histograma ou ECDF em eixo log | ECDF decrescente em log-log para olhar a cauda |
| Poucos grupos, comparar a forma | densidades transparentes sobrepostas | cada grupo sobre o total em cinza, um painel por grupo |
| Vários grupos, poucos pontos cada (< ~15) | todos os pontos, com jitter, e a mediana | |
| Vários grupos, muitos pontos | violino, ou sina (pontos + forma) | boxplot é compacto, mas esconde dois picos |
| Dezenas de grupos, ou mudança no tempo | ridgeline | |
| Contra uma distribuição teórica | q-q plot com a linha x = y | |

### Partes de um todo
| Situação | Primeira escolha | Quando trocar |
|---|---|---|
| Fração simples (metade, um terço), 2 ou 3 partes | pizza ou uma barra dividida | |
| Comparar as partes entre si | barras lado a lado | |
| 2 partes em várias condições ou no tempo | barras empilhadas em 100 %, com linha em 50 % | |
| 3 ou mais partes em várias condições | barras lado a lado, um painel por parte | empilhadas, se só a primeira e a última importam |
| Escala ordinal (Likert) por item | barras empilhadas divergentes em torno do neutro | tabela de % se houver poucos itens |
| Duas categorias cruzadas | mosaico com as contagens escritas | barras lado a lado para público leigo |
| Hierarquia (setor → produto) | treemap com rótulos dentro | barras ordenadas dentro de cada grupo |
| Três ou mais categorias | parallel sets, cor pela variável principal | painéis por uma das categorias |

Some as porcentagens antes de desenhar: passar de 100 % indica categorias que se sobrepõem. Só empilhe o
que faz sentido somar: nunca médias, medianas ou taxas.

### Relações entre medidas
| Situação | Primeira escolha | Quando trocar |
|---|---|---|
| Duas contínuas | dispersão, cor por grupo | bins 2D ou contornos com pontos demais |
| Três ou quatro contínuas | matriz de dispersão | evite bolhas: tamanho é mal lido |
| Muitas contínuas | correlograma (escala divergente) | PCA; nos dois casos, veja também os dados brutos |
| Compromisso entre duas medidas | dispersão com a fronteira de Pareto e rótulo nos casos citados | |
| Pares, muitos casos | dispersão com a linha x = y, sem grade | histograma das diferenças, com o zero marcado |
| Pares, poucos casos | linhas ligando antes e depois (slopegraph) | |

### Ordem, tempo e tendência
| Situação | Primeira escolha | Quando trocar |
|---|---|---|
| x ordenado, poucos pontos (dose, tamanho, bits) | linha com marcadores | y em log se varia por ordens de grandeza |
| x ordenado, série densa | só a linha, com rótulo no fim | mediana móvel sobre os dados em cinza |
| Muitas séries | uma destacada, as outras em cinza | pequenos múltiplos |
| Duas medidas no mesmo tempo | dois painéis empilhados com o mesmo x | dispersão ligada, com direção e datas marcadas |
| Efeito de uma ação numa data | série com a data marcada e a tendência anterior prolongada, com faixa | grupo com e sem a ação, se houver |
| Tempo até falha, cura ou cancelamento | curva de sobrevivência em degraus, até onde cada grupo foi observado, com o n em risco | barras com a fração que resiste até um tempo comum, para público leigo |
| Ciclo (hora × dia, mês × ano) | mapa de calor | uma linha por ciclo; decomposição em tendência, ciclo e resto |

Só ligue pontos com linha se cada um tem um antes e um depois. Se dois casos caem no mesmo x (dois
formatos com a mesma largura), separe-os em séries ou painéis.

### Espaço
| Situação | Primeira escolha | Quando trocar |
|---|---|---|
| Valor por região | coropleto de uma **taxa ou densidade**, em 4 a 6 faixas de cor | cartograma, ou uma célula igual por região, se a área engana |
| Eventos em locais | mapa de pontos, com as camadas mínimas | bins 2D com pontos demais |
| Só importa quem tem mais | barras ordenadas: o mapa não ajuda | |

Contagem bruta em mapa mostra onde mora mais gente. Para dados, prefira projeção que preserva área.
Ponha escala e norte.

### Desempate entre candidatos
1. Responde à pergunta com o valor em **posição** numa escala comum?
2. Quem está com pressa entende a mensagem de imediato?
3. Quantas idas à legenda o leitor precisa? Menos é melhor (rotule direto).
4. Funciona em cinza e para daltônicos (cor nunca sozinha)?
5. Cabe na largura da página sem fonte menor que ~7 pt?
6. Mostra os dados ou só um resumo deles? Com poucos dados, mostre os pontos.

## 2. O que o tipo de dado permite

| Tipo | Exemplos | Canais que servem | Cuidado |
|---|---|---|---|
| Contínuo | peso, tempo, renda | posição, comprimento, cor sequencial | verifique assimetria antes de usar média |
| Contagem | casos, erros, vendas | posição, comprimento | compare por taxa se os totais diferem |
| Proporção | % de sim, taxa de acerto | posição, comprimento, área | mostre o n; mudança se mede em pontos percentuais |
| Categoria sem ordem | região, espécie, marca | posição, cor qualitativa, forma | ordene pelo valor, não pelo alfabeto |
| Categoria com ordem | Likert, faixa etária, escolaridade | posição, cor sequencial | mantenha a ordem natural; média só com ressalva |
| Tempo | data, hora | posição no x | buraco não é zero |
| Tempo até um evento | horas até falhar, dias até a alta | posição, curva em degraus | sem o evento, o valor é um mínimo; não use a média |
| Local | município, coordenada | mapa | pergunte se a posição importa mesmo |
| Identificador | id, CPF, código postal | nenhum | não é medida: não resuma nem procure outlier |
| Texto livre | comentários | classifique em categorias e conte | nuvem de palavras não permite comparar |

Contínuo nunca vai em forma ou tipo de linha. A variável principal fica em posição. Três canais (x, y e
cor) é o usual; cada canal a mais custa esforço do leitor.

## 3. Escalas e base do eixo

- **Tinta proporcional:** se o tamanho representa o valor, ele tem de ser proporcional. Barra e área
  preenchida em eixo linear começam no **zero**. Não preencha a área sob uma curva com o y cortado.
- **Zero esmaga a diferença?** Troque para pontos ou linha, que não exigem zero, ou plote a própria
  diferença a partir de zero.
- **Log quando os dados cobrem ordens de grandeza** ou quando a razão importa mais que a diferença. Em
  log, quantidades vão em **pontos**; barras só para razões, a partir de **1** (assim 2× e 0,5× ficam à
  mesma distância). Zero não aparece em log: diga como foi tratado.
- **Rótulo do eixo log** traz a variável com os valores originais, não "log(x)".
- **Log-log para leis de potência** (a inclinação é o expoente); **semi-log para exponenciais.** Ajuste a
  reta nos dados transformados, não a curva nos dados brutos.
- **dB já é log:** não ponha uma grandeza em dB num eixo log.
- **Mesma unidade em x e y:** mesma escala nos dois eixos.
- **Duas escalas y no mesmo painel (eixo duplo): evite.** O cruzamento das curvas depende de uma escolha
  arbitrária. Use dois painéis empilhados com o mesmo x.
- **Marcas legíveis:** valores redondos (1, 2, 5 × 10ⁿ), unidade no rótulo do eixo entre colchetes ou
  parênteses, conforme o manual.

## 4. Pontos e séries sobrepostos

Acontece até com poucos dados, quando os valores são arredondados ou os fatores são discretos. Uma série
inteira pode sumir sob outra. Suba a escada só até resolver:

1. Transparência.
2. Jitter leve, só na direção que não carrega valor; diga na legenda e fixe a semente.
3. Bins 2D, hexágonos ou contornos, com muitos pontos.
4. Um painel por grupo, com os mesmos eixos.

**Séries que coincidem:** junte num rótulo só ("A = B") ou deixe uma fina por cima da outra grossa.
Símbolo vazado não resolve sobreposição: só aumenta o ruído visual.

## 5. Incerteza

| Situação | Use |
|---|---|
| Estimativa por grupo (média, taxa) | ponto + IC 95 %, com os dados ao fundo se couberem |
| A pergunta é se A e B diferem | o **IC da diferença**, com a linha do zero |
| Várias diferenças contra um controle | um ponto + IC por diferença, zero marcado, com correção para comparações múltiplas |
| Curva ou ajuste | faixa de confiança; em ajuste não linear, algumas curvas sorteadas |
| Público leigo | contagens ("9 em cada 10") ou ~10 pontos |

- A legenda diz sempre o que é a barra (desvio padrão, erro padrão, IC) e o n. **Desvio padrão** = quanto
  os casos variam; **erro padrão** = quão bem se conhece a média.
- Média ± barra não mostra uma distribuição. Para isso, use a tabela de distribuições.
- Não julgue diferença pela sobreposição de barras.

## 6. Cor

| Função | Escala |
|---|---|
| Distinguir grupos | qualitativa, 3 a 5 cores (Okabe-Ito); acima de ~8, rótulo direto |
| Mostrar quantidade | sequencial, do claro ao escuro sem inversão (viridis, um matiz) |
| Desvio de um centro com significado | divergente e equilibrada (0, 50 %, média) |
| Destacar | uma cor forte, o resto em cinza |

Sem função, sem cor. Teste a figura final em cinza e num simulador de daltonismo: uma paleta segura não
garante, porque linhas finas e pontos pequenos são mais difíceis de distinguir. O manual do projeto
decide as cores de fato.

## 7. Painéis, ordem e destaque

- O que o leitor deve comparar fica **no mesmo painel** ou alinhado no mesmo eixo.
- Pequenos múltiplos: mesma escala, mesma ordem das categorias, um fator por linha/coluna. Se as escalas
  precisam ser diferentes, diga isso no título do painel.
- Ordem das categorias: pela grandeza, ou pela ordem natural quando ela existe (meses, faixas etárias).
  Alfabética só para busca.
- Legenda na mesma ordem visual das séries. Melhor ainda, nome no fim de cada linha.
- A cor segue a entidade, não a posição: se uma série sai, as outras mantêm a cor.
- Grade leve, perpendicular à variável de interesse. Sem molduras nem grade secundária por padrão.
- Várias figuras: do dado bruto para o derivado, da simples para a complexa.

## 8. Anti-padrões

| Anti-padrão | Problema | Troque por |
|---|---|---|
| Pizza/rosca com > 3 fatias, ou várias pizzas | ângulo e área são lidos mal | barras lado a lado |
| 3D decorativo | distorce posição e esconde pontos | 2D, mapa de calor, painéis |
| Eixo y duplo | correlação aparente arbitrária | dois painéis com x comum |
| Arco-íris (jet) para valores | brilho não monotônico, cria fronteiras falsas | sequencial ou divergente |
| Empilhar para comparar segmentos do meio | segmentos sem base comum | barras lado a lado |
| Histogramas empilhados ou sobrepostos | parecem um grupo a mais | densidades ou painéis |
| Linha ligando categorias sem ordem | sugere tendência que não existe | barras ou pontos |
| Densidade ou violino com poucos pontos | inventa dados | todos os pontos |
| Rótulos girados | difíceis de ler | barras horizontais |
| Legenda longe e com muitas entradas | vai e volta do olho | rótulo direto, pequenos múltiplos |
| Média sem dispersão em dados ruidosos | esconde variação e outliers | pontos + mediana |
| Contagem bruta entre grupos de tamanhos diferentes | mostra o tamanho do grupo | taxa com o n |
| Média de valores em dB | média geométrica disfarçada | média no linear e depois dB (se for potência) |

## 9. Tabela em vez de gráfico

Prefira tabela quando há poucos números e o valor exato importa, quando o leitor vai procurar um valor
específico, ou quando não há tendência nem comparação visual a mostrar. Uma figura e uma tabela podem
conviver: a figura mostra a forma, a tabela dá os números.

Na tabela: sem linhas verticais nem linhas entre as linhas de dados; texto à esquerda; números à direita,
com as mesmas casas decimais; cabeçalho alinhado como a coluna.
