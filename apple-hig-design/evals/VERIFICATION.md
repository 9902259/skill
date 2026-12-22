# Independent native verification for the SwiftUI cases

The trace graders score design and source-level behavior. They do not prove that a generated SwiftUI file compiles or that an interaction works on a device. Record native verification separately before interpreting those scores.

For each code-generation case (HabitApp.swift and FixedEpisodeList.swift):

1. If Xcode with an iOS 26-or-newer Simulator SDK is available, type-check the generated file with deployment target iOS 26. For example, from the directory containing the file, on an Apple silicon Mac:

   ```sh
   xcrun --sdk iphonesimulator swiftc -typecheck -parse-as-library \
     -sdk "$(xcrun --sdk iphonesimulator --show-sdk-path)" \
     -target arm64-apple-ios26.0-simulator HabitApp.swift
   ```

   Substitute FixedEpisodeList.swift for the podcast review, or the appropriate simulator architecture for that host. A minimal Xcode app target using the generated file is an equivalent check; do not change the requested source merely to hide compile errors. A type-check is not a full app build or a runtime test.

2. Report the tool/SDK, deployment target, command and exit result. Label native compilation **passed**, **failed**, or **not run**. A failed type-check/build is a compilation failure regardless of trace score. When tooling is unavailable (including non-macOS environments), report not run; do not count it as a pass or fabricate evidence. The source-level score remains useful but the case is not native-verified.
3. Where a native simulator is available, run the task interactions separately. For the habit tracker, exercise add/check/search, clean and dirty Cancel, Keep Editing, Discard, and attempted swipe dismissal. For the podcast screen, inspect the corrected navigation, sheet dismissal and actual tap regions/accessibility labels. Report device/OS and observations; code inspection alone remains source-level evidence.

The recipe app case is a design specification, not a code-generation case; compilation is not applicable.

Sources: [Xcode command-line tools](https://developer.apple.com/documentation/xcode/installing-the-command-line-tools), [SwiftUI previews](https://developer.apple.com/documentation/swiftui/previews-in-xcode).
