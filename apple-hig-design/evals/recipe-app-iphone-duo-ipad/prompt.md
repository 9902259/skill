---
max_turns: 20
timeout_seconds: 600
# What the agent under test needs to do, in plain words. Map each item to
# your agent's own tools. If the agent can't load skills, have it read
# SKILL.md and the references/ files directly; if it can't run commands,
# copy the input files into place by hand.
capabilities: [read files, search file names and contents, load this skill, write and edit files, run shell commands]
---

We have a recipe app on iPhone today: a tab bar with Discover, My Recipes, Shopping List and a recipe detail screen with ingredients, steps and a "Start Cooking" mode. We want to bring it to iPad and the new iPhone Duo. Write a design spec (design-spec.md) for how the navigation, recipe detail and cooking mode should adapt across iPhone, iPhone Duo (outer and inner displays, folding) and iPad, following Apple's current guidelines. Include a short table or list covering the closed outer display, open landscape and portrait, a partially folded or tabletop pose, and an iPad window resizing. Explain how the same navigation and cooking task remain available in each state.
