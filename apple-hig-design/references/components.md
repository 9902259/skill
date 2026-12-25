# Components

Component rules in the Liquid Glass era. Each section: what it's for, the rules, the API. Fetch the live HIG page (append `.md`) when a detail is decisive; the sheets page changed March 2026 and the search page June 2026.

## Contents
1. Navigation structure (stacks, split views, choosing a pattern)
2. Tab bars
3. Toolbars and navigation bars
4. Search
5. Buttons
6. Sheets
7. Popovers, menus, context menus
8. Alerts, action sheets, confirmation dialogs
9. Lists, tables, collections, forms
10. Controls (toggles, pickers, sliders, segmented controls, steppers, text fields)
11. Progress, loading and empty states
12. Sidebars and inspectors
13. App icons

## 1. Navigation structure

Pick the pattern from the information architecture:
- **Hierarchical** (drill-down): `NavigationStack` with push. Back button returns. Use for content trees (Settings, Mail folders → messages).
- **Flat** (peer sections): tab bar on iPhone; on iPad, consider a tab bar first, which can turn into a sidebar (`.sidebarAdaptable`; see platforms.md, section 4); sidebar on Mac.
- **Content-driven / experience**: games, media, books, where content defines navigation.
- **Multi-column**: `NavigationSplitView` (sidebar → content → detail) for iPad and Mac; collapses to a stack in compact width.

Rules:
- Make the current location obvious (titles, selected tab/sidebar row). In a split view, keep the current selection highlighted in every pane that leads to the detail, not only in the last one ([Split views](https://developer.apple.com/design/human-interface-guidelines/split-views)).
- Keep navigation predictable; don't hide the path back. Use the standard Back button (chevron, no "Back" text label you invent) and edge swipe.
- Use modality (sheets, full-screen covers) only for self-contained tasks, not for navigation between sections.
- Preserve state when people switch tabs or sections.

## 2. Tab bars

For navigating between top-level sections. Not for actions.

Rules:
- Tabs navigate; never use a tab to trigger an action (put "Add/Compose" in a toolbar or content). The one exception-like pattern is a dedicated **search tab** (`Tab(role: .search)`) which is navigation to search.
- Keep the tab bar visible when people navigate to different sections. The only exception Apple gives is a modal view that covers the tab bar, because a modal is temporary and self-contained. Don't remove, disable or hide tabs; if a section is empty, explain why inside it ([Tab bars](https://developer.apple.com/design/human-interface-guidelines/tab-bars)).
- Use as few tabs as needed; on iPhone, aim for five or fewer and avoid the "More" overflow tab. How many fit depends on the device and orientation ([Tab bars](https://developer.apple.com/design/human-interface-guidelines/tab-bars)); in UIKit, six or more tabs show as four plus More ([UITabBarController](https://developer.apple.com/documentation/uikit/uitabbarcontroller)). iPadOS: keep default tabs to five or fewer and let people customize via sidebar.
- Labels: short, ideally one word, title case. Icons: SF Symbols, filled variants, consistent visual weight.
- Badges only for important, actionable information (counts of new items needing attention), sparingly.
- iOS 26+: the tab bar floats on Liquid Glass above content, can minimize on scroll (`.tabBarMinimizeBehavior(.onScrollDown)`), and can host a **bottom accessory** (e.g. now-playing mini player) via `tabViewBottomAccessory`. A search tab can look like the other tabs, or appear as a separate button at the trailing end ([Search fields](https://developer.apple.com/design/human-interface-guidelines/search-fields)).
- iPadOS: tab bar sits near the top; can convert to a sidebar (`.tabViewStyle(.sidebarAdaptable)`); sections and customization supported.
- macOS: generally use a sidebar or a toolbar segmented control instead of a tab bar; `TabView` on macOS renders differently.
- visionOS: vertical tab bar (ornament) on the leading side. watchOS: vertical page-style tabs (`.verticalPage`). tvOS: tab bar at top.
- Don't add custom backgrounds or colors to the tab bar.

```swift
TabView {
    Tab("Today", systemImage: "checkmark.circle") { TodayView() }
    Tab("History", systemImage: "calendar") { HistoryView() }
    Tab("Insights", systemImage: "chart.bar") { InsightsView() }
    Tab(role: .search) { SearchView() }
}
.tabBarMinimizeBehavior(.onScrollDown)
```

## 3. Toolbars and navigation bars

For actions relevant to the current view, plus title and back navigation.

Rules:
- Show only the most important actions; move secondary ones into a More (`ellipsis`) menu ([Toolbars](https://developer.apple.com/design/human-interface-guidelines/toolbars), [Icons](https://developer.apple.com/design/human-interface-guidelines/icons)). Avoid overcrowding: at most about three groups of items per bar.
- iPadOS and macOS add an overflow menu automatically when items no longer fit. Don't add an overflow menu manually, and avoid layouts that overflow by default ([Toolbars](https://developer.apple.com/design/human-interface-guidelines/toolbars)).
- iPhone Duo is different: use the system overflow menu, reserve `ellipsis` for it, and give any other menu a distinct symbol ([Designing for iPhone Duo](https://developer.apple.com/design/human-interface-guidelines/designing-for-iphone-duo)). See platforms.md, section 3.
- Group related items; the system places them in shared glass capsules. Use `ToolbarSpacer` (fixed or flexible) to separate groups, except on iPhone Duo, where Apple says to group items and avoid adding fixed spacing yourself ([Designing for iPhone Duo](https://developer.apple.com/design/human-interface-guidelines/designing-for-iphone-duo)).
- Prefer SF Symbols for common actions; use text labels for actions with no clear symbol, such as **Edit**, which Apple says symbols don't represent well ([Toolbars](https://developer.apple.com/design/human-interface-guidelines/toolbars)). In Apple's standard icons, `pencil` means Rename, not Edit ([Icons](https://developer.apple.com/design/human-interface-guidelines/icons)). Don't mix a symbol and text inside the same group when you can avoid it. Text-labeled items get their own glass shape.
- **One primary action** can be prominent (tinted glass) and goes on the **trailing** side (e.g. Done, Add, Send). Don't make several prominent.
- Use the standard **Back** (chevron) and **Close** (`xmark`) buttons; don't write "Back" or the previous title as text yourself.
- On iPhone and iPad, use the system's **Cancel** button in a sheet: `Button(role: .cancel) { … }` with no title, in `.cancellationAction`. Apple's documentation for [`init(role:action:)`](https://developer.apple.com/documentation/swiftui/button/init(role:action:)) (iOS 26 and later) says this displays an X symbol in the toolbar. Use `Button(role: .close)` when there's nothing to cancel ([close](https://developer.apple.com/documentation/swiftui/buttonrole/close)). Apple's [standard icons](https://developer.apple.com/design/human-interface-guidelines/icons) give `xmark` for both Cancel and Close, and `checkmark` for both Done and Save.
- Titles: short (aim under 15 characters for toolbar titles), describe the content, never just the app name. Large titles on iOS for top-level screens (`.navigationBarTitleDisplayMode(.large)`), collapse to inline on scroll. Subtitles available for context (`navigationSubtitle`).
- Bottom toolbar on iPhone for actions people use often on the current content (Mail's compose/reply area), especially when the top is crowded.
- Hide toolbars only for immersive content, and bring them back with a tap.
- macOS: the toolbar sits in the window title area; every toolbar command should also exist in the menu bar (toolbars are customizable and can be hidden). Support toolbar customization for document/pro apps.
- Remove custom backgrounds; rely on the scroll edge effect.
- iPhone Duo: bars may become vertical along the side; provide both a title and a symbol for each toolbar item that isn't text-only (text-only items, such as **Edit**, stay in a horizontal bar, so keep them few), set visibility priorities so overflow works (iOS 27.0 and later; see platforms.md).

```swift
.navigationTitle("Habits")
.toolbar {
    ToolbarItem(placement: .topBarLeading) {
        Button("Edit") { } // a word, not a symbol: Apple's Toolbars page
    }
    ToolbarItemGroup(placement: .topBarTrailing) {
        Menu("More", systemImage: "ellipsis") { /* secondary actions */ }
        // On iPhone Duo, put these in the system overflow menu instead (ToolbarOverflowMenu, iOS 27.0+).
    }
    // Use automatic spacing between groups in adaptive toolbars.
    ToolbarItem(placement: .topBarTrailing) {
        Button("Add Habit", systemImage: "plus") { }
            .buttonStyle(.glassProminent)
    }
}
```

## 4. Search

Updated June 2026 (WWDC26 "Design intuitive search experiences").

Choosing placement on iPhone:
- **Search tab** (`Tab(role: .search)`) when search is a primary way to find content across the app (Music, Photos, App Store). Apple describes two styles ([Search fields](https://developer.apple.com/design/human-interface-guidelines/search-fields)):
  - **Standard tab**: looks like the other tabs and opens a search landing page with the field at the top. Choose it to offer suggestions and recent searches and encourage exploring (Apple TV app).
  - **Button appearance**: a separate button at the trailing end of the tab bar that focuses the field and shows the keyboard at once (the field appears at the bottom, or at the top on iPad, ready to type). Choose it when people want to find something quickly and return to their previous tab. On iPad with only a software keyboard, leave the dedicated search field unfocused initially so it does not obscure the discovery view; with a hardware keyboard, consider automatic focus ([Search fields](https://developer.apple.com/design/human-interface-guidelines/search-fields)).
  - **SwiftUI implementation:** [`TabRole.search`](https://developer.apple.com/documentation/swiftui/tabrole/search) is available from iOS/iPadOS 18. From iOS/iPadOS 26, configure a searchable `TabView` using [`.tabViewSearchActivation(.searchTabSelection)`](https://developer.apple.com/documentation/swiftui/view/tabviewsearchactivation(_:)) for quick lookup: selecting the search tab starts search and dismissing search returns to the prior tab ([activation behavior](https://developer.apple.com/documentation/swiftui/tabsearchactivation/searchtabselection)). Use [`.automatic`](https://developer.apple.com/documentation/swiftui/tabsearchactivation/automatic) for a landing page that remains selected until the user changes tabs, with search starting on interaction with the field (also useful for the iPad keyboard exception). These settings control activation, not the tab’s visual treatment. On iOS/iPadOS 27+, [`.prominent`](https://developer.apple.com/documentation/swiftui/tabrole/prominent) explicitly gives one tab prominent treatment; a `.search` tab may already receive that treatment without it. Preserve the search role, respect API availability and verify the actual appearance on the target OS rather than assuming one activation mode forces a particular look.
- **Bottom toolbar search field** when search applies to the current view and there's room at the bottom (Mail, Notes, Files). Reachable with the thumb. `.searchable` with toolbar placement; can minimize to a button (`searchToolbarBehavior(.minimize)`) if other bottom actions matter more.
- **Top of the screen** (navigation bar) when bottom space is taken by important content or controls.
- **Inline search** within content for scoped searches (filtering one list).

iPadOS/macOS: search field at the trailing end of the toolbar, or at the top of the sidebar to search everything the sidebar covers.

Rules:
- Show suggestions, recent searches and useful scopes before people type; show results as they type when fast.
- Use scope bars or tokens for filtering (`searchScopes`, `searchSuggestions`, tokens) rather than separate screens.
- Placeholder text says what can be searched ("Search Habits"), not just "Search".
- Make "no results" helpful (suggest corrections or broader scope).
- Keep search consistent across the app; don't put multiple search fields on one screen.

```swift
NavigationStack { HabitList() }
    .searchable(text: $query, prompt: "Search Habits")
    .searchSuggestions { ForEach(suggestions) { Text($0.name).searchCompletion($0.name) } }
```

## 5. Buttons

Rules:
- Hit region at least 44x44 pt on iOS/iPadOS/watchOS (60x60 visionOS, 28x28 macOS-typical, 66x66 tvOS-default), even when the glyph is smaller.
- Every button needs a visible pressed/highlighted state and, where relevant, disabled and loading states. Show an activity indicator inside or near the button for actions that take time, and disable re-tapping.
- Prominence by **style**, not size: use `.borderedProminent` / `.glassProminent` for the primary action, `.bordered`/`.glass` for secondary, `.borderless`/plain for tertiary. One or two prominent buttons per view at most.
- Roles: normal, primary (default; Return key on Mac), cancel, destructive (red). Never give a destructive action the primary/default role, so people can't trigger it by accident with Return. Whether the confirming button is red depends on the component: see section 8.
- Labels: verbs in title case ("Add Habit"); or a clear symbol with an accessibility label. Don't use "Click here".
- On Mac, end a push button's title with an ellipsis (…) when the button opens another window, view or app, such as "Edit…" ([Buttons](https://developer.apple.com/design/human-interface-guidelines/buttons)).
- Shapes: capsule is the default for many touch buttons; rounded rectangles in dense layouts and on Mac. Sizes: `.controlSize(.mini … .extraLarge)`.
- Don't use a button style for non-interactive elements, and don't make tappable things look like plain text without an affordance.
- Info buttons, add buttons and close buttons use standard symbols.

## 6. Sheets

Updated March 2026.

- For a self-contained task or focused content related to the current context (compose, add item, edit, quick details). Not for complex multi-step flows that would be better as navigation, and not for navigation between sections.
- **One sheet at a time.** If a sheet needs another modal step, push inside the sheet's own navigation stack or replace content; don't stack sheets.
- iOS 26+: at partial heights sheets are inset with Liquid Glass and rounded concentric corners; at full height they become opaque and edge-anchored. Sheets emerge from the button that opened them when possible.
- **Detents**: `.medium` and `.large` (custom fractions/heights possible). Use medium for content people check while still seeing the context behind; large for focused tasks. Show the grabber (`presentationDragIndicator(.visible)`) when resizable.
- **Unsaved changes (the repo owner's choice)**: use only SwiftUI. Block the swipe and confirm on Cancel, as in the sample below, and don't wrap UIKit's delegate for this. Apple prefers confirming on the swipe itself; the next bullet has the details and sources, and its UIKit part is background only: this choice wins over its wrapper exception.
- **Dismissal**: allow clean sheets to swipe away. If edits would be lost, confirm before discarding. SwiftUI’s [interactiveDismissDisabled](https://developer.apple.com/documentation/swiftui/view/interactivedismissdisabled(_:)) only blocks interactive dismissal; route every explicit close action through the same dirty-state check. Apple’s [sheet guidance](https://developer.apple.com/design/human-interface-guidelines/sheets.md) recommends a confirmation on an attempted swipe if there are unsaved changes. The SwiftUI-only example instead blocks a dirty swipe and leaves Cancel available: this is a loss-prevention fallback, not equivalent interaction. For the recommended behavior, Apple documents UIKit’s presentation delegate ([presentationControllerDidAttemptToDismiss(_:)](https://developer.apple.com/documentation/uikit/uiadaptivepresentationcontrollerdelegate/presentationcontrollerdidattempttodismiss(_:))); no SwiftUI equivalent was found. Keep the SwiftUI fallback above unless you have checked a wrapper on the target OS (no Apple sample of such a wrapper found).
- **Buttons**: in iOS and iPadOS, a sheet with a single view that creates or edits something has **Cancel** on the **leading** side and the confirming action (**Done**, **Add**, **Save**) on the **trailing** side. On iPhone and iPad, Cancel is the system's X (see section 3). On Mac and TV, people expect the dismiss button in the main content view instead ([Modality](https://developer.apple.com/design/human-interface-guidelines/modality)); the untitled X button hasn't been checked on the Mac. A sheet that only presents information can have a single **Close** (`xmark`). Don't use Done as the only button: if you provide Done, always pair it with Cancel or Back, because Done alone implies that finishing the task is the only way out. Never show Cancel, Back and Done together ([Sheets](https://developer.apple.com/design/human-interface-guidelines/sheets)).
- Put the confirming button in `.confirmationAction` and Cancel in `.cancellationAction`. In iOS and iPadOS, Apple's documentation says [`confirmationAction`](https://developer.apple.com/documentation/swiftui/toolbaritemplacement/confirmationaction) items go in the same place as `primaryAction`; on macOS they're trailing-most and get the app's accent color as a background. Apple's documentation doesn't say the button becomes bold or filled on iPhone (no Apple reference found). A team review's simulator run (iOS 27.3) showed Save bold but not filled; if you want it filled, `.buttonStyle(.glassProminent)` is an option (no Apple reference found for using it here).
- iPadOS: form sheet (centered) and page sheet styles; on large screens, consider whether a popover or inspector fits better.
- macOS: sheets attach to the window and are modal to it; use panels (non-modal) for repeated input such as inspectors or find panels.
- visionOS: sheets appear in front of the window; watchOS: full-screen modal with Cancel/close at top-leading.

```swift
import SwiftUI

// Present this view in a sheet and pass the saved value by value, not as
// a live binding. Only onSave writes to the caller's state.
struct EditHabitSheet: View {
    let onSave: (String) -> Void
    private let originalName: String

    @State private var draftName: String
    @State private var showingDiscard = false
    @Environment(\.dismiss) private var dismiss

    init(name: String, onSave: @escaping (String) -> Void) {
        originalName = name
        self.onSave = onSave
        _draftName = State(initialValue: name)
    }

    private var isDirty: Bool { draftName != originalName }

    var body: some View {
        NavigationStack {
            Form {
                TextField("Name", text: $draftName)
            }
            .navigationTitle("Edit Habit")
            .toolbar {
                ToolbarItem(placement: .cancellationAction) {
                    // System Cancel button: an X on iPhone and iPad (iOS 26+).
                    Button(role: .cancel) {
                        if isDirty { showingDiscard = true }
                        else { dismiss() }
                    }
                    // Attach the dialog to the button that opens it.
                    .confirmationDialog("Discard your changes?",
                                        isPresented: $showingDiscard,
                                        titleVisibility: .visible) {
                        Button("Discard Changes", role: .destructive) { dismiss() }
                        Button("Keep Editing") {} // no cancel role: keep it visible
                    } message: {
                        Text("Your saved habit won’t change.")
                    }
                }
                ToolbarItem(placement: .confirmationAction) {
                    Button("Save") {
                        onSave(draftName)
                        dismiss()
                    }
                    .disabled(draftName.trimmingCharacters(in: .whitespacesAndNewlines).isEmpty)
                }
            }
        }
        .interactiveDismissDisabled(isDirty)
    }
}
```

If the parent can set the presentation binding to false (for example, via a separate close command), route that action through the same edit-session decision; the modifier can’t protect that path.

Why Keep Editing has no cancel role: in a confirmation dialog, a button with the cancel role takes the place of the standard dismiss action, and in regular size classes on iOS the dialog is a popover that people dismiss by tapping outside it, without a dismiss button ([confirmationDialog](https://developer.apple.com/documentation/swiftui/view/confirmationdialog(_:ispresented:titlevisibility:actions:message:))). For a choice that must remain visible, prefer an ordinary button such as the example's Keep Editing action. A cancel-role alternative needs native evidence on the target OS and presentation that the choice remains visible and preserves the draft. On iPhone, a team review's simulator run (iOS 27.3) also showed the cancel-role button hidden when the dialog was anchored; Apple's documentation doesn't say this for iPhone, so treat that part as unconfirmed. Apple's [Alerts](https://developer.apple.com/design/human-interface-guidelines/alerts) page uses the same kind of choice in Mail: delete the edits, save the draft, or return to editing.

## 7. Popovers, menus, context menus

- **Popovers** (iPad, Mac, visionOS): transient content anchored to a control; on iPhone they adapt to sheets. Don't use for large tasks; dismiss on outside tap; one at a time.
- **Menus**: for a list of actions or options from a button (`Menu`). Use short title-case labels. Use menu item icons sparingly and with purpose (common actions, key features, locations, devices, visual concepts, user content), and use standard icons for standard actions; skip an icon if none clearly fits. In a group, give every item an icon or none of them ([Menus](https://developer.apple.com/design/human-interface-guidelines/menus), updated June 8, 2026). Group with dividers/sections, put destructive items last with destructive role. Avoid deep submenu nesting (one level). End an item's title with an ellipsis (…) when the action needs more information before it can finish, such as "Open…". Dim unavailable items here; only context menus hide them ([Menus](https://developer.apple.com/design/human-interface-guidelines/menus)).
- **Context menus** (long press / secondary click): shortcuts to frequent actions on an item; always offer every action in the main interface too. Don't show keyboard shortcuts here; show them in the app's main menus. Order by frequency; keep the top items consistent with the item's **swipe actions** ([Adopting Liquid Glass](https://developer.apple.com/documentation/technologyoverviews/adopting-liquid-glass)). Include a preview where helpful. Keep the menu short, hide unavailable items instead of dimming them (on macOS, Cut, Copy and Paste may appear dimmed), and aim for no more than about three groups ([Context menus](https://developer.apple.com/design/human-interface-guidelines/context-menus)).
- **Pull-down buttons** for actions related to the button; **pop-up buttons** for choosing one option from a set (show current selection).
- Edit menus: system provided; add custom actions sparingly.

## 8. Alerts, action sheets, confirmation dialogs

- **Alerts** only for critical, actionable information (errors that block, destructive confirmation, important decisions). Don't use them for routine info or success messages.
  - Title: short, clear; message only if needed (sentence case). Buttons: one to three, specific verbs ("Delete", "View All"); the safe/cancel option uses the cancel role, and Apple says to always title it "Cancel" ([Alerts](https://developer.apple.com/design/human-interface-guidelines/alerts)). For multiple choices after an intentional action, prefer an action sheet on iPhone and iPad (see the sample in section 6); on other platforms use the appropriate native confirmation UI ([Action sheets](https://developer.apple.com/design/human-interface-guidelines/action-sheets)). Destructive actions in red and never the default. Use the destructive style only for a destructive action people didn't deliberately choose; when they chose it (like Empty Trash), the confirming button doesn't get the destructive style ([Alerts](https://developer.apple.com/design/human-interface-guidelines/alerts)).
- **Confirmation dialogs / action sheets**: choices related to an action people just initiated (e.g. "Delete Habit" with options). On iPhone they can appear anchored to the source control (iOS 26+), and in regular iOS size classes SwiftUI uses a popover. On Mac, popover presentation was previously described here but is unconfirmed; verify the actual native presentation. Provide a safe way to decline the action; an explicit Cancel is appropriate when necessary, but regular-size iOS popovers use outside-tap dismissal instead of the default Cancel button. For an unsaved draft, keep an explicit Keep Editing choice visible. visionOS does not support the action sheet component, but SwiftUI provides equivalent confirmation-dialog functionality across platforms using `confirmationDialog(_:isPresented:titleVisibility:actions:)` ([Action sheets](https://developer.apple.com/design/human-interface-guidelines/action-sheets), [confirmationDialog](https://developer.apple.com/documentation/swiftui/view/confirmationdialog(_:ispresented:titlevisibility:actions:message:))).
  - Action sheets: put destructive buttons at the top, where they're most noticeable. On Apple Watch, show no more than four buttons including Cancel. On iPhone and iPad, keep the list short enough that the action sheet doesn't scroll ([Action sheets](https://developer.apple.com/design/human-interface-guidelines/action-sheets); the four-button limit is in its watchOS section).
- Prefer **undo** over confirmation for reversible actions.
- **Red or not**, when people chose to delete: in an **alert**, the confirming button isn't red ([Alerts](https://developer.apple.com/design/human-interface-guidelines/alerts)); in an **action sheet** (SwiftUI's `confirmationDialog` on iPhone and iPad), it is ([Action sheets](https://developer.apple.com/design/human-interface-guidelines/action-sheets)).

## 9. Lists, tables, collections, forms

- Use `List`/`UITableView`/`UICollectionView` (list configuration) for scrolling rows; standard styles: inset grouped (iOS Settings-style), grouped, plain, sidebar.
- Rows got larger and more spacious in the 26 design; section headers are **title case** (no longer all caps; source: [Adopting Liquid Glass](https://developer.apple.com/documentation/technologyoverviews/adopting-liquid-glass)) and inset-grouped corners follow concentricity. Use system row heights and insets rather than fixed values.
- Content rows are **content layer**: no glass on rows or cards.
- Swipe actions (`swipeActions`): the most common action on the trailing edge full swipe (often Delete with destructive role), others revealed; keep consistent with the context menu.
- Support selection, editing (reorder, delete), and multiple selection with standard Edit modes where relevant.
- **Rows with two actions** (for example, open the details and check off): use two real buttons, not a tap gesture on the row (Apple's [`onTapGesture`](https://developer.apple.com/documentation/swiftui/view/ontapgesture(count:perform:)) page also points to a button for anything that works like one). Give each one an explicit style such as `.plain` or `.borderless`, so that each responds only to its own tap (no Apple reference found for this; Apple says only that a [button's default style](https://developer.apple.com/documentation/swiftui/primitivebuttonstyle/automatic) can change inside a container such as a list). At accessibility text sizes, put the second button below the text, so long words keep the full width. [Typography](https://developer.apple.com/design/human-interface-guidelines/typography) suggests a stacked layout at large sizes, and [`AnyLayout`](https://developer.apple.com/documentation/swiftui/anylayout) switches without losing state. This example hasn't been compiled or tried on a device:

```swift
struct HabitRow: View {
    let name: String
    let isDone: Bool
    let showDetails: () -> Void
    let toggleDone: () -> Void

    @Environment(\.dynamicTypeSize) private var dynamicTypeSize

    var body: some View {
        // Side by side normally, stacked at accessibility text sizes.
        let layout = dynamicTypeSize.isAccessibilitySize
            ? AnyLayout(VStackLayout(alignment: .leading, spacing: 12))
            : AnyLayout(HStackLayout(spacing: 12))

        layout {
            Button(action: showDetails) {
                Text(name)
                    .frame(maxWidth: .infinity, minHeight: 44, alignment: .leading)
                    .contentShape(.rect)
            }
            .buttonStyle(.plain)
            .accessibilityHint(Text("Shows the habit's details"))

            Button(action: toggleDone) {
                Image(systemName: isDone ? "checkmark.circle.fill" : "circle")
                    .font(.title2)
                    .frame(minWidth: 44, minHeight: 44)
                    .contentShape(.rect)
            }
            .buttonStyle(.borderless)
            .accessibilityLabel(isDone ? Text("Mark \(name) as not done") : Text("Mark \(name) as done"))
        }
    }
}
```

- Collections/grids: consistent item sizes, adaptive columns (`LazyVGrid(columns: [GridItem(.adaptive(minimum:))])`), reflow at large Dynamic Type.
- **Forms** (`Form` appears as a grouped list on iOS and as aligned vertical stacks on macOS ([Form](https://developer.apple.com/documentation/swiftui/form)); on the Mac, add `.formStyle(.grouped)` if you want the grouped look): group related controls in sections with title-case headers and explanatory footers; labels leading, values trailing; use pickers, toggles, steppers rather than free text when possible; validate inline and explain errors next to the field.
- Empty states inside lists: `ContentUnavailableView` with title, description and an action.

## 10. Controls

- **Toggles**: binary settings that take effect immediately. Label states the setting ("Daily Reminder"), not the action. On iOS they show a green track by default (tint with accent only if meaningful). On iPhone and iPad, use the switch style only in a list row; outside a list, use a button that behaves like a toggle. On the Mac, prefer a switch for settings you want to emphasize; in a grouped form, consider a mini switch ([`.controlSize(.mini)`](https://developer.apple.com/documentation/swiftui/controlsize/mini)) for a setting in a single row, so rows keep a consistent height; generally use checkboxes for hierarchical settings (in a grouped form, a regular parent switch with mini subordinate switches is also appropriate); avoid replacing existing checkboxes with switches without a reason, and keep switches and checkboxes in the window body, not in a toolbar or status bar ([Toggles](https://developer.apple.com/design/human-interface-guidelines/toggles)).
- **Segmented controls**: switch between closely related views or modes of the same content; aim for no more than about five segments on iPhone and about five to seven in a wide interface ([Segmented controls](https://developer.apple.com/design/human-interface-guidelines/segmented-controls)); equal-width segments, short labels or symbols, not both mixed.
- **Pickers**: choose from a set; menu style for short lists, wheel/inline for dates and times, navigation-link style in forms for long lists. Date pickers: compact, graphical, wheel.
- **Sliders**: continuous values; show min/max symbols where meaningful; become glass while dragging (system).
- **Steppers**: small incremental changes; show the value next to it.
- **Text fields**: clear placeholder describing the expected input, appropriate keyboard type, content type for AutoFill (`textContentType`), submit label, clear button for search-like fields, secure field for passwords; don't use placeholder as the only label in forms.
  - **Number keypads on iPhone** (`.numberPad`, `.decimalPad`, `.phonePad`) have no Return key ([Virtual keyboards](https://developer.apple.com/design/human-interface-guidelines/virtual-keyboards), shown in the pictures), so people can't use it to go to the next field or finish. Add a Next or Done button above the keyboard with [`ToolbarItemPlacement.keyboard`](https://developer.apple.com/documentation/swiftui/toolbaritemplacement/keyboard) and move focus with [`FocusState`](https://developer.apple.com/documentation/swiftui/focusstate). **No Apple reference found** for adding this button. With a hardware keyboard, the same toolbar sits at the bottom of the screen. It works when Next moves to the following field and Done closes the keypad (set the focus to `nil`) and keeps what people typed. Test it on a device with the keypad and with a hardware keyboard, and keep a visible button in the screen itself if the toolbar doesn't appear. A [developer forum thread](https://developer.apple.com/forums/thread/758729) seems to report that problem (unconfirmed: the thread couldn't be read).
- **Color wells, gauges, progress**: use system components.
- Avoid custom controls that mimic system controls with different behaviour.

## 11. Progress, loading and empty states

- Show content as soon as possible; load progressively; use placeholders (`redacted(reason: .placeholder)`) instead of blank screens.
- Determinate `ProgressView(value:)` when duration is known; indeterminate spinner otherwise. Keep it near the content being loaded.
- Don't block the whole UI while loading if people can do something else.
- Empty states explain and offer the first action (`ContentUnavailableView`). Search's empty state is `ContentUnavailableView.search`.
- Pull to refresh (`refreshable`) for content that updates.

## 12. Sidebars and inspectors

- **Sidebars** (iPad, Mac, visionOS): top-level navigation and collections; floating Liquid Glass pane in 26+ with content extending under it (background extension). Keep hierarchy shallow (one or two levels), use SF Symbols (on Mac, the accent color tints them), allow collapse, let people customize where useful. When the app uses a sidebar, don't hide it by default, so people can find it. On iPad, starting with a tab bar that can turn into a sidebar is fine and doesn't break this rule, and on Mac the sidebar can collapse by itself when the window gets small ([Sidebars](https://developer.apple.com/design/human-interface-guidelines/sidebars)). 27 updated sidebar corner treatment on iPadOS/macOS (check the live page if the exact geometry matters).
- **Inspectors** (`inspector(isPresented:content:)`): details/properties of the current selection on the trailing side in regular width; becomes a sheet in compact width. Content can extend under it with `backgroundExtensionEffect`.
- Don't put custom backgrounds behind sidebars/inspectors.

## 13. App icons

- How to make them depends on the platform ([App icons](https://developer.apple.com/design/human-interface-guidelines/app-icons)):
  - **iPhone, iPad, Mac and Apple Watch**: a layered **Icon Composer** file (foreground layers over a background), so the system can render Liquid Glass effects (specular highlights, depth, appearances), or a single nonlayered bitmap. Apple prefers the Icon Composer format for control.
  - **Apple TV and Vision Pro**: add the layers directly to an image stack in Xcode (not Icon Composer). TV icons are a landscape rectangle, not a square.
- Appearances (iPhone, iPad and Mac only; Apple lists none for TV, Vision Pro or Watch): **Default**, **Dark**, **Clear** (light and dark), **Tinted** (light and dark). Design so each reads well; annotate which layers are default/dark/mono-tintable.
- Sizes: one 1024x1024 px design for iOS, iPadOS and macOS (the system masks it; macOS now uses the same rounded-rectangle shape); watchOS 1088x1088 px circular; tvOS 800x480 px layered for parallax (2-5 layers); visionOS 1024x1024 px circular, layered 3D (background plus one or two layers).
- Provide unmasked layers (square for iPhone, iPad, Mac, Vision Pro and Watch; rectangular for TV); the system applies the mask. Don't bake in shadows, gloss, blur or glass; the system adds them.
- Use simple, bold, filled shapes with clear silhouettes; overlapping shapes show depth well. Avoid text (except when it's the brand mark), photos, fine detail and screenshots of UI. Don't use Apple hardware images or SF Symbols as the icon.
- Keep the design centered and away from the edges so masks and circular variants don't crop it.
- October 2026 update: you can provide either a layered Icon Composer file or a single bitmap that the system automatically separates into layers; the layered file gives you control. Check the live App Icons page for the current format options.
- Alternate icons are allowed; keep them recognizably the same app.
