# Liquid Glass

Liquid Glass is Apple's material and design language introduced June 9, 2025 with iOS, iPadOS, macOS (Tahoe), watchOS, tvOS and visionOS 26. It is a translucent, dynamic material that bends (lenses) and reflects the content behind it, reacts to touch, and adapts its tint and contrast to what's underneath and to the person's settings.

Live sources (fetch `.md` versions when a detail matters):
- HIG Materials: https://developer.apple.com/design/human-interface-guidelines/materials
- Adopting Liquid Glass: https://developer.apple.com/documentation/technologyoverviews/adopting-liquid-glass
- Applying Liquid Glass to custom views: https://developer.apple.com/documentation/swiftui/applying-liquid-glass-to-custom-views
- WWDC25 "Meet Liquid Glass" (219) and "Get to know the new design system" (356)

## Contents
1. The mental model
2. Where glass goes (and where it doesn't)
3. Variants, tint and color
4. Scroll edge effect and background extension
5. Shapes and concentricity
6. Motion and morphing
7. Accessibility and the person's settings
8. What later releases changed
9. APIs: SwiftUI, UIKit, AppKit
10. Adoption checklist for an existing app

## 1. The mental model

Think of two layers:

- **Content layer** (bottom): what people came for. Lists, media, documents, cards, maps. Opaque or standard materials.
- **Functional layer** (top): the controls and navigation that act on content. Floats above it on Liquid Glass. Tab bars, toolbars, sidebars, search, floating buttons, sheets, popovers, menus, alerts.

Glass makes the functional layer feel light and lets content run edge to edge underneath it, while still separating "things you press" from "things you read". Everything else in this file follows from protecting that distinction.

## 2. Where glass goes (and where it doesn't)

Do:
- Let standard components supply glass. Navigation bars, tab bars, toolbars, sidebars, sheets, popovers, menus, alerts, search fields and many controls adopt it automatically when built with current SDKs.
- Use custom glass for a small number of custom functional elements: a floating action cluster, a custom media control bar, a map's floating controls.
- Group nearby custom glass elements in one container (`GlassEffectContainer`) so they share one sampling region, blend and morph together, and render efficiently.
- Let content extend under bars to the screen edges; bars float.

Don't:
- Put glass on content: list rows, table cells, cards, tiles, text blocks, backgrounds, images. It flattens the hierarchy and makes content harder to read.
  - Exception: some controls in the content layer (sliders, toggles, steppers) turn into glass momentarily while being manipulated. That's system behaviour; don't imitate it on static content.
- Stack glass on glass (a glass button inside a glass panel). Inside a glass container, use fills, vibrancy or plain symbols for inner elements.
- Crowd the screen with many glass pieces. Use it sparingly; most screens need none beyond the system bars.
- Add custom backgrounds (solid colors, blurs, gradients, images) to navigation bars, tab bars, toolbars, sidebars or split view columns. They fight the system material and the scroll edge effect. Remove them when adopting.
- Draw shadows, borders or separators under bars to "help" them; the system handles separation.
- Recreate glass by hand with blur plus opacity in native code. Use the APIs so the material adapts to settings and future changes.

## 3. Variants, tint and color

- **Regular** (default): adapts to any content, stays legible. Use it almost everywhere.
- **Clear**: more transparent, for elements floating over visually rich media (photos, video, maps) where the media should stay visible. Use only when:
  - the element sits over media-rich content,
  - the content underneath won't suffer from a dimming layer,
  - the symbols/labels on top are bold and bright.
  If the media behind is bright, add a dark dimming layer of about 35% opacity behind clear glass. (Not needed when you use AVKit's standard playback controls; they handle it.)
- **Identity**: no effect, used to conditionally turn glass off without restructuring views.

Color:
- Glass has no inherent color. It takes color from content behind it.
- Tint to signal meaning or a primary action, not for decoration. Tint the glass background of the primary action (e.g. `.glassProminent`, `.tint()` on the glass), not just its label.
- Don't tint multiple controls on the same surface. One tinted, prominent action per area.
- Over colorful content, keep bars and controls monochrome so they don't compete.
- Labels and symbols on glass should use the system's vibrant/primary label colors so they adapt automatically; avoid hard-coded colors on glass.
- Keep brand color in the content layer (headers, hero imagery, accent color for selection), not painted across the bars.

## 4. Scroll edge effect and background extension

- **Scroll edge effect**: when content scrolls under a floating bar, the system applies a soft fade/blur at the edge so bar items stay legible. It replaces custom bar backgrounds.
  - Soft style (default on iOS/iPadOS) for most cases; hard style (more common on macOS) where the bar has text or controls that need a stronger, more opaque separation, such as column headers.
  - Use one scroll edge effect per edge per view; don't stack or mix styles in split views; don't add it where nothing scrolls under a bar.
  - Custom bars above scroll views: use `safeAreaBar(edge:alignment:spacing:content:)` in SwiftUI (or `UIScrollEdgeElementContainerInteraction` in UIKit) so the system applies the effect.
- **Background extension effect**: content (often a hero image) visually extends under a sidebar or inspector, mirrored and blurred, so the layout feels edge to edge while content stays unobscured. SwiftUI `backgroundExtensionEffect()`, UIKit `UIBackgroundExtensionView`, AppKit `NSBackgroundExtensionView`.

## 5. Shapes and concentricity

- Hardware has rounded corners; the system aligns UI to them. Nested shapes should be **concentric**: an inner element's corner radius equals the container's radius minus the inset, sharing a center.
- Three shape kinds: fixed (constant radius), capsule (radius = half height; default for glass and many buttons), concentric (derived from the container).
- Use `ConcentricRectangle` or `.rect(corners: .concentric, isUniform:)` in SwiftUI, `UICornerConfiguration` in UIKit, instead of guessing radii. Capsules fit touch-first controls; on Mac, smaller controls use rounded rectangles in denser layouts.
- Controls and groups near the screen corners should respect the corner curvature and safe area.

## 6. Motion and morphing

- Glass elements can morph into one another (e.g. a button expanding into a menu, a toolbar group splitting). Use `glassEffectID(_:in:)` with a shared `@Namespace` inside a `GlassEffectContainer`, and change state inside `withAnimation`.
- `glassEffectUnion(id:namespace:)` merges several views into one glass shape.
- Transitions: `.matchedGeometry` (morph between shapes; default when IDs match) and `.materialize` (fade/materialize in and out).
- `.interactive()` makes custom glass respond to touch (scale, bounce, shimmer) like system controls. Use it on custom glass that is tappable.
- Menus, popovers and sheets emerge from the control that opened them. Keep that source relationship (anchor confirmation dialogs to their source button).
- Keep motion purposeful; respect Reduce Motion (the system tones down glass motion; do the same for your own animations).

## 7. Accessibility and the person's settings

Glass adapts automatically when you use the APIs. Test each:
- **Reduce Transparency**: glass becomes frostier/more opaque.
- **Increase Contrast**: glass gets stronger borders and higher-contrast fills (mostly black or white).
- **Reduce Motion**: elastic and lensing motion is reduced.
- **Liquid Glass look preference**: people can choose a clearer or more tinted look (iOS 26.1 added a Clear/Tinted choice; the 27 releases are reported to have turned it into a slider and made the default slightly less transparent). Your UI must stay legible at both ends.
- Light/Dark and tinted/clear Home Screen appearances affect app icons and widgets.
- Text on glass still needs to meet contrast minimums in practice; if a custom element sits over unpredictable content and fails, use regular (not clear) glass, add a dimming layer, or move the label off the glass.

## 8. What later releases changed

- **26.1**: a setting to choose a clearer or more tinted glass appearance.
- **27 (June 2026)**: per reporting around Apple's keynote, the default glass is a little less transparent, the clear-to-tinted choice became a continuous slider, sidebars on iPadOS/macOS got an updated corner treatment, and many system icons were refreshed. The core rules above are unchanged. Before relying on a 27-specific API or behaviour, fetch the live HIG Materials page and the latest "Adopting Liquid Glass" doc; don't invent API names.
- [Apple’s temporary compatibility key](https://developer.apple.com/documentation/bundleresources/information-property-list/uidesignrequirescompatibility) was a migration aid for SDK 26. Apple says the key is ignored when building for iOS 27+, iPadOS 27+, Mac Catalyst 27+, macOS 27+, or tvOS 27+. Don’t confuse the build SDK with the deployment target; gate newer APIs and use native fallback controls on older OS versions.

## 9. APIs

### SwiftUI

```swift
// Basic glass on a custom view (default: .regular in a Capsule)
Text("Hello").font(.title).padding().glassEffect()

// Custom shape
Label("Map", systemImage: "map").padding()
    .glassEffect(in: .rect(cornerRadius: 16))

// Tint + interactivity (primary, tappable custom element)
Image(systemName: "plus").padding()
    .glassEffect(.regular.tint(.accentColor).interactive())

// Clear variant over rich media
PlaybackControls().glassEffect(.clear)

// Group and morph
@Namespace private var ns
@State private var expanded = false

GlassEffectContainer(spacing: 24) {
    HStack(spacing: 24) {
        Button { withAnimation { expanded.toggle() } } label: {
            Image(systemName: "pencil")
        }
        .glassEffect(.regular.interactive())
        .glassEffectID("pencil", in: ns)

        if expanded {
            Button { } label: { Image(systemName: "eraser") }
                .glassEffect(.regular.interactive())
                .glassEffectID("eraser", in: ns)
        }
    }
}

// Buttons
Button("Share") { }.buttonStyle(.glass)
Button("Add") { }.buttonStyle(.glassProminent)   // one primary action

// Custom bar that participates in the scroll edge effect
List(items) { ... }
    .safeAreaBar(edge: .bottom) { FilterBar() }
    .scrollEdgeEffectStyle(.soft, for: .top)

// Hero image extending under a sidebar/inspector
Image("hero").resizable().scaledToFill()
    .backgroundExtensionEffect()

// Tab bar that minimizes on scroll, with a bottom accessory
TabView {
    Tab("Today", systemImage: "sun.max") { TodayView() }
    Tab("Library", systemImage: "books.vertical") { LibraryView() }
    Tab(role: .search) { SearchView() }
}
.tabBarMinimizeBehavior(.onScrollDown)
.tabViewBottomAccessory { NowPlayingBar() }

// Toolbar grouping
.toolbar {
    ToolbarItemGroup(placement: .topBarTrailing) {
        Button("Filter", systemImage: "line.3.horizontal.decrease") { }
        Button("Sort", systemImage: "arrow.up.arrow.down") { }
    }
    // On iPhone Duo, Apple says to group items and avoid adding fixed spacing yourself.
    ToolbarSpacer(.fixed, placement: .topBarTrailing)
    ToolbarItem(placement: .topBarTrailing) {
        Button("Add", systemImage: "plus") { }
            .buttonStyle(.glassProminent)
    }
}
```

Notes:
- Apply `glassEffect` after other appearance modifiers (padding, font, frame) so it wraps the final shape.
- Limit the number of glass effects and containers on screen; each has a rendering cost.
- `GlassEffectContainer(spacing:)`: elements closer than `spacing` blend and merge as they move.
- Use `.glassEffect(.identity)` or a conditional style to turn glass off rather than branching view structure.

### UIKit and AppKit names (for wrapped views and existing code)

Write code in SwiftUI (rule 13 in `SKILL.md`). Use the UIKit and AppKit names below only to read existing code, or inside a view you wrap for SwiftUI with [`UIViewRepresentable`](https://developer.apple.com/documentation/swiftui/uiviewrepresentable) or [`NSViewRepresentable`](https://developer.apple.com/documentation/swiftui/nsviewrepresentable).

### UIKit

- `UIGlassEffect` (in a `UIVisualEffectView`), with `tintColor` and `isInteractive`.
- `UIGlassContainerEffect` to group glass views (spacing).
- Buttons: `UIButton.Configuration.glass()`, `.prominentGlass()`, `.clearGlass()`, `.prominentClearGlass()`.
- `UIScrollEdgeElementContainerInteraction` for custom bars over scroll views; scroll edge effect style per edge on scroll views.
- `UIBackgroundExtensionView` for content extending under sidebars.
- `UICornerConfiguration` for concentric/capsule corners.
- Tab bars: `tabBarMinimizeBehavior = .onScrollDown`, bottom accessory, `UISearchTab`, `UITabBarController.Mode.tabSidebar`.

### AppKit

- `NSGlassEffectView` and `NSGlassEffectContainerView`.
- `NSButton.BezelStyle.glass`.
- `NSBackgroundExtensionView`.
- Toolbars and sidebars adopt glass automatically; remove custom `NSVisualEffectView` backgrounds behind them.

## 10. Adoption checklist for an existing app

1. Build with the current SDK and look at every screen before changing anything; most bars update themselves.
2. Remove custom backgrounds, borders and shadows from navigation bars, tab bars, toolbars, sidebars and split view columns.
3. Remove custom blur/visual-effect views that sat behind bars.
4. Move actions out of tab bars into toolbars or content; put search in a search tab or toolbar per the search guidance.
5. Reduce toolbar items; group related ones; give one primary action prominence on the trailing side.
6. Replace hard-coded corner radii on containers near edges with concentric shapes.
7. Let content scroll and extend under bars; add `backgroundExtensionEffect` for hero media under sidebars.
8. Review custom controls: use system styles (`.glass`, `.glassProminent`) or apply `glassEffect` only to functional elements.
9. Check sheets (inset with glass at partial heights), popovers and menus anchor to their source.
10. Update the app icon to the layered Icon Composer format with dark, clear and tinted appearances.
11. Test with Reduce Transparency, Increase Contrast, Reduce Motion, both Liquid Glass look preferences, Light/Dark, and large Dynamic Type.
