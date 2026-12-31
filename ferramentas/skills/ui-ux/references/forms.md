# Forms and input (ch10)

Nobody fills out a form for pleasure. Work in this order: **delete, deduce, default, forgive, explain, validate.** Improving a field that should not exist is wasted work.

## Decide field by field

1. **Is it needed now?** If nobody uses the answer, delete it. If it can wait, ask later.
2. **Can the system find out?** Postal code gives city and state; card number gives the brand; account, location, date and previous answers give the rest.
3. **Is there a likely answer?** Good Defaults. Not for sensitive topics (gender, citizenship), and never against the person's interest: marketing e-mail starts unchecked. If the choice matters, make people choose, because a filled field may go unread.
4. **Does the format vary?** Accept every reasonable format and normalize it.
5. **Does it need explaining?** Say why you ask and what the format is, before the error.

## Which input

The named patterns are from the book. The choice between basic controls is common practice. **[extra]**

| Answer | Control |
|---|---|
| Yes or no, immediate effect | switch |
| Yes or no, sent with the form | checkbox |
| One of a few options | radio buttons, all visible |
| One of many, known options | select, or a field with autocompletion if the list is long |
| Several of a short list | checkboxes |
| A set built from a long list | **List Builder**: source and destination, with search |
| Date, color, rich choice in little space | **Drop-down Chooser** |
| Format that varies (date, phone, card, search) | **Forgiving Format**: one field, interprets and shows back what it understood |
| Fixed, familiar format (security code) | **Structured Format**. Not for names, addresses or international phones |
| Rule or condition ("when X exceeds Y, notify Z") | **Fill-in-the-Blanks**. Hard to translate |
| Predictable text | **Autocompletion**: never accepts on its own, lets people type straight through |
| Password | **Password Strength Meter**, rules shown before, show/hide toggle |

Extra on passwords: allow pasting and password managers, prefer length to composition rules, use `autocomplete="new-password"` or `"current-password"`. **[extra]**

## Labels, hints and placeholders

| Element | Role |
|---|---|
| **Label** | always visible, above the field on small and responsive screens |
| **Input Hint** | format or reason, 1 or 2 sentences, beside or below, always visible or on focus with space reserved |
| **Input Prompt** (placeholder) | short instruction when there is no default. Disappears when typing, so it **never replaces the label** nor holds a rule needed later |

- Field width suggests the length of the answer.
- Mark required and optional the same way in every form. Marking all required is the most usable option; "(optional)" on the few exceptions also works.

## Structure

- One column, aligned left edges, label close to its field, natural order for the person who answers.
- Group in **titled sections**. Hide optional parts.
- Long: sections on one page. Long **and** branched or unfamiliar: Wizard with Progress Indicator. **Not tabs**: they hide fields and errors.
- Sign-up and checkout: Center Stage, few distractions, a visible way out. Let people try or buy before creating an account when possible.
- The submit button comes right after the last field, with a specific verb ("Create account", not "Submit").
- At the end, confirm success and say what happens next.
- Keep what was typed after an error, a reload or an expired session.

## Errors

1. **Prevent** with the right control, hint, default and forgiving format.
2. **Validate on leaving the field**, not on each key. Once there is an error, clear it as soon as the value becomes valid. (second sentence: **[extra]**)
3. **Message next to the field.** On a long form, also a summary at the top with links to the fields.
4. Red **plus** text or icon.
5. Short, specific, polite, with the way out: "The postal code has 8 digits; one is missing" instead of "Invalid field".
6. No modal and no separate page for errors.

**Disabled submit button**: the book accepts disabling it until the form is valid. In practice this can leave people without knowing what is missing. Prefer an enabled button that validates, focuses the first error and explains it. If you do disable it, show the unmet requirements. **[extra]**

## In the code **[extra]**

```html
<label for="cep">CEP</label>
<input id="cep" name="cep" inputmode="numeric" autocomplete="postal-code"
       aria-describedby="cep-hint cep-error" aria-invalid="true">
<p id="cep-hint">Preenche cidade e estado para você.</p>
<p id="cep-error">O CEP tem 8 dígitos; falta um.</p>
```

- `label` linked by `for`/`id`; radio and checkbox groups in `fieldset` with `legend`.
- The right `type`, `inputmode` and `autocomplete` give the right keyboard and automatic filling.
- `aria-invalid="true"` only while there is an error; the message linked by `aria-describedby`.
- `Enter` submits: use a real `form` with `button type="submit"`. Other buttons have `type="button"`.
- Block double submission while sending, and show that it is sending.
- Client validation helps the person. The server validates again.

## International

Names in one field when possible; address, phone and postal code without a fixed national format; dates and numbers in the local format; room for longer text and right-to-left languages.
