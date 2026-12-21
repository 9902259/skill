# Web and cross-platform interfaces

Use this reference when the requested output is web, Flutter, React Native, or an Apple-inspired prototype that cannot use Apple’s native navigation and controls. Treat Apple’s visual conventions as guidance, not a substitute for accessibility or device-specific conventions.

## Choose the right implementation
- For web pages, use links for navigation, buttons for actions, and native form controls where possible. Keep route history, deep links, browser Back, and keyboard behavior intact. For app-like React Native or Flutter screens, prefer the host’s platform-adaptive controls before drawing replacements.
- Use a readable, mostly opaque content plane. Reserve translucent material for a few floating controls. CSS `backdrop-filter` is an approximation, not Liquid Glass. Start with a sufficiently opaque background and use a feature query to add blur progressively. Choose the fallback first; use system font stacks rather than redistributing Apple fonts.
- Honor light/dark, reduced motion and high-contrast preferences. Where supported, also honor reduced transparency. Don’t make legibility depend on preference support, blur, shadow, or color alone. Preserve visible outlines and test forced colors.
- On the web, [WCAG 2.2 contrast](https://www.w3.org/WAI/WCAG22/Understanding/contrast-minimum.html) is 4.5:1 for normal text and 3:1 for qualifying large text (at least 18 CSS pt regular or 14 CSS pt bold). Measure against the actual lightest or darkest relevant backdrop. Apple’s native table uses these WCAG AA ratios in points; on the web, measure sizes in CSS pt as WCAG defines them.
- Keep navigation and actions separate. Don’t trap page focus. For true modal interactions, follow the [W3C dialog pattern](https://www.w3.org/WAI/ARIA/apg/patterns/dialog-modal/): focus inside, Escape to close when appropriate, and restore focus to the opener or a logical successor. An irreversible action should not be the accidental default.

## Verify the task, not just the screenshot
- Follow the main task with keyboard and pointer. Include a narrow viewport and long labels. With fixed bars, Tab and Shift+Tab through the last controls; their focus indicators should stay visible without manual scrolling. Prefer bars that take up layout space; if using overlays, reserve actual measured space and check [scroll padding](https://www.w3.org/WAI/WCAG22/Techniques/css/C43).
- Test the flat fallback, bright/dark content behind translucent controls, keyboard focus and browser zoom. Use a basic assistive-technology check if available. Treat automated scans and static inspection as supporting evidence, not proof a person can complete the task.
- Say what you rendered and interacted with, on which browser or device. If you could only inspect code, say which checks remain unverified. Don’t claim native behavior or WCAG conformance from this prototype alone.
