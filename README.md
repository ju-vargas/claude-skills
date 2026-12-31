# claude-skills

Minhas skills para o [Claude Code](https://code.claude.com/docs/en/skills), agrupadas em plugins locais.

## `ferramentas`

Ferramentas do dia a dia.

| Skill | Para que serve |
|---|---|
| [`analise-dados-figuras`](ferramentas/skills/analise-dados-figuras/SKILL.md) | Analisa tabelas de resultados (outliers, tendências, ruído) e ajuda a escolher e criar a figura certa. Tem guias para FPGA/HLS, ponto fixo, Monte Carlo, experimentos, software, aprendizado de máquina e séries temporais. |
| [`academic-writing-review`](ferramentas/skills/academic-writing-review/SKILL.md) | Diagnostica textos acadêmicos em português e inglês: repetição, redundância e legibilidade. Só edita o arquivo se você mandar. |
| [`test-review`](ferramentas/skills/test-review/SKILL.md) | Revisa testes unitários e de integração em Go, Vue e C/C++, e aponta o que falta testar. |
| [`pre-commit-clean-code`](ferramentas/skills/pre-commit-clean-code/SKILL.md) | Remove comentários desnecessários: só nos trechos alterados, nos arquivos alterados (padrão) ou no código todo. |

## Instalação

```bash
git clone https://github.com/ju-vargas/claude-skills.git
mkdir -p ~/.claude/skills
cp -r claude-skills/ferramentas ~/.claude/skills/
```

Abra uma nova sessão do Claude Code ou rode `/reload-plugins`. As skills aparecem com o prefixo do grupo, por exemplo `/ferramentas:test-review`.

O script de `analise-dados-figuras` precisa de Python 3 com `numpy` e `pandas` (e `openpyxl` para Excel). Para rodar os testes dele: `python3 -m unittest discover -s ferramentas/skills/analise-dados-figuras/tests`.

## Ligar e desligar

```bash
claude plugin disable ferramentas@skills-dir
claude plugin enable ferramentas@skills-dir
```
