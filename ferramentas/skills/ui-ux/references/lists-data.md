# Lists, tables, dashboards and interactive data (ch02, ch07, ch09)

## Lists: first the use, then the format

What do people do here: get an overview, browse one by one, look for a specific item, sort and filter, or reorganize? How many items are there today and in a year? Do they have an image? An order? Do they change on their own?

**1. Where do details open?**

| Pattern | Use | Weak point |
|---|---|---|
| **Two-Panel Selector** | wide screen, fast browsing; the list stays visible | one item at a time |
| **One-Window Drilldown** | small screen, or content that needs all the space | back-and-forth: add previous/next and more data per row |
| **List Inlay** | comparing items; medium-sized details | many open ones hide the list |

**2. How does the item look?**

| Pattern | Use | Weak point |
|---|---|---|
| Rows or table | text, comparison of attributes, many items | – |
| **Cards** | mixed content with the same actions | poor for comparing and for dense overview |
| **Thumbnail Grid** | recognized by the picture | poor when text identifies the item |
| **Carousel** | casual browsing in little height; up to 10 visible | poor for finding something. If people race through it, switch to a list with search |

If people compare numbers or attributes, use a table, not cards. Test cards with the longest and the shortest content.

**3. What if it is long?**

| Situation | Use |
|---|---|
| The answer is likely on the first page; position matters | **Pagination** with total and current page |
| Endless, casual reading | **Infinite List**. "Load more" keeps the footer reachable (footer: **[extra]**) |
| Sorted, with a known target | **Jump to Item** (typing) or **Alpha/Numeric Scroller** |
| Any long list | search and filters; best results first |

**4. Are there groups?** One level: Titled Sections. Few groups: Accordion. More levels: tree. Grouping can get in the way: someone who doesn't know the category finds things faster in one ordered list.

**Create in place**: **New-Item Row** in the first or last row, with defaults.

**Selection and bulk actions**: visible checkboxes, count of selected, actions near the selection.

## Tables **[extra], except sorting**

- Let people sort (ch09). Show the current column and direction.
- Numbers aligned right with the same decimals; text aligned left. Units in the header.
- Fixed header when it scrolls. On a phone: keep the 2 or 3 columns that decide, move the rest to the detail.
- Real `<table>` with `<th scope>`; `aria-sort` on the sorted column.
- State in color also in text.

## Empty, loading and error

- **Nothing yet**: say what will appear here and offer the first action.
- **No results**: say which filters are active and offer to clear them.
- **Error**: say what failed, keep the filters, offer to try again.
- These three are different messages. (the separation: **[extra]**)

## Dashboards

1. List the decisions the person makes with the screen. A metric that changes no decision goes out.
2. One page, little scrolling. Order by importance, not by data source.
3. Titled Sections. Tabs only if nothing needs to be compared.
4. Every number has something to compare it with: target, previous period, limit. **[extra]**
5. Lines and bars before gauges, pies and 3D.
6. Details on demand: Datatips and drilldown.
7. Say when the data was updated. **[extra]**

## Exploring data

| People want to | Pattern |
|---|---|
| read an exact value | **Datatips**, or a fixed panel that covers nothing |
| follow one series among many | **Data Spotlight**: highlight one, dim the rest |
| narrow by attributes | **Dynamic Queries**: controls beside it, immediate result |
| see the same points in another view | **Data Brushing** |
| compare different measures over the same time | **Multi-Y Graph**: stacked, one x-axis |
| compare the same picture across conditions | **Small Multiples**: same scale in all |

- Filter controls: one value → slider; range → double slider; one of several → radio or select with "All"; any subset → checkboxes; exact → text field.
- Show active filters, let each one be removed, keep them in the URL.
- Highlighting can be better than hiding, because the context stays.
- No meaning only on hover: touch, keyboard and print don't have it.
- What needs attention first uses color, size or position, never only the number in the middle of others.

For the choice of the chart itself, use `ferramentas:analise-dados-figuras`. This file is about the interface around it.
