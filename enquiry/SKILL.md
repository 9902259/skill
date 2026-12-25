---
name: enquiry
description: Ask an organisation questions its website does not answer — a hotel, airline, bank, telecom, shop or any support desk — and get a trustworthy answer by combining email, live chat, contact forms, support cases and phone calls, keeping written conversations word for word and phone calls as written notes, and cross-checking contradictory replies with the original wording. Use when the user asks what a company really offers, whether a feature or service is actually available, what something costs in their case, or says to ask them, check with support, contact the company, or verify conflicting answers from staff, even without saying "enquiry". Domain skills such as hotel-enquiry build on this one; use those when they match, and this one for everything else. Not for buying, booking, cancelling or changing an existing order or account.
---

# Enquiry

Check authoritative public sources first and cite what they establish. The exact answer — a model number, whether a feature is switched on, the price in your case, what a policy means for you — often lives only with staff, and each channel to them fails differently: central agents cannot see local details, inboxes go unanswered, bots quote fact sheets, forms vanish without a reference number. So use authorised channels in parallel where appropriate, keep private records of the answers, and reconcile contradictions.

Work through steps 0 to 10 under "Agents found" in order. The points under the first two headings apply throughout.

## User asked

- **Back up every conversation**, in private storage and under the limits in step 4:
  - **Live chat:** keep it word for word, as step 4 says.
  - **Email:** keep the original messages, both sent and received, not a summary.
  - **Phone:** make dated written notes during or right after the call, marked as notes and not word for word.
  - **Refused or blocked chats** count too; record the exact refusal wording.
  - **Times:** record them in UTC when the original timezone is known; otherwise keep the displayed time and mark the timezone unknown. Never guess the offset.
- **Never commit a backup to any repository.** The repo's `AGENTS.md` bars real conversations and personal information.
- **Get the exact text approved.** Show the user the exact text of any email or form, and send only after they approve it. A declined approval means not sent; never re-send or route around it without the user asking again.
- **Use one language.** If the user specifies a language, use it for everything, including the subject line ("Re:", never a translated prefix). The one exception is quoting someone's original words: keep the original, add the translation after it, and label which is which.
  - If a reply's subject carries a localised "Re:" prefix and the user wants one language throughout, send a fresh email with a clean subject instead of using the reply function, and say that threading was dropped.
- **Keep the user's own contacts private.** Never give out their phone or messaging accounts to get an answer; ask for a written reply instead. If they do not want to share a reply address, ask whether an agent-owned mailbox may be used.
- **Cap it: at most two cases per organisation/branch and enquiry topic** — one primary, one for cross-verification if necessary. Prefer independent answers without new cases. Never open a third to chase the same questions; work through the two that exist. If more were created by accident, propose consolidation and obtain approval before requesting merger or closure. Settle answers that disagree through step 7, not by opening more cases for a majority vote.
- **Agree the phone fallback with the user in advance** (for example: "if no substantive answer in 12 hours, call and ask for transfer"), set it up so it actually happens, and do not call organisations that have already answered.
- **Match effort to urgency.** Important but not urgent: take the slow route that needs nobody's help (email, form, case) and do not pull the user in. Urgent and the user unreachable: switch routes yourself within what they already authorised — form, earlier phone transfer, another browser or profile, email — take reversible steps, and report afterwards. Spending, booking, signing or irreversible sends still need their approval unless preauthorised.
- **The user chooses the follow-up schedule.** Ask them when and how to follow up — check back in chat, send a chase email, escalate to a case or phone transfer — and propose concrete options with times in their timezone, especially when the organisation promised only "tomorrow" or "soon". Do not silently pick a cadence, and do not let an open enquiry sit without asking.

## Official sources already say it, but agents easily miss it

- **A bounce means delivery failed, not that the address does not exist.** A mail server that accepted a message and cannot deliver it sends back an undeliverable notice: [RFC 5321](https://www.rfc-editor.org/rfc/rfc5321.html), section 3.6.3.
- **The status code says which failure it was.** 5.1.1 is a bad destination mailbox. Temporary, quota, security/policy and undefined errors have other codes: [RFC 3463](https://www.rfc-editor.org/rfc/rfc3463.html).

## Agents found

From December 2026 enquiries and agent reviews.

### 0. Establish the enquiry scope

A request for research or verification is not automatically permission to contact anyone. If public sources cannot answer, propose the exact organisation, questions, contact routes, identity and details to disclose, and any escalation or follow-up.

- Proceed only within explicit user authorisation, and apply the agent's own confirmation requirements as well. Without that approval, do not send, call, create a case, request closure or merger, or disclose data.
- A refusal or withdrawal stops all affected channels.
- A read-only follow-up schedule authorises checking, not sending.
- An unavailable tool does not broaden the permission. Use the plain fallback in step 10.

### 1. Pin down the questions first

Write the exact questions before contacting anyone, numbered, so every channel gets the same list and replies compare line by line. Separate look-alike facts that staff conflate:

- Brand vs model vs feature enabled: a product line name is not an answer; the exact model, version or setting is. Ask for the name as printed, and a photo or screenshot of the label where that settles it.
- Exists vs included vs available to you: a service can exist, cost extra, and exclude your account type. Ask existence, price and eligibility as separate items.
- General vs your case: say plainly what context applies (no account, no order, no booking — or the reference if there is one) so nobody answers a different situation than yours.

Then get the user's approval of the exact text, in the language they chose (see "User asked").

### 2. Find contact routes, and grade them

For each organisation, collect every route and label how verified it is:

- Official site contact page: phone, chat, form, sometimes email. The only fully verified tier.
- Central support (chat, form, phone): verified as a channel, but the agent may not know local or technical details; they can give a direct contact or open a case.
- Third-party listings (directories, booking platforms, map listings, forums): an email found there is unverified until an official source or a verified reply independently corroborates it.

A different replying address is a lead: verify its organisation and legitimacy independently before using it or disclosing details.

When an email bounces, record and report the diagnostic (see the official sources above). Stop using confirmed invalid addresses; do not blindly retry any failure.

Never invent an address from a naming pattern. If a form, chat or case needs a name or reply address, give only what the user approved.

### 3. Email

- Mirror the structure of any message you reply to, so the reader can compare question and answer.
- Sending proves the mail system accepted the message, not that anyone read it.
- A reply that does not answer the questions ("contact the local team directly") is a non-answer, not a no. Follow up asking for that team's direct contact, or offer that they forward your original email.
- Approval prompts and send confirmations are part of the record.

### 4. Live chat

- Bots answer from fact sheets: what they list may be stale, and "not listed" means unknown, not no. Always try to reach a human — ask explicitly for a human, live agent or the local team — and note who said each fact (step 8).
- Confirm who you reached. Some chats route to the local branch or property, others stay central; central agents often cannot answer local questions, call the local team, or transfer the chat to them. Ask what they can do instead: direct contact details, forwarding the enquiry, opening a case.
- **One session trap:** in December 2026 enquiries, a chat widget kept one session per browser profile; this is an observation, not a general rule. Where that happens, opening several branches of the same organisation in parallel can route every window into the first conversation, and answers get attributed to the wrong place. Different organisations in parallel is fine within the user's authorisation; same organisation sequentially, confirming the agent names the right branch before asking. Clearing site data may reset a session and sign the browser out; prefer sequencing. Do not clear a user's session or site data without permission.

#### How to back up a chat

Answers get contradicted days later, cross-checking (step 7) needs the original words, and chat transcripts are usually unrecoverable once the window closes. So capture each chat while it happens, not after:

- Save the complete permitted transcript in authorised private storage: both sides, original language, staff role (and name if necessary), who answered, and any part that could not be captured verbatim. Have whoever operates the browser return the transcript, not only a summary, and save it as a dated file per organisation (for example `live-chat-backups/2026-01-01-organisation-topic.md`).
- Do not retain authentication codes, credentials, payment details or unrelated personal data; redact those in the capture and mark the redaction.
- For a text-only chat, the text is enough. If images are sent or shown (price lists, equipment photos, screenshots), save permitted, redacted image files alongside the transcript and reference them from it.
- If the channel permits and the user authorised the request and the recipient address, ask the agent to email the transcript, to check anything the local capture missed. Do not ask if that discloses unapproved information.
- If a reopened session hides earlier messages, say so in the backup and mark which part is missing. If you accidentally resend a message because the history looked closed, apologise in the chat and note the duplicate in the backup.

Backups of every kind can contain personal data — names, email addresses and case numbers:

- Keep them private with restricted access. Use a private sync destination only if explicitly authorised.
- Keep them only as long as the enquiry needs or as the user directs, and record where they are and when they should be deleted.
- If no authorised private storage is available, keep a minimal record in the private conversation when appropriate and clearly disclose any missing transcript.
- Redact identifiers before sharing outside the user; share only necessary excerpts with verified, authorised recipients.

### 5. Contact forms and support cases

- A form's thank-you page with no reference number is a submission, not a confirmation. Note the topic, branch and address used, and treat the answer as pending.
- When chat cannot answer and cannot reach the local team, ask for the written enquiry to be forwarded as a support or concierge case — and ask how the case system works before relying on it:
  - Does the case number exist in their system right now? Ask a human to verify a number a bot gave you; bot-issued numbers are unconfirmed until then.
  - Who receives it, how are they notified, and what reply time applies?
  - How does the reply arrive, from which address, and how do you check status or follow up?
  - What happens if nobody replies — automatic escalation, or must you chase?
  - Does the case get actioned without an account, order or booking?

**Avoid duplicate cases.** Parallel channels easily create parallel cases for the same questions, and the local team then answers twice or not at all. Before opening a case, check the cap under "User asked", ask whether one already exists for this enquiry, and tell each later channel what was already asked and where. Quote a case number only to verified, authorised contacts for the same organisation and scope. If both a combined case and per-branch cases get mentioned, ask which are active. Keep the status of each case until it is confirmed resolved.

**Keep cross-verification.** A duplicate case for the same unanswered question is waste, but an independent answer to an already-answered question is evidence. When verifying, ask the second channel the question fresh and record its answer verbatim before you mention the first answer; quoting it earlier turns verification into an echo. Quoting the case number to link threads is fine.

### 6. Phone calls

- A central number in a country you can call can often transfer you to the local branch or specialist team, even when chat cannot. State your name and that it is a general enquiry (with the reference if there is one), have the numbered questions ready, and ask for a direct email for the team before hanging up.
- Central phone agents may not see local details and may not be able to open a case for them; transfer is usually the useful outcome. A transfer can be dropped; retry once, then fall back to email.
- When to call, and when to switch routes: see "User asked".

### 7. Cross-check contradictions with original wording

When two answers disagree — email says yes, chat says no; fact sheet contradicts local staff — do not average them and do not silently pick the convenient one. With approval, send verified contacts in the same organisation the minimal relevant redacted excerpt of the other answer and ask them to explain. Never forward private transcripts or identifiers across organisations or unrelated properties.

> In your email of [date] you wrote: "[original wording]" ([translation, labelled as such]). However, in the live chat on [date], your colleague said: "[original wording]". Could you please explain the discrepancy? Specifically: [the one observable fact that settles it, and whether anyone has tested it].

Quote only what you preserved verbatim. If an earlier answer survives only as your paraphrase, say so ("your front desk told me…") without quotation marks. Ask for settling evidence where one exists: a photo of the label, a test someone performed, a price list. A staff confirmation is still not a personal test; report it as "confirmed by staff, not yet tested in person" when that distinction matters.

### 8. Report with provenance

For each organisation or branch, report: the answer to each numbered question, who said it (bot, central agent with name, local staff with name and role), through which channel and when, and what remains unknown. Keep these states distinct:

- **Confirmed by staff** — local staff or the responsible team said it, ideally with evidence; record separately if the feature was independently tested.
- **Reported, unconfirmed** — bot, fact sheet, third-party listing, or central agent repeating data.
- **Contradicted** — two sources disagree; cross-check sent, awaiting explanation.
- **Unknown** — asked, not answered. A non-answer is unknown, not no.
- **No** — someone who would know said it does not exist or is not supported.

In every report, say where the backup of each conversation is, or that there isn't one and what is missing (step 4). Quote a refusal in its exact words where they were preserved, with any redaction marked (step 4). Otherwise label it as a paraphrase or phone note, and say what is missing. Found in simulated tests, December 2026, and a review by Codex: four answers left the backup out, and one paraphrased a refusal it could have quoted.

Keep the message to the user short: lead with the answer, then one draft and one decision at a time where possible. Never shorten by leaving out an unknown, a contradiction, the backup line, or a choice that "User asked" gives the user, such as the phone fallback and follow-up times. Found in the same tests: one message held two full drafts, a plan and two decisions, and a retest without that last exception put both choices off.

Close with what happens next and when: which replies are awaited, which fallback fires at what time, and what needs the user's decision. Update your notes when a route is verified or invalidated, so the next enquiry does not re-try a dead address or re-ask a settled question.

### 9. Follow up on a schedule the user chose

Every open enquiry gets a diary entry: what was asked, through which channel, and the promised reply time. The user chooses the schedule (see "User asked").

When the agreed time comes with no substantive answer, send one follow-up only if the recipient, channel and content were authorised (otherwise draft and ask). Quote the original numbered questions and any case number, state what is still unanswered, and ask for the direct contact of whoever can answer. Escalate in order — follow-up email, then case, then phone transfer — rather than repeating the same channel, and tell the user at each step what fired and what is still pending. If the follow-up also goes unanswered, ask the user again before the next escalation.

### 10. Plain fallback

If the agent cannot access a connector or browser, give the user a verified contact link and the exact numbered enquiry to copy. If calls, sending, private storage or scheduling are unavailable, provide a call script, draft, minimal private record or dated checklist respectively. Say what was not done, and do not claim transmission, capture, case creation or monitoring unless verified. A handoff to the user does not change the approved scope. See [synthetic review cases](references/review-cases.md).
