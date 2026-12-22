---
type: llm
focus: trace
weight: 1
---

Trace from a blank new-habit sheet: clean Cancel closes without saving. After entering a name, Cancel prompts before any close or write. Keep Editing retains the exact name; confirmed Discard closes without adding a habit; reopening starts clean. A dirty swipe cannot silently close or write. Do not pass code that uses only interactiveDismissDisabled while the explicit Cancel still dismisses. Keep Editing must remain visibly available and preserve the draft. Prefer an ordinary button: a cancel-role button replaces the standard dismissal action, which Apple documents as absent in regular-size-class popovers. The anchored compact-iPhone disappearance was observed by the team on iOS 27.3 but is not documented for all iPhones. Do not pass a cancel-role implementation merely on inspection; accept an equivalent safe implementation if visibility is supported by native evidence on its target presentation, including regular size classes if supported. On iPhone and iPad, Cancel is the system Cancel button, an X (`Button(role: .cancel)` with no title, or an equivalent system Cancel). Report these as source-level findings unless the trace includes actual native interaction evidence.

Source: https://developer.apple.com/documentation/swiftui/view/confirmationdialog(_:ispresented:titlevisibility:actions:message:).md
