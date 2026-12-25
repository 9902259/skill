# Rule groups

Three kinds of rule need extra care. This file only sorts them, in a few words each. The full rule and its sources are in the place named; if the wording ever differs, that place wins. When you add or change a rule there, update its line here.

A rule that isn't listed here hasn't been sorted yet. Don't assume it's Apple's: go by its source link, or check the live page.

## 1. The repo owner chose

The owner asked for these, or picked one side where Apple's pages differ. Follow them, and don't reopen them in a review. When you explain one, say it's this skill's choice.

| Rule | What Apple says | Full rule |
|---|---|---|
| Always use SwiftUI for native code. | Apple also supports UIKit and AppKit. | `SKILL.md`, rule 13 |
| Keep Apple's system colors. If one falls short on contrast, rely on its Increase Contrast version. | The Accessibility page allows this. The Dark Mode page asks for 4.5:1 with no exception. | `foundations.md`, sections 3 and 7 |
| Unsaved changes in a sheet: block the swipe and confirm on Cancel, in SwiftUI only. | The Sheets page prefers confirming when people swipe. | `components.md`, section 6 |
| Reserve the `ellipsis` symbol for the system overflow menu on iPhone Duo only. Elsewhere, a More menu uses it. | The iPhone Duo page reserves it. The Toolbars and Icons pages use it for More. | `platforms.md`, section 3 |

## 2. Agents found, but Apple doesn't say

Useful advice with **no Apple reference found**. Apply it, but never present it as Apple's rule or cite an Apple page for it.

| Advice | Where it comes from | Full rule |
|---|---|---|
| Add a Next or Done button above iPhone number keypads. | An agent's design test; still needs a check on a device | `components.md`, section 10 |
| Explicit button styles when a list row has two buttons. | A review of this skill's test runs; still needs a check on a device | `components.md`, section 9 |
| No Save button in a Mac Settings window. | An agent's design test | `platforms.md`, section 5 |
| 3:1 contrast for icons and control edges. | Web standard (WCAG 2.2) | `foundations.md`, section 3 |
| Aim above the minimum contrast for body text and small bold labels. | This skill | `foundations.md`, section 3 |
| Layout margins of about 16 pt and 20 pt on iPhone. | This skill | `foundations.md`, section 4 |
| An appearance switch for a strong reason, such as media editing. | This skill | `foundations.md`, section 7 |
| Title case for tab labels and navigation titles. | This skill | `foundations.md`, section 9 |
| Text can grow 30-50% when translated. | This skill | `foundations.md`, section 9 |

## 3. Apple says, but agents often miss

These are Apple's rules. Reviews of this skill, or of designs made with it, found them missing or wrong. Check each one that applies.

| Rule | Full rule |
|---|---|
| **Mac Settings window:** dim minimize and maximize, and don't repeat systemwide settings. With several panes, reopen the last one and title the window after it. | `platforms.md`, section 5 |
| **"…" in titles:** Mac push buttons that open another window, view or app, and menu items that need more information. | `components.md`, sections 5 and 7 |
| **Red delete button:** not in an alert when people chose to delete, but yes in an action sheet. | `components.md`, section 8 |
| **Unavailable menu items:** hide them in context menus, dim them in regular menus. | `components.md`, section 7 |
| **Context menus:** no keyboard shortcuts, and every action is in the main interface too. | `components.md`, section 7 |
| **Menu icons:** use them sparingly, and give every item in a group an icon or none. | `components.md`, section 7 |
| **Edit in a toolbar:** write the word, on iPhone Duo too. The `pencil` symbol means Rename. | `components.md`, section 3; `platforms.md`, section 3 |
| **Prominent buttons:** only one in a toolbar, and at most two in a view. | `SKILL.md`, rule 5 |
| **Space around borderless buttons:** measure it from the visible edges, not the tap area. | `foundations.md`, section 4 |
| **Largest text sizes:** consider stacking rows, with the text above secondary items such as a second button. | `components.md`, section 9 |
| **iPad navigation:** consider a tab bar first. | `platforms.md`, section 4 |
| **Sidebar:** don't hide it by default. Starting with a tab bar on iPad is fine. | `components.md`, section 12 |
| **Split view:** keep the selection highlighted in every pane that leads to the detail. | `components.md`, section 1 |
| **iPhone Duo, closed in landscape:** a split arrangement shows only its primary view. | `platforms.md`, section 3 |
| **Overflow menu:** iPad and Mac add one by themselves, so don't add your own. | `components.md`, section 3 |
| **Done in a sheet:** never the only button. Pair it with Cancel or Back. | `components.md`, section 6 |
| **Tab bar:** keep it visible. Only a modal view may cover it. | `components.md`, section 2 |
| **Switches on iPhone and iPad:** only in a list row. Elsewhere, use a button that toggles. | `components.md`, section 10 |
| **Switches in a Mac grouped form:** consider a mini switch for a setting in a single row. | `components.md`, section 10 |
| **Appearance setting:** don't add your own light and dark switch. | `foundations.md`, section 7 |
