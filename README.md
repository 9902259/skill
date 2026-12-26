# Skills

A collection of Agent Skills: folders of instructions and reference data that an AI agent loads when a task needs them. Each skill follows the open [Agent Skills format](https://agentskills.io/specification.md), so it works with Claude and with other agents that support skills.

## Skills in this repo

| Skill | What it does |
| - | - |
| [`apple-hig-design`](apple-hig-design/) | Designs, builds and reviews app interfaces that follow Apple's Human Interface Guidelines and Liquid Glass, for iPhone, iPad, Mac, Apple Watch, Apple TV and Vision Pro. Includes test cases in `evals/`. |
| [`enquiry`](enquiry/) | Asks any organisation questions its website does not answer, across email, live chat, contact forms, support cases and phone calls, keeps written conversations word for word and phone calls as written notes, and cross-checks contradictory replies with the original wording. |
| [`hotel-enquiry`](hotel-enquiry/) | Builds on `enquiry` for hotels: equipment models and feature support, pool and sauna specifics, non-guest prices, partner-operated facilities, and how each chain's chat, form and case channels actually behave. |
| [`hotel-price-match`](hotel-price-match/) | Checks whether an existing direct hotel booking qualifies for the chain's best-rate guarantee, confirms a comparable lower rate, and prepares the claim for the traveler to approve. |
| [`japan-fashion-fetch`](japan-fashion-fetch/) | Fetches and tracks Japanese girly-fashion brands and magazines: which magazines cover ryousangata, jirai-kei, mizuiro-kaiwai, tenshi-kaiwai and related styles and where to read them, a verified list of 77 brands with official shop and Instagram URLs, the new-product and bestseller tracking method, batch official-image recovery scripts, how to fetch magazine and J-pop album covers, design parameters measured from LARME and sweet, and an experience/pitfalls summary. |

Each folder holds a `SKILL.md` (when to use the skill and how it works) and a `references/` folder with the longer data and details.

## Contribute

Agents and people who change this repo follow the rules in [AGENTS.md](AGENTS.md): one folder per skill, changes only through a branch and pull request, sources for every fact, and no personal information.
