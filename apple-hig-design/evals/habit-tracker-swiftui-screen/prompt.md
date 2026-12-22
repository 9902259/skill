---
max_turns: 20
timeout_seconds: 600
# What the agent under test needs to do, in plain words. Map each item to
# your agent's own tools. If the agent can't load skills, have it read
# SKILL.md and the references/ files directly; if it can't run commands,
# copy the input files into place by hand.
capabilities: [read files, search file names and contents, load this skill, write and edit files, run shell commands]
---

I'm building a habit tracker for iPhone (iOS 26 and up). Can you write the SwiftUI for the main app structure and the Today screen? Today shows my habits for the day with a way to check them off, there should be a way to add a new habit, plus History and Insights sections and search across habits. I want it to look and feel like a current Apple app with the new Liquid Glass look. Put the code in a single file called HabitApp.swift and add a short notes.md explaining your design choices. If you can’t run a native build or interaction test, report that separately. If Xcode and an iOS Simulator SDK are available, type-check or build HabitApp.swift against its minimum supported iOS 26 deployment target, report command, SDK and result; otherwise mark native compilation not run. Do not report a source inspection as a successful build.
