# claude-skills

Minhas skills para o [Claude Code](https://code.claude.com/docs/en/skills), agrupadas em plugins locais.

## `ferramentas`

Ferramentas do dia a dia.

| Skill | Para que serve |
|---|---|
| [`analise-dados-figuras`](ferramentas/skills/analise-dados-figuras/SKILL.md) | Analisa dados de qualquer área (outliers, tendências, diferença real ou ruído) e ajuda a escolher, criar ou criticar a figura certa, pelo tipo de dado e pela mensagem. Tem guias extras para experimentos, pesquisas e taxas, séries temporais, software, aprendizado de máquina, Monte Carlo, sinais, ponto fixo e FPGA/HLS. |
| [`academic-writing-review`](ferramentas/skills/academic-writing-review/SKILL.md) | Diagnostica textos acadêmicos em português e inglês: repetição, redundância e legibilidade. Só edita o arquivo se você mandar. |
| [`test-review`](ferramentas/skills/test-review/SKILL.md) | Revisa testes unitários e de integração e aponta o que falta testar. Tem guias próprios para Go, Vue e C/C++; em outras linguagens, pesquisa a documentação oficial e guarda um guia em `~/.config/test-review/stacks/`. |
| [`pre-commit-clean-code`](ferramentas/skills/pre-commit-clean-code/SKILL.md) | Remove comentários desnecessários e aponta nomes ruins, funções que fazem demais e código duplicado, sem aplicar essas sugestões até você pedir. Vale para os trechos alterados, os arquivos alterados (padrão) ou o código todo; com `relatorio`, não edita nada. Se encontrar uma linguagem que não conhece, pesquisa e guarda um guia em `~/.config/pre-commit-clean-code/languages/`. |
| [`ui-ux`](ferramentas/skills/ui-ux/SKILL.md) | Cria, revisa, corrige e refatora interfaces (web, desktop e mobile) com os padrões do livro *Designing Interfaces*, 3ª ed. (Tidwell, Brewer e Valencia). `criar` e `corrigir` editam os arquivos; `revisar` só aponta os problemas e a mudança concreta para cada um. Mudanças de estrutura são propostas antes de aplicadas. |

Quatro delas consultam um livro em caso de dúvida, se a skill dele estiver instalada no grupo `livros`: `analise-dados-figuras` (Wilke), `ui-ux` (*Designing Interfaces*), `test-review` (Aniche) e `pre-commit-clean-code` (*Clean Code*). Sem o livro, funcionam do mesmo jeito.

## Instalação

```bash
git clone https://github.com/ju-vargas/claude-skills.git
mkdir -p ~/.claude/skills
cp -r claude-skills/ferramentas ~/.claude/skills/
```

Abra uma nova sessão do Claude Code ou rode `/reload-plugins`. As skills aparecem com o prefixo do grupo, por exemplo `/ferramentas:test-review`.

O script de `analise-dados-figuras` precisa de Python 3 com `numpy` e `pandas` (e `openpyxl` para Excel). Para rodar os testes dele: `python3 -m unittest discover -s ferramentas/skills/analise-dados-figuras/tests`.

Os casos de avaliação de `pre-commit-clean-code` ficam em `ferramentas/evals/` e precisam de `bubblewrap` e `socat`. No Ubuntu, o AppArmor também pode bloquear o `bubblewrap`: veja a [documentação do sandbox](https://code.claude.com/docs/en/sandboxing).

```bash
claude plugin eval ferramentas --tag pre-commit-clean-code --scaffold --no-publish --ablation none --judge-model sonnet --allow-tools Bash Edit Write WebSearch WebFetch 'Edit(~/.config/pre-commit-clean-code/**)'
```

Os de `ui-ux` e `test-review` não usam `Bash`:

```bash
claude plugin eval ./ferramentas --tag ui-ux --scaffold --no-publish --ablation none --judge-model sonnet --allow-tools Edit Write
claude plugin eval ./ferramentas --tag test-review --scaffold --no-publish --ablation none --judge-model sonnet --allow-tools Edit Write WebSearch WebFetch 'Edit(~/.config/test-review/**)'
```

## Ligar e desligar

```bash
claude plugin disable ferramentas@skills-dir
claude plugin enable ferramentas@skills-dir
```
