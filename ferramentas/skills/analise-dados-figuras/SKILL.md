---
name: analise-dados-figuras
description: "Análise de dados e escolha/criação de figuras para trabalhos acadêmicos e técnicos, em qualquer área: perfil dos dados, outliers, tendências, diferença real versus ruído, comparação de candidatos de gráfico, recomendação do melhor e texto de resultados. Use sempre que o usuário pedir para analisar uma tabela, CSV ou Excel de resultados, tirar insights, comparar configurações, achar outliers ou tendências, escolher, criar ou melhorar gráficos, mesmo sem dizer \"gráfico\". Tem guias para hardware FPGA/HLS e baixo consumo, ponto fixo, Monte Carlo, sinais (BER, SNR, dB), medidas de laboratório e experimentos com réplicas, desempenho de software, aprendizado de máquina e séries temporais. Também cria ou segue o manual de figuras do projeto. Triggers: analisar dados, resultados do experimento, benchmark, outlier, tendência, qual gráfico, figura de resultados, data analysis, which chart, compare results."
---

# Análise de dados e figuras

Esta skill cuida do **conteúdo** da figura: entender os dados, achar o que é real (tendência) e o
que é suspeito (outlier), escolher o gráfico que responde à pergunta e escrever o achado com
números. O acabamento visual (paleta, validação de cores) pode vir de outra skill, como `dataviz`,
se estiver instalada; o manual do projeto tem prioridade sobre as duas.

O fluxo vai do passo 0 ao 6. Não pule o passo 1: quase todo gráfico ruim vem de um dado que ninguém
olhou antes de plotar.

**Ajuste o tamanho da resposta ao pedido.** O passo 1 e a conferência da imagem valem sempre; o resto
é proporcional:

| Pedido | O que fazer |
|---|---|
| Pergunta pontual ("qual é o melhor?", "isto é outlier?") | Passo 1, a resposta com número e a ressalva que importa. Sem relatório nem figura não pedida |
| "Qual gráfico?" | Passos 0 a 3 e o guia da área (5). Gere a figura se foi pedida |
| "Faça a figura" | Passos 0 a 3, 5 e 6; avise se o perfil mostrou problema nos dados |
| "Analise estes dados" | Todos os passos e o formato de relatório do fim |

## 0. Manual de figuras do projeto

Antes de desenhar qualquer coisa, procure as regras de figura do projeto:

```bash
find . -maxdepth 5 \( -name node_modules -o -name .git -o -name .venv \) -prune -o -type f \
     \( -iname "*manual*graf*" -o -iname "*manual*fig*" -o -iname "*style*guide*" \
        -o -iname "*figure*guide*" -o -iname "*plot*style*" -o -iname "*.mplstyle" \) -print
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

Rode o script de perfil (`scripts/perfil_dados.py`, na pasta desta skill; precisa de Python 3 com
pandas, e openpyxl para Excel) e leia a saída inteira antes de opinar:

```bash
python3 <pasta da skill>/scripts/perfil_dados.py tabela.csv
python3 <pasta da skill>/scripts/perfil_dados.py tabela.csv --grupo colG,colH --fator colF
```

A primeira chamada mostra colunas, tipos, faltantes, avisos de leitura e quais colunas podem ser
fatores. Decida os fatores e **rode a segunda**: `--grupo` recebe tudo que define linhas comparáveis
(arquitetura, modelo, tratamento) e `--fator`, o parâmetro ordenado (bits, SNR, tamanho, tempo). Só
com eles aparecem o ponto que foge dos vizinhos, os buracos na grade, a variação entre repetições e
a tendência. `--chave` procura duplicatas.

- Leia os **avisos de leitura** primeiro: vírgula decimal, texto no meio de números e unidade junto
  do valor mudam tudo que vem depois. Confira um valor contra o arquivo original.
- "Nenhum candidato" não prova que os dados estão limpos, sobretudo em grupos pequenos.
- Se o formato não é uma tabela simples (JSON, log, cabeçalho em várias linhas, uma coluna por
  condição), converta antes para uma linha por observação, num arquivo novo, sem tocar no original.
- Se o pandas não estiver disponível, faça o mesmo perfil com o que houver e diga isso.

Depois, responda (por escrito, se for um relatório):

- **O que é cada linha?** (uma síntese, uma rodada, uma amostra, um instante...) Qual a chave?
- **Fatores versus medidas.** Quais colunas são parâmetros escolhidos (formato, arquitetura,
  modelo, dose) e quais são medidas (potência, tempo, erro)? O eixo x e a cor saem dos fatores.
- **Unidades e escalas.** W ou mW? Ciclos ou ns? Porcentagem do dispositivo ou contagem? dB ou
  linear? Se não estiver no cabeçalho, procure no código que gerou a tabela ou pergunte.
- **Grade do experimento.** O cruzamento de fatores está completo? Faltam combinações? Uma
  comparação só é justa entre linhas que diferem em um fator.
- **Consistência interna.** Partes somam o total (estática + dinâmica = total)? Valores estão
  na faixa física (porcentagem ≤ 100, taxa de erro entre 0 e 1, potência > 0)? Há linhas
  duplicadas com valores diferentes?
- **Procedência.** De onde veio cada número (ferramenta ou instrumento, versão, máquina, etapa,
  medido ou estimado)? Misturar procedências é uma causa comum de "outlier".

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
- **Normalize antes de comparar.** Uma medida sozinha engana quando os casos diferem em outra:
  potência com latências diferentes pede energia por operação; tempo com entradas diferentes pede
  tempo por item; contagens com totais diferentes pedem taxa.

## 5. Conhecimento da área

Antes de interpretar, leia só os guias que se aplicam aos dados (podem ser mais de um):

| Dados | Guia |
|---|---|
| Síntese FPGA/HLS: potência, LUT/DSP/FF/BRAM, latência, II, clock | [hardware-fpga.md](references/dominios/hardware-fpga.md) |
| Consumo é o foco do trabalho ou da pergunta | [baixo-consumo.md](references/dominios/baixo-consumo.md) |
| Bits inteiros e fracionários, quantização, overflow | [ponto-fixo.md](references/dominios/ponto-fixo.md) |
| Taxas estimadas por simulação, poucos eventos | [monte-carlo.md](references/dominios/monte-carlo.md) |
| dB, SNR, BER, SER | [sinais.md](references/dominios/sinais.md) |
| Medidas de bancada, laboratório, campo ou questionário; réplicas | [experimentos.md](references/dominios/experimentos.md) |
| Tempo de execução, vazão, latência de serviço, speedup | [software.md](references/dominios/software.md) |
| Métricas de modelos, sementes, curvas de treino | [aprendizado-de-maquina.md](references/dominios/aprendizado-de-maquina.md) |
| Sensores, logs, qualquer medida ao longo do tempo | [series-temporais.md](references/dominios/series-temporais.md) |

**Área sem guia:** diga isso e responda antes de interpretar: qual é o valor esperado ou a faixa
física de cada medida? O que é ruído aqui, e de que tamanho? Qual normalização a área usa? Que
referência o leitor espera ver? Procure as respostas no projeto (texto, código, referências) e
pergunte ao usuário o que faltar, em vez de supor.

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

Se o usuário pedir um arquivo, ou se houver figuras para acompanhar, salve o relatório em
`analise.md` ao lado delas.

1. **Perfil dos dados**: o que é cada linha, fatores, medidas, unidades, buracos na grade.
2. **Achados principais** (3 a 6, ordenados), cada um com número.
3. **Outliers**: caso, por que é suspeito, causa provável, como confirmar.
4. **Tendências**: com inclinação, razão ou expoente.
5. **Foco do trabalho** (quando o projeto tem um, como baixo consumo ou latência): os achados do
   guia correspondente, cada um com número.
6. **Figuras propostas**: candidatos e a recomendação (formato do passo 3).
7. **Próximas verificações**: o que falta rodar ou conferir antes de escrever.

Se o projeto tiver regras de redação (idioma, cor do texto novo, citações), elas valem também
para o texto que esta skill produzir.
