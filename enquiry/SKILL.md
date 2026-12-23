---
name: enquiry
description: Ask an organisation questions its website does not answer — a hotel, airline, bank, telecom, shop or any support desk — and get a trustworthy answer by combining email, live chat, contact forms, support cases and phone calls, backing up every conversation verbatim, and cross-checking contradictory replies with the original wording. Use when the user asks what a company really offers, whether a feature or service is actually available, what something costs in their case, or says to ask them, check with support, contact the company, or verify conflicting answers from staff, even without saying "enquiry". Domain skills such as hotel-enquiry build on this one; use those when they match, and this one for everything else. Not for buying, booking, cancelling or changing an existing order or account.
---

# Enquiry

Public sources can omit the exact operational detail; check authoritative public sources first and cite what they establish. The specific answer — a model number, whether a feature is switched on, the price in your case, what a policy means for you — lives with staff, and reaching staff who actually know takes several channels, because each channel fails differently: central agents cannot see local details, inboxes go unanswered, bots quote fact sheets, forms vanish without a reference number. Use authorised channels in parallel where appropriate, preserve answers verbatim in private records, and reconcile contradictions using minimal relevant excerpts.

## 0. Establish the enquiry scope

A request for research or verification is not automatically permission to contact anyone. Start with public sources; if those cannot answer, propose the exact organisation, questions, contact route(s), identity/details to disclose, and any escalation or follow-up. Proceed only within explicit user authorisation, applying the agent's own confirmation requirements as well. A refusal or withdrawal stops all affected channels; an unavailable tool does not broaden that permission. Do not send, create a case, request closure/merger, call, or disclose data without applicable approval. A read-only follow-up schedule authorises checking, not sending. Use the plain fallback in section 10 whenever a capability is missing.

## 1. Pin down the questions first

Write the exact questions before contacting anyone, numbered, so every channel gets the same list and replies compare line by line. Separate look-alike facts that staff conflate:

- Brand vs model vs feature enabled: a product line name is not an answer; the exact model, version or setting is. Ask for the name as printed, and a photo or screenshot of the label where that settles it.
- Exists vs included vs available to you: a service can exist, cost extra, and exclude your account type. Ask existence, price and eligibility as separate items.
- General vs your case: say plainly what context applies (no account, no order, no booking — or the reference if there is one) so nobody answers a different situation than yours.

Show the user the exact text of any email or form before sending, and send only after they approve that text. If they specify a language, use it for everything, including the subject line ("Re:", never a translated prefix). Quoting someone's original words is the one exception: keep the original, add the translation after it, and label which is which.

## 2. Find contact routes, and grade them

For each organisation, collect every route and label how verified it is:

- Official site contact page: phone, chat, form, sometimes email. The only fully verified tier.
- Central support (chat, form, phone): verified as a channel, but the agent may not know local or technical details; they can give a direct contact or open a case.
- Third-party listings (directories, map listings, forums): an email found there is unverified until independently corroborated by an official source or a verified reply. A bounce is evidence of failed delivery, not necessarily a nonexistent address. Record the diagnostic; distinguish a confirmed bad destination mailbox (for example 5.1.1) from temporary, quota, security/policy and unknown errors. Stop using confirmed invalid addresses; do not blindly retry any failure. A different replying address is a lead: verify its organisation and legitimacy independently before using it or disclosing details. See [RFC 5321](https://www.rfc-editor.org/rfc/rfc5321.html) and [RFC 3463](https://www.rfc-editor.org/rfc/rfc3463.html).

Never invent an address from a naming pattern. Never give out the user's phone or messaging accounts to get an answer; ask for a written reply instead. If a form or chat needs a reply address and the user does not want to share theirs, ask whether an agent-owned mailbox may be used.

## 3. Email

- One numbered question list, identical across channels. Mirror the structure of any message you reply to, so the reader can compare question and answer.
- If a reply's subject carries a localised "Re:" prefix and the user wants one language throughout, send a fresh email with a clean subject instead of using the reply function, and say that threading was dropped.
- Sending proves the mail system accepted the message, not that anyone read it. A bounce is a result: report the diagnostic and whether it actually establishes an invalid address (section 2).
- A reply that does not answer the questions ("contact the local team directly") is a non-answer, not a no. Follow up asking for that team's direct contact, or offer that they forward your original email.
- Approval prompts are part of the record. A declined approval means not sent; never re-send or route around it without the user asking again.

## 4. Live chat

- Bots answer from fact sheets: what they list may be stale, and "not listed" means unknown, not no. Always try to reach a human — ask explicitly for a human, live agent or the local team — and label every fact with who said it: bot, central agent, or local staff.
- Confirm who you reached. Some chats route to the local branch or property, others stay central; central agents often cannot answer local questions, call the local team, or transfer the chat to them. Ask what they can do instead: direct contact details, forwarding the enquiry, opening a case.
- **One session trap:** chat widgets often bind one session per browser profile. Opening several branches of the same organisation in parallel can route every window into the first conversation, and answers get attributed to the wrong place. Different organisations in parallel is fine within the user's authorisation; same organisation sequentially, confirming the agent names the right branch before asking. Clearing site data may reset a session and sign the browser out; prefer sequencing. Do not clear a user's session or site data without permission.
- **Region restrictions:** some organisations serve human chat only to customers located in one country, judged by IP. A December 2026 enquiry observed availability differing between sessions with different apparent exit locations; pooled exits can vary, so a result from one session does not establish a universal policy. Do not treat this observation as a workaround. Respect eligibility, access controls and the site's stated restrictions; do not change or cycle exits or profiles to evade them. Retry ordinary transient errors only if permitted and bounded, then use an authorised official form, email or phone route.
- If the chat needs a name and reply email to transfer or open a case, use only what the user approved giving.

### Back up every live chat verbatim, locally

For each live chat, back up the complete permitted transcript in authorised private storage outside any repository: both sides, original language, staff role/name if necessary, timestamps as shown. Do not retain authentication codes, credentials, payment details or unrelated personal data; redact those in the capture and mark the redaction. Instruct whoever operates the browser to return the transcript, not only a summary, and save it as a dated file per organisation (for example `live-chat-backups/2026-01-01-organisation-topic.md`) noting who answered and any part that could not be captured verbatim. Refused or blocked chats count too; record the exact refusal wording.

This is not bureaucracy. Answers get contradicted days later, and cross-checking (section 7) needs the original words. A paraphrase in a report cannot be quoted back, and chat transcripts are usually unrecoverable once the window closes.

Capture it reliably, during the chat rather than after. Keep the permitted relevant content the chat actually contains: if it is text only, the text backup is enough; if images are sent or shown (price lists, equipment photos, screenshots), save permitted, redacted image files alongside the transcript and reference them from it. Record times in UTC when the original timezone is known; otherwise preserve the displayed time and mark timezone unknown. Never guess the offset. If the channel permits and the user authorised the recipient/address and request, ask the agent to email the transcript; the emailed copy can check anything the local capture missed. Do not request an additional email if doing so discloses unapproved information. If a reopened session hides earlier messages, say so in the backup and mark which part is missing; if you accidentally resend a message because the history looked closed, apologise in the chat and note the duplicate in the backup.

Backups can contain personal data — names, email addresses and case numbers. Keep them private with restricted access; never commit them to any repository. Use a private sync destination only if explicitly authorised. Retain them only as long as needed for the enquiry or as the user directs. Record where and when they should be deleted. If no authorised private storage is available, keep a minimal record in the private conversation when appropriate and clearly disclose any missing transcript. Redact identifiers before sharing outside the user; share only necessary excerpts with verified, authorised recipients.

## 5. Contact forms and support cases

- A form's thank-you page with no reference number is a submission, not a confirmation. Note the topic, branch and address used, and treat the answer as pending.
- When chat cannot answer and cannot reach the local team, ask for the written enquiry to be forwarded as a support or concierge case — and ask how the case system works before relying on it:
  - Does the case number exist in their system right now? Ask a human to verify a number a bot gave you; bot-issued numbers are unconfirmed until then. Ask about duplicates if a combined case and per-branch cases were both mentioned.
  - Who receives it, how are they notified, and what reply time applies?
  - How does the reply arrive, from which address, and how do you check status or follow up?
  - What happens if nobody replies — automatic escalation, or must you chase?
  - Does the case get actioned without an account, order or booking?

Dedupe across channels. Parallel channels easily create parallel cases for the same questions, and the local team then answers twice or not at all. Before opening a case, ask whether one already exists for this enquiry; tell each later channel what was already asked and through which channel; once a case number exists, quote it only to verified, authorised contacts for the same organisation and scope. If both a combined case and per-branch cases get mentioned, ask which ones are active and retain status for each until disposition is confirmed.

Dedupe must not destroy cross-verification. Deliberately asking a second channel the same question is how contradictions surface, so keep the two purposes separate: a duplicate case for the same unanswered question is waste, but an independent answer to an already-answered question is evidence. When verifying, do not hand the second channel the first answer to simply agree with — ask the question fresh, record the answer verbatim, and only then confront any discrepancy with original wording (section 7). Quoting the case number to link threads is fine; quoting the earlier answer before the new one is given turns verification into an echo.

Cap it: **at most two cases per organisation/branch and enquiry topic** — one primary, one for cross-verification if necessary. Prefer independent answers without new cases. Never open a third to chase the same questions; if two already exist, work through those, and if more were created by accident, propose consolidation and obtain approval before requesting merger/closure. Keep the status of each case until confirmed resolved. Two independent answers that disagree are settled by confronting each side with the other's original wording, not by opening more cases for a majority vote.

## 6. Phone calls

- A central number in a country you can call can often transfer you to the local branch or specialist team, even when chat cannot. State your name, that it is a general enquiry (with the reference if there is one), prepare the numbered questions, and ask for a direct email for the team before hanging up.
- Central phone agents may not see local details and may not be able to open a case for them; transfer is usually the useful outcome. A transfer can be dropped; retry once, then fall back to email.
- Agree the fallback with the user in advance (for example: "if no substantive answer in 12 hours, call and ask for transfer"), set it up so it actually happens, and do not call organisations that have already answered.
- Match effort to urgency. Important but not urgent: take the slow route that needs nobody's help (email, form, case) and do not pull the user in. Urgent and the user unreachable: switch routes yourself within what they already authorised — form, earlier phone transfer, another browser or profile, email — take reversible steps, and report afterwards. Spending, booking, signing or irreversible sends still need their approval unless preauthorised.

## 7. Cross-check contradictions with original wording

When two answers disagree — email says yes, chat says no; fact sheet contradicts local staff — do not average them and do not silently pick the convenient one. With approval, send verified contacts in the same organisation the minimal relevant redacted excerpt of the other answer and ask them to explain. Never forward private transcripts or identifiers across organisations or unrelated properties:

> In your email of [date] you wrote: "[original wording]" ([translation, labelled as such]). However, in the live chat on [date], your colleague said: "[original wording]". Could you please explain the discrepancy? Specifically: [the one observable fact that settles it, and whether anyone has tested it].

Quote only what you preserved verbatim. If an earlier answer survives only as your paraphrase, say so ("your front desk told me…") without quotation marks; never dress a paraphrase up as a quote. Ask for settling evidence where one exists: a photo of the label, a test someone performed, a price list. A staff confirmation is still not a personal test; report it as "confirmed by staff, not yet tested in person" when that distinction matters.

## 8. Report with provenance

For each organisation or branch, report: the answer to each numbered question, who said it (bot, central agent with name, local staff with name and role), through which channel and when, and what remains unknown. Keep these states distinct:

- **Confirmed by staff** — local staff or the responsible team said it, ideally with evidence; record separately if the feature was independently tested.
- **Reported, unconfirmed** — bot, fact sheet, third-party listing, or central agent repeating data.
- **Contradicted** — two sources disagree; cross-check sent, awaiting explanation.
- **Unknown** — asked, not answered. A non-answer is unknown, not no.
- **No** — someone who would know said it does not exist or is not supported.

Close with what happens next and when: which replies are awaited, which fallback fires at what time, and what needs the user's decision. Update your notes when a route is verified or invalidated, so the next enquiry does not re-try a dead address or re-ask a settled question.

## 9. Follow up on a schedule the user chose

Every open enquiry gets a diary entry: what was asked, through which channel, and the promised reply time. The chase schedule is the user's call, not yours: proactively ask them when to follow up and how — check back in chat, send a chase email, escalate to a case or phone transfer — and propose concrete options with times in their timezone, especially when the organisation promised only "tomorrow" or "soon". Do not silently pick a cadence, and do not let an open enquiry sit without asking.

When the agreed time comes with no substantive answer, send one follow-up only if the recipient, channel and follow-up content were authorised (otherwise draft and ask). The follow-up quotes the original numbered questions and any case number, states what is still unanswered, and asks for the direct contact of whoever can answer. Escalate channels in order — follow-up email, then case, then phone transfer — rather than repeating the same channel, and tell the user at each step what fired and what is still pending. If the follow-up also goes unanswered, ask the user again before the next escalation rather than looping on your own.


## 10. Plain fallback

If the agent cannot access a connector or browser, give the user a verified contact link and the exact numbered enquiry to copy. If calls, sending, private storage or scheduling are unavailable, provide a call script, draft, minimal private record or dated checklist respectively; be explicit about what was not done. Do not claim transmission, capture, case creation or monitoring unless verified. A handoff to the user does not change the approved scope. See [synthetic review cases](references/review-cases.md).
