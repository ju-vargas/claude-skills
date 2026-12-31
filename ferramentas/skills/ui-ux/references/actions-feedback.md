# Actions, feedback and recovery (ch08)

Goal: the right action visible, a label that says what will happen, a preview when it matters, and a way to stop, undo and repeat.

## Where to put the action

| Situation | Pattern | Watch |
|---|---|---|
| 2 to 5 related actions | **Button Groups**, next to what they affect | don't mix actions on the item with actions on the whole app |
| Final step of a task | **Prominent "Done" Button**: looks like a button, contrast, right after the last item | specific verb |
| Actions for each item in a list | **Hover Tools**, with space reserved and no movement | on touch and keyboard they must appear another way |
| Many or complex actions | **Action Panel**, always visible, grouped by task | not for small screens |
| Complete set | menu | important actions should not live only there |
| Action that depends on the object | **Smart Menu Items**: "Delete 3 invoices" | disabled with nothing selected |
| Editing the object itself | direct manipulation: click, drag | offer a keyboard alternative |

A drop-down is for choosing a value, not for launching actions.

## Hierarchy and labels

- **One primary action per screen.** Secondary ones look quieter. Two buttons with equal weight means no next step.
- Position: at the end of the visual path, close to the last thing read or filled.
- Label = verb + object: "Send proposal", "Remove Ana". Avoid "OK", "Submit", "Yes/No", "Click here".
- What looks clickable is clickable, and what is clickable looks it.
- Icon alone only when it is universal (search, close). Even then it needs an accessible name. (accessible name: **[extra]**)
- The destructive action is not the primary one, and it does not sit beside the most used button. **[extra]**

## Waiting

| Time | What to show |
|---|---|
| up to 0.1 s | nothing: feels instant |
| 0.1 to 1 s | usually nothing. For an action that sends data, block a second click **[extra]** |
| over 1 s | **Spinner** (short or unknown) or **Loading Indicator** (long or measurable), where the result will appear |
| over about 2 s | the indicator plus **Cancel** |

- Show what is ready. Reserve the space of what is missing, so the page doesn't jump.
- A long wait says what is happening, how much is done and how much is left. The rest of the screen keeps working.
- Cancel takes effect at once and leaves no trace.
- When it ends, say so: success is feedback too.

## Prevent, undo, confirm

Choose by what can go wrong:

| The action is | Use |
|---|---|
| Reversible | do it and offer **Undo**. No question |
| Costly or hard to predict (print, publish, pay, bulk change) | **Preview**, with the commit in the preview and "Change" beside the data |
| Truly irreversible and rare | specific confirmation with three parts: the object, the consequence and buttons named by the action. "Delete order A-10? This can't be undone." → "Delete order" / "Keep" |
| Frequent | never confirm: it becomes a reflex |

The book prefers undo and preview to confirmation. The case of a rare, irreversible action is an **[extra]** for when neither is possible.

**To make undo possible**: soft delete, delay before executing, or a stack of actions with name, object and inverse operation. In editors, keep at least 10 to 12 levels, group by units people recognize, and leave out selection and scrolling. It is hard to add later, so decide in the architecture. If the code has no support for undo, propose it as a structural change and use a specific confirmation meanwhile.

## Speed for people who repeat

- Multi-select with bulk action before anything more elaborate.
- Shortcuts shown next to the command.
- **Command History** and **Macros** only for long, repeated sequences by experienced users.

## Checks in the code **[extra]**

- `<div onclick>` → `<button type="button">`. Navigation is `<a href>`.
- `confirm()` can't name its buttons: use the project's dialog. If you keep it, the text still says the object and the consequence.
- Icon button without a name → visible text or `aria-label`.
- Visible focus: no `outline: none` without a replacement.
- Tools shown by `:hover` also appear with `:focus-within`, and always on touch.
- Status that changes without focus → `role="status"`; urgent error → `role="alert"`.
- Dialog → `<dialog>` with `showModal()` or the project's component: focus goes in, stays, returns to the opener, and `Esc` closes it.
- Each request has the four outcomes in the code: loading, success, error with retry, empty.
