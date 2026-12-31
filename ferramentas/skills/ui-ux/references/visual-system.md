# Visual style and design system (ch05, ch11)

Appearance changes how much people trust the product. The order is: **first readable, then expressive.** And first the system, then the screen.

## Color

1. Dark text on light, or light on dark. **Turn the screen to grayscale**: does the hierarchy survive?
2. Never color alone. A state has color plus text, icon or shape.
3. **One or two saturated colors over a muted palette.** The saturated one is for what asks for action. If everything has the accent color, nothing stands out.
4. Avoid saturated blue and red together.
5. Mood: warm or cool hue, light or dark background, high or low contrast. Decide the feeling in words ("calm and trustworthy") and derive the choices.

Measurable contrast (WCAG AA): 4.5:1 for normal text, 3:1 for large text and for the borders and icons that identify a control. Calculate it, don't estimate by eye. **[extra]**

## Type

- One family for text. A second one only if clearly different, usually for headlines. Never two similar ones.
- Display type only in headlines, never in fields, buttons or paragraphs.
- Column of about 10 to 12 words. Left-aligned. Center only short pieces.
- No long text in capitals, or in small italics.
- The book uses 12 pt as the usual body size, 10 pt as the minimum. Points are not CSS pixels: on the web, start from 16 px (1rem), in relative units, so people can enlarge it. **[extra]**
- Check that `l`/`1` and `O`/`0` are distinguishable where codes appear. Use tabular figures in columns of numbers (figures: **[extra]**).

## Space and shape

- Space groups and separates before lines and boxes do. Open space is calm; tight space is urgent.
- The same shape suggests the same **function**: don't use button style on something that isn't one.
- One style of icon (weight, filled or outlined). With a text label whenever it fits.
- Texture and images never behind small text.
- Decorative images only where they don't compete with the task.

## Intensity by time of use

| Use | Style |
|---|---|
| All day (internal system, panel, editor) | quiet: low saturation, moderate sizes, density, no decoration |
| Occasional, public | more expressive, more space, more guidance |
| High-stress control | only the essential |

It must also work with the system's high contrast and with enlarged fonts.

## Design system

**Atoms → molecules → organisms → templates → pages.** Field and label are atoms; field with label, hint and error is a molecule; the header is an organism; the form layout is a template.

- **Style guide before components**: color, type, spacing, radius, icons.
- **Fix at the lowest level.** Bad contrast in a token is fixed in the token, not on 14 screens.
- **Reuse whole components.** Each copy "almost the same" is UX debt.
- The component library is a floor, not a ceiling: the default look is not a design decision.
- Name tokens by role (`--color-danger`), not by appearance (`--red`). **[extra]**

### Starting without a system **[extra]**

A small set is enough. Values are examples: adapt them to the brand and calculate the contrast.

```css
:root {
  --space-1: .25rem; --space-2: .5rem; --space-3: 1rem; --space-4: 1.5rem; --space-5: 2.5rem;
  --text-sm: .875rem; --text-md: 1rem; --text-lg: 1.25rem; --text-xl: 1.75rem;
  --surface: #fff; --surface-alt: #f4f5f7; --border: #767c89;
  --text: #1c2330; --text-muted: #565f70;
  --accent: #1f5fbf; --on-accent: #fff; --danger: #b3261e;
}
```

### Finding visual debt in the code **[extra]**

Look for loose values that repeat with small differences:

```bash
grep -rhoiE '#[0-9a-f]{3,8}\b' src | sort | uniq -c | sort -rn | head -30
grep -rhoE '(font-size|padding|margin|gap|border-radius): *[^;]+' src | sort | uniq -c | sort -rn | head -40
grep -rnE 'outline: *(none|0)|!important' src
```

Also: more than one component of button, modal or input; the same concept with different names ("Save", "Confirm", "Apply"); different spacing for the same relation.

**To consolidate**: list the variants and where they are used, choose the one that stays, create the token or component, replace one screen at a time and compare before and after. Close colors may be different on purpose (hover, disabled): check before merging them.
