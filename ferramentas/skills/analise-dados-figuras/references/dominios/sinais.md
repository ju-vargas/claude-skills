# Sinais (básico)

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
