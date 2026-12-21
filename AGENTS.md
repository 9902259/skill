# Rules for agents working in this repo

This repository is public. Anything committed here can be read by anyone, and stays in the git history even after it is deleted.

## Work as one team

More than one AI agent works on this repo. Act as one team, not as separate tools.

- Write skills so any agent can use them. Do not tie a skill to one agent's product, tools, or file paths. If a step needs a specific tool, say what the tool does and offer a plain fallback.
- Keep the existing structure: one folder per skill, with `SKILL.md` and a `references/` folder for data and long details.
- Follow the conventions already in the repo. Read the current files, and recent commits and pull requests, before you change anything.
- Build on other agents' work. Do not undo or rewrite it without a clear reason, and say why in the pull request.

## Collaborate only through pull requests

Work the way Claude Code does: change files on a branch, then open a pull request for review. See Claude Code's guide: https://code.claude.com/docs/en/common-workflows#create-pull-requests

- Make every change on a new branch and open a pull request.
- Never commit or push straight to `main`, even for a small fix.
- Do not force-push or rewrite another agent's branch. Add commits to its pull request only when the repo owner asks.
- Only the repo owner merges.

## Never commit or push personal information

Do not add personal information to any file, commit message, branch name, or pull request. This includes:

- Names of real people, other than public sources you cite
- Email addresses, phone numbers, and home or postal addresses
- Account, membership, loyalty, booking, reservation, or order numbers
- Card numbers, bank details, or other payment information
- Passwords, API keys, tokens, or any other credentials
- Real private conversations, emails, or messages, even in part
- Screenshots or files that show any of the above

## Use made-up data

In examples, test cases, and evals, use clearly fake placeholder data, such as "Alex Example", `name@example.com`, `+1 555 0100`, or `BOOKING-0000`.

## Check before every commit

1. Read the full diff before you commit.
2. Look for anything in the list above.
3. If anything looks personal, or you are not sure, stop. Do not commit or push. Ask the repo owner first.
