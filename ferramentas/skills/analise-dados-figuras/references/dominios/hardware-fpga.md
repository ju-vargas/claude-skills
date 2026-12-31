# Hardware FPGA/HLS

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
