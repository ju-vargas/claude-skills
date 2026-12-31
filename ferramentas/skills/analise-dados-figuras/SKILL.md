---
name: analise-dados-figuras
description: "Análise de dados experimentais e escolha/criação de figuras para trabalhos acadêmicos e técnicos: perfil dos dados, outliers, tendências, comparação de candidatos de gráfico e recomendação do melhor, texto de resultados. Use sempre que o usuário pedir para analisar uma tabela/CSV de resultados, tirar insights, comparar configurações, achar outliers ou tendências, escolher ou melhorar gráficos, mesmo sem dizer \"gráfico\". Forte em hardware FPGA/HLS e baixo consumo (potência estática/dinâmica, energia por resultado, LUT/DSP/FF/BRAM, latência, II, clock), ponto fixo (bits I/F, quantização, overflow) e Monte Carlo (taxa de erro, intervalo de confiança), com o básico de sinais (BER, SER, SNR, dB, log). Também cria ou segue o manual de figuras do projeto. Triggers: analisar dados, tabela de potência, síntese, outlier, tendência, qual gráfico, figura de resultados, data analysis, which chart, power table, low power."
---

# Análise de dados e figuras

Esta skill cuida do **conteúdo** da figura: entender os dados, achar o que é real (tendência) e o
que é suspeito (outlier), escolher o gráfico que responde à pergunta e escrever o achado com
números. O acabamento visual (paleta, validação de cores) pode vir de outra skill, como `dataviz`,
se estiver instalada; o manual do projeto tem prioridade sobre as duas.

O fluxo tem seis passos. Não pule o passo 1: quase todo gráfico ruim vem de um dado que ninguém
olhou antes de plotar.

## 0. Manual de figuras do projeto

Antes de desenhar qualquer coisa, procure as regras de figura do projeto:

```bash
find . -iname "*manual*graf*" -o -iname "*style*guide*" -o -iname "*figure*guide*" \
       -o -iname "*MANUAL*" | grep -v node_modules | head
```

Olhe também `CLAUDE.md`, a memória do projeto e o código de figuras existente (cores e funções
de salvar que já se repetem).

- **Achou um manual:** siga-o. Cada entidade (algoritmo, formato, grupo, categoria) tem uma cor,
  marcador e textura fixos; reutilize-os. Se a figura precisa de uma entidade que o manual não
  tem, proponha a regra nova ao usuário e espere a resposta. Só escreva no manual depois que ele
  aprovar: o manual é um documento do usuário, e uma regra escrita sem aprovação passa a valer
  em todas as figuras seguintes. Isso mantém todas as figuras do trabalho coerentes entre si.
  Se não der para perguntar agora, não edite o manual: gere a figura só com as regras que já
  existem (ou com uma codificação neutra, como cinza e um marcador simples, para o item novo) e
  liste no fim da resposta as regras propostas, para o usuário aprovar.
- **Não achou:** pergunte ao usuário se quer criar um, e ajude a montar a partir de
  [references/modelo-manual.md](references/modelo-manual.md). Faça as perguntas do modelo (idioma
  e separador decimal das figuras, largura útil da página, fonte, cores proibidas, formatos de
  saída). Enquanto o manual não existe, use os padrões seguros do modelo e diga que são
  provisórios.

## 1. Perfil dos dados

Rode o script de perfil (pandas) e leia a saída inteira antes de opinar:

```bash
python <dir da skill>/scripts/perfil_dados.py tabela.csv [--chave col1,col2] [--grupo colG]
```

Ele mostra colunas, tipos, valores únicos, faltantes, duplicatas pela chave, colunas constantes
e candidatos a outlier por coluna numérica (robusto: mediana e MAD, dentro de cada grupo se
`--grupo` for dado). Depois, responda por escrito, em poucas linhas:

- **O que é cada linha?** (uma síntese, uma rodada de simulação, uma condição...) Qual a chave?
- **Fatores versus medidas.** Quais colunas são parâmetros escolhidos (formato, arquitetura,
  clock, SNR) e quais são medidas (potência, LUT, SER)? O eixo x e a cor saem dos fatores.
- **Unidades e escalas.** W ou mW? Ciclos ou ns? Porcentagem do dispositivo ou contagem? dB ou
  linear? Se não estiver no cabeçalho, procure no código que gerou a tabela ou pergunte.
- **Grade do experimento.** O cruzamento de fatores está completo? Faltam combinações? Uma
  comparação só é justa entre linhas que diferem em um fator.
- **Consistência interna.** Partes somam o total (estática + dinâmica = total)? Valores estão
  na faixa física (porcentagem ≤ 100, taxa de erro entre 0 e 1, potência > 0)? Há linhas
  duplicadas com valores diferentes?
- **Procedência.** De onde veio cada número (ferramenta, versão, etapa: síntese ou
  implementação, estimativa vetorless ou com atividade simulada)? Misturar procedências é a
  causa mais comum de "outlier".

## 2. A pergunta da figura

Uma figura sustenta **uma** afirmação do texto. Escreva a afirmação candidata antes de escolher o
gráfico, por exemplo "a potência dinâmica cresce quase linearmente com a largura da palavra" ou
"a arquitetura B gasta menos energia por operação apesar de usar mais potência". Classifique a
pergunta:

| Tipo de pergunta | Exemplo |
|---|---|
| Comparar magnitudes entre categorias | potência por arquitetura |
| Tendência com um parâmetro ordenado | erro × bits fracionários |
| Compromisso entre duas medidas | potência × latência; área × precisão |
| Parte de um todo | estática versus dinâmica; LUT por módulo |
| Desvio de uma referência | aumento sobre o ponto flutuante |
| Distribuição / variabilidade | valores ao longo de condições ou sementes |
| Limiar / decisão | menor formato que cumpre um limite |

Se houver mais de uma afirmação importante, são mais figuras (ou painéis com o mesmo eixo), não
uma figura com tudo.

## 3. Candidatos e escolha do gráfico

Proponha de 2 a 4 candidatos e escolha um. Para cada candidato, diga em uma linha o que ele
mostra bem e o que esconde. O critério principal é a precisão de leitura: posição numa escala
comum é lida com mais precisão que comprimento, que é melhor que ângulo, área e cor (Cleveland e
McGill, 1984). Então, quando o número exato importa, ponha-o em posição; use cor para separar
categorias ou para uma grandeza secundária.

A tabela de decisão, os anti-padrões e as regras de escala estão em
[references/escolha-de-graficos.md](references/escolha-de-graficos.md). Leia antes de recomendar.

Formato da recomendação:

```
Recomendado: <gráfico> — <por que responde à pergunta>
Alternativas: <gráfico> (<o que perde>); <gráfico> (<o que perde>)
```

Quando a escolha não for óbvia, gere os 2 melhores candidatos de verdade, renderize em PNG e
olhe as imagens (Read no PNG) antes de recomendar. Ver o resultado pega problemas que a teoria
não pega: rótulos sobrepostos, pontos escondidos, escala esmagada.

## 4. Outliers e tendências

Detalhes e métodos em [references/outliers-e-tendencias.md](references/outliers-e-tendencias.md).
O essencial:

- **Outlier é uma pergunta, não um achado.** Para cada candidato, compare com o esperado (o
  vizinho na grade, o modelo físico, o mesmo caso em outra rodada) e volte ao dado bruto (log,
  relatório da ferramenta, JSON da simulação). Classifique: erro de dado (unidade, cópia,
  rodada incompleta), artefato da ferramenta (outra versão, outra etapa, estimativa diferente)
  ou efeito real (mudou o recurso dominante, a ferramenta trocou de arquitetura). Só o terceiro
  vira resultado; os dois primeiros viram correção.
- **Tendência precisa de número.** "Cresce" não basta: dê a inclinação com unidade (mW por bit),
  a razão entre extremos ou o expoente (escala log-log), e onde ela muda (joelho, saturação,
  cruzamento).
- **Compare com o ruído.** Uma diferença menor que a variação entre repetições, sementes ou
  condições, ou menor que o intervalo de confiança da simulação, não é diferença. Diga isso.
- **Normalize antes de comparar.** Potência sozinha engana quando as arquiteturas têm latências
  diferentes: compare energia por operação (P × tempo). Recursos se comparam em porcentagem do
  dispositivo e pelo recurso mais usado.

## 5. Conhecimento da área

Antes de interpretar, leia a seção da área em [references/dominios.md](references/dominios.md):

- **Hardware FPGA/HLS:** potência estática e dinâmica, energia, recursos, latência, II, clock,
  estimativas de cada etapa da ferramenta.
- **Baixo consumo:** fração estática, onde está a dinâmica, energia por resultado, folga do
  prazo, custo de cada bit, orçamento. Sempre que houver potência nos dados, passe pelas nove
  perguntas dessa seção e traga os achados de baixo consumo no relatório, mesmo sem pedido
  explícito: em trabalhos com esse viés, é a parte que o leitor mais procura.
- **Ponto fixo:** largura W, parte inteira I e fracionária F, ruído de quantização, overflow,
  modos de arredondamento e saturação.
- **Monte Carlo:** taxa de erro com poucas ocorrências, intervalos de confiança, sementes e
  comparações pareadas.
- **Sinais (básico):** dB, escala log, curvas de taxa de erro × SNR, distância horizontal entre
  curvas.

## 6. Apresentação

- **Achado = afirmação + número + referência.** "A arquitetura B usa 18 % menos energia por
  operação que A (2,1 contra 2,6 nJ)", não "B é mais eficiente".
- **Ordene os achados** pelo que importa para a pergunta do trabalho, não pela ordem das colunas.
- **Legenda descreve, texto interpreta.** A legenda (caption) diz o que está plotado e em que
  condição; a interpretação fica no texto.
- **Rótulos com unidade** em todo eixo; mesma escala nos painéis que se comparam; rótulo direto
  na série quando há poucas séries (menos idas à legenda).
- **Reprodutível:** cada figura sai de um script, com um CSV dos números plotados ao lado.
- **Confira a imagem final** (abrir o PNG) antes de dar a figura como pronta, com a lista de
  conferência visual abaixo.

## Conferência visual

Ao abrir o PNG, procure cada item. Se algum aparecer, corrija e renderize de novo.

- **Rótulos e chamadas:** nenhum texto sobre outro texto, sobre marcadores ou sobre linhas de
  dados; linhas de chamada (setas, leader lines) não se cruzam entre si nem passam por cima de
  marcadores. Ponha o rótulo numa região vazia do painel e puxe a chamada até o ponto. Com muitos rótulos
  perto do mesmo ponto, rotule só o que importa para a afirmação (o escolhido, o vizinho mais
  próximo) e deixe o resto para o texto ou para uma tabela.
- **Dados presos na borda:** não empilhe pontos fora da escala na borda do eixo. Se os valores
  cobrem ordens de grandeza, use eixo log; se o detalhe importa só numa região, use um painel de
  zoom ao lado do painel completo.
- **Legenda honesta:** cada símbolo da legenda aparece como na figura; quando cor, preenchimento
  e forma codificam fatores diferentes, a legenda mostra um fator por grupo, sem misturar.
- **Séries distinguíveis sem cor:** duas séries não usam o mesmo marcador e o mesmo traço.
- **Tamanho final:** texto legível na largura em que a figura vai entrar no documento.

## Formato do relatório de análise

Quando o pedido for "analise estes dados" (antes da figura), responda nesta ordem:

1. **Perfil dos dados**: o que é cada linha, fatores, medidas, unidades, buracos na grade.
2. **Achados principais** (3 a 6, ordenados), cada um com número.
3. **Outliers**: caso, por que é suspeito, causa provável, como confirmar.
4. **Tendências**: com inclinação, razão ou expoente.
5. **Baixo consumo** (se houver potência ou energia): os achados da seção de baixo consumo de
   `dominios.md`, cada um com número.
6. **Figuras propostas**: candidatos e a recomendação (formato do passo 3).
7. **Próximas verificações**: o que falta rodar ou conferir antes de escrever.

Se o projeto tiver regras de redação (idioma, cor do texto novo, citações), elas valem também
para o texto que esta skill produzir.
