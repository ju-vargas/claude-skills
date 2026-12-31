# Outliers e tendências

## Índice
1. Detectar candidatos
2. Investigar um candidato
3. Tendências
4. Diferença real versus ruído
5. Como relatar

## 1. Detectar candidatos

Use mais de um olhar; cada um pega um tipo de problema.

- **Robusto por grupo:** dentro de cada grupo comparável (mesma arquitetura, mesmo fator), o
  escore robusto `|x − mediana| / (1,4826 · MAD)` acima de ~3,5 é candidato. Média e desvio
  padrão são puxados pelo próprio outlier; mediana e MAD não. O script faz isso com `--grupo`.
- **Resíduo de um modelo esperado:** ajuste o que a física ou o projeto prevê (linear em bits,
  proporcional ao recurso, constante entre condições) e olhe os resíduos. Um ponto pode estar
  dentro da faixa geral e ser absurdo para a sua posição na grade.
- **Monotonicidade quebrada:** se mais bits nunca deveriam usar menos recursos, um ponto que
  desce é suspeito. Ordene pelo fator e procure inversões.
- **Vizinhos na grade:** compare com o caso que difere em um só fator. Um salto isolado num
  fator que varia devagar é suspeito. O script faz isso com `--fator`: marca o ponto que sai da
  faixa dos dois vizinhos. Ele não testa o primeiro nem o último ponto da série, nem duas linhas
  ruins seguidas. Também dá alarme falso: em séries curtas (até 30 pontos) só de ruído, cerca de
  15 % têm um ponto marcado; em séries longas, alguns a cada mil pontos.
- **Consistência entre medidas da mesma linha:** potência alta com recursos baixos, latência
  que não bate com II e número de iterações, partes que não somam o total.
- **Repetição:** o mesmo caso em outra rodada, semente ou versão da ferramenta.

"Nenhum candidato" na saída do script não prova que os dados estão limpos. Com poucas linhas
(< ~8 por grupo), estatística robusta tem pouco poder: confie mais no modelo
esperado e nos vizinhos.

## 2. Investigar um candidato

1. Volte ao dado bruto (relatório da ferramenta, log, JSON). O número foi copiado certo? Unidade?
2. A linha veio do mesmo processo que as outras? (versão da ferramenta, etapa, clock-alvo,
   dispositivo, testbench, estimativa com ou sem atividade)
3. A rodada terminou? Logs truncados e arquivos parciais geram zeros e valores pela metade.
4. Algo mudou de regime? (o recurso mais usado trocou de LUT para DSP, a ferramenta inferiu
   outra memória, o pipeline não fechou o II pedido, o timing falhou)
5. O efeito se repete em casos parecidos? Um efeito real costuma aparecer em mais de um ponto.

Classifique e diga a evidência:

| Classe | Exemplo | Ação |
|---|---|---|
| Erro de dado | mW lido como W, linha duplicada, rodada incompleta | corrigir ou rodar de novo; não plotar o valor errado |
| Artefato da ferramenta | uma linha de outra versão ou etapa; estimativa vetorless no meio de estimativas com atividade | refazer no mesmo fluxo ou separar na figura e no texto |
| Efeito real | mudança de recurso dominante, troca de arquitetura inferida | é resultado: explicar com a evidência e destacar na figura |

Nunca remova um ponto em silêncio. Se ficar fora da figura, diga onde e por quê.

## 3. Tendências

- **Direção:** correlação de Spearman (só ordem) diz se é monotônica sem supor reta.
- **Tamanho:** inclinação com unidade (regressão linear simples quando a reta faz sentido), ou
  razão entre extremos ("de 8 para 16 bits, a potência dinâmica dobra").
- **Forma:** em log-log, a inclinação é o expoente (área ∝ W² aparece como inclinação 2).
  Em semi-log, crescimento exponencial vira reta.
- **Mudança de regime:** joelho (a partir de onde mais bits não melhoram), saturação, degrau
  (troca de recurso), cruzamento entre duas séries (a partir de que valor B passa A). Dê o valor
  do fator onde isso acontece.
- **Ajuste com poucos pontos:** não extrapole além da grade; diga quantos pontos sustentam a
  tendência.

## 4. Diferença real versus ruído

- Estime o ruído: variação entre repetições, sementes, condições equivalentes, ou o intervalo de
  confiança da simulação (ver `dominios/monte-carlo.md`).
- Diferença menor que esse ruído: "não há diferença perceptível", não "A é melhor".
- Com a mesma semente nos dois casos (comparação pareada), diferenças pequenas são mais
  confiáveis que com sementes independentes, porque o ruído é em grande parte o mesmo.
- Estimativas de ferramenta (potência, timing) têm erro próprio; diferenças de poucos por cento
  entre estimativas não são medidas de bancada.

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
