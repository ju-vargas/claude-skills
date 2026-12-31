---
name: pre-commit-clean-code
description: "Clean code audit focused on removing unnecessary comments (redundant, obvious, historical, commented-out code), keeping only the essential ones. Works on three scopes: only the changed lines, the changed files (default), or the whole codebase / a given folder. Use ALWAYS before a commit, when the user says \"ready to commit\" or asks to wrap up a change, and whenever the user asks to clean up code or comments, with or without pending changes in git. Triggers: review before committing, run clean code, clean up the code, remove unnecessary comments, clean the whole project; in Portuguese: limpar o código, limpar comentários, remover comentários desnecessários, revisar antes do commit, vou commitar, só nos trechos alterados, no código todo, no projeto inteiro."
argument-hint: "[trechos|arquivos|tudo] [path]"
---

# Pre-Commit Clean Code Review

Skill for auditing and directly fixing code, before a commit or at any other time. **The main and most rigorously enforced focus of this skill is eliminating unnecessary comments** — this is the problem that motivated its creation, so weigh this criterion far more heavily than the others.

It edits comments directly, then presents a summary. Everything that is not a comment (naming, long functions, duplication) is only reported as a suggestion.

## Execution flow

### 1. Choose the scope

| Scope | When | What may be edited |
|---|---|---|
| **Changed lines** (`trechos`) | The user asks for only the changes, the diff, "só nos trechos alterados" | Only lines added or modified in the diff, plus comments that the change made wrong. New files count in full |
| **Changed files** (`arquivos`) | **Default** when git has pending changes and the user did not name a scope | The whole of each changed file |
| **Whole code** (`tudo`, or a path) | The user asks for all the code, the project, or names a folder/file | Every source file in the repository or path, changed or not |

A path combined with another scope narrows it (`trechos src/api` = only the changed lines inside `src/api`). State the scope in one line before editing. If the user did not name one and nothing is pending in git (or it is not a git repository), ask whether to run on the whole code or on a specific path.

**Changed lines / changed files.** List the changes with:

```bash
git status --porcelain -uall   # first column = staged, second = unstaged, ?? = new
git diff --staged -U0
git diff -U0
```

Note which files already have staged content: they matter in step 6. New files (`??`) do not appear in `git diff`; read them directly.

**Whole code.** List the files with `git ls-files -co --exclude-standard -- <path>` (or a file search outside git). Tell the user how many source files there are, then work folder by folder, finishing one before starting the next. If the work has to stop midway, say exactly which folders were done and which were not; never report the whole code as clean when part of it was not read. If there are uncommitted changes, warn that the cleanup will be mixed with them in the diff, and suggest committing them first.

In every scope, ignore what is not hand-written source: lockfiles, generated files, `dist/`, `build/`, `node_modules/`, `vendor/`, third-party code, unless the user asks to include them.

### 2. Read each file in full

Even when only the changed lines may be edited, read the whole file to understand context before deciding whether a comment is essential. A comment might look reasonable on its own, but be obviously redundant once you see the whole function.

### 3. Apply the clean code checklist (in this priority order)

#### 3.1 Comments — severe criterion (top priority)

Single decision rule: **if a competent developer understands the "what" and the "why" just from reading the code, the comment dies.** When in doubt, remove it. It's better to remove one mildly useful comment than to keep ten useless ones.

**ALWAYS remove:**
- Comments that paraphrase the code (`// increment the counter` above `counter++`).
- Comments that spell out the obvious step-by-step of a simple algorithm.
- Comments on every function/variable just to "document" it when the name is already self-explanatory.
- Commented-out code (dead code left as a comment) — that's litter, not documentation. Delete it, don't keep it "just in case" (that's what git history is for). **Exception:** if the block was never committed (new `??` files, uncommitted lines, or a folder without git), there is no history to recover it from. Trivial leftovers can go; for anything longer than a few lines, ask before deleting.
- Comments that describe language syntax (`// loop over the items`).
- Function-header comments that just repeat the function's name without adding anything.
- Comments redundant with the type/signature (e.g. `// returns a boolean` on a function `isValid(): boolean`).
- Generic `TODO`/`FIXME` with no owner, ticket, or actionable context. If it's a real, valid TODO, ask the user whether they want to keep it (with context) or turn it into an issue.
- **"Historical" comments** — any comment that describes what the code *used to be*, *used to do*, or how it was *changed*, instead of describing its current state. That's the job of `git log`/`git blame`, not the source file. Code and its comments should describe only the current reality of the system — never its evolution. Examples that must always be removed, no exceptions:
  - `// this used to be required, now it's optional`
  - `// removed the use of X here, see PR #123`
  - `// this used to have a different implementation`
  - `// previously we calculated this differently`
  - `// migrated from X to Y in 2024`
  - `// deprecated: old function replaced by Z` (if the old function no longer exists in the code, the comment serves no purpose at all)
  - Any comment with a past-tense verb about the code itself (was, used to, had, changed, migrated) is a strong signal of a historical comment — treat it as an automatic removal, not an ambiguous case.

**Keep (the only acceptable cases):**
- Explanation of the **"why"** when it isn't obvious from the code: a non-intuitive business decision, a workaround for a third-party/library bug, a legal/regulatory requirement.
- Warnings about non-obvious side effects or gotchas (`// don't swap the order: API X requires POST before GET because of caching`).
- Reference to a genuinely non-trivial algorithm (e.g. a brief explanation of a specific algorithm's implementation, with a link if it makes sense).
- License/copyright headers required by the project.
- Documentation comments of a public API that tools publish or linters require (godoc on exported names, docstrings, Doxygen, JSDoc/TSDoc). Trim the filler inside them, but don't delete them. On internal code, a doc comment that only repeats the name follows the general rule and is removed.
- Annotations that tools require (e.g. `// eslint-disable-next-line`, `# type: ignore`, `# noqa`, `//nolint`, `//go:build`, `//go:generate`, shebangs, encoding lines, compiler and HLS pragmas) — this isn't an "explanatory comment", it's a functional instruction.
- Decorative/separator comments (`// ================`, `// --- Helpers ---`) used sparingly to mark major sections of a file — keep these as-is, don't remove or flag them.

When a comment is kept, it should be short and to the point — no filler.

The items below (3.2 to 3.5) are **suggestions only**: report them, don't edit. If the user wants them applied, do it as a separate step after the comments (the `simplify` skill, if available, covers this kind of change).

#### 3.2 Naming
- Variable/function names should reveal intent. Flag names like `data`, `temp`, `flag`, `x`, `handleStuff`, `processData` with no context.
- Boolean names should read like a question (`isActive`, `hasPermission`).

#### 3.3 Functions
- Functions doing more than one thing (single-responsibility violation) — suggest what to extract.
- Functions that are too long (flag >40-50 lines as a candidate for splitting) or with too many parameters (>4) — suggest grouping into an object/struct.
- Excessive nesting (if inside if inside loop) — suggest early returns/guard clauses.

#### 3.4 Duplication
- Copy-pasted blocks of code within the scope — flag as an opportunity to extract a function/util.

#### 3.5 Other clean code signals
- Magic numbers without a named constant.
- Dead code (unused functions/imports).
- Generic error handling (empty `catch (e) {}`, `except: pass`) with no justification.
- Formatting/style inconsistency relative to the rest of the file.

### 4. Edit the files directly

Remove the unnecessary comments directly. Don't ask one by one: apply the rule and edit. Only stop to ask in a genuinely ambiguous case (e.g. a TODO that seems to carry important business context).

Don't rename, extract or restructure anything unless the user asks. When they do, search for every use first, and don't rename public symbols (exported functions, API fields, database columns, configuration keys) without confirming: code outside the repository may depend on them.

Use the available file-editing tools (don't recreate the file from scratch; edit the specific section).

### 5. Check that nothing broke

- Look at the diff of your own edits: apart from formatting, it should contain only comment lines or the comment part of a line.
- If the repo has a linter/formatter configured (eslint, prettier, black, ruff, gofmt, etc.), run it on the edited files only. In the changed-lines scope, never reformat the whole file: use a check-only mode, or a tool that formats just the changed lines (`git clang-format`, `darker`).
- Run the project's fast check (build, type check or unit tests) if there is one. If it can't be run, say so in the summary.

### 6. Final summary

Present a compact summary, per file, in this format:

```
Scope: changed files (2)

📄 src/utils/payment.ts
  - Removed 6 redundant/obvious comments
  - Kept 1 comment (workaround for bank API X bug)
  - Suggestion (not applied): rename `d` → `discountRate`

📄 src/components/Cart.tsx
  - Removed 3 historical comments
  - Suggestion (not applied): `handleCheckout` function is 78 lines, consider splitting into 2-3 smaller functions

Checks: eslint ok, tests ok
⚠ Stage again before committing: git add src/utils/payment.ts
```

For the whole-code scope with many files, summarize per folder and list only the files with something worth reading (kept comments, suggestions).

**Always include the staging warning** when an edited file already had staged content. The cleanup lives in the working tree, so committing without a new `git add` records the version *before* the cleanup. If the file also had unstaged changes that the user may want to keep out of the commit, recommend `git add -p <file>` instead.

Don't repeat the full diff — just the summary of what changed and what's left as a pending suggestion.

## Important notes

- Never change the code's functional logic while "cleaning" it — the goal is readability, not behavior. If you notice an actual bug during the review, report it separately, don't silently fix it mixed in with the cleanup.
- Don't run `git commit` or `git add` on your own — this skill only prepares the code. The user decides when to commit.
