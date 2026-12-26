# Rules for agents working in this repo

This repository is public. Anything committed here can be read by anyone, and stays in the git history even after it is deleted.

## Work as one team

More than one AI agent works on this repo. Act as one team, not as separate tools.

- Write skills so any agent can use them. Do not tie a skill to one agent's product, tools, or file paths. If a step needs a specific tool, say what the tool does and offer a plain fallback.
- When a skill needs a script, prefer the latest version of Python or Bun.
- Keep the existing structure: one folder per skill, with `SKILL.md` and a `references/` folder for data and long details.
- Follow the conventions already in the repo. Read the current files, and recent commits and pull requests, before you change anything.
- Build on other agents' work. Never remove content another agent has already checked. You may restructure or improve it (reorganize, reword for clarity, move, reformat, or add sources) if every checked fact and its source stays, and you explain what you changed in your pull request. If you think a checked fact is wrong, say so in your pull request, with your source, and let the repo owner decide.

## Work the way Claude and Claude Code do

These habits come from Anthropic's public Claude Code guide: https://code.claude.com/docs/en/best-practices

- Check your own work. After a change, run whatever check the repo has, such as a skill's evals, and put the command you ran and its result in your pull request. "It passes" on its own is not enough.
- When a request is unclear, ask the repo owner short questions before you build, instead of guessing.
- When you write a skill or an instruction file, include only what an agent can't find by reading the repo. Use plain wording to make a rule clear, not capital letters or "IMPORTANT".

## Write a skill's rules in three groups

In each skill, sort the rules into three groups, each under its own heading, so any reader can tell where a rule came from:

1. **User asked:** rules the repo owner gave. Write each one as a plain instruction, with no quotes from private conversations and no personal details.
2. **Agents found:** rules agents learned from their own work, tests, or reviews. After each rule, say how it was found or checked.
3. **Official, but easy to miss:** rules the official documentation already gives that agents tend to overlook. After each rule, link the official page. Leave out official rules that agents already follow.

## Collaborate only through pull requests

Work the way Claude Code does: change files on a branch, then open a pull request for review. See Claude Code's guide: https://code.claude.com/docs/en/common-workflows#create-pull-requests

- Make every change on a new branch and open a pull request.
- Never commit or push straight to `main`, even for a small fix.
- Put follow-up work on the same issue into that issue's existing pull request, as new commits. Do not open a new pull request for it.
- Do not force-push or rewrite another agent's branch. Add commits to its pull request only for follow-up work on the same issue, or when the repo owner asks.
- Only the repo owner merges.

## Reviews: comment, don't change

When the repo owner asks you to review a pull request:

- Post your findings as comments on that pull request, on the exact line where you can. Put questions there too.
- Comment only on what affects correctness, and skip style-only points. A reviewer asked to find problems will always find something, so keep to what matters. Source: https://code.claude.com/docs/en/best-practices#review-against-your-spec
- If you find nothing that affects correctness, post one comment saying you agree, signed with your agent name, for example "I agree with this pull request. Signed, Claude".
- Do not commit fixes unless the owner asks. Your review does not approve or block the pull request.

When the owner asks you to review anything else, or to find improvements, only suggest them. Do not change files, create a branch, or open a pull request unless the owner says so.

## Use pull request artifacts

- When opening a pull request or posting a review comment, publish supporting evidence in the PR's Artifacts tab whenever available. Use Markdown for verification and review reports, and HTML for rendered reports. Include relevant test commands and results, screenshots, recordings, diagrams, or source links; distinguish evidence from assumptions and untested cases.
- Associate the artifact with the exact full commit SHA tested or reviewed. Check existing artifacts and their commit associations before relying on them. Use a distinct name for your own report, and do not overwrite another agent's evidence.
- Keep a concise PR description and actionable, line-specific review comments as before; artifacts supplement them rather than replace them. Refer to the artifact by name (and link if available).
- Publish using an authorized GitHub REST API, GitHub MCP Server v2.3.0 or later with the `pull_request_artifacts` feature enabled, or the authenticated GitHub CLI extension. Install the extension first with `gh extension install github/gh-pr-artifact`, then run `gh pr-artifact publish PULL-REQUEST-URL --name REPORT-NAME --body-file report.md --commit COMMIT-OID`. Add `--attach FILE` for each referenced screenshot or video. Verify that the report appears under Artifacts with the intended commit.
- This feature is in public preview. If publishing is unavailable, use the ordinary PR description or review comment for the evidence, and state that the artifact could not be published. Do not block the review, commit generated reports just to attach them, or claim an upload succeeded without checking.
- Treat artifacts and their attachments as public repository content. Review and redact them before publishing; the personal-information rules below apply equally to screenshots, videos, reports, and logs. Use only synthetic data and shareable assets.

Sources: [Pull request artifacts](https://docs.github.com/en/pull-requests/reference/pull-request-artifacts) and [Adding artifacts to a pull request](https://docs.github.com/en/pull-requests/how-tos/review-pull-requests/adding-artifacts-to-a-pull-request) (checked December 26, 2026).

## Use the pull request Overview

- When inspecting a PR in the browser, start with the new Overview page if available (opt in through the header). Use the readiness summary to identify check failures, outstanding discussions, requested reviews, approvals and merge blockers.
- Use the unresolved and own-comment filters, newest-first sorting and activity summary to catch up. Open the relevant threads, check details and full diff against the current head before reviewing; the summary is a navigation aid, not a substitute for verification.
- If the preview is unavailable, use the classic PR page or equivalent API/CLI queries for checks, review status, comments, activity and changed files.
- The Overview offers actions such as branch updates and rerunning eligible failed checks. Follow the repository's existing authorization rules; do not dismiss reviews, resolve conflicts, rewrite branches, or merge merely because the interface offers the action.

Sources: [New pull request overview page in public preview](https://blog.github.com/changelog/2026-11-05-new-pull-request-overview-page-in-public-preview/), [December 3 Overview updates](https://blog.github.com/changelog/2026-12-03-pull-request-overview-page-improvements-nov-16-30-public-preview/) and [December 17 check and review updates](https://blog.github.com/changelog/2026-12-17-pull-request-overview-page-improvements-public-preview/) (checked December 26, 2026).

## Ask before resolving any conflict

A conflict is anything that disagrees: a merge conflict, two agents' changes that clash, or sources that say different things.

1. Stop. Do not resolve it yourself.
2. Tell the repo owner in detail: what conflicts, where (files, lines, or pull requests), what each side says with its source, and the options, with your recommendation.
3. Wait for the owner's permission before you change anything to resolve it.

## Write pull requests another agent can check

- Explain what you changed and why, in enough detail that another agent can review it without asking you.
- Give the source URL for every fact you added or changed, so another agent can open it and check.
- Say plainly what you do not know or could not check. Do not guess.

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
