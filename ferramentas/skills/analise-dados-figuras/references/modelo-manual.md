# Modelo de manual de figuras

Use quando o projeto não tem um manual. Pergunte ao usuário as decisões da seção 1, preencha e
salve o manual na pasta do código das figuras (por exemplo `MANUAL_GRAFICOS.md`). Depois, toda
entidade nova precisa de uma regra: proponha-a ao usuário e só a escreva no manual com a aprovação
dele. Até lá, use uma codificação neutra (cinza, marcador simples) para o item novo.

## 1. Perguntas para o usuário

1. Idioma do texto das figuras e separador decimal (ponto ou vírgula)?
2. Largura útil da página (em polegadas ou cm) e se haverá figuras de meia largura.
3. Fonte e tamanhos (ou "a padrão da ferramenta"). Negrito é permitido?
4. Cores proibidas ou obrigatórias (identidade visual, cores que o orientador não aceita)?
5. Precisa funcionar em preto e branco / para daltônicos? (padrão: sim, cor nunca sozinha)
6. Formatos de saída (pdf para o texto, png para revisão) e se cada figura sai com um CSV dos
   números plotados.
7. Quais entidades se repetem entre figuras (grupos, tratamentos, produtos, algoritmos,
   condições)? Cada uma recebe cor, marcador e textura fixos.
8. Nomes oficiais e grafias (siglas, unidades, nomes de configurações).

## 2. Padrões provisórios (enquanto não há respostas)

- Texto no idioma do documento; unidade em todo eixo.
- Fonte padrão da ferramenta, sem negrito; títulos de painel ~8 pt, eixos ~7,5–8 pt, marcas e
  legenda ~7 pt na largura final.
- Paleta categórica Okabe-Ito, segura para daltônicos (#E69F00, #56B4E9, #009E73, #F0E442, #0072B2,
  #D55E00, #CC79A7, #000000), sem as cores que o usuário proíbe, com marcadores diferentes por série;
  sequencial de um matiz ou viridis para grandezas contínuas.
- Fundo claro, grade fina e discreta só onde ajuda a ler valores.
- Saída em pdf (vetorial) e png (≥ 200 dpi), mais CSV dos dados.

## 3. Esqueleto do manual

```markdown
# Manual de figuras

Uma cor (ou marcador, ou textura) tem um só significado em todas as figuras. Antes de criar uma
figura nova, procure aqui a entidade; se não existir, proponha a regra e espere a aprovação.

## 1. Regras gerais
- Idioma: ... ; separador decimal: ...
- Cores proibidas: ...
- Cor nunca sozinha: toda série tem também marcador, textura ou rótulo.
- A cor segue a entidade, não a posição.
- Saída: ...

## 2. Texto e layout
| Item | Regra |
|---|---|
| Fonte | ... |
| Tamanhos | ... |
| Largura | ... |
| Nomes | ... |

## 3. Entidades
| Entidade | Cor | Marcador | Textura | Linha |
|---|---|---|---|---|

## 4. Grandezas derivadas e faixas
| Grandeza | Cor / escala | Observação |
|---|---|---|

## 5. Fora do padrão (corrigir ao regenerar)
| Onde | Desvio | Correção |
|---|---|---|
```
