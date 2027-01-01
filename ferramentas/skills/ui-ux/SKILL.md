---
name: ui-ux
description: "Creates, reviews, fixes and refactors real user interfaces (web, desktop, mobile). Use when building a screen, page, form, dashboard, list, menu or flow, or when an existing interface should be reviewed, fixed or improved, even if the user only says it is confusing, ugly or hard to use. In Portuguese: criar tela, página, formulário, dashboard; revisar, corrigir, melhorar ou refatorar a UI, o UX, o layout, a navegação ou a usabilidade; a tela está confusa, feia ou poluída. Works on code (HTML, CSS, React, Vue...), a running app or a screenshot. A review only reports; files are edited when the user asks to create, fix or apply. To study the book use livros:designing-interfaces; for charts use ferramentas:analise-dados-figuras."
argument-hint: "[criar|revisar|corrigir] [screen, file, URL or screenshot]"
---

# UI/UX: create, review, fix

Based on *Designing Interfaces*, 3rd ed. (Tidwell, Brewer, Valencia; O'Reilly, 2020). Chapters are cited as `ch04`. Pattern names stay in English, because that is how people look them up. What does not come from the book is marked **[extra]**.

The idea behind every step: an interface is a means to someone's goal. Structure comes before navigation, navigation before layout, layout before style. A problem in one layer is not solved by polishing the next one.

Answer in the user's language. Write interface text in the language the product already uses.

## 1. Choose the mode

The verb in the request decides whether files may be edited.

| Mode | The user says | Edits files? |
|---|---|---|
| **Create** (`criar`) | build, create, design a screen; criar, montar, fazer uma tela | Yes |
| **Review** (`revisar`) | review, evaluate, what do you think, suggest improvements; revisar, avaliar, sugerir melhorias | **No.** Report and ask what to apply |
| **Fix** (`corrigir`) | fix, improve, refactor, apply; corrigir, melhorar, refatorar, aplicar | Yes, within the limits of section 5 |

- Unclear request about an existing interface ("this screen is confusing"): review first, then ask what to apply.
- Only a screenshot or a URL, no code: review. If a fix is asked, describe it precisely or deliver the snippet.
- A new screen inside an existing product is **Create**, and it follows the product's conventions.

**Match the size of the answer to the request.** "Which is better here, tabs or accordion?" gets the pattern, the reason, the main risk and the condition that would change the choice, in a few lines. One button gets fixed, not a whole-screen audit.

## 2. Understand before drawing

1. **Goal.** What is the person trying to get done? Ask why until the answer is no longer about the interface: "fill in the form" is never the goal. If the goal can be reached without the screen, field or step, say so. (ch01)
2. **People.** First-time, occasional or all-day users? This sets density, how much guidance to give and how many shortcuts to offer. (ch01)
3. **Project.** Find out before writing code:
   - framework, component library, styling method and icon set already in use
   - design tokens or theme, and two or three neighboring screens
   - rules in `CLAUDE.md`, `CONTRIBUTING.md` or a style guide
   - i18n: are texts in the code or in translation files?

Infer the goal and the people from the code, routes, texts and README, and **state the assumptions in one or two lines**. Ask only when a wrong guess would change the structure of the screen.

Precedence when rules conflict: the user's request, then the project's conventions, then the platform guidelines, then this skill. If a project convention is itself the problem, report it as one finding about the system, and don't diverge from it on a single screen.

## 3. Read the references that apply

Read only what the screen needs, before deciding on patterns.

| The screen has | Read |
|---|---|
| A new structure or flow, menus, tabs, sections, modals, wizard, settings | [references/structure-navigation-layout.md](references/structure-navigation-layout.md) |
| Fields, validation, search box, sign-up, checkout | [references/forms.md](references/forms.md) |
| Buttons, commands, delete, loading, undo, confirmation | [references/actions-feedback.md](references/actions-feedback.md) |
| Lists, cards, tables, filters, dashboards, interactive data | [references/lists-data.md](references/lists-data.md) |
| Use on phones or touch | [references/mobile.md](references/mobile.md) |
| Color, type, spacing, icons, tokens, components | [references/visual-system.md](references/visual-system.md) |
| **Review or Fix mode, always** | [references/review-guide.md](references/review-guide.md) |

## 4. Create

Decide in this order. Each decision limits the next.

1. **Job of the screen**: *overview* (a set of things), *focus* (one thing), *make* (tools to create) or *do* (one task). One main job per screen. (ch02)
2. **Content**: list what must be there, rank it, cut what does not serve the goal. Group it in categories that don't overlap and leave nothing out.
3. **Navigation**: where the user comes from, where they go next, how they leave. Bring steps together: aim for 80% of the use on one page. (ch03)
4. **Layout**: what the eye should hit first, second and third. Choose the pattern for the main area, then for the secondary content. (ch04)
5. **Actions**: one primary action, with a specific verb, where the task ends. (ch08)
6. **States**: design all of them, not only the full one: loading, empty, error, success, no permission, one item, too many items, very long text. **[extra]**
7. **Style**: from the project's tokens. With no project style, define a small set first (colors, type scale, spacing) and build from it. (ch05, ch11)

For a new screen or flow, write the decision down in a few lines before the code: job, main pattern, primary action, and the alternative you rejected with its reason. If the structure is a real bet (a wizard or a single page, a new navigation), show it and wait for an answer before writing a lot of code. For an ordinary screen, go ahead.

In the code:

- Reuse existing components whole. A new variant is worth it only when the need is really different: small divergences build up as UX debt. (ch11)
- Use native elements (`button`, `a`, `label`, `fieldset`, `dialog`, `details`) before recreating them. Everything must work by keyboard. (ch01; native elements: **[extra]**)
- Use realistic content, including the longest and the shortest case. Never invent testimonials, numbers or claims that the user could publish by accident: mark placeholders as placeholders.
- Avoid the generic look: a hero with a gradient, three equal cards with icons, everything centered. Let the content and the goal define the layout. **[extra]**

## 5. Review and fix

**Review.** Follow the procedure and the report format in [references/review-guide.md](references/review-guide.md). In short:

- See the screen working if possible (section 6), and read the code behind it.
- Go from structure to detail: goal, job, orientation, hierarchy, next step, input, feedback and recovery, access, consistency.
- Report the few problems that most hurt the goal. Each one has its location, what happens to the user, the pattern and the **concrete change**.
- Say what works and must be kept, so that a later fix doesn't destroy it.
- Edit nothing. End by asking which items to apply.

**Fix.** Do the diagnosis first, even if short: fixing only what was named may leave the cause in place. Then separate the changes:

| Level | Examples | What to do |
|---|---|---|
| **Local** | label, contrast, target size, message, order of buttons, focus, spacing | Apply |
| **Component** | shared button, input, modal, token | Apply if the request covers it. List the other screens affected. Fix at the lowest level that contains the problem (ch11) |
| **Structure** | form to wizard, tabs to sections, modal to page, new navigation, removing a field or feature | **Propose and wait**, unless the user asked for exactly that. It changes what people have learned and may touch the backend |

Rules while editing:

- **Preserve behavior**: handlers, validation rules, routes, field `name`s, data sent, i18n keys, analytics events, test selectors (`data-testid`, ids used in tests) and existing `aria-*`. If one has to change, say so and update who uses it.
- Keep things where people expect them. Moving a familiar control has a cost, so do it only when the gain is clear. (ch01, Spatial Memory)
- Never loosen an existing test so that it passes. If the project tests its interface, cover the new behavior in new tests.
- Small steps: one kind of change at a time, with the interface working between them.
- Don't redesign what was not asked for. Report it at the end, as a suggestion.
- If the files have uncommitted work, don't mix in reformatting.

## 6. Check on the screen

Reading the code does not show overlap, cut text or what stands out. When the project can run, or the page is a file that opens in a browser:

1. Look at a wide screen (about 1280 px) and a phone (about 360 px), using the browser tool available in the session, the project's own (Playwright, Cypress, Storybook) or headless Chrome.
2. **Confirm the real width** (`window.innerWidth`). Headless Chrome does not go below about 500 px: with `--window-size=360,700` the page is laid out at 500 and the image can come out cut, which looks like a layout bug. Use device emulation, or a temporary page outside the project that loads the screen in a 360 px `iframe`.
3. Go through the main task: by keyboard only, with wrong input, with an empty list and with long text.
4. Do the squint test: with the screenshot blurred or in grayscale, does the most important thing still stand out? (ch05 for grayscale)
5. Run the project's lint, type check and tests.

If you could not see the screen, **say that the work was done from the code only** and what remains to be checked. Never describe a visual result you did not see.

## 7. Final answer

- **Create**: what was built and where, the assumptions, the main pattern and why, states covered, what was checked and how, open decisions.
- **Review**: the format in the review guide.
- **Fix**: problem, change and `file:line`, in order of impact. Then what was preserved, what was only proposed, and the checks.

## When to consult the book

Use `livros:designing-interfaces` only when the references here don't settle the question: a pattern they don't describe, two patterns that still tie after the tiebreakers below, or the user asking for the reason or the source. Not by default.

Invoke the skill by name, find the pattern or topic in its index, read only that chapter, then come back and cite it (`ch07`). Precedence stays as in section 2, with the book last. If it is not installed, go on without it, say what is still in doubt, and don't cite chapters from memory.

## Tiebreakers

- Convention beats originality, unless originality is the product.
- Visible beats hidden for important actions. Hide what is rare.
- Preventing beats warning. Undo beats confirmation.
- Stable positions beat clever rearranging.
- Removing beats organizing. Organizing beats decorating.
- Two good options and no data: choose the simpler one, and say what a quick test with 3 to 5 users should observe. (test with users: ch10; the number: **[extra]**)

## Limits

- The book covers screen-based interfaces. It leaves out voice, chatbots, AR/VR and TV.
- Its examples are from 2019 or earlier. For numbers tied to a platform (touch target, contrast), check the current guideline when the decision depends on it.
- A review by patterns finds likely problems. It does not replace watching people use the product, nor a full accessibility audit.
