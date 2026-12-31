# Baixo consumo (low power)

Use quando o consumo é o foco do trabalho ou da pergunta. Passe por todas as perguntas; cada uma
vira um achado com número, ou um "não se aplica" com o motivo. Se a potência é só uma das colunas
e o foco é outro, bastam as perguntas 1 e 3.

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
