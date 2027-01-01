---
name: analise-dados-figuras
description: "Analisa dados de qualquer área e escolhe, cria ou critica o gráfico certo. Use SEMPRE que o pedido for analisar uma tabela, CSV, Excel, pesquisa ou resultado de experimento, tirar insights, comparar grupos, ver outlier ou tendência, perguntar qual gráfico usar, ou criar, revisar ou melhorar uma figura, mesmo sem dizer \"gráfico\". Vem antes de dataviz, que só cuida do acabamento, e do livro do Wilke, que esta skill consulta quando precisa. In English: data analysis, which chart, compare results, improve a figure. Inclui diferença real versus ruído, incerteza, texto de resultados e o manual de figuras do projeto, com guias para experimentos, questionários, séries temporais, software, aprendizado de máquina, Monte Carlo, sinais (BER, SNR, dB), ponto fixo e FPGA/HLS."
---

# Análise de dados e figuras

Esta skill cuida do **conteúdo** da figura: entender os dados, achar o que é real (tendência) e o
que é suspeito (outlier), escolher o gráfico que responde à pergunta e escrever o achado com
números. O acabamento visual (paleta, validação de cores) pode vir de outra skill, como `dataviz`,
se estiver instalada; o manual do projeto tem prioridade sobre as duas.

A escolha parte da **estrutura dos dados** e da **mensagem**, não da área: as mesmas regras valem para
vendas, saúde, laboratório ou hardware. Os guias de área só acrescentam o que é próprio de cada uma.

O fluxo vai do passo 0 ao 6. Não pule o passo 1: quase todo gráfico ruim vem de um dado que ninguém
olhou antes de plotar.

**Ajuste o tamanho da resposta ao pedido.** O passo 1 e a conferência da imagem valem sempre; o resto
é proporcional:

| Pedido | O que fazer |
|---|---|
| Pergunta pontual ("qual é o melhor?", "isto é outlier?") | Passo 1, a resposta com número e a ressalva que importa. Sem relatório nem figura não pedida |
| "Qual gráfico?" | Passos 0 a 3 e o guia da área (5). Gere a figura se foi pedida |
| "Faça a figura" | Passos 0 a 3, 5 e 6; avise se o perfil mostrou problema nos dados |
| "Critique/melhore esta figura" | A conferência visual, na ordem dela, e os dados por trás, se houver. Diga o motivo de cada problema |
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

- **Achou um manual:** siga-o. Cada entidade (grupo, tratamento, produto, algoritmo) tem uma cor,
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
fatores. Decida os fatores e, se houver um parâmetro ordenado, **rode a segunda**: `--grupo` recebe
tudo que define linhas comparáveis (tratamento, região, modelo) e `--fator`, o parâmetro ordenado
(tempo, dose, idade, tamanho). Com o fator aparecem o ponto que foge dos vizinhos, os
buracos na grade, a variação entre repetições e a tendência. Sem fator ordenado, como em pesquisas, use
só `--grupo`: sai o resumo de cada grupo, com n e % das categorias. `--chave` procura duplicatas.

- Leia os **avisos de leitura** primeiro: vírgula decimal, texto no meio de números e unidade junto
  do valor mudam tudo que vem depois. Confira um valor contra o arquivo original.
- "Nenhum candidato" não prova que os dados estão limpos, sobretudo em grupos pequenos.
- Se o formato não é uma tabela simples (JSON, log, cabeçalho em várias linhas, uma coluna por
  condição), converta antes para uma linha por observação, num arquivo novo, sem tocar no original.
- Coluna assimétrica (renda, tempo, população): muitos "outliers" de um lado só costumam ser a cauda.
  O script diz quantos restam em escala log.
- **Valor repetido demais, linhas idênticas, grafias diferentes e casos incompletos** mudam a conclusão,
  não só o acabamento. Resolva cada um numa cópia dos dados, diga o que fez e refaça a conta do outro
  jeito quando a escolha for discutível (999 é "não medido" ou o limite da balança?). O que fazer em cada
  caso está na seção 1 de [outliers-e-tendencias.md](references/outliers-e-tendencias.md).
- Se o pandas não estiver disponível, faça o mesmo perfil com o que houver e diga isso.

Depois, responda (por escrito, se for um relatório):

- **O que é cada linha?** (uma pessoa, uma amostra, uma venda, uma rodada, um instante...) Qual a
  chave? A linha já é um resumo (média, total, taxa) ou é o dado bruto?
- **Tipo de cada coluna.** Contínua, contagem, proporção, categoria sem ordem, categoria com ordem
  (Likert, faixa etária), tempo, local, identificador ou texto. Número nem sempre é quantidade: código
  postal e id são nomes; notas de 1 a 5 são ordem.
- **Fatores versus medidas.** O que foi escolhido ou define grupos (tratamento, região, dose, modelo) e
  o que foi medido (tempo, renda, erro)? O eixo x e a cor saem dos fatores.
- **Estrutura.** Há pares (antes/depois, mesma pessoa em duas condições), hierarquia (aluno em turma em
  escola) ou repetições? Linhas ligadas não são independentes.
- **Denominador.** Toda contagem e porcentagem é "de quantos"? Grupos de tamanhos diferentes se
  comparam por taxa, com o n à vista.
- **Unidades e escalas.** g ou mg? Reais de que ano? Porcentagem ou ponto percentual? Linear ou dB? Se
  não estiver no cabeçalho, procure na fonte da tabela ou pergunte.
- **Grade ou cobertura.** O cruzamento de fatores está completo? Quem ou o que ficou de fora, e era
  diferente dos outros? O primeiro e o último período estão inteiros? Uma comparação só é justa entre
  casos que diferem em um fator.
- **O valor é a medida ou só um limite dela?** "Até o fim do teste", "acima de 1000" e "abaixo do
  detectável" dizem que o valor real é maior ou menor que o anotado: a média da coluna engana.
- **Consistência interna.** Partes somam o total? Valores estão na faixa possível (porcentagem ≤ 100,
  idade ≥ 0)? Há linhas duplicadas com valores diferentes?
- **Procedência.** De onde veio cada número (instrumento, formulário, ferramenta, versão, medido ou
  estimado)? Misturar procedências é uma causa comum de "outlier".

## 2. A pergunta da figura

Uma figura sustenta **uma** afirmação do texto. Escreva a afirmação candidata antes de escolher o
gráfico, por exemplo "o tempo de espera cai pela metade depois da mudança" ou "a região Sul vende mais,
mas cresce menos". Tire da figura toda variável que não está na afirmação. Classifique a pergunta:

| Tipo de pergunta | Exemplo |
|---|---|
| Comparar quantidades entre categorias | vendas por região; energia por arquitetura |
| Distribuição / variabilidade | renda; tempo de resposta; valores entre réplicas |
| Parte de um todo | votos por partido; gasto por setor |
| Relação entre medidas | altura × peso; preço × demanda |
| Tendência com um parâmetro ordenado | temperatura no tempo; resposta × dose; erro × tamanho |
| Mudança em pares | antes × depois; mesmo item em dois métodos |
| Desvio de uma referência | variação sobre o ano anterior; ganho sobre o método-base |
| Compromisso / decisão | custo × qualidade; menor dose que cumpre o limite |
| Padrão no espaço | incidência por município |
| Tempo até um evento | vida útil; tempo até a cura; cancelamento |
| Efeito de uma ação no tempo | pedidos antes e depois da campanha |
| Incerteza de uma estimativa | diferença entre médias com intervalo |

Se houver mais de uma afirmação importante, são mais figuras (ou painéis com o mesmo eixo), não
uma figura com tudo.

## 3. Candidatos e escolha do gráfico

Proponha de 2 a 4 candidatos e escolha um. Para cada candidato, diga em uma linha o que ele
mostra bem e o que esconde. O critério principal é a precisão de leitura: posição numa escala
comum é lida com mais precisão que comprimento, que é melhor que ângulo, área e cor (Cleveland e
McGill, 1984). Então, quando o número exato importa, ponha-o em posição; use cor para separar
categorias ou para uma grandeza secundária.

As tabelas por mensagem e tipo de dado, as regras de escala, cor, pontos sobrepostos e incerteza e os
anti-padrões estão em [references/escolha-de-graficos.md](references/escolha-de-graficos.md). Leia
antes de recomendar.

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
  caso vizinho, o modelo teórico, o mesmo caso em outra medida) e volte ao dado bruto (formulário,
  log, relatório). Classifique: erro de dado (unidade, digitação, medida incompleta), artefato da
  medição (outro instrumento, outra versão, outra definição) ou efeito real (caso extremo legítimo,
  mudança de regime). Só o terceiro vira resultado; os dois primeiros viram correção.
- **Tendência precisa de número.** "Cresce" não basta: dê a inclinação com unidade (R$ por ano),
  a razão entre extremos ou o expoente (escala log-log), e onde ela muda (joelho, saturação,
  cruzamento).
- **Compare com o ruído, do jeito certo.** Para dizer se A e B diferem, use o **intervalo da
  diferença** (pareado, se os casos são os mesmos). Se ele inclui o zero, os dados não distinguem os
  dois, o que não prova que são iguais. Não decida pela sobreposição das barras de erro nem pelo desvio
  padrão: ele mede a dispersão dos dados, não a precisão da média. Com um só valor por caso, sem
  repetição nem contagem, não há intervalo: diga isso e não afirme diferença pequena.
- **Normalize antes de comparar.** Uma medida sozinha engana quando os casos diferem em outra: casos
  de doença pedem taxa por habitante; valores de anos diferentes, correção pela inflação; tempo com
  entradas diferentes, tempo por item; potência com durações diferentes, energia.
- **Separe os grupos antes de crer no total.** Uma tendência geral pode sumir ou se inverter dentro dos
  grupos (paradoxo de Simpson); com `--fator`, o script avisa quando isso acontece com uma coluna da
  tabela. Correlação não é causa.

## 5. Conhecimento da área

Em qualquer área, responda antes de interpretar: qual é o valor esperado ou a faixa possível de cada
medida? O que é ruído aqui, e de que tamanho? Que normalização a área usa? Que referência o leitor
espera ver? Procure no projeto (texto, código, referências) e pergunte ao usuário o que faltar, em vez
de supor. Se nenhum guia abaixo se aplica, isso basta: siga com os passos gerais e diga quais respostas
ficaram em aberto.

Leia só os guias que se aplicam aos dados (podem ser mais de um):

| Dados | Guia |
|---|---|
| Medidas de bancada, laboratório ou campo; réplicas; tratamentos | [experimentos.md](references/dominios/experimentos.md) |
| Questionários, contagens, taxas, dados de população ou de registros | [pesquisas-e-contagens.md](references/dominios/pesquisas-e-contagens.md) |
| Sensores, logs, vendas, qualquer medida ao longo do tempo | [series-temporais.md](references/dominios/series-temporais.md) |
| Tempo de execução, vazão, latência de serviço, speedup | [software.md](references/dominios/software.md) |
| Métricas de modelos, sementes, curvas de treino | [aprendizado-de-maquina.md](references/dominios/aprendizado-de-maquina.md) |
| Taxas estimadas por simulação, poucos eventos | [monte-carlo.md](references/dominios/monte-carlo.md) |
| dB, SNR, BER, SER | [sinais.md](references/dominios/sinais.md) |
| Bits inteiros e fracionários, quantização, overflow | [ponto-fixo.md](references/dominios/ponto-fixo.md) |
| Síntese FPGA/HLS: potência, LUT/DSP/FF/BRAM, latência, II, clock | [hardware-fpga.md](references/dominios/hardware-fpga.md) |
| Consumo de circuitos é o foco do trabalho | [baixo-consumo.md](references/dominios/baixo-consumo.md) |

## 6. Apresentação

- **Achado = afirmação + número + referência.** "O grupo B esperou 19 % menos que o A
  (mediana de 21 contra 26 min)", não "B é mais rápido".
- **Ordene os achados** pelo que importa para a pergunta do trabalho, não pela ordem das colunas.
- **Legenda descreve, texto interpreta.** A legenda (caption) diz o que está plotado, em que condição,
  o que são as barras ou faixas de erro (desvio padrão, erro padrão ou IC 95 %) e o n; a interpretação
  fica no texto.
- **Rótulos com unidade** em todo eixo; mesma escala nos painéis que se comparam; rótulo direto
  na série quando há poucas séries (menos idas à legenda).
- **Reprodutível:** cada figura sai de um script, com um CSV dos números plotados ao lado.
- **Confira a imagem final** (abrir o PNG) antes de dar a figura como pronta, com a lista de
  conferência visual abaixo.

## Conferência visual

Ao abrir o PNG, procure cada item, nesta ordem: um erro de conteúdo importa mais que um de
acabamento. Se algum aparecer, corrija e renderize de novo.

**1. Está errado?**
- **Base:** barra ou área preenchida num eixo linear começa no zero. Em eixo log, barra só para razões,
  a partir de 1.
- **Eixos:** painéis que se comparam têm a mesma escala, ou o título avisa que não.
- **Nada escondido:** conte as séries e os pontos visíveis em cada painel e compare com a legenda e os
  dados. Se duas séries coincidem, diga na própria figura ("A = B").
- **Incerteza:** barra ou faixa de erro tem definição e n. Porcentagens de um todo somam 100.

**2. Está confuso?**
- **Afirmação:** quem só olha a figura chega à afirmação do passo 2? Se não, corte variáveis, destaque o
  que importa ou troque o gráfico.
- **Séries distinguíveis sem cor:** duas séries não usam o mesmo marcador e o mesmo traço. Confira em
  cinza.
- **Legenda honesta:** cada símbolo da legenda aparece como na figura; quando cor, preenchimento
  e forma codificam fatores diferentes, a legenda mostra um fator por grupo, sem misturar. As entradas
  seguem a ordem visual das séries.

**3. Está mal-acabado?**
- **Rótulos e chamadas:** nenhum texto sobre outro texto, sobre marcadores ou sobre linhas de
  dados; linhas de chamada (setas, leader lines) não se cruzam entre si nem passam por cima de
  marcadores. Ponha o rótulo numa região vazia do painel e puxe a chamada até o ponto. Com muitos rótulos
  perto do mesmo ponto, rotule só o que importa para a afirmação (o escolhido, o vizinho mais
  próximo) e deixe o resto para o texto ou para uma tabela.
- **Dados presos na borda:** não empilhe pontos fora da escala na borda do eixo. Se os valores
  cobrem ordens de grandeza, use eixo log; se o detalhe importa só numa região, use um painel de
  zoom ao lado do painel completo.
- **Tamanho final:** renderize na largura em que a figura vai entrar no documento e leia nessa escala,
  sem ampliar. Se aumentar o texto, aumente marcadores e linhas junto.

## Quando consultar o livro

A base desta skill para figuras é o livro do Wilke. Consulte `livros:fundamentals-of-data-visualization`
só quando as referências daqui não resolverem: um tipo de gráfico ou de dado que as tabelas não cobrem,
dois candidatos empatados, uma escala de cor ou uma forma de mostrar incerteza em dúvida, ou quando o
usuário perguntar o porquê ou a fonte de uma regra. Não consulte por padrão.

Chame a skill pelo nome, ache o tema no Topic Index e leia só o capítulo que responde. Depois volte para
cá e cite o capítulo na resposta ("Wilke, cap. 16"). Se houver conflito, valem nesta ordem: o manual do
projeto, esta skill, o livro. O livro trata de figuras, não de estatística. Se ele não estiver instalado,
siga sem ele e diga o que ficou em dúvida, sem citar capítulo de memória.

## Formato do relatório de análise

Quando o pedido for "analise estes dados" (antes da figura), responda nesta ordem:

Se o usuário pedir um arquivo, ou se houver figuras para acompanhar, salve o relatório em
`analise.md` ao lado delas.

1. **Perfil dos dados**: o que é cada linha, fatores, medidas, unidades, buracos na grade.
2. **Achados principais** (3 a 6, ordenados), cada um com número.
3. **Outliers**: caso, por que é suspeito, causa provável, como confirmar.
4. **Tendências**: com inclinação, razão ou expoente.
5. **Foco do trabalho** (quando o projeto tem um, como custo, segurança ou latência): os achados do
   guia correspondente, cada um com número.
6. **Figuras propostas**: candidatos e a recomendação (formato do passo 3).
7. **Próximas verificações**: o que falta medir, rodar ou conferir antes de escrever.

Se o projeto tiver regras de redação (idioma, cor do texto novo, citações), elas valem também
para o texto que esta skill produzir.
