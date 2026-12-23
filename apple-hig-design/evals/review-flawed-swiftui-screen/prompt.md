---
max_turns: 20
timeout_seconds: 600
# What the agent under test needs to do, in plain words. Map each item to
# your agent's own tools. If the agent can't load skills, have it read
# SKILL.md and the references/ files directly; if it can't run commands,
# copy the input files into place by hand.
capabilities: [read files, search file names and contents, load this skill, write and edit files, run shell commands]
---

Our designer left and I inherited this SwiftUI screen for our podcast app (iOS 26). Can you review it against Apple's guidelines and Liquid Glass, tell me what's wrong in order of importance, and give me a fixed version? Write the review to review.md and the fixed code to FixedEpisodeList.swift.

If Xcode and an iOS Simulator SDK are available, type-check or build FixedEpisodeList.swift against iOS 26 and report command, SDK and result in review.md. If unavailable, mark native compilation not run. Separate source findings from actual native interaction evidence.

Input files: EpisodeList.swift
