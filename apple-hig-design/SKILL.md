---
name: apple-hig-design
description: Design, build and review UI and UX that follows Apple's Human Interface Guidelines, Liquid Glass and Apple's other official design resources, for iPhone (including iPhone Duo), iPad, Mac, Apple Watch, Apple TV and Vision Pro. Use this skill whenever someone asks for an app screen, flow, wireframe, design spec, SwiftUI interface (including moving a UIKit/AppKit screen to SwiftUI), design critique, accessibility pass or "make it feel native/Apple-like", and whenever they mention HIG, Liquid Glass, iOS 26 or 27, SF Symbols, Dynamic Type, tab bars, toolbars, sheets, app icons or Icon Composer, even if they don't say "HIG". Also use it for web or cross-platform prototypes meant to look and behave like an Apple app.
---

# Apple HIG design

This skill helps you design interfaces that feel at home on Apple platforms, the way Apple's own apps do. It packs the parts of the Human Interface Guidelines (HIG) that matter most for everyday design work, the Liquid Glass design language, and the developer APIs that make a design real.

The guidance here was checked against Apple's official pages in December 2026 (iOS/iPadOS/macOS/watchOS/tvOS/visionOS 27 era). Apple revises the HIG several times a year, so treat the numbers and rules here as a strong default and check the live page when a detail matters (see "Staying current" below).

## How to work

### 1. Pin down the context first

Before designing, know (or pick and state a sensible default for):

- **Platform(s) and devices.** iPhone, iPhone Duo, iPad, Mac (pointer, keyboard and touch display), Apple Watch, Apple TV, Vision Pro. Each has its own idioms; read `references/platforms.md` for the ones in play.
- **Deployment target.** Liquid Glass arrived with the 26 releases (June 2025). If the app must also run on 18 or earlier, say how the design degrades, using the system appearance and availability checks. The temporary `UIDesignRequiresCompatibility` key is ignored by the SDK 27 builds Apple lists; see the compatibility note in the Liquid Glass reference.
- **Output the person wants.** A written spec, SwiftUI code (native code is always SwiftUI; see rule 13), an HTML/web prototype, a critique of existing work, or Figma direction. Match it; don't hand back an essay when they asked for code.
- **The job of the screen.** What is the content, and what is the one most likely action? Apple design starts from purpose (see the design principles in `references/foundations.md`).

If something important is missing and you can't infer it, make the reasonable choice, say which, and keep going rather than stopping to ask.

### 2. Start from system components

The single biggest lever for an Apple-feeling app is using the standard components (NavigationStack, NavigationSplitView, TabView, toolbars, List/Form, sheets, menus, standard buttons and controls). They pick up Liquid Glass, Dynamic Type, Dark Mode, accessibility settings, iPhone Duo's vertical bars and future system changes for free. A custom control has to re-earn every one of those. Reach for custom only when the system has nothing that does the job, and then match system metrics, states and behaviour.

### 3. Structure in two layers

Liquid Glass splits every screen into:

- **Content layer**: your data, media, lists, cards and backgrounds. Uses opaque surfaces and, where needed, the standard materials (ultraThin to thick). No Liquid Glass here.
- **Functional layer**: navigation and controls that float above content: tab bars, sidebars, toolbars, the search entry point, floating action groups, sheets, popovers, menus. This is where Liquid Glass lives, mostly automatically.

Keep that separation clean and the rest of the Liquid Glass rules mostly follow. Read `references/liquid-glass.md` before you design any custom glass, floating control, or bar.

### 4. Apply the foundations

Use `references/foundations.md` for exact values: text styles and sizes, system and semantic colors, target sizes, spacing, contrast ratios, layout margins, safe areas, size classes, SF Symbols, Dark Mode and motion. Use `references/components.md` for component-level rules (tab bars, toolbars, search, sheets, buttons, lists, menus, alerts and more).

### 5. Design for every setting, not one screenshot

An Apple-quality design holds up when people change things. Check it against:

- Light and Dark appearance, plus Increase Contrast in both
- The person's Liquid Glass look preference (more clear or more tinted) and Reduce Transparency
- Dynamic Type from xSmall up to AX5 (layouts stack, nothing important truncates)
- Reduce Motion, VoiceOver, Voice Control, Full Keyboard Access, Bold Text
- Right-to-left languages and longer localized strings
- Every size class and window size the app can appear in (iPad and Mac windows resize freely; iPhone Duo changes size as it opens and folds)

### 6. Deliver, then self-review

Produce the requested output (templates below), then run the checklist in `references/review-checklist.md` over your own work and fix what fails before handing it over. When you critique someone else's design or code, use the same checklist and the critique format below.

## The rules that matter most

These come up in almost every task. Each has a reason; keep the reason in mind for cases the rule doesn't cover. `references/rule-groups.md` sorts the special cases: rules the repo owner chose, advice with no Apple reference, and Apple rules that agents often miss.

1. **Liquid Glass is for controls and navigation, not content.** Glass on list rows, cards or backgrounds muddies the hierarchy between what people act on and what they look at. The exception: sliders, toggles and similar controls in content take on glass briefly while someone is touching them.
2. **Use glass sparingly on custom elements.** Standard bars already have it. Add it only to the few most important custom functional elements, group them in one `GlassEffectContainer`, and never stack glass on glass.
3. **Remove custom bar backgrounds.** Custom colors or blurs behind navigation bars, tab bars, toolbars and split views fight the system glass and the scroll edge effect. Let content show through; use a scroll edge effect for legibility.
4. **Regular glass by default; clear glass only over rich media.** Clear glass needs a dimming layer (about 35% black) when the content behind it is bright.
5. **One prominent action per view, at most two, and only one of them in a toolbar** ([Buttons](https://developer.apple.com/design/human-interface-guidelines/buttons), [Toolbars](https://developer.apple.com/design/human-interface-guidelines/toolbars)). Color the background of the primary action (`.glassProminent`, `.borderedProminent`, a prominent toolbar item on the trailing side), not its label. Keep other controls monochrome, especially over colorful content.
6. **Tab bars navigate; toolbars act.** Never put actions in a tab bar. Keep the tab bar visible across sections, use short single-word labels with filled SF Symbols, and give search its own tab with `Tab(role: .search)` when search spans the app: a standard tab that opens a search page with suggestions (for exploring), or the button appearance that opens the keyboard at once (for quick lookups; on iPad with only an onscreen keyboard, leave the dedicated field unfocused initially). Search can also go in a toolbar ([Search fields](https://developer.apple.com/design/human-interface-guidelines/search-fields)).
7. **Hierarchy through the system's type, color and symbols.** Use text styles (body is 17 pt on iOS, 13 pt on macOS) so Dynamic Type works; use semantic colors (`label`, `secondaryLabel`, `systemBackground`...) so Dark Mode and Increase Contrast work; use SF Symbols so icons scale and match text weight.
8. **Comfortable targets.** 44x44 pt on iPhone/iPad/Watch (28x28 absolute minimum), 28x28 pt on Mac, 60x60 pt on Vision Pro, 66x66 pt on TV. Leave about 12 pt around bezeled controls. Around borderless ones, leave about 24 pt, measured from the visible edges of the symbol or text, not from the tap area ([Accessibility](https://developer.apple.com/design/human-interface-guidelines/accessibility)).
9. **Contrast.** For native UI, Apple’s accessibility table lists 4.5:1 up to 17 pt and 3:1 for 18 pt and up or bold. If the default colors don't reach that minimum, Apple asks that the app at least provide a higher contrast color scheme when Increase Contrast is on ([Accessibility](https://developer.apple.com/design/human-interface-guidelines/accessibility)). So prefer system colors, which have Increase Contrast variants, and check that those variants meet the minimum, rather than swapping in custom colors. For web, use the WCAG AA ratios in `references/web-and-cross-platform.md`. Check both appearances and the actual backdrop behind translucent material. Never use color as the only signal.
10. **Concentric shapes.** Corners of nested elements share a center with their container and, ultimately, the device's corners. Use `ConcentricRectangle` / `.rect(corners:isUniform:)` or UIKit's corner configuration instead of hard-coded radii.
11. **Adapt by size class, not device.** Layout decisions follow the space available. Keep functionality the same as space changes; show more of it when there's room (tab bar to sidebar, more toolbar items, a second column).
12. **Familiar beats clever.** Standard Back, Close and Cancel buttons (symbols, no hand-written "Back" text; on iPhone and iPad, Cancel and Close both appear as the system's X). In iPhone and iPad sheets with a single view, Cancel goes on the leading edge and Done on the trailing edge ([Sheets](https://developer.apple.com/design/human-interface-guidelines/sheets)); on Mac and TV, people expect the dismiss button in the main content view ([Modality](https://developer.apple.com/design/human-interface-guidelines/modality)). Swipe to dismiss, swipe actions that match the top of the context menu. People already know these.
13. **Always use SwiftUI for native code.** Write every screen, code example and fix in SwiftUI. When something exists only in UIKit or AppKit, wrap it for SwiftUI with [`UIViewRepresentable`](https://developer.apple.com/documentation/swiftui/uiviewrepresentable), [`UIViewControllerRepresentable`](https://developer.apple.com/documentation/swiftui/uiviewcontrollerrepresentable) or [`NSViewRepresentable`](https://developer.apple.com/documentation/swiftui/nsviewrepresentable) instead of writing the screen in UIKit or AppKit. When the existing app is UIKit or AppKit, including in a review, write the new or fixed screen in SwiftUI and host it with [`UIHostingController`](https://developer.apple.com/documentation/swiftui/uihostingcontroller) or [`NSHostingController`](https://developer.apple.com/documentation/swiftui/nshostingcontroller). Apple's [SwiftUI overview](https://developer.apple.com/documentation/swiftui) describes views and controls that adapt to their context across platforms, and says SwiftUI views can be integrated with UIKit, AppKit and WatchKit objects. "Always SwiftUI" is this skill's own rule: Apple supports all three frameworks, and no Apple page found says to always use SwiftUI (no Apple reference found for "always").

## Output templates

Use the one that matches the request. Adapt headings to the task; skip sections that don't apply.

**Design spec** (for "design a screen/flow"):

```
# [Screen or flow name]: [platform(s)], [OS target]
## Purpose: what people come here to do, the primary action
## Structure: navigation container, functional layer (bars, floating controls), content layer
## Layout: per size class / device, with margins and adaptive behaviour
## Components: each one, its system component, style, states
## Type, color, symbols: text styles, semantic/accent colors, SF Symbols names
## Interaction and motion: gestures with on-screen alternatives, transitions, Reduce Motion fallback
## Accessibility: labels, Dynamic Type behaviour, contrast, VoiceOver order
## Settings matrix: how it looks with Dark, Increase Contrast, Reduce Transparency, AX sizes
## Open questions
```

**Code** (always SwiftUI, per rule 13): working code built from system components, with a short note on the HIG choices that aren't obvious from the code. Include accessibility labels for icon-only buttons, text styles instead of fixed sizes, semantic colors, and previews for light/dark and a large Dynamic Type size where previews make sense.

**Critique / review**:

```
# HIG review: [what was reviewed]
## Summary: overall verdict in 2-3 sentences, the top 3 fixes
## Findings (most severe first)
- [Severity: Blocker / Major / Minor] [Area] What's wrong → why it matters (cite the HIG page) → the fix (with code or spec)
## What already works well
```

Severity guide: Blocker = fails accessibility minimums or breaks a core platform convention (custom tab bar that hides, glass on content making text unreadable, unlabeled icon buttons); Major = clearly off-platform or fragile under settings; Minor = polish.

## Web and non-native prototypes

When asked for an HTML/CSS/React prototype or a cross-platform app that should look Apple-like, read `references/web-and-cross-platform.md`. This is only for when the person asks for web or another non-native stack; native Apple-platform code is always SwiftUI (rule 13). In short: emulate the structure and behaviour (layers, bars, spacing, type scale) faithfully, approximate glass with `backdrop-filter` and honor `prefers-reduced-transparency`, `prefers-contrast` and `prefers-reduced-motion`; use the `-apple-system, system-ui` font stack rather than bundling SF fonts (Apple licenses them only for designing Apple-platform interfaces); and don't use Apple logos, product images or app icons.

## Staying current

Apple publishes every HIG page in Markdown. Append `.md` to a page URL to fetch a clean copy, for example `https://developer.apple.com/design/human-interface-guidelines/materials.md`. Each page ends with a dated change log, which shows whether it changed after this skill was written. Fetch the live page when:

- the person names an OS version newer than 27 or a device not covered here,
- a specific number or API name decides the outcome,
- you are writing guidance someone will ship or publish.

Never invent an API name. If you're not sure one exists, check the docs or describe the behaviour instead. `references/sources.md` lists the most useful pages, developer articles, WWDC sessions and design resources (UI kits, SF Symbols, Icon Composer, fonts).

## Reference files

| File | Read it when |
|---|---|
| `references/liquid-glass.md` | Any bar, floating control, custom glass, sheet, icon, or OS 26+ adoption question |
| `references/foundations.md` | You need type sizes, colors, spacing, targets, contrast, layout, symbols, motion, principles |
| `references/components.md` | Designing or reviewing specific components (navigation, tab bars, toolbars, search, sheets, buttons, lists, menus, alerts, forms, app icons) |
| `references/platforms.md` | The design targets iPad, iPhone Duo, Mac, Watch, TV or Vision Pro, or must adapt across them |
| `references/rule-groups.md` | Before you design, build or review: what the repo owner chose, what Apple doesn't say, and what Apple says but agents often miss |
| `references/review-checklist.md` | Before handing over any design or code, and for every critique |
| `references/web-and-cross-platform.md` | The output is HTML/CSS/JS/React, Flutter, React Native or another non-native stack |
| `references/sources.md` | You need an official link, a WWDC session, or a design resource |
