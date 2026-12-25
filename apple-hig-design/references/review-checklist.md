# Review checklist

Run this over your own output before handing it over, and use it as the backbone of any critique. Mark each item pass / fail / n.a. Items that Apple states but agents often miss are listed in `rule-groups.md`, group 3; check those twice. In a critique, every fail becomes a finding with severity, why it matters, and the fix.

## Structure and navigation
- [ ] The screen's purpose and primary action are obvious within a glance.
- [ ] Navigation pattern fits the information (tab bar for peer sections, stack for drill-down, split view for multi-column).
- [ ] Standard containers used (NavigationStack / NavigationSplitView / TabView / List / Form / sheet) instead of custom recreations.
- [ ] Tab bar contains only navigation (no "Add" or other action tabs), stays visible, no hidden/disabled tabs, ≤5 on iPhone, no More overflow.
- [ ] Search placement follows the search guidance (search tab, bottom toolbar, top, or inline) with a specific prompt.
- [ ] Standard Back (chevron, no hand-written "Back" text) and Close (`xmark`) buttons; on iPhone and iPad, Cancel in a sheet is the system's X (`Button(role: .cancel)` with no title).

## Liquid Glass
- [ ] No glass on content (rows, cards, tiles, backgrounds, text blocks).
- [ ] No custom backgrounds, colors, shadows or blurs on navigation bars, tab bars, toolbars, sidebars.
- [ ] Custom glass limited to a few functional elements, grouped in a `GlassEffectContainer`; no glass nested on glass.
- [ ] Regular variant by default; clear only over rich media, with dimming over bright content.
- [ ] At most one tinted/prominent action per toolbar, on its trailing side.
- [ ] Concentric shapes for nested/near-edge containers (no arbitrary hard-coded radii fighting the device corners).
- [ ] Content runs edge to edge under bars; scroll edge effect (or `safeAreaBar`) used for custom bars over scrolling content.

## Typography
- [ ] Text uses system text styles (or custom fonts tied to text styles) so Dynamic Type works; no fixed point sizes for body text.
- [ ] No text below platform minimum (11 pt iOS, 10 pt macOS, 12 pt watch/vision, 23 pt tv); no Ultralight/Thin/Light for UI text.
- [ ] Layout holds at AX5: stacks vertically (list rows with two buttons too), wraps, no clipped essential text.
- [ ] Clear hierarchy through size and weight, one or two typefaces.

## Color and appearance
- [ ] Semantic colors (`label`, `secondaryLabel`, `systemBackground`, grouped backgrounds, `separator`) or asset colors with Light, Dark and Increased Contrast variants; no hard-coded RGB for text/backgrounds.
- [ ] One accent color used consistently for interactive elements.
- [ ] Native: apply Apple’s size/weight contrast table (4.5:1 up to 17 pt; 3:1 for 18 pt+ or bold). If the default colors fall short, the Increase Contrast versions meet it (system colors provide these). Web: 4.5:1, or 3:1 for large text; `web-and-cross-platform.md` says what counts as large and links the exceptions. Check both appearances and the actual background, including behind translucent material.
- [ ] Meaning never carried by color alone.
- [ ] Works in Dark Mode, Increase Contrast, Reduce Transparency, and both Liquid Glass look preferences.

## Interaction and controls
- [ ] Targets meet platform defaults (44 pt iOS/watch, 28 pt Mac, 60 pt vision, 66 pt tv); spacing ~12 pt around bezeled and ~24 pt around borderless controls, measured from their visible edges.
- [ ] Button prominence by style; ≤2 prominent buttons per view, of which at most one in a toolbar; destructive actions use the destructive role (except in an alert confirming something people chose) and are never the default.
- [ ] Every action has feedback (pressed state, progress, confirmation or undo).
- [ ] Custom gestures have visible alternatives; swipe actions match context menu actions.
- [ ] Sheets: one at a time; on iPhone and iPad, Cancel (system X) leading + Done/Add/Save trailing (or a single Close for info), on Mac and TV the dismiss button in the content; never Cancel + Back + Done; detents and grabber where resizable; dirty Cancel asks before closing; Keep Editing is visible and preserves the draft (ordinary button preferred; a cancel-role alternative requires native evidence for the target presentation); Discard closes without saving; swipe and other close paths cannot silently discard edits.
- [ ] Alerts only for critical information, with specific verb buttons; confirmation dialogs anchored to their source.
- [ ] Toolbars not overcrowded (≤3 groups), secondary actions in a More menu (iPhone Duo: system overflow menu, `ellipsis` reserved for it); no manual overflow menu on iPad or Mac; Edit as a word, not `pencil`; on Mac, all commands also in the menu bar.
- [ ] Menus: icons used sparingly, all or none in a group. Context menus hide unavailable items, keep to about three groups, show no keyboard shortcuts, and offer nothing that the main interface lacks.
- [ ] Action sheets: destructive button at the top; on Apple Watch at most four buttons including Cancel; on iPhone and iPad short enough not to scroll. Alerts: destructive style only for actions people didn't deliberately choose.
- [ ] iPhone and iPad: switches only in list rows; elsewhere a button that toggles. Mac: switches for settings to emphasize, consider a mini switch for a single-row setting in a grouped form, usually checkboxes for a hierarchy (regular parent and mini subordinate switches are a grouped-form option), neither in toolbars.
- [ ] Tab bar stays visible; hidden only under a modal view.
- [ ] Ellipsis (…) ends the title of Mac push buttons that open another window, view or app, and of menu items that need more information. Regular menus dim unavailable items.
- [ ] Number keypad fields on iPhone have a way to go to the next field or finish (no Apple reference found).

## Accessibility
- [ ] Every icon-only control has an accessibility label; decorative images hidden; logical VoiceOver order; grouped elements combined where helpful.
- [ ] Reduce Motion handled (fades instead of slides/zooms, no blur animations, tighter springs).
- [ ] No timed auto-dismiss for content people must read or act on.
- [ ] Keyboard / Voice Control / Full Keyboard Access reachable; visible labels match accessibility labels.

## Layout and platforms
- [ ] Safe areas and layout margins respected; nothing interactive in the Dynamic Island, corners, Home indicator, or iPhone Duo reserved regions (cameras, fold).
- [ ] Mac Settings window (if in scope): opened from the App menu, not from a button in a window's toolbar; minimize and maximize dimmed; no copies of systemwide settings. Several panes: fixed toolbar showing the active pane, title follows the pane, last pane reopens. One pane: titled "*App Name* Settings".
- [ ] Adapts by size class (compact/regular), not device model; same capabilities in all sizes.
- [ ] iPad: a tab bar was considered before a sidebar. Starting with a tab bar is fine; if the app starts with a sidebar instead, it isn't hidden by default. Split views highlight the selection in every pane that leads to the detail.
- [ ] Platform idioms respected (iPad: windows, sidebar, pointer, menu bar commands; Mac: menu bar, density, windows, touch-display targets; Watch: glanceable; TV: focus, safe area; Vision Pro: windows, ornaments, comfort).
- [ ] iPhone Duo (if targeted): continuity across fold/unfold, poses, controls on the side on the outer display and in inner landscape, arrangement views with navigation outside them and not inside lists, scroll views or split views, a split arrangement's secondary view still reachable when closed in landscape, toolbar items with title + symbol (unless text-only, kept few) and visibility priorities, grouped rather than spaced manually, system overflow menu; iOS 27.0/27.1 APIs behind availability checks when earlier versions are supported.

## Content and copy
- [ ] Title case for buttons, menu items, titles, tab labels and section headers; sentence case for explanatory text.
- [ ] Short, specific titles (not the app name); verbs on actions; helpful empty states and error messages.
- [ ] Ready for localization (text expansion, RTL, locale formatters).

## Icons and symbols
- [ ] SF Symbols for standard actions, matching weight/scale to text; filled variants in tab bars.
- [ ] App icon (if in scope): iPhone, iPad, Mac and Watch: Icon Composer file (or a single bitmap), with default, dark, clear and tinted appearances on iPhone, iPad and Mac; TV and Vision Pro: layers in an Xcode image stack (TV rectangular); no baked-in effects, text or photos; no Apple products or symbols.

## Code-specific (SwiftUI)
- [ ] Written in SwiftUI. Any UIKit or AppKit piece is wrapped (`UIViewRepresentable`, `UIViewControllerRepresentable`, `NSViewRepresentable`), or the SwiftUI screen is hosted in an existing app (`UIHostingController`, `NSHostingController`).
- [ ] Uses current APIs (`Tab`, `glassEffect`, `.buttonStyle(.glass/.glassProminent)`, `safeAreaBar`, `ContentUnavailableView`, `confirmationDialog`) with availability checks when supporting older OS versions.
- [ ] `glassEffect` applied after appearance modifiers; effects grouped in containers; limited count.
- [ ] Previews for light/dark and a large Dynamic Type size where practical.
- [ ] No invented API names. If unsure an API exists, say so or check Apple's docs.
