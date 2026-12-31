# Review guide

The order of the questions and the symptom tables combine the book's principles; they are not a procedure stated by the authors. The "in the code" clues are **[extra]**.

Contents: [procedure](#procedure) · [symptoms on the screen](#symptoms-on-the-screen) · [clues in the code](#clues-in-the-code) · [severity](#severity) · [report](#report) · [from diagnosis to refactoring](#from-diagnosis-to-refactoring)

## Procedure

Go through the main task as the user would, then answer. Stop to write a finding only when something harms the task.

1. **Goal**: what does the person want? Is this screen, step or field needed? (ch01)
2. **Job**: overview, focus, make or do? Or several competing? (ch02)
3. **Orientation**: do I know where I am, where I can go and how to leave? (ch03)
4. **Hierarchy**: where does the eye go first? Is that the most important thing? (ch04)
5. **Next step**: is there one obvious primary action, with a clear label? (ch08)
6. **Input**: what can be deleted, deduced, filled in or accepted in another format? (ch10)
7. **Feedback and recovery**: what happens while loading, on error, when empty, after success? Can I cancel and undo? (ch08, ch10)
8. **Access**: keyboard, focus, contrast, meaning without color, target size, narrow screen. (ch01, ch05, ch06)
9. **Consistency**: same thing, same place, same name, same component. (ch04, ch11)

A problem in items 1 to 3 makes many of the later ones irrelevant: say so instead of listing details of a screen that should change.

## Symptoms on the screen

| You see | Suspect | Direction |
|---|---|---|
| Two or more strong buttons | no clear next step | one primary, the rest quieter |
| Everything in bold, colored or in boxes | too many focal points | rank; reduce to 1 or 2 |
| "Others", "Miscellaneous", "General" | wrong grouping | regroup by how people search |
| People go back and forth between tabs | content to be compared | side by side, or sections |
| Many confirmations | reflex, no protection | undo; confirm only the irreversible |
| Sign-up before any value | newcomers leave | let them try first |
| Wizard for a small task | rigid for no reason | short form |
| Form split into tabs | hidden fields and errors | titled sections, or wizard |
| Carousel with important items | nobody finds them | list or grid |
| Cards for comparing attributes | no alignment between items | table |
| Collapsed panel that everybody opens | wrong default | open |
| Logo, banner, tabs, then content | layer cake | content first |
| Icons without text | guessing | label |
| Modal for something that can wait | interruption | field or notice in the page |
| Empty area with no explanation | is it an error, loading or empty? | distinct states |
| People repeat the same steps | missing bulk action | multi-select |

## Clues in the code

Search first, then confirm by reading: a match is a suspicion, not a finding.

| Clue | Possible problem |
|---|---|
| `onClick`/`@click` on `div` or `span` | no keyboard, no role |
| `outline: none` without `:focus-visible` | invisible focus |
| `placeholder` without `label` | the label disappears when typing |
| `alert(`, `confirm(` | generic interruption |
| `catch` that only logs | the person doesn't know it failed |
| `await` on submit without a pending state | double submission, silent wait |
| `.map(`/`v-for` without an empty case | blank screen |
| `disabled={...}` without an explanation nearby | dead end |
| Validation on each key | error while still typing |
| Error only as `border-color` or `color` | meaning only in color |
| `:hover` that reveals actions, without `:focus-within` | inaccessible on touch and keyboard |
| `width: NNNpx`, `overflow-x`, table without adaptation | breaks on a phone |
| Buttons with `Submit`, `OK`, `Confirm` | vague label |
| `defaultChecked` on marketing or data sharing | default against the person |
| State of filter, tab or page only in memory | lost on reload; can't be shared |
| Close colors and spacing repeated | visual debt |
| `<img>` without `alt`, icon button without a name | silent in a screen reader |

## Severity

| Level | Criterion |
|---|---|
| **High** | prevents or misleads: the task isn't completed, data is lost, an action is taken by mistake, part of the people can't use it |
| **Medium** | slows down: hesitation, rework, search, avoidable error |
| **Low** | polish: small inconsistency, style |

Weigh by frequency: a medium problem on the main path is worth more than a high one on a rare screen that nobody depends on. Most screens have one to three High findings: if nearly all are High, the scale stopped helping, so rank them again against the main task. Taste is not a finding. If you can't say what happens to the person, leave it out.

## Report

Up to about 7 findings, ordered by impact on the goal. If there are more, say how many and offer the rest. Group repetitions ("the same in 5 fields"). A good screen gets a short report.

```
Interface review: <screen>
Goal assumed: <who, what for>          Seen: <running at 1280 and 360 px | screenshot | code only>

Verdict: <one or two sentences: does it serve the goal? what is the main cause?>

1. [High] <problem in one sentence> · src/Checkout.vue:42
   What happens: <effect on the person>
   Change: <exact text, component, position or value>
   Pattern: <name> (ch08) · level: local | component | structure

Keep: <1 to 3 things that work>
Not checked: <what you could not see or run>
Suggested order: <what first, and why>
```

- **Every finding names the pattern or principle and its chapter**, even in a short report: it is what lets the reader look up the reasoning and reuse it on other screens. Without one that fits, name the source (`[extra]`, WCAG).
- "Change" is specific enough to be applied without asking again: not "improve the contrast", but "`--text-muted` from #9aa0aa to #565f70 (2.6:1 → 6.4:1 on white)". Give a contrast ratio only if you calculated it.
- For a structural change, add a small sketch in text and the alternative considered.
- Say **suspicion** when it depends on data you don't have ("if most people come from a phone…").
- End by asking which items to apply.

## From diagnosis to refactoring

Common routes. Those marked with ★ change the structure: propose before doing.

| From | To | Take care to |
|---|---|---|
| Long flat form | titled sections, optional fields hidden | keep `name`s, order of the data sent, validation |
| ★ Long and branched form | wizard with progress and Back | keep answers between steps; validate per step and at the end |
| ★ Short wizard | one page | check rules that depended on the order |
| ★ Tabs with content to compare | sections or columns | links and state that pointed to a tab |
| ★ Edit modal with many fields | page or side panel with its own URL | return to the same point of the list |
| Generic confirmation | undo, or specific confirmation | undo needs support in the backend (★) |
| ★ Cards for comparison | table on wide screens, short list on a phone | actions of each card |
| Vague button and message | verb + object; cause + way out | i18n keys in all languages, tests that search by text |
| Clickable `div` | `button` or `a` | default style, `type="button"`, propagation |
| Loose colors and spacing | tokens | intentional variants |
| Local copy of a component | shared component | differences that someone depends on |

Order: first what doesn't change behavior (tokens, semantics, texts), then components, then structure. After each stage the screen works and the tests pass.
