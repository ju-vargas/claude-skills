# Outliers e tendências

## Índice
1. Detectar candidatos
2. Investigar um candidato
3. Tendências
4. Diferença real versus ruído
5. Como relatar

## 1. Detectar candidatos

Use mais de um olhar; cada um pega um tipo de problema.

- **Robusto por grupo:** dentro de cada grupo comparável (mesmo tratamento, mesma região), o
  escore robusto `|x − mediana| / (1,4826 · MAD)` acima de ~3,5 é candidato. Média e desvio
  padrão são puxados pelo próprio outlier; mediana e MAD não. O script faz isso com `--grupo`.
- **Cauda ou outlier?** Renda, tempo, tamanho e contagem costumam ter cauda longa: dezenas de "outliers"
  para o mesmo lado são a forma da distribuição. Olhe em escala log; o que ainda destoa ali é candidato.
- **Valor repetido demais:** muitas linhas com exatamente o mesmo valor, quase sempre o máximo ou o
  mínimo. Não é cauda nem outlier. Descubra o que é antes de calcular qualquer média:

  | O que pode ser | Pistas | O que fazer |
  |---|---|---|
  | Código de faltante (999, −99, −1, 0) | valor impossível ou redondo, longe dos outros; padrão regular | tratar como faltante |
  | Limite do aparelho ou da escala | vários valores logo abaixo dele | o valor real é maior (ou menor): mediana, se menos da metade está no limite, ou método para censura |
  | Fim do teste ou do acompanhamento | uma coluna diz se o evento ocorreu | censura: ver `dominios/experimentos.md` |
  | Preenchimento automático, valor mínimo | um só sistema, canal ou período | perguntar; mostrar o resultado com e sem |
  | Zero real | faz sentido na área (dias sem chuva) | manter; dizer a % de zeros e analisar o resto à parte |

  Se a conclusão muda conforme a leitura, diga isso junto da resposta, não numa nota no fim.
- **Nomes e linhas repetidos:** "Rio", "rio" e "RIO " são três grupos para o computador. Unifique, mas
  confira antes se a diferença significa algo (A+ e A−, m e M). Linha idêntica em todas as colunas,
  incluindo a que identifica o caso, costuma ser exportação dobrada e infla o n.
- **Resíduo de um modelo esperado:** ajuste o que a teoria ou a experiência prevê (linear na dose,
  proporcional ao tamanho, constante entre condições) e olhe os resíduos. Um ponto pode estar
  dentro da faixa geral e ser absurdo para a sua posição na grade.
- **Monotonicidade quebrada:** se a medida nunca deveria cair quando o fator sobe (altura
  de uma criança com a idade), um ponto que desce é suspeito. Ordene pelo fator e procure inversões.
- **Vizinhos na grade:** compare com o caso que difere em um só fator. Um salto isolado num
  fator que varia devagar é suspeito. O script faz isso com `--fator`: marca o ponto que sai da
  faixa dos dois vizinhos. Ele não testa o primeiro nem o último ponto da série, nem duas linhas
  ruins seguidas. Também dá alarme falso: em séries curtas (até 30 pontos) só de ruído, cerca de
  15 % têm um ponto marcado; em séries longas, alguns a cada mil pontos.
- **Consistência entre medidas da mesma linha:** idade que não bate com a data de
  nascimento, preço × quantidade diferente do valor, partes que não somam o total.
- **Repetição:** o mesmo caso em outra rodada, semente ou versão da ferramenta.

"Nenhum candidato" na saída do script não prova que os dados estão limpos. Com poucas linhas
(< ~8 por grupo), estatística robusta tem pouco poder: confie mais no modelo
esperado e nos vizinhos.

## 2. Investigar um candidato

1. Volte ao dado bruto (formulário, caderno, relatório, log). O número foi copiado certo? Unidade?
2. A linha veio do mesmo processo que as outras? (instrumento, operador, lote, versão da
   ferramenta, definição da variável, medido ou estimado)
3. A medida terminou? Formulários incompletos, logs truncados e arquivos parciais geram zeros e valores pela metade.
4. Algo mudou de regime? (troca de fornecedor, mudança de regra, saturação do sensor, dados que
   deixaram de caber na memória)
5. O efeito se repete em casos parecidos? Um efeito real costuma aparecer em mais de um ponto.

Classifique e diga a evidência:

| Classe | Exemplo | Ação |
|---|---|---|
| Erro de dado | g lido como kg, linha duplicada, medida incompleta | corrigir ou rodar de novo; não plotar o valor errado |
| Artefato da medição | uma linha de outro instrumento, versão ou definição; estimativa no meio de medidas | refazer no mesmo fluxo ou separar na figura e no texto |
| Efeito real | caso extremo legítimo, mudança de regime | é resultado: explicar com a evidência e destacar na figura |

Nunca remova um ponto em silêncio. Se ficar fora da figura, diga onde e por quê.

## 3. Tendências

- **Direção:** correlação de Spearman (só ordem) diz se é monotônica sem supor reta.
- **Tamanho:** inclinação com unidade (regressão linear simples quando a reta faz sentido), ou
  razão entre extremos ("de 2015 a 2025, o preço dobra").
- **Forma:** em log-log, a inclinação é o expoente (área ∝ lado² aparece como inclinação 2).
  Em semi-log, crescimento exponencial vira reta.
- **Mudança de regime:** joelho (a partir de onde aumentar o fator não ajuda), saturação, degrau
  (troca de regra ou de tecnologia), cruzamento entre duas séries (a partir de que valor B passa A). Dê o valor
  do fator onde isso acontece.
- **Efeito de uma ação (campanha, regra, troca de máquina):** a média de antes contra a de depois conta
  como efeito o que já vinha subindo. Prolongue a tendência anterior e compare com ela: houve degrau ou
  mudança de inclinação na data? Desconte o ciclo (dia da semana, mês) e teste outros inícios para a
  tendência. Sem um grupo que não passou pela ação, diga que outra causa na mesma data é possível.
- **Ajuste com poucos pontos:** não extrapole além da grade; diga quantos pontos sustentam a
  tendência.

## 4. Diferença real versus ruído

- **Dispersão não é incerteza.** O desvio padrão diz quanto os casos variam e não encolhe com mais
  dados. O erro padrão (≈ desvio padrão / √n) diz quão bem se conhece a média, e encolhe. Com n
  suficiente, uma diferença menor que o desvio padrão pode ser real.
- **Use o intervalo da diferença.** Para médias independentes, ≈ diferença ± 2 · √(EP_A² + EP_B²); com
  poucas repetições (< ~15 por grupo) use a t de Student (Welch) no lugar do 2. Para pares, calcule a
  diferença de cada par e o intervalo da média delas. Para medianas, percentis ou resultados de um
  cálculo longo, use bootstrap.
- Intervalo que inclui o zero: "os dados não distinguem A de B", não "A é igual a B". Dê o intervalo: ele
  mostra o tamanho da diferença que ainda é possível.
- Intervalo que exclui o zero: diga também se o tamanho importa na prática.
- Não combine os extremos de dois intervalos nem julgue pela sobreposição: isso exagera a incerteza.
- **Um só valor por caso:** não há intervalo. Diga isso, use a variação de casos equivalentes só como
  ordem de grandeza e sugira repetir.
- Pontos com linhas ligadas (mesma pessoa, mesma turma, instantes vizinhos) não valem como repetições
  independentes.
- Com a mesma semente nos dois casos (comparação pareada), diferenças pequenas são mais
  confiáveis que com sementes independentes, porque o ruído é em grande parte o mesmo.
- Estimativas e modelos têm erro próprio, que repetir não revela; diferenças de poucos por cento entre
  estimativas não valem como medida.

## 5. Como relatar

Para cada outlier:

```
<caso>: <medida> = <valor> (esperado ~<valor>, pelo <vizinho/modelo/repetição>)
Causa provável: <classe> — <evidência>
Como confirmar: <o que abrir ou rodar>
```

Para cada tendência:

```
<medida> <cresce/cai/é constante> com <fator>: <inclinação, razão ou expoente>, de <a> a <b>
(<n> pontos). <joelho/cruzamento, se houver>.
```
