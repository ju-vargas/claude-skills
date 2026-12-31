---
name: academic-writing-review
description: "Diagnoses academic writing (repetitive stylistic patterns, unnecessary complexity, redundancy, readability) and, only when asked to edit, applies the corrections to the file. Works for texts in Portuguese and English: papers, theses, dissertations, reports, abstracts, LaTeX, Markdown or pasted text. Without an explicit request to edit, it only diagnoses. Use when the user asks to review, diagnose, improve or edit an academic text, or says it sounds artificial, repetitive, heavy or wordy. Triggers in Portuguese: revisar o texto, revisar o capítulo, analisar a escrita, diagnóstico do texto, o texto está repetitivo, artificial ou pesado, melhorar a redação, corrigir o texto do TCC, da dissertação, da tese ou do artigo."
argument-hint: "[diagnose|edit] [text or file path]"
---

# Academic Writing Review

## 1. Objective

Improve the readability, clarity, and naturalness of academic texts by identifying syntactic, rhetorical, and structural patterns that make them predictable, artificially elaborate, redundant, or unnecessarily complex.

The objective is not to determine whether a text was written by artificial intelligence, but to recognize patterns that impair writing quality, regardless of authorship.

Always preserve:
- The original meaning and the author's intent.
- Technical and scientific accuracy, and the degree of certainty of each statement.
- Field-specific terminology and the formality appropriate for academic writing.
- The author's voice and stylistic choices that do not impair readability.

## 2. Mode: diagnose or edit

Decide the mode before reading the text, and state it in one line.

| The user... | Mode | Files |
|---|---|---|
| gives a text or path and says nothing else | **Diagnose** (default) | Not modified |
| asks to review, analyze, evaluate ("revise", "revisar", "analise", "o que acha") | **Diagnose** | Not modified |
| asks to change the text ("edite", "corrija", "reescreva", "melhore", "simplifique", "encurte", "aplique", "pode mudar"; edit, fix, rewrite, improve, shorten), or passes `edit` | **Edit** | Edited in place |
| approves a diagnosis already given ("aplique", "pode aplicar os itens 1 e 3") | **Edit**, only the approved findings | Edited in place |

"Revise"/"revisar" alone is ambiguous, so it means diagnose: a diagnosis can always be applied afterwards, while an unwanted edit has to be undone. End every diagnosis by offering to apply the findings.

In edit mode, pasted text has no file to change: return the revised text in the answer.

Follow the language of the conversation in explanations, and the language of the document in excerpts and suggestions.

## 3. References

Read the file for the language of the text before evaluating it. It has the examples and typical expressions for each criterion below:

- Portuguese: [references/pt.md](references/pt.md)
- English: [references/en.md](references/en.md)

For another language, apply the criteria below and say that there is no specific list for it. If the project has its own writing rules (`CLAUDE.md`, style guide, journal or university template), they take priority over this skill.

## 4. General principles

**Evaluate in context.** Do not treat isolated features as errors. Consider their frequency, distribution, and function. Flag a construction when its repetition or inappropriate use produces unnecessary complexity, redundancy, an artificially uniform rhythm, predictable argumentation, or difficulty understanding the text. The only exception is the corrective contrast (criterion G), which is flagged even when it occurs once.

**Prefer simplicity.** Direct sentences (subject + verb + object), verbs instead of unnecessary nominalizations, connectors only when they express a real logical relationship, sentence division when information accumulates, precise vocabulary without embellishment.

**Do not confuse simplicity with informality.** Keep:
- Terminological repetition: consistent terms are preferable to synonyms in scientific writing.
- Connectors that establish important argumentative relationships.
- Passive constructions, when they communicate the procedure or result better.
- Conventional nominalizations of the field.
- Long sentences that clearly express complex technical relationships.
- Qualifications, conditions, and limitations. A shorter sentence is not better if it becomes less precise.

## 5. Criteria

### Syntactic patterns

**A. Sentence-final participial or gerund clauses.** Reduced clauses at the end of a sentence that introduce consequences or conclusions. Check whether the clause adds information or only restates an obvious consequence. Keep those that express a necessary temporal, causal, or technical relationship.

**B. Excessive nominalization.** Abstract nouns derived from verbs, where the verb would be more direct without changing the meaning.

**C. Excessive or predictable subordination.** Accumulated subordinate clauses, especially chained relative clauses. Check whether the information can be distributed across sentences without losing dependencies or conditions.

**D. Inversion and front-loading.** Recurrent adverbial phrases, introductory expressions, and subordinate clauses before the subject. Keep them when they establish focus, context, or contrast.

**E. Syntactic uniformity.** Consecutive sentences with the same opening or structure; paragraphs that repeat the same alternation between explanation and conclusion. Do not introduce artificial variation just to diversify.

### Rhetorical patterns

**F. Rule of three and mechanical parallelism.** Recurring groups of three elements with the same structure and weight. Do not flag legitimate technical enumerations.

**G. Symmetrical contrast.** Recurrent "not only X but also Y", "it is not X, but Y", and equivalents. Check whether the contrast expresses a conceptual distinction or the statement could be direct.

Special case, the short corrective contrast **"X, not Y"**, which assigns a cause by dismissing another. Flag it even when it occurs only once, if:
- it oversimplifies, presenting as absolute a dependence that is partial or non-linear; or
- it explains nothing, asserting what drives X without saying how or how much.

Suggest stating the mechanism instead: how X depends on each factor and by how much; or removing the sentence when the following text already shows it. Keep it only when it marks a real distinction that the surrounding text explains. A style review cannot verify the technical claim, so ask the author to check whether the dismissed factor (Y) truly has no effect.

**H. Dashes and parenthetical insertions.** Excessive explanations or comments inserted within sentences. Check whether they can be integrated or moved to another sentence. Do not replace all of them automatically.

### Cohesion and progression

**I. Transitional adverbs and connectors.** Recurrent introductory expressions at the beginning of sentences and paragraphs. Check whether the relationship is necessary, whether it is already clear without the connector, and whether the same one is repeated.

**J. Redundant explanations.** The same idea in consecutive sentences, obvious consequences, reformulations, repeated definitions. Keep what is necessary for rigor or comprehension.

**K. Redundant concluding sentences.** Paragraph endings that only restate its content. Not every paragraph needs a conclusion.

**L. Generic introductions.** Sentences that announce a topic without information.

**M. Empty hedging and emphasis.** Expressions that weaken or announce a statement without adding precision. Keep those that express scientific uncertainty, experimental limitations, or conditions of validity.

**N. Artificial signposting.** Recurrent announcements of the structure or upcoming content. Keep those that really help navigation, such as the outline at the end of an introduction.

### Rhythm and readability

**O. Sentence length uniformity.** Sequences of sentences with very similar length and number of clauses. There is no universal ideal length.

**P. Information overload.** Too many independent ideas, definitions, or conditions in one sentence.

**Q. Unnecessary fragmentation.** Very short sentences that interrupt a relationship better expressed in one. Direct writing should not become a mechanical sequence of short sentences.

## 6. Diagnose

Do not modify any file, and do not provide a rewritten version of the whole text. Report only what deserves attention, recurring problems first. Number the findings so the user can choose which to apply. For each one:

1. Location (`file:line`, or the paragraph in pasted text) and original excerpt.
2. Pattern, with how many times it occurs when it is recurrent. Group repeated occurrences in one finding.
3. Why it impairs readability here.
4. Suggested improvement, when applicable.

There is no need to find problems in every category. When the text is adequate, say so.

## 7. Edit

1. If there was no diagnosis, do one first, internally, and use it to choose what to change.
2. Edit the file in place, sentence by sentence. Never recreate the whole file. Prefer local changes and keep the paragraph structure when it works.
3. Do not add explanations, conclusions, connectors, or information absent from the original, and do not remove technical content.
4. Preserve relationships of cause, consequence, condition, comparison, and contrast.
5. In LaTeX and Markdown, do not touch equations, `\cite`, `\ref`, `\label`, commands, code blocks, tables of numbers, or direct quotations.
6. When a correction depends on a technical fact you cannot confirm (as in criterion G), do not edit: list it as a question for the author.
7. Finish with a short summary: what changed per section (with before/after for the most significant changes) and what was left for the author to decide.

Adapt the intensity to the request. In a light revision, change only what clearly impairs reading. In a stylistic revision, also evaluate how patterns are distributed across the entire text.

Order of priority: (1) clarity and accuracy of meaning; (2) grammar; (3) redundancy; (4) unnecessary complexity; (5) repetitive patterns; (6) rhythm. Readability never takes precedence over scientific accuracy.

## 8. Never

- Attempt to determine whether the text was written by AI.
- Treat the criteria as a mandatory list of errors, or systematically eliminate a word or construction (all initial connectors, all nominalizations, all long sentences).
- Introduce synonyms merely to avoid repetition, or vocabulary more elaborate than the original.
- Add rhetorical formulas or symmetrical structures to improve the style.
- Change scientific claims to obtain simpler sentences.
