---
name: academic-writing-review
description: Diagnoses and improves academic writing by identifying repetitive stylistic patterns, unnecessary complexity, redundancy, and readability issues. Use when diagnosing or revising academic texts.
argument-hint: "[diagnose|revise] [text or file path]"
---

# Academic Writing Review

## Objective

This skill aims to improve the readability, clarity, and naturalness of academic texts by identifying and correcting excessively repetitive syntactic, rhetorical, and structural patterns.

The review should identify constructions that make the text predictable, artificially elaborate, redundant, or unnecessarily complex.

The objective is not to determine whether a text was written by artificial intelligence, but to recognize stylistic patterns that may impair writing quality, regardless of authorship.

The skill must preserve:
- The original meaning and author's intent.
- Technical and scientific accuracy.
- Field-specific terminology.
- The level of formality appropriate for academic writing.
- The author's voice and stylistic choices that do not impair readability.

## 2. General Principles

### 2.1. Contextual Evaluation

Do not treat isolated stylistic features as errors. Evaluate their frequency, distribution, and function throughout the text.

A construction should only be flagged when its repetition or inappropriate use produces:
- Unnecessary syntactic complexity.
- Redundancy.
- An artificial or excessively uniform rhythm.
- Predictable argumentative progression.
- Difficulty understanding the text.

Do not eliminate linguistic features simply because they appear in lists of characteristics frequently associated with AI-generated text.

### 2.2. Preference for Simplicity

Prefer direct and natural constructions whenever they preserve the original meaning.

Prioritize:
- Direct sentence structures, preferably subject + verb + object.
- Verbs instead of unnecessary nominalizations.
- Sentences with clear syntactic structures.
- Connectors used according to the logical relationship between ideas.
- Sentence division when information accumulates excessively.
- Precise technical vocabulary without unnecessary embellishment.

Avoid:
- Recurrent syntactic inversions.
- Excessive front-loading of adverbial modifiers.
- Connectors at the beginning of sentences when the relationship between ideas is already clear.
- Explanations that repeat previously presented information.
- Overly elaborate constructions used to express simple ideas.

### 2.3. Preservation of Academic Writing

Do not confuse simplicity with informality.

The review must maintain the formality, precision, and objectivity expected in scientific writing.

Do not eliminate:
- Terminological repetition necessary for precision.
- Connectors that establish important argumentative relationships.
- Passive constructions when appropriate to the context.
- Conventional nominalizations used in the field.
- Long sentences that clearly express complex technical relationships.

## 3. Diagnostic Criteria

Evaluate the following patterns throughout the text.

### 3.1. Syntactic Patterns

**A. Participial Clauses and Gerund Constructions**

Identify excessive use of reduced clauses that introduce consequences, explanations, or conclusions at the end of a sentence.

Example:

"The proposed method reduces computational complexity, improving overall performance and enabling faster processing."

Check whether the final clause adds relevant information or merely reformulates an obvious consequence.

Consider splitting the sentence or integrating the information into the main clause when this improves clarity.

Do not automatically flag gerund or participial constructions that express necessary temporal, causal, or technical relationships.

**B. Excessive Nominalization**

Identify unnecessary use of abstract nouns derived from verbs.

Example:

"The implementation of the algorithm enables the reduction of computational complexity."

Alternative:

"Implementing the algorithm reduces computational complexity."

Evaluate whether replacing the nominalization with a verb makes the sentence more direct without changing its meaning.

Do not eliminate conventional nominalizations or those required by scientific terminology.

**C. Excessive or Predictable Subordination**

Identify sentences that accumulate subordinate clauses, particularly relative clauses introduced by "which", "that", and equivalent constructions.

Example:

"The algorithm uses an iterative process, which updates the weights at each step, which allows the method to converge under specific conditions."

Check whether the information can be distributed across independent sentences.

Do not eliminate logical dependencies or conditions necessary for the accuracy of the statement.

**D. Syntactic Inversions and Front-Loading of Modifiers**

Identify recurrent front-loading of adverbial modifiers, introductory expressions, and subordinate clauses.

Example:

"To improve system performance, the proposed method modifies the equalization process."

Alternative:

"The proposed method modifies the equalization process to improve system performance."

Prefer direct sentence structures when they produce a more natural reading.

Do not consider front-loaded constructions inappropriate when they establish focus, context, or contrast.

**E. Syntactic Uniformity**

Identify sequences of sentences with excessively similar grammatical structures.

Look for:
- Repetition of the same subject–verb structure.
- Consecutive sentences with similar openings.
- Paragraphs built around predictable syntactic patterns.
- Sentences with very similar lengths.
- Recurrent introductory clauses.

Suggest variations when repetition impairs rhythm or readability.

Do not introduce artificial variation merely to diversify sentence structures.

### 3.2. Rhetorical Patterns

**F. Rule of Three and Mechanical Parallelism**

Identify recurring groups of three elements with similar grammatical structures and rhetorical weight.

Example:

"The method is efficient, reliable, and scalable."

Do not flag legitimate technical enumerations. Only evaluate groupings that appear artificial, redundant, or unnecessarily repeated throughout the text.

**G. Symmetrical Contrast Structures**

Identify recurrent use of constructions such as:
- "Not only... but also..."
- "Not just... but..."
- "Not merely... but..."
- "Rather than..."
- "It is not X, but Y."

Check whether the contrast is necessary to express a conceptual distinction or whether the statement could be presented more directly.

Do not eliminate contrasts that are important to the scientific argument.

Also identify the short corrective contrast "X, not Y" (e.g., "Resource usage follows the architecture, not the cycle limit."; "The sample collection is set by the estimation method, not by the hardware."). Unlike the other patterns, flag it even when it occurs only once, if:
- the contrast oversimplifies, presenting as absolute a dependence that is partial or non-linear; or
- it explains nothing, asserting what drives X without saying how or how much.

Suggest stating the mechanism instead: how X depends on each factor and by how much. Keep the contrast only when it marks a real distinction that the surrounding text explains. A style review cannot verify the technical claim, so when flagging, ask the author to check whether the dismissed factor (Y) truly has no effect.

**H. Em Dashes and Parenthetical Insertions**

Identify excessive use of em dashes to introduce explanations, qualifications, or comments within sentences.

Check whether the information can be integrated into the sentence or presented in a separate sentence.

Do not automatically replace all em dashes. Consider their function and the relevant editorial conventions.

### 3.3. Cohesion and Textual Progression

**I. Transitional Adverbs and Connectors**

Identify recurrent introductory expressions, especially at the beginning of sentences and paragraphs.

Examples:
- Furthermore
- Moreover
- Additionally
- Consequently
- Therefore
- Thus
- Hence
- Ultimately
- In this context
- In this regard
- As a result

Check whether:
- The connector expresses a necessary logical relationship.
- The relationship between ideas is already clear without it.
- The same connector appears repeatedly.
- Paragraphs systematically begin with introductory expressions.

Remove unnecessary connectors while preserving those that contribute to argumentative progression.

**J. Redundant Explanations and Overexplaining**

Identify explanations that repeat previously presented information or make explicit relationships that readers can already understand from the context.

Look for:
- Repetition of the same idea in consecutive sentences.
- Explanations of obvious consequences.
- Unnecessary reformulations of previous statements.
- Repeated definitions without a clear need.
- Explanations that do not contribute additional precision or context.

Preserve explanations that are necessary for scientific rigor or reader comprehension.

**K. Redundant Concluding Sentences**

Identify final sentences that merely summarize or restate the paragraph's content without adding a consequence, interpretation, or relevant transition.

Do not require every paragraph to have a concluding sentence.

**L. Generic Paragraph Introductions**

Identify sentences that generically announce a topic without presenting relevant information.

Example:

"It is important to understand that the proposed method has several advantages."

Prefer directly presenting the relevant information or argument.

**M. Excessive Hedging and Qualification**

Identify the accumulation of expressions that unnecessarily weaken or qualify a statement without adding meaningful precision.

Examples:
- "It is important to note that..."
- "It should be noted that..."
- "It is worth mentioning that..."
- "It is possible to observe that..."
- "It should be emphasized that..."

Preserve qualifications that express scientific uncertainty, experimental limitations, or conditions of validity.

**N. Artificial Signposting**

Identify recurrent announcements of the document's structure or upcoming content.

Examples:
- "In the following section, we will discuss..."
- "The next step consists of..."
- "As previously mentioned..."
- "It is worth discussing..."

Evaluate whether the announcement is necessary to guide the reader or whether the content can be presented directly.

### 3.4. Rhythm and Readability

**O. Sentence Length Uniformity**

Identify sequences of sentences with very similar lengths and limited rhythmic variation.

Consider:
- Sentence length.
- Number of clauses per sentence.
- Distribution of short and long sentences.
- Repetition of syntactic structures.

Do not establish a universal ideal sentence length. The complexity of the scientific content should determine the appropriate length.

**P. Information Overload**

Identify sentences that present too many independent ideas, definitions, conditions, or consequences within a single sentence.

Evaluate whether splitting the sentence improves comprehension without fragmenting important conceptual relationships.

**Q. Unnecessary Fragmentation**

Identify excessively short sentences that interrupt logical relationships that could be expressed more naturally within a single sentence.

The preference for direct sentences should not result in a mechanical sequence of short sentences.

## 4. Diagnostic Mode

When the user requests a diagnosis, do not modify or rewrite the original text.

Analyze the text according to the criteria in Section 3 and report only problems that genuinely deserve attention.

For each relevant occurrence, provide:

1. Original excerpt.
2. Identified pattern.
3. Explanation of why the construction may impair readability.
4. Suggested improvement, when applicable.

Prioritize recurring problems over isolated occurrences.

There is no need to identify problems in every category.

When the text is adequate, state that no relevant patterns requiring changes were identified.

## 5. Revision Mode

When the user requests a revision, propose changes directly to the text.

Follow these rules:

1. Preserve all technical and scientific content.
2. Maintain terminology, references, citations, and equations.
3. Prefer local changes instead of complete rewrites.
4. Preserve the original paragraph structure whenever it works adequately.
5. Correct repetitive patterns identified during diagnosis.
6. Do not replace words merely to avoid repetition.
7. Do not introduce unnecessary connectors or transitional expressions.
8. Do not add explanations, conclusions, or information absent from the original.
9. Do not alter the degree of certainty of statements.
10. Preserve relationships of cause, consequence, condition, comparison, and contrast.

Whenever possible, maintain the original sentence structure and modify only the elements responsible for a lack of clarity or naturalness.

## 6. Restrictions

Never:
- Attempt to determine whether the text was written by AI.
- Treat the criteria as a mandatory list of errors.
- Systematically eliminate specific words or constructions.
- Replace all long sentences with short ones.
- Eliminate all sentence-initial connectors.
- Replace all nominalizations with verbs.
- Introduce synonyms merely to avoid repetition.
- Use more elaborate vocabulary than the original.
- Add rhetorical formulas or symmetrical structures to artificially improve the style.
- Change scientific claims to obtain simpler syntactic constructions.

## 7. Revision Priorities

When revising a text, follow this order of priority:

1. Clarity and accuracy of meaning.
2. Grammatical and syntactic correctness.
3. Elimination of redundancies.
4. Simplification of unnecessarily complex constructions.
5. Reduction of repetitive syntactic and rhetorical patterns.
6. Improvement of rhythm and fluency.

Readability must never take precedence over scientific accuracy.

## 8. General Behavior

Adapt the intensity of the revision to the user's request.

If the user requests a light revision, preserve the original construction even more carefully.

If the user requests a stylistic revision, also evaluate the distribution of patterns across paragraphs and throughout the entire text.

If the user requests only a diagnosis, do not provide a rewritten version as a replacement for the original.

If the user provides specific writing preferences, follow them even when they differ from the general recommendations of this skill.
