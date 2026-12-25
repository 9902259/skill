# Platforms

How each Apple platform changes the design. Shared rules (Liquid Glass, components, foundations) still apply; this file covers what's different. Live pages: `https://developer.apple.com/design/human-interface-guidelines/designing-for-<platform>.md`.

## Contents
1. Adapting across platforms
2. iPhone (iOS)
3. iPhone Duo
4. iPad (iPadOS)
5. Mac (macOS), including touch displays
6. Apple Watch (watchOS)
7. Apple TV (tvOS)
8. Apple Vision Pro (visionOS)
9. Platform comparison table

## 1. Adapting across platforms

- Share content, structure and identity; adapt navigation, density, input and controls to each platform. "Same app, native everywhere", not a pixel-identical port.
- Use SwiftUI's adaptive containers: `NavigationSplitView` (collapses on compact), `TabView` with `.sidebarAdaptable`, `inspector`, `ViewThatFits`, size classes (`@Environment(\.horizontalSizeClass)`).
- Keep functionality equal as space shrinks; reveal more (columns, inspectors, extra toolbar items) as space grows.
- Inputs: touch (iPhone/iPad/touch Mac), pointer and keyboard (Mac, iPad with trackpad), Apple Pencil, Digital Crown, Siri Remote focus, eyes and hands (visionOS), voice. Every core task must work with each input the platform supports.

## 2. iPhone (iOS)

- Primarily portrait, one-handed use: put frequent controls in the lower half (tab bar, bottom toolbar, bottom search) and keep the top for titles and less frequent actions.
- Tab bar for flat top-level sections; `NavigationStack` for drill-down; sheets for focused tasks.
- Large titles on top-level screens; edge-to-edge scrolling content under floating glass bars.
- Avoid the Dynamic Island and sensor housing area for controls; keep content inside safe areas. Live Activities and the Dynamic Island have their own HIG pages for glanceable states.
- Support landscape where the content benefits (media, games, charts), and every Dynamic Type size.
- Widgets, Control Center controls, Lock Screen and StandBy surfaces follow their own pages; in 26+, widgets can render in clear/tinted styles (use `widgetAccentable`, test tinted/clear modes).

## 3. iPhone Duo

Apple's foldable iPhone (HIG page added September 9, 2026). Two displays: an **outer display** that people use when the device is closed (compact width, but wider and shorter than the display on other iPhone models) and an **inner display** when unfolded (regular width, closer to a small iPad), with a **fold/hinge** region down the middle. Source: [Designing for iPhone Duo](https://developer.apple.com/design/human-interface-guidelines/designing-for-iphone-duo).

Design rules:
- Treat it as one app that changes size: outer = compact width, inner = regular width. Use size classes and adaptive layouts; don't detect the device model.
- **Continuity**: when people open or fold the device, keep their place, selection, scroll position and in-progress input. Avoid extreme layout changes; content should feel like it expanded or contracted, not like a different app.
- **Device poses**: flat open, partially folded (tabletop/book-like), closed. In a partially folded pose, put content to view on one half and controls on the other; avoid placing critical content or targets across the fold.
- **Reserved regions**: the outer camera area, the inner camera area and the fold are reserved regions. Keep interactive controls and important text out of them. The outer camera region is always present (and expands into the Dynamic Island for Live Activities); the inner camera region is only present while the camera is active; the fold region only matters when the device is partially open ([Designing for iPhone Duo](https://developer.apple.com/design/human-interface-guidelines/designing-for-iphone-duo)). Use the [`ReservedRegion`](https://developer.apple.com/documentation/swiftui/reservedregion) APIs (SwiftUI/UIKit; the SwiftUI `ReservedRegion` needs iOS 27.1 or later) to find them; backgrounds and media can extend across.
- **Arrangement views** ([`ArrangementView`](https://developer.apple.com/documentation/swiftui/arrangementview) in SwiftUI, [`UIArrangementViewController`](https://developer.apple.com/documentation/uikit/uiarrangementviewcontroller) in UIKit; both iOS 27.1 and later): show two pieces of content side by side (split) or one over the other (overlay) on the inner display. Apple's examples are now playing beside lyrics (split) and player controls over a video (overlay). For a list and its detail, use a navigation split view instead, because that is navigation. Keep primary navigation (tab bar, sidebar) outside the arrangement view so it doesn't duplicate. Don't place an arrangement view inside a navigation split view, list, scroll view or other container that might make part of it inaccessible ([Preparing your app for iPhone Duo](https://developer.apple.com/documentation/technologyoverviews/preparing-your-app-for-iphone-duo)).
  - **Closed in landscape, a split arrangement shows only its primary view** ([SplitArrangementViewStyle](https://developer.apple.com/documentation/swiftui/splitarrangementviewstyle)). Put what people need most in the primary view, and give them another way to reach the secondary one, because Apple asks for the same controls and content in every pose ([Designing for iPhone Duo](https://developer.apple.com/design/human-interface-guidelines/designing-for-iphone-duo)).
- **Vertical controls**: when the device is closed (outer display), the system places toolbars, tab bars, the Dynamic Island and the status bar vertically along the side to save vertical space. They stay on the side when the device opens in landscape, so the experience is consistent between displays. Standard bars handle this automatically. Exception: on the inner display in portrait, bars stay horizontal ([Designing for iPhone Duo](https://developer.apple.com/design/human-interface-guidelines/designing-for-iphone-duo)).
  - Toolbar order in a vertical toolbar follows priority: Back/Close at the top, then the prominent action, then others.
  - Give every toolbar item that isn't text-only both a title and an SF Symbol so it can render either way. Apple says labels that include text stay in a horizontal bar, so keep text-only buttons to a minimum and prefer a symbol wherever one works ([Designing for iPhone Duo](https://developer.apple.com/design/human-interface-guidelines/designing-for-iphone-duo)). **Edit** is one of those few: keep the word, because Apple says symbols don't represent it well ([Toolbars](https://developer.apple.com/design/human-interface-guidelines/toolbars)), and expect it in a horizontal bar.
  - Set visibility priorities ([`ToolbarItemVisibilityPriority`](https://developer.apple.com/documentation/swiftui/toolbaritemvisibilitypriority) / [`UIBarButtonItemVisibilityPriority`](https://developer.apple.com/documentation/uikit/uibarbuttonitemvisibilitypriority), both iOS 27.0 and later) so lower-priority items move into the overflow menu ([`ToolbarOverflowMenu`](https://developer.apple.com/documentation/swiftui/toolbaroverflowmenu), iOS 27.0 and later / `additionalOverflowItems`) when space is short.
  - Group related items instead of spacing them manually: toolbar item groups add space between items and groups automatically and adapt as space changes, so avoid adding fixed spacing yourself on iPhone Duo ([Designing for iPhone Duo](https://developer.apple.com/design/human-interface-guidelines/designing-for-iphone-duo)).
  - Choose how bars compress vertically ([`ToolbarVerticalCompressionBehavior`](https://developer.apple.com/documentation/swiftui/toolbarverticalcompressionbehavior) / [`UIVerticalBarCompressionBehavior`](https://developer.apple.com/documentation/uikit/uiverticalbarcompressionbehavior), both iOS 27.1 and later).
  - **Use the system overflow menu.** If the app has its own overflow menu, move those actions into the system menu so people find everything in one place. Reserve the `ellipsis` symbol for the system overflow menu and give other menus a distinct symbol ([Designing for iPhone Duo](https://developer.apple.com/design/human-interface-guidelines/designing-for-iphone-duo); developer API `ToolbarOverflowMenu` / `additionalOverflowItems`). This rule comes from the iPhone Duo page only; Apple's [Toolbars](https://developer.apple.com/design/human-interface-guidelines/toolbars) and [Icons](https://developer.apple.com/design/human-interface-guidelines/icons) pages still describe a More menu with `ellipsis` for other devices (see components.md, section 3).
- **Availability**: the iPhone Duo APIs above need iOS 27.0 (visibility priorities, overflow menu) or iOS 27.1 (arrangement views, reserved regions, vertical compression), per each API's Apple documentation page. When the app also supports earlier versions, such as iOS 26, wrap them in an availability check (`if #available(iOS 27.1, *)`) and use an ordinary adaptive layout otherwise. In SwiftUI, use the SwiftUI names; the UIKit names are listed for wrapping existing UIKit code (see SKILL.md, rule 13).
- **Grids**: prefer layouts with an even number of columns on the inner display so nothing straddles the fold awkwardly; keep text columns readable (don't stretch lines across the whole width).
- **Media and games**: let video and immersive content span both halves; place controls on one side away from the fold.
- Test in Xcode's Device Hub simulator for every pose and transition.

## 4. iPad (iPadOS)

- Windows are resizable and can be placed side by side (iPadOS 26 windowing). Design for every width from compact (narrow window) to full screen; never assume full screen.
- Navigation: **consider a tab bar first**. It sits at the top and leaves more room for content; if the app has more areas than fit, let it turn into a sidebar (`.sidebarAdaptable`). Keep to about five default tabs, customizable. To show only a sidebar, use `NavigationSplitView` ([Sidebars](https://developer.apple.com/design/human-interface-guidelines/sidebars), [Tab bars](https://developer.apple.com/design/human-interface-guidelines/tab-bars)). Sidebar rules are in components.md, section 12. Inspectors on the trailing side.
- Menu bar: iPadOS 26 has a Mac-like menu bar revealed by swiping down or moving the pointer to the top; provide app commands (`commands { }`) with keyboard shortcuts.
- Toolbars at the top can hold more items than on iPhone; still group and prioritize.
- Pointer: support hover effects (system controls do), right-click context menus, drag and drop between apps, keyboard shortcuts (hold Command to see them), Apple Pencil (Scribble in text fields, PencilKit, hover).
- Use popovers for transient choices instead of full sheets; form sheets for focused tasks.
- Multi-column layouts and readable widths for text (`readableContentGuide`).

## 5. Mac (macOS)

- Windows, menu bar, toolbars and sidebars are the backbone. Every command lives in the **menu bar** (with standard menus: App, File, Edit, View, Window, Help) and has keyboard shortcuts where common; toolbar items duplicate menu commands, never replace them.
- Density: Mac uses smaller controls (body text 13 pt, default controls 28x28 pt minimum 20x20) and more information per screen; precision pointer.
- Sidebars on the leading side (translucent glass, content extends underneath), toolbars integrated with the title bar, inspectors on the trailing side.
- Support multiple windows, tabs in windows, full screen, Split View, Stage Manager; restore window state at relaunch.
- Respect the system accent color and highlight color; use system materials and vibrancy for sidebars and popovers.
- Avoid controls along the bottom edge of windows; use context menus, drag and drop, hover states, and tooltips (`help(_:)`).
- Settings live in a Settings window (`Settings { }` scene), opened from the Settings item in the App menu or with Command-comma. Apple's rules for this window are easy to miss ([Settings](https://developer.apple.com/design/human-interface-guidelines/settings)):
  - Don't put a settings button in a window's toolbar.
  - Dim the window's minimize and maximize buttons.
  - With several panes, switch between them in a toolbar that stays visible, can't be customized and always shows which pane is active. In SwiftUI, use a `TabView` inside the [`Settings`](https://developer.apple.com/documentation/swiftui/settings) scene.
    - Title the window after the visible pane, and reopen the pane people used last.
  - With only one pane, no toolbar is needed; title the window "*App Name* Settings".
  - Don't repeat systemwide settings, such as Dark Mode or accessibility options.
  - Apply each change at once, with no Save button. **No Apple reference found** for this as a rule: the Settings page doesn't mention Save, and Apple's `Settings` sample binds its controls directly to stored values.
- Sheets are window-modal; panels for non-modal utilities; alerts sparingly.
- **Touch displays (designing-for-macos updated October 28, 2026)**: Macs with touch screens accept direct touch. Keep Mac density and pointer behaviour, but make targets touch-friendly: standard controls enlarge their touch areas and may expand when touched; avoid tiny custom hit targets, hover-only affordances and actions that require precise pointing. Provide touch alternatives for drag-heavy interactions and check scrolling, selection and context menus by touch. Fetch the live page for specifics before designing touch-specific behaviour.
- Mac Catalyst / iPad apps on Mac: opt into Mac idiom where possible and adopt the menu bar and window behaviours.

## 6. Apple Watch (watchOS)

- Glanceable, focused, quick interactions (seconds, not minutes). One primary task per screen.
- Use SF Compact; text styles scale with Dynamic Type; keep two or three controls per row at most: no more than three buttons with glyphs, or two with text ([Layout](https://developer.apple.com/design/human-interface-guidelines/layout)).
- Vertical scrolling with the Digital Crown; `NavigationStack`, vertical page `TabView`, toolbar buttons at top corners and bottom; Liquid Glass applies to controls and toolbars in watchOS 26.
- Use background color to convey useful supporting information, and materials to show hierarchy and a sense of place ([Designing for watchOS](https://developer.apple.com/design/human-interface-guidelines/designing-for-watchos)). Use background color when you have something to communicate, not as decoration, and avoid full-screen background color in views that stay onscreen a long time, such as a workout ([Color](https://developer.apple.com/design/human-interface-guidelines/color)). Using full-bleed black backgrounds so content merges with the bezel is this skill's own advice (no Apple reference found).
- Design the app to function independently of iPhone, complementing notifications and complications with more detail and functionality. The Action button lets people start an essential action without looking at the screen ([Designing for watchOS](https://developer.apple.com/design/human-interface-guidelines/designing-for-watchos)).
- Complications, Smart Stack widgets, notifications and Live Activities are often the main experience; design them first.
- Large, high-contrast targets (44x44 pt default); avoid text entry; use dictation, Scribble, quick replies, pickers.
- Workout and media apps: always-on states (dimmed, reduced updates) must stay legible and private.

## 7. Apple TV (tvOS)

- Viewed from across the room (often 8 feet or more away, per [Designing for tvOS](https://developer.apple.com/design/human-interface-guidelines/designing-for-tvos)). Controlled by the Siri Remote, a game controller, voice, or apps on other devices, with a **focus** model. Every interactive element must be focusable with clear focus effects (system lift, parallax, highlight); focus moves predictably in a grid.
- Safe area: 60 pt top and bottom, 80 pt left and right; keep text and controls inside.
- Large type (body 29 pt default, 23 pt minimum), high contrast, limited text.
- Tab bar at the top; content in rows of large, focusable cards (top shelf, posters); minimize the number of steps to playback.
- Liquid Glass applies to tab bar, buttons and overlays in tvOS 26; use system playback (AVKit) whose controls handle glass and dimming.
- App icons and top shelf images are layered for parallax (800x480 px icon, 2-5 layers).
- Menu/Back button always goes back; Play/Pause works for media; don't override standard remote behaviour.
- Shared use: make sign-in easy and infrequent, handle shared sign-in, and switch profiles automatically when the viewer changes. Integrate with the TV app, SharePlay, Top Shelf and TV provider accounts ([Designing for tvOS](https://developer.apple.com/design/human-interface-guidelines/designing-for-tvos)).

## 8. Apple Vision Pro (visionOS)

- Content lives in **windows** (glass by default), **volumes** (3D content), and **immersive spaces**. Start in the Shared Space with a window; go immersive only when it adds value and let people exit easily. By default, an app launches in the **Shared Space**, where apps run side by side; people can move it to a **Full Space**, where it's the only app running ([Designing for visionOS](https://developer.apple.com/design/human-interface-guidelines/designing-for-visionos)).
- **Passthrough** shows people their real surroundings; they turn the Digital Crown to see more or less of them. Pressing the Digital Crown recenters content in front of them, and the app doesn't need to do anything to support this ([Designing for visionOS](https://developer.apple.com/design/human-interface-guidelines/designing-for-visionos), [Spatial layout](https://developer.apple.com/design/human-interface-guidelines/spatial-layout)).
- Input: people look and pinch (indirect) or touch directly. Targets at least 60x60 pt with centers 60 pt apart and 16 pt or more of space between regular-size buttons ([Spatial layout](https://developer.apple.com/design/human-interface-guidelines/spatial-layout)); add 4 pt of padding around buttons that are 60 pt or larger, and avoid small or mini buttons in a row or stack ([Buttons](https://developer.apple.com/design/human-interface-guidelines/buttons)); system hover effects show where people are looking. Don't rely on precise or prolonged gazing; never use eye position as a hidden signal.
- Windows use the visionOS glass material and adapt to surroundings; avoid opaque, flat backgrounds that block the room; keep text legible with vibrancy.
- **Ornaments** hold toolbars and tab bars outside the window (tab bar vertical on the leading side, toolbar at the bottom).
- Comfort: place content within the field of view, at comfortable distance, avoid fast motion, large moving objects, or content that follows the head; respect people's space and safety.
- Spatial audio, depth and materials should feel physical but restrained.
- Use the system's typography (body 17 pt, min 12 pt) with weight increased for legibility on glass.
- WWDC26 covered immersive environments (session 234) and Reality Composer Pro 3; check the live pages for new environment guidance.

## 9. Platform comparison table

| | iPhone | iPhone Duo outer | iPhone Duo inner | iPad | Mac | Watch | TV | Vision Pro |
|---|---|---|---|---|---|---|---|---|
| Primary nav | Tab bar | Tab bar (vertical, on the side) | Tab bar (vertical in landscape, horizontal in portrait); arrangement views for content, with navigation outside them | Tab bar ↔ sidebar | Sidebar + menu bar | Vertical pages / stack | Top tab bar | Vertical tab bar ornament |
| Body text | 17 pt | 17 pt | 17 pt | 17 pt | 13 pt | 16 pt | 29 pt | 17 pt |
| Default target | 44 pt | 44 pt | 44 pt | 44 pt | 28 pt | 44 pt | 66 pt | 60 pt |
| Input | Touch | Touch | Touch, poses | Touch, pointer, Pencil, keyboard | Pointer, keyboard (+ touch on touch Macs) | Touch, Crown | Remote focus | Eyes + hands |
| Glass | Bars, controls | Bars (vertical) | Bars (vertical in landscape) | Bars, sidebar | Toolbar, sidebar | Controls, toolbar | Tab bar, overlays | Windows, ornaments |

The iPhone Duo columns follow [Designing for iPhone Duo](https://developer.apple.com/design/human-interface-guidelines/designing-for-iphone-duo): outer display is compact width with controls on the side; inner display keeps controls on the side in landscape and horizontal bars in portrait. Body text and target sizes for iPhone Duo are the iOS values; the iPhone Duo page doesn't list separate ones.
