# Structure, navigation and layout (ch01–ch04)

Contents: [people](#people) · [structure](#structure) · [application patterns](#application-patterns) · [navigation](#navigation) · [layout](#layout) · [splitting content](#splitting-content)

## People

| People do this | So the interface must |
|---|---|
| Explore only when mistakes are free | offer undo, a predictable Back, no surprises |
| Want a result now | give a first success in seconds, before sign-up, tour or settings |
| Take the first option that looks right | use plain labels whose first guess is correct, and one clear call to action |
| Change their mind halfway | keep exits open, save partial work, allow resuming |
| Prefer to decide later | ask few questions up front, mark what is optional, give good defaults |
| Build by trial and error | show the result at once and keep it visible |
| Act by habit | make the same gesture do the same thing everywhere. Frequent confirmations become a reflex and protect nothing |
| Remember by position | keep controls in place |
| Leave things out as reminders | not close, sort or clean up on its own |
| Repeat operations | offer multi-select, bulk actions, shortcuts |
| Use only the keyboard | make everything reachable, with visible focus and logical order |

**How much freedom?** A guided flow suits rare, unfamiliar tasks. An open workspace suits skilled people. Most products are in the middle: easy to start, with room to go faster later.

## Structure

- **Categories** must not overlap and must hold everything, including future content. A "Miscellaneous" or "Others" group usually means the division is wrong.
- **Ordering**: alphabet (names), number (value, rank), time (feeds, history), location (distance), hierarchy (containers), category or facets (combined filters). Choose by how people *search*, not by how the database stores it.
- **Job of the screen**: overview, focus, make or do. Two jobs competing for one screen is a common cause of clutter.
- What is used often stays visible. What is rare (settings, help) can be hidden.

## Application patterns

| Situation | Pattern | Watch |
|---|---|---|
| Many items to find, plus visitors to engage | **Feature, Search, and Browse** | in task-centered products, search dominates |
| App with one main job | **Mobile Direct Access**: open on a useful result | ask for location only when it helps |
| Content that updates all the time | **Streams and Feeds**: newest first | in chat, newest at the bottom |
| Images, videos, files | **Media Browser**: grid plus single view | previous/next in the single view |
| Monitoring at a glance | **Dashboard**: one page, little scrolling | cut metrics that lead to no decision; gauges and 3D compare badly |
| Graphical editor | **Canvas Plus Palette** | creation gestures need testing |
| Long, branched and unfamiliar task | **Wizard**: 3 to 14 steps, always with Back and a map | first try to shrink the task to a short form; bad for experts |
| Preferences and profile | **Settings Editor**: guessable groups, current values visible | saves at once or with a button? follow the platform, and don't mix both on one screen **[extra]** |
| Conflicting needs (map or list, edit or preview) | **Alternative Views** | switching must keep selection, position and unsaved data |
| Comparing or doing several things at once | **Many Workspaces** | restore everything after closing |
| Help | **Help Systems** in layers: text on screen, tooltip, panel, tour, manual, support | on touch there is no hover |
| Topics across a lot of content | **Tags** | every tag is a link, and search reads it |

## Navigation

The best navigation is little navigation. Each jump costs loading and attention. The user must always know **where they are, where they can go and how to get back**.

**To shorten the path**: simplify the task; put frequent items on the first level, wherever they belong in the hierarchy; join steps on one page; only then split it.

| Model | Fits | Cost |
|---|---|---|
| Hub and Spoke | mobile, isolated tasks | always going back to the start |
| Fully Connected | websites | menu space |
| Multilevel | large sites | several jumps between subpages |
| Step by Step | checkout, wizard | little freedom |
| Pyramid (list plus previous/next) | galleries, chapters | – |
| Pan and Zoom | maps, timelines | needs a reset |
| Flat | editors | tools hard to find |

| Problem | Pattern | Avoid when |
|---|---|---|
| Newcomers don't know where to start | **Clear Entry Points**: a few doors, in their words | expert users |
| A page that is only an index | **Menu Page** | you need to explain or attract |
| Reading in sequence, with random entry | **Pyramid** | – |
| Impossible to continue without an answer | **Modal Panel**: 1 to 3 exits with verbs, plus Close | the question can wait: put it in the page |
| Sharing or returning to an exact state | **Deep Links**: filters, tab and position in the URL | don't include personal preferences |
| Restricted screen, 404, visitor from search | **Escape Hatch**: a labeled way out | never |
| Many pages in many categories | **Fat Menus** | can't be made accessible: use Sitemap Footer |
| The same, simpler and static | **Sitemap Footer**, up to half a window | huge site |
| Account, help, cart | **Sign-In Tools**, upper right | – |
| Position in a sequence | **Progress Indicator**: number and short title, completed steps clickable | hierarchy: use Breadcrumbs |
| Position in a hierarchy | **Breadcrumbs**: shows the place, not the history | there is only one level |
| Searching in a long document | **Annotated Scroll Bar** | – |
| A change of state disorients | **Animated Transition**, about 300 ms, only the part that changes | respect `prefers-reduced-motion` **[extra]** |

In a checkout or wizard, reduce the global menu: Back, Next and a way out are enough.

## Layout

Rank the content **before** drawing. At a glance the screen should answer: what matters, what belongs together, what do I do next?

- **Levers of importance**: size, position (top and left; the upper-right corner too), contrast, density, whitespace. A small item stands out when it is isolated.
- **Few focal points.** Each extra one weakens the others.
- **Grouping**: proximity first, then similarity and alignment. Boxes and lines come last; nested boxes are noise.
- **Flow**: the call to action comes after what must be read before deciding. Controls scattered around break the path.
- **Grid**: consistent margins and gutters.
- Never scroll text horizontally.

| Main content | Pattern |
|---|---|
| One document, item or task | **Center Stage**: at least twice the width of the side margins |
| Items of equal importance | **Grid of Equals**: one template, equal weight; highlight by color, not size |
| Any product with several screens | **Visual Framework**: the same colors, type, positions and spacing |

## Splitting content

First check that it is really too much: does everything need to exist? Then ask: **one at a time, or several together?**

| Pattern | Use | Avoid when |
|---|---|---|
| **Titled Sections** | everything fits and should be scanned. The default | – |
| **Module Tabs** | one at a time; fewer than 10; similar size; titles of 1 or 2 words | content must be compared; inside a form; the tabs need two rows |
| **Accordion** | several open, varied heights, order kept | most people need all of it open |
| **Collapsible Panels** | optional support for the main content | the content is essential: whoever doesn't see it never knows |
| **Movable Panels** | personal workspace, long use | occasional use |

- Selected tab: joined to its panel, not only another color.
- Accordion: allow several open, keep the state, use an arrow as a cue.
- If most people open the panel, leave it open.
- **Responsive Enabling** (visible but disabled until its turn) shows the whole path. **Progressive Disclosure** (appears when needed) keeps it simple. When something is disabled, the reason must be clear. (last sentence: **[extra]**)
