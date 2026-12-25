# Foundations

Exact values for everyday design decisions. Numbers are from the HIG as checked in December 2026; fetch the live page (append `.md`) if a number is decisive.

## Contents
1. Design principles
2. Typography
3. Color
4. Layout
5. Accessibility minimums
6. SF Symbols and icons
7. Dark Mode
8. Motion
9. Writing (UI copy)
10. Inclusion, privacy and feedback

## 1. Design principles

Apple reintroduced its design principles in June 2026 (WWDC26 session "Principles of great design"). Use them to justify decisions and to judge trade-offs:

| Principle | What it means in practice |
|---|---|
| Purpose: make something meaningful | Every screen creates real value; keep each one focused on its job. |
| Agency: let people do things their own way | Stay out of the way; support undo and recovery from mistakes; let people customize where it helps. |
| Responsibility: act in people's best interest | Be transparent about what happens; keep people's information safe; ask for permissions in context with a reason. |
| Familiarity: build on what people know | Consistent visuals and behaviour; standard components and gestures; clear feedback for every action. |
| Flexibility: adapt to diverse contexts | Design for everyone (accessibility, languages); preserve context across sizes and devices; consider every input method. |
| Simplicity: be clear and direct | Include just what's necessary; be concise; establish a clear hierarchy. |
| Craft: care about every detail | Experiment and iterate; get spacing, alignment, motion and copy right. |
| Delight: make it human | Moments of personality that serve the task. Don't mistake delight for decoration. |

The 2025 design system's trio still holds: **hierarchy** (controls float above content), **harmony** (shapes align with hardware and each other), **consistency** (designs adapt across platforms and sizes).

## 2. Typography

### Fonts
- **SF Pro** (iOS, iPadOS, macOS, tvOS, visionOS), **SF Compact** (watchOS), **SF Mono** (code), **New York** (serif, for reading-heavy or editorial UI). SF Pro Rounded for friendly accents.
- Use the system font via APIs (`.font(.body)`, `UIFont.preferredFont(forTextStyle:)`) rather than naming font files, so optical sizes, tracking and Dynamic Type work automatically. Don't embed the system fonts in your app bundle.
- Custom fonts are fine for branding; still support Dynamic Type (`Font.custom(_:size:relativeTo:)`, `UIFontMetrics`) and keep them legible at small sizes.
- Avoid Ultralight, Thin and Light weights for UI text; prefer Regular, Medium, Semibold, Bold. Use weight and size, not many typefaces, for hierarchy.
- Minimize the number of typefaces (one or two).

### Minimum sizes (default / minimum)
| Platform | Default | Minimum |
|---|---|---|
| iOS, iPadOS | 17 pt | 11 pt |
| macOS | 13 pt | 10 pt |
| tvOS | 29 pt | 23 pt |
| visionOS | 17 pt | 12 pt |
| watchOS | 16 pt | 12 pt |

### iOS/iPadOS text styles (Large, the default Dynamic Type size)
| Style | Weight | Size / leading (pt) |
|---|---|---|
| Large Title | Regular | 34 / 41 |
| Title 1 | Regular | 28 / 34 |
| Title 2 | Regular | 22 / 28 |
| Title 3 | Regular | 20 / 25 |
| Headline | Semibold | 17 / 22 |
| Body | Regular | 17 / 22 |
| Callout | Regular | 16 / 21 |
| Subheadline | Regular | 15 / 20 |
| Footnote | Regular | 13 / 18 |
| Caption 1 | Regular | 12 / 16 |
| Caption 2 | Regular | 11 / 13 |

Emphasized variants use heavier weights. Sizes scale with Dynamic Type from xSmall to xxxLarge, then five accessibility sizes (AX1 to AX5); Body reaches 53 pt at AX5.

### macOS text styles (macOS has no Dynamic Type; people change size in Accessibility settings)
| Style | Weight | Size / leading (pt) |
|---|---|---|
| Large Title | Regular | 26 / 32 |
| Title 1 | Regular | 22 / 26 |
| Title 2 | Regular | 17 / 22 |
| Title 3 | Regular | 15 / 20 |
| Headline | Bold | 13 / 16 |
| Body | Regular | 13 / 16 |
| Callout | Regular | 12 / 15 |
| Subheadline | Regular | 11 / 14 |
| Footnote | Regular | 10 / 13 |
| Caption 1 | Regular | 10 / 13 |
| Caption 2 | Medium | 10 / 13 |

watchOS, tvOS and visionOS have their own tables; fetch https://developer.apple.com/design/human-interface-guidelines/typography.md for them.

### Dynamic Type behaviour
- Support text sizes up to at least 200% (140% on watchOS). Every text style must grow; nothing that matters may be clipped.
- At accessibility sizes, switch horizontal layouts to vertical stacks (`ViewThatFits`, `dynamicTypeSize.isAccessibilitySize`, `AnyLayout`), wrap instead of truncate, and let rows grow in height ([Typography](https://developer.apple.com/design/human-interface-guidelines/typography) suggests considering a stacked layout, with text above secondary items). See the row example in components.md, section 9.
- Keep symbols scaling with text (SF Symbols do this automatically with text styles).
- Minimize truncation; when unavoidable, truncate the least important part and provide the full text elsewhere.
- Test the largest accessibility size and the smallest size.

## 3. Color

### Principles
- Use color to communicate (status, interactivity, grouping), not as the only carrier of meaning; pair it with text, shape or symbols.
- Choose one **accent color** (tint) for interactive elements and selection; use it consistently. Don't use the same color for interactive and non-interactive elements.
- Prefer **system colors** and **semantic colors**; they adapt to Light/Dark, Increase Contrast, vibrancy and the glass look. Don't hard-code their RGB values (they change between releases).
- When you define custom colors, supply variants for Light, Dark, and Increased Contrast (both appearances) in the asset catalog, even if the app ships a single appearance, because Liquid Glass and accessibility settings still adapt around them.
- Don't redefine semantic meanings (e.g. using `label` for a background, or red for "success").
- Keep brand color mostly in the content layer; keep bars and controls neutral unless tinting a primary action.
- Test colors in different lighting, on different displays, with color-blindness simulators, and with Increase Contrast.

### Semantic colors (iOS/iPadOS names; SwiftUI/UIKit)
- Text: `label`, `secondaryLabel`, `tertiaryLabel`, `quaternaryLabel`, `placeholderText`, `link`.
- Separators: `separator`, `opaqueSeparator`.
- Backgrounds for plain content: `systemBackground` → `secondarySystemBackground` → `tertiarySystemBackground` (each level layered on the previous).
- Backgrounds for grouped content (Settings-style lists): `systemGroupedBackground` → `secondarySystemGroupedBackground` → `tertiarySystemGroupedBackground`.
- Fills for small controls/shapes: `systemFill` … `quaternarySystemFill`.
- Grays: `systemGray` through `systemGray6`.
- SwiftUI: `.primary`, `.secondary`, `.tertiary`, `.quaternary` foreground styles; `Color(.systemBackground)` etc.; `.background`, `.tint`.
- macOS has its own set (`labelColor`, `windowBackgroundColor`, `controlBackgroundColor`, `selectedContentBackgroundColor`, `controlAccentColor`, …). Respect the person's accent color on Mac unless the app has strong reason to override.

### System colors
Red, Orange, Yellow, Green, Mint, Teal, Cyan, Blue, Indigo, Purple, Pink, Brown (plus grays). Each has Light, Dark and increased-contrast variants. Example (2025 values): Blue is about RGB 0,136,255 in light and 0,145,255 in dark. Use `Color.blue`/`UIColor.systemBlue` and never copy the numbers into code.

### Contrast
Native minimums, from [Apple HIG Accessibility](https://developer.apple.com/design/human-interface-guidelines/accessibility), which lists the WCAG Level AA values that Accessibility Inspector uses:

| Text size | Text weight | Minimum contrast ratio |
|-----------|-------------|------------------------|
| Up to 17 pt | All | 4.5:1 |
| 18 pt | All | 3:1 |
| All | Bold | 3:1 |

- Check both light and dark appearances. If the default colors fall short, at least provide a higher-contrast scheme when Increase Contrast is on. Also check representative backgrounds behind translucent text.
- Prefer system-defined colors: they have accessible variants that adapt automatically to Increase Contrast and to light and dark ([Accessibility](https://developer.apple.com/design/human-interface-guidelines/accessibility)). When a system color falls short of the minimum by default, keep it and check that its Increase Contrast variant meets the minimum, rather than replacing it with a custom color.
- Aim higher than the minimum for body text and for small bold labels; that is advice, not Apple's rule.
- On the web, apply WCAG's own text contrast rule instead of this table: see `web-and-cross-platform.md`.
- Non-text UI (icons that carry meaning, control boundaries) should reach at least 3:1 against adjacent colors. **No Apple reference found:** this ratio comes from [WCAG 2.2 SC 1.4.11](https://www.w3.org/WAI/WCAG22/Understanding/non-text-contrast.html), not Apple's pages.
- Text on glass: rely on system vibrant label colors; verify legibility over bright, dark and busy content.

## 4. Layout

- Design for **size classes** (compact/regular width and height) and available space, not device models. iPad apps run in resizable windows; Mac windows resize; iPhone Duo changes width as it opens.
- Respect **safe areas** and **layout margins**: keep interactive content inside the safe area (avoid the Dynamic Island, sensor housing, Home indicator, rounded corners, and iPhone Duo's fold and camera regions). Backgrounds and media may extend full-bleed.
- **Hierarchy**: put the most important content and actions near the top and leading side (reading order); group related items; use spacing, alignment and size to show relationships rather than lines and boxes.
- **Spacing**: about 12 pt around bezeled controls and about 24 pt around non-bezeled (borderless) elements so targets don't collide. Measure the 24 pt from the element's visible edges ([Accessibility](https://developer.apple.com/design/human-interface-guidelines/accessibility)), so padding inside a 44 pt tap area counts toward it. Use the system's layout margins and default padding rather than hard-coding (they're about 16 pt at compact iPhone widths and 20 pt at wider ones; **no Apple reference found** for these two numbers on the [Layout](https://developer.apple.com/design/human-interface-guidelines/layout) page).
- **Alignment**: align text and controls to a consistent leading edge; use the system list/form insets.
- **Controls vs content**: controls float on glass above content and the scroll edge effect separates them; don't add separators or backgrounds to fake that separation.
- **Edge to edge**: let scrolling content run under bars to the screen edges; scroll views handle insets so content doesn't start hidden under bars.
- **Platform specifics**: tvOS safe area 60 pt top/bottom and 80 pt sides; visionOS centers of targets at least 60 pt apart, with 16 pt or more between regular-size buttons and 4 pt of padding around buttons of 60 pt or more ([Spatial layout](https://developer.apple.com/design/human-interface-guidelines/spatial-layout), [Buttons](https://developer.apple.com/design/human-interface-guidelines/buttons)); macOS avoid controls along the bottom edge of a window; watchOS keep two or three controls per row at most.
- Adapt by showing **more** in more space (extra columns, sidebar instead of tab bar, inspector) while keeping the same capabilities in less space.

## 5. Accessibility minimums

| Platform | Default control size | Minimum control size |
|---|---|---|
| iOS, iPadOS | 44 x 44 pt | 28 x 28 pt |
| macOS | 28 x 28 pt | 20 x 20 pt |
| tvOS | 66 x 66 pt | 56 x 56 pt |
| visionOS | 60 x 60 pt | 28 x 28 pt (mini visual size; aim for a 60 x 60 pt hit region) |
| watchOS | 44 x 44 pt | 28 x 28 pt |

Source: [Accessibility](https://developer.apple.com/design/human-interface-guidelines/accessibility). On visionOS, 28 pt is the mini button size; Apple's [Buttons](https://developer.apple.com/design/human-interface-guidelines/buttons) page says the area people can select should still be at least 60x60 pt.

A small glyph can have a larger hit region (`contentShape`, padding, `frame(minWidth:minHeight:)`).

Also:
- **VoiceOver**: every meaningful element has a concise label (don't include "button"; the trait says it), hints only when needed, logical reading order, grouped elements where it helps (`accessibilityElement(children: .combine)`), custom actions for swipe-only actions, rotor support for long content. Hide decorative images.
- **Voice Control and Full Keyboard Access**: visible labels match accessibility labels; everything reachable by keyboard.
- **Gestures**: always provide an on-screen alternative to custom gestures; avoid complex or timed gestures.
- **Color**: never color alone; support Differentiate Without Color.
- **Motion**: respect Reduce Motion (see §8); no flashing content.
- **Time**: don't auto-dismiss content people need to read or act on; if a timeout is needed, make it long and adjustable.
- **Settings to honor**: Bold Text, Increase Contrast, Reduce Transparency, Smart Invert (mark images/media to not invert), Button Shapes, Larger Text, Dim Flashing Lights, Prefer Cross-Fade Transitions.
- **Assistive Access**: if relevant, provide a simplified experience for people with cognitive disabilities.
- **Accessibility Nutrition Labels** on the App Store describe supported features; design so you can honestly claim VoiceOver, Voice Control, Larger Text, Dark Interface, Differentiate Without Color, Sufficient Contrast, Reduced Motion, Captions and Audio Descriptions where they apply.
- Test with Accessibility Inspector and with the real assistive technologies.

## 6. SF Symbols and icons

- SF Symbols 27 (2026; the [SF Symbols download](https://developer.apple.com/sf-symbols/) is SF Symbols 27): over 7,000 symbols, 9 weights, 3 scales (small, medium, large), rendering modes monochrome, hierarchical, palette, multicolor; variable values; animations (bounce, pulse, variable color, replace, appear/disappear, breathe, rotate, wiggle, draw on/off).
- Use symbols for standard actions so meaning is familiar: share `square.and.arrow.up`, add `plus`, delete `trash`, more `ellipsis`, cancel or close `xmark`, done or save `checkmark`, back `chevron.backward`, search `magnifyingglass`, settings `gearshape`, filter `line.3.horizontal.decrease`, rename `pencil` (Apple's [standard icons](https://developer.apple.com/design/human-interface-guidelines/icons) give `pencil` for Rename, not Edit; write Edit as a word), favorite `heart`/`star`.
- Match symbol weight and scale to adjacent text; let symbols follow text styles so they scale with Dynamic Type.
- Tab bars use **filled** variants; toolbars and navigation bars typically use outline variants; the system often picks the right variant automatically.
- Don't use SF Symbols or Apple product images as your app icon or logo. Make custom symbols from templates in the SF Symbols app.
- Give icon-only buttons accessibility labels (`Label("Add", systemImage: "plus")` provides one).

## 7. Dark Mode

- Support both appearances; use semantic colors and asset catalog variants so the switch is automatic.
- In Dark Mode, backgrounds have base and elevated levels for layered content like sheets and popovers; system backgrounds handle this.
- Provide dark variants of images and illustrations where needed.
- Avoid offering an app-specific appearance setting; respect the system setting. In rare cases, such as immersive media viewing, an app can use only a dark appearance ([Dark Mode](https://developer.apple.com/design/human-interface-guidelines/dark-mode)). Offering a switch for another strong reason, such as media editing, is this skill's own exception (**no Apple reference found**).
- Check contrast in both, plus Increase Contrast in both. At a minimum, contrast between colors should be no lower than 4.5:1; for custom foreground and background colors, aim for 7:1, especially for small text ([Dark Mode](https://developer.apple.com/design/human-interface-guidelines/dark-mode)).
  - Apple's pages differ here: the Dark Mode page gives 4.5:1 as the minimum with no exceptions, while the more recently updated [Accessibility](https://developer.apple.com/design/human-interface-guidelines/accessibility) page allows 3:1 for 18 pt or bold text and, when the default colors fall short, accepts a higher contrast color scheme under Increase Contrast. This skill follows the Accessibility page (see the Contrast section above), as the repo owner chose.

## 8. Motion

- Motion should communicate (where something came from, what changed, what's possible), not decorate. Keep it brief and interruptible; people shouldn't wait on animations.
- Prefer system transitions (navigation push, sheets, zoom transitions with `navigationTransition(.zoom(sourceID:in:))`, matched geometry, glass morphing); they're consistent and respect settings.
- Use springs with natural timing; avoid long or bouncy animations for frequent actions.
- **Reduce Motion**: tighten springs to reduce bounce, replace sliding/zooming/parallax with fades or dissolves, avoid animating blur and depth, stop auto-playing animated effects. Read `@Environment(\.accessibilityReduceMotion)`.
- Haptics: use system feedback (`sensoryFeedback`, `UIFeedbackGenerator`) consistently with their meaning (success, warning, error, selection); don't overuse.

## 9. Writing (UI copy)

From the HIG Writing page and WWDC26 "Craft clear names":
- Be clear, concise, specific. Use words people use, not internal jargon.
- Write action labels as verbs (Save, Add Event, Share Photo). Alert buttons describe the result ("Delete Draft", not "OK", when it deletes).
- Use **title case** for button labels, menu items, tab and navigation titles, toolbar labels and list section headers; use sentence case for longer descriptive text and alert messages. Follow the Apple Style Guide. Sources: title-style section headers come from [Adopting Liquid Glass](https://developer.apple.com/documentation/technologyoverviews/adopting-liquid-glass). The HIG [Writing](https://developer.apple.com/design/human-interface-guidelines/writing) page itself says to choose a capitalization style for each type of UI element and use it consistently; Apple's [Buttons](https://developer.apple.com/design/human-interface-guidelines/buttons), [Menus](https://developer.apple.com/design/human-interface-guidelines/menus) and [Alerts](https://developer.apple.com/design/human-interface-guidelines/alerts) pages ask for title-style capitalization on button labels, menu items and alert buttons. **No Apple reference found** for title case on tab labels or navigation titles.
- Keep titles short (under about 15 characters in toolbars) and don't use the app's name as a screen title.
- Errors: say what happened and how to fix it; no blame, no bare codes.
- Empty states: explain what goes here and offer the action to add the first item.
- Permissions: explain the benefit in the purpose string; ask at the moment of need.
- Be inclusive: gender-neutral language, avoid idioms; plan for localization (text can grow 30-50%; **no Apple reference found** for this number), right-to-left layout, and locale formats (formatters for dates, numbers, units, names).
- Name features and actions consistently everywhere.

## 10. Inclusion, privacy and feedback

- **Inclusion**: diverse imagery, no stereotypes, gender-neutral defaults, respect names and pronouns, support RTL and localization.
- **Privacy**: request only what's needed, explain why, offer limited-access options (PhotosPicker without full library access, approximate location), don't block core functions behind permissions, use system pickers.
- **Feedback**: every action gets a visible result (state change, progress, confirmation). Activity indicators for unknown durations, progress views for known ones; avoid blocking modal progress. Prefer undo for reversible destructive actions; confirm the irreversible ones.
- **Onboarding**: get people into the app quickly; teach in context instead of long tutorials; defer sign-in until needed; launch screens should look like the first screen without text.
