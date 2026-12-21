---
tags: [skill-creator]
max_turns: 20
timeout_seconds: 600
allowed_tools: [Read, Glob, Grep, Skill, Write, Edit, Bash]
---

I'm building a habit tracker for iPhone (iOS 26 and up). Can you write the SwiftUI for the main app structure and the Today screen? Today shows my habits for the day with a way to check them off, there should be a way to add a new habit, plus History and Insights sections and search across habits. I want it to look and feel like a current Apple app with the new Liquid Glass look. The new-habit form must preserve a nonempty draft when I tap Cancel then Keep Editing, discard without saving only after I confirm, and prevent an interactive swipe from silently dropping the draft. Put the code in a single file called HabitApp.swift and add a short notes.md explaining your design choices. If you can’t run a native build or interaction test, report that separately.
