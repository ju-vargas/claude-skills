# Ponto fixo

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
