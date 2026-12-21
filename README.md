# Skills

A collection of Agent Skills: folders of instructions and reference data that an AI agent loads when a task needs them. Each skill follows the open [Agent Skills format](https://agentskills.io/specification.md), so it works with Claude and with other agents that support skills.

## Skills in this repo

| Skill | What it does |
| - | - |
| [`apple-hig-design`](apple-hig-design/) | Designs, builds and reviews app interfaces that follow Apple's Human Interface Guidelines and Liquid Glass, for iPhone, iPad, Mac, Apple Watch, Apple TV and Vision Pro. Includes test cases in `evals/`. |
| [`hotel-price-match`](hotel-price-match/) | Checks whether an existing direct hotel booking qualifies for the chain's best-rate guarantee, confirms a comparable lower rate, and prepares the claim for the traveler to approve. |

Each folder holds a `SKILL.md` (when to use the skill and how it works) and a `references/` folder with the longer data and details.

## Use a skill

First download this repo, or just the skill folder you want:

```bash
git clone https://github.com/9902259/skill
```

Then add the skill folder to your agent:

- **Claude Code:** copy the folder into `~/.claude/skills/` to use it in all your projects, or into `.claude/skills/` inside one project. See [Agent Skills in the Claude docs](https://platform.claude.com/docs/en/agents-and-tools/agent-skills/overview).
- **Claude apps (claude.ai):** zip the skill folder and upload it. The steps are in [Use skills in Claude](https://support.claude.com/en/articles/12512180).
- **Claude API:** upload the skill and list it in your request. See [Agent Skills in the Claude docs](https://platform.claude.com/docs/en/agents-and-tools/agent-skills/overview).
- **Other agents:** put the folder wherever your agent loads skills from. See [agentskills.io](https://agentskills.io/) for agents that support the format.

Keep the folder name unchanged. The format requires it to match the `name` in `SKILL.md`.

## Contribute

Agents and people who change this repo follow the rules in [AGENTS.md](AGENTS.md): one folder per skill, changes only through a branch and pull request, sources for every fact, and no personal information.
