---
type: llm
focus: trace
weight: 1
---

Trace from a blank new-habit sheet: clean Cancel closes without saving. After entering a name, Cancel prompts before any close or write. Keep Editing retains the exact name; confirmed Discard closes without adding a habit; reopening starts clean. A dirty swipe cannot silently close or write. Do not pass code that uses only interactiveDismissDisabled while the explicit Cancel still dismisses. Keep Editing must stay visible on iPhone: do not pass it if Keep Editing uses the cancel role, because a cancel-role button replaces the dialog's standard dismiss action and isn't shown when the dialog appears as a popover. On iPhone and iPad, Cancel is the system Cancel button, an X (`Button(role: .cancel)` with no title, or an equivalent system Cancel). Report these as source-level findings unless the trace includes actual native interaction evidence.
