# claude-skills

Minhas skills para o [Claude Code](https://code.claude.com/docs/en/skills), agrupadas em plugins locais.

## `ferramentas`

Ferramentas do dia a dia.

| Skill | Para que serve |
|---|---|
| [`analise-dados-figuras`](ferramentas/skills/analise-dados-figuras/SKILL.md) | Analisa dados experimentais (outliers, tendências) e ajuda a escolher e criar a figura certa. Forte em FPGA/HLS, ponto fixo e Monte Carlo. |
| [`academic-writing-review`](ferramentas/skills/academic-writing-review/SKILL.md) | Diagnostica e revisa textos acadêmicos: repetição, redundância e legibilidade. |
| [`test-review`](ferramentas/skills/test-review/SKILL.md) | Revisa testes unitários e de integração em Go, Vue e C/C++, e aponta o que falta testar. |
| [`pre-commit-clean-code`](ferramentas/skills/pre-commit-clean-code/SKILL.md) | Limpa os arquivos alterados antes do commit, com foco em comentários desnecessários. |

## Instalação

```bash
git clone https://github.com/ju-vargas/claude-skills.git
mkdir -p ~/.claude/skills
cp -r claude-skills/ferramentas ~/.claude/skills/
```

Abra uma nova sessão do Claude Code ou rode `/reload-plugins`. As skills aparecem com o prefixo do grupo, por exemplo `/ferramentas:test-review`.

O script de `analise-dados-figuras` precisa de Python 3 com `numpy` e `pandas`.

## Ligar e desligar

```bash
claude plugin disable ferramentas@skills-dir
claude plugin enable ferramentas@skills-dir
```
