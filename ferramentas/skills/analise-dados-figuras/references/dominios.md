# Conhecimento da área

## Índice
1. Hardware FPGA/HLS
2. Baixo consumo (low power)
3. Ponto fixo
4. Simulação Monte Carlo
5. Sinais (básico)

## 1. Hardware FPGA/HLS

**Potência.**
- Total = estática + dinâmica. A estática depende sobretudo do dispositivo, da temperatura e da
  tensão; muda pouco entre projetos no mesmo chip. Diferenças entre arquiteturas aparecem na
  dinâmica: compare a dinâmica (e por bloco: lógica, sinais, DSP, BRAM, clock) além do total.
- Dinâmica ∝ atividade × capacitância × V² × f. Mesmo circuito com o dobro do clock tem cerca de
  o dobro de dinâmica; compare no mesmo clock ou normalize.
- **Energia por operação** = potência × tempo por operação (latência, ou intervalo entre
  operações para circuitos em pipeline). Uma arquitetura com mais potência e muito menos tempo
  pode gastar menos energia. Diga qual tempo foi usado e por quê.
- Procedência da estimativa: sem atividade (vetorless, taxas padrão) é bem menos confiável que
  com atividade de simulação (SAIF/VCD). Estimativas após síntese e após implementação diferem.
  Não misture procedências na mesma comparação sem dizer.
- Potência que quase não muda entre entradas diferentes é esperado quando a atividade é parecida;
  não é sinal de erro.

**Recursos.**
- LUT, FF, DSP, BRAM (e URAM) em contagem e em % do dispositivo. O **recurso mais usado** (maior %)
  limita quantas instâncias cabem: use-o para comparar ocupação.
- Mais bits nem sempre usam mais DSP: os DSPs têm multiplicadores de largura fixa, então o uso
  sobe em degraus quando a largura passa do limite de um bloco. Degraus são esperados; inversões
  (mais bits, menos recurso) merecem investigação.
- Recursos da síntese HLS são estimativas; os da implementação (após place & route) são os reais.

**Tempo.**
- Latência em ciclos × período = tempo. Compare em tempo quando os clocks diferem.
- II (intervalo de iniciação): de quantos em quantos ciclos entra uma nova operação. Vazão ∝
  f / II. Latência e vazão são métricas diferentes: diga qual a figura mostra.
- Clock pedido versus alcançado: confira o slack (negativo = timing falhou). Um ponto com timing
  falho não vale como o mesmo projeto no clock pedido.

**Gráficos típicos.** Barras horizontais de recurso mais usado ou de energia por arquitetura;
dispersão potência × latência (ou energia × recurso) com a fronteira de Pareto; barras
empilhadas estática/dinâmica só se a divisão for a mensagem; linha de recurso × largura de
palavra com os degraus visíveis.

## 2. Baixo consumo (low power)

Quando o trabalho tem viés de baixo consumo, toda tabela com potência deve ser lida com estas
perguntas. Cada uma vira um achado com número, ou um "não se aplica" com o motivo.

1. **Quanto é estático?** Fração estática = estática / total. Se a estática domina, mudar a
   arquitetura mexe pouco no total: o ganho grande está no dispositivo (menor, de baixo
   consumo), na tensão ou em desligar o circuito quando ocioso. Se a dinâmica domina, a
   arquitetura e a largura de palavra importam. Diga qual é o caso e com que porcentagem.
2. **Onde está a dinâmica?** Separe por bloco (lógica, sinais/roteamento, DSP, BRAM, clock, E/S).
   O maior bloco é o alvo da otimização. Clock alto costuma indicar muitos registradores ou
   árvore de clock grande; BRAM alta, muitos acessos à memória.
3. **Energia por resultado, não só potência.** Energia = potência × tempo por resultado. Para
   baixo consumo de bateria ou orçamento de energia, a energia manda; para limite térmico ou de
   fonte, a potência de pico manda. Diga qual métrica responde à restrição do trabalho.
4. **Correr e dormir ou devagar e sempre?** Se o resultado é necessário só a cada intervalo T
   (prazo), compare: (a) circuito rápido que termina cedo e fica ocioso, gastando a potência
   ociosa (≈ estática) no resto de T; (b) circuito lento que ocupa todo T. A energia por
   intervalo é P_ativa · t_ativo + P_ociosa · (T − t_ativo). Com estática alta, terminar cedo
   ajuda pouco se o circuito não pode ser desligado.
5. **Folga do prazo.** Se a latência está muito abaixo do prazo, há espaço para reduzir clock ou
   paralelismo e economizar potência. Calcule a folga (prazo / latência) e diga o que ela
   permite.
6. **Sensibilidade à precisão.** Quanto a potência dinâmica (ou a energia) cai por bit a menos na
   palavra? Junto com a perda de qualidade por bit (ponto fixo), isso dá o custo de cada bit:
   mW (ou nJ) por bit contra dB por bit. O formato mais econômico é o menor que cumpre o limite
   de qualidade.
7. **Recurso versus potência.** Ocupar menos área nem sempre consome menos: DSP costuma ser mais
   eficiente que multiplicador em LUT; menos BRAM pode significar mais acessos. Confira se a
   ordem por recurso e a ordem por potência coincidem; quando não coincidem, é um achado.
8. **Orçamento.** Se o trabalho tem um limite (potência máxima, energia por quadro, mW por canal),
   mostre quais casos cumprem e com que margem. Um gráfico com a linha do orçamento responde
   melhor que uma tabela.
9. **Escala para o sistema.** Multiplique pelo número de instâncias necessárias (canais, antenas,
   blocos por segundo) antes de concluir: 10 mW por instância vezes 64 instâncias é outra
   conclusão.

Cuidado: estimativas de potência de ferramenta têm erro. Diferenças de poucos por cento entre
casos não sustentam "mais eficiente"; diga que são equivalentes dentro da estimativa.

**Quando a estática domina, mostre a dinâmica.** Numa escala de potência total, a faixa
estática ocupa quase todo o eixo e esmaga as diferenças entre arquiteturas. A figura principal
deve ter a dinâmica (sozinha ou num segundo painel com o mesmo x), e a estática entra como
número no texto ou como faixa no painel do total.

**Gráficos típicos de baixo consumo.** Barras empilhadas estática/dinâmica (quando a fração
estática é a mensagem); barras horizontais de energia por resultado; dispersão energia ×
qualidade (ou potência × latência) com a fronteira de Pareto e a linha do orçamento; linha de
potência dinâmica × largura de palavra com a inclinação anotada.

## 3. Ponto fixo

- Notação: largura total W, parte inteira I, fracionária F (W = I + F, com o sinal dentro de I
  ou não: siga a convenção da ferramenta e diga qual é). Escrever qual convenção evita confusão
  entre ⟨W, I⟩ e (I, F).
- Resolução: passo Δ = 2^−F. Com arredondamento, o erro de quantização tem variância ≈ Δ²/12;
  cada bit fracionário a mais reduz o ruído em ≈ 6,02 dB (fator 4 em potência). Em escala log,
  erro × F tende a uma reta, até bater num piso (outra fonte de erro domina).
- Parte inteira: poucos bits geram overflow. Com wrap (dar a volta), o erro é enorme e súbito:
  aparece como um precipício, não uma rampa. Com saturação, o erro é limitado, mas o circuito é
  maior. Um precipício entre dois tamanhos vizinhos indica o I mínimo.
- Modos de quantização: truncar (para −∞) introduz viés; arredondar não. Diferenças entre modos
  costumam ser pequenas perto do formato escolhido e grandes perto do limite.
- Comparação de formatos: o critério costuma ser um limite de perda (por exemplo, distância a
  uma referência em ponto flutuante) e, entre os que cumprem, o menor custo. Mostre a perda no
  y, o formato (ordenado por W) no x, a linha do limite, e marque o escolhido.
- Formato escolhido deve valer no **pior caso** das condições de interesse, não na média.

## 4. Simulação Monte Carlo

- Uma taxa de erro estimada com n tentativas e k erros tem incerteza que depende de k. Com poucos
  erros (k < ~10), o valor é pouco confiável; uma regra prática comum é observar ao menos ~100
  erros por ponto para curvas suaves.
- Zero erros não quer dizer taxa zero: o limite superior aproximado (95 %) é 3/n ("regra de
  três"). Num gráfico log, um ponto com zero erros não pode ser plotado: omita e diga, ou marque
  o limite superior.
- Intervalo de confiança para proporção: Wilson é melhor que a aproximação normal quando k é
  pequeno. Use-o para barras de erro ou para dizer se duas curvas diferem.
- Mesma semente em dois sistemas = comparação pareada: os dois veem o mesmo ruído e o mesmo canal,
  então diferenças pequenas são mais confiáveis. Diga se foi assim.
- Variação entre condições (canais, cenários) costuma ser maior que o ruído de Monte Carlo:
  mostre faixas (mín–máx ou percentis) entre condições, não só a média.
- Piso de erro: a curva para de cair com a SNR. Pode ser real (limite do algoritmo, precisão) ou
  falta de amostras; confira k nos pontos do piso.

## 5. Sinais (básico)

- dB de potência: 10·log10(P/P₀); de amplitude: 20·log10(A/A₀). +3 dB ≈ dobro da potência;
  +10 dB = 10 vezes.
- SNR em dB é razão de potências. Diferenças em dB são razões no linear.
- Médias: tire a média no linear e converta para dB no fim; média de dB é média geométrica.
- Taxa de erro (BER, SER) × SNR: y em log, x em dB linear; linha horizontal na taxa-alvo. A
  diferença entre dois sistemas é a **distância horizontal** na taxa-alvo (quanto de SNR a mais o
  pior precisa), não a razão vertical.
- Se uma curva não chega à taxa-alvo dentro da grade simulada, a distância é desconhecida (só um
  limite). Diga isso em vez de extrapolar.
- Eb/N0 e SNR não são a mesma coisa (diferem pelos bits por símbolo e pela taxa do código):
  diga qual o eixo usa.
