# Mobile and touch (ch06)

A phone is another situation of use, not a smaller screen: one hand, sunlight, a slow connection, two minutes, interruptions.

## Method

1. **What do people need in this context?** "I need this now", "tell me if something happens", "let me pass the time", "what is near me?"
2. **Reduce to the essential**, without removing features from people who only have the phone: leave a path to everything.
3. **Use the device**: camera, location, voice, notifications, prefilled data.
4. **One column**, in order of importance.
5. **Optimize the common path**: remove typing first, then page loads, then taps. One long page beats several small ones that load.

## Rules

- **Useful content at the top**, within about the first 100 px. Logo, banner, tabs and title stacked before the content are the **layer cake**: cut or move them.
- **Targets**: 48 × 48 dp on Android, 44 × 44 pt on iOS, with space between. The visible icon can be smaller if the tappable area is not (**Generous Borders**).
- **Labels above** the fields. Buttons side by side only if they fit in every language.
- **Typing is the last resort**: choices, autocompletion, defaults, camera, numeric keyboard.
- **Resumable**: keep filled data, position and sign-in after an interruption.
- **No hover**: everything that appears with the mouse needs a tap or must be visible.
- **Strong contrast**: gray on gray disappears in the sun.

## Patterns

| Situation | Pattern | Watch |
|---|---|---|
| Most pages, text and forms | **Vertical Stack** | – |
| A few parallel full screens | **Filmstrip** (swipe) | show the dots; doesn't scale |
| Video, photo, map, reading | **Touch Tools**: tap to show, disappears after about 5 s | ignore accidental taps |
| Site with low-priority global links | **Bottom Navigation**: links at the end of the page | not the same as an app's tab bar |
| Lists with images | **Collections and Cards** | thumbnail plus text |
| Endless content | **Infinite List** | – |
| Slow content | **Loading Indicators** where it will appear | show what is ready |
| Phone, address, date, e-mail | **Richly Connected Apps**: `tel:`, map, calendar, `mailto:` | – |

## From desktop to phone

A synthesis of the patterns, not a table from the book.

| On desktop | On the phone |
|---|---|
| Two-Panel Selector | One-Window Drilldown, with previous/next |
| Fat Menu | one column, on its own screen |
| Tabs that don't fit | scroll with a visible cut, or a list |
| Side panel | below the content, or opened by a labeled button |
| Hover Tools | always visible, or on tapping the item |
| Table | the columns that decide, and the rest in the detail |
| Grid of Equals | one column, or two if the items are pictures |

A main menu with 3 to 5 destinations works better visible in a bar than hidden behind an icon. **[extra]**

## Checks in the code **[extra]**

- `<meta name="viewport" content="width=device-width, initial-scale=1">`, without `user-scalable=no` or `maximum-scale=1`.
- No fixed width larger than the screen; `min-width: 0` on flex and grid children that hold long text; images with `max-width: 100%`.
- No horizontal scrolling at 320–360 px, and nothing lost with text at 200%.
- Field text of at least 16 px, so iOS doesn't zoom on focus.
- `100vh` on a phone includes the browser bar: use `100dvh`.
- Fixed bars respect `env(safe-area-inset-*)` and don't cover the focused field or the button.
- Hover styles inside `@media (hover: hover)`.
