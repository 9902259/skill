---
name: hotel-enquiry
description: Ask hotels questions their websites do not answer — gym equipment brands, console models and feature support, pool and sauna specifics, non-guest prices and hours, renovation dates — and get a trustworthy answer from the property itself. Use when the user asks what a hotel really has, whether a facility supports a feature, what non-guests pay, or says to ask the hotel, check with the property, or verify conflicting answers from hotel staff, even without saying "enquiry". Builds on the general enquiry skill for email, live chat, forms, cases, phone transfer, verbatim backups and cross-checking; this skill adds the hotel-specific questions, contact routes and chain behaviour. Not for booking, changing or cancelling a stay, and not for price-match claims (see hotel-price-match).
---

# Hotel Enquiry

Prefer the installed `enquiry` skill (in this repository: [`../enquiry/SKILL.md`](../enquiry/SKILL.md)) for numbered questions, graded routes, private live-chat backups, case and phone escalation, contradictions and provenance. It is a companion skill, not necessarily present in every installation. If unavailable, use the self-contained fallback below; do not assume a sibling file is accessible. See the [Agent Skills specification](https://agentskills.io/specification). This skill adds what is specific to hotels. Read `references/channels.md` before contacting a chain: which chains route chat to the property and which keep it central, region restrictions, and the traps found in practice. Chain behaviour changes; re-verify anything you rely on.

## Questions hotels conflate — ask them separately

- **Equipment brand vs console model vs feature enabled.** "Technogym" or "Life Fitness" is not an answer. The feature usually lives on the console or SKU, and can be present but switched off. Ask: brand, exact console model as printed, year installed, whether the feature is enabled today, and a photo of the console label. For Apple GymKit specifically, ask for either compatibility label ("Connects to Apple Watch" or "Connect to Apple Watch") and the contactless reader. Have staff verify actual pairing if possible: enable gym equipment detection or open Workout, hold the watch display near the reader, look for pairing feedback, then press Start on the machine and verify workout data sync. A tap alone does not start the workout. Distinguish label present, pairing verified, and workout sync verified; staff reports are not personal testing. Source: [Apple Watch User Guide](https://support.apple.com/en-ie/guide/watch/apd15b0268fd/27/watchos/27).
- **Facility exists vs included vs open.** A pool, sauna or gym can exist, cost extra, open only certain hours, or close for renovation. Ask existence, price inclusion and hours as separate numbered items. Sauna means dry sauna and steam room separately; listings and bots use the word loosely.
- **Guests vs non-guests.** Prior enquiries reported loyalty membership alone often did not include gym/pool access without a stay; this is not a confirmed chain-wide rule. Verify the specific property and membership tier. Ask non-guest single-visit and monthly prices, whether pool and sauna are included in that price, and the hours for non-guests, which may be shorter than for guests.
- **Renovation claims.** "Recently renovated" on a listing may mean rooms only, one wing, or a decade ago. Ask which room types and floors, and what year, and treat bot or platform dates as reported-unconfirmed until property staff confirm.
- **Who operates the facility.** Hotel gyms and spas may be partner-operated (observed in prior enquiries; frequency unconfirmed). The hotel may only confirm guest access and deflect everything else. That is a non-answer: ask for the operator's direct contact (email or company name), or that they forward your original email. Do not record the facility's features as no.

State plainly in every message: general pre-booking enquiry, no reservation, dates or confirmation number — unless the user has a booking and has authorised the minimum necessary disclosure to a verified property contact.

## Contact routes at hotels

- Property page first: look for a phone and, when published, a general or general-manager email; availability varies. A reply from a named manager's address is a lead, independently verify the route before sensitive disclosure.
- Central chat and forms are verified channels but often cannot answer property questions; their value is the property's direct email and opening a case. See `references/channels.md` per chain.
- Emails from booking platforms or map listings are unverified; check through official sources or a verified reply. A bounce is a delivery failure, not necessarily an invalid address; record the diagnostic and stop using confirmed bad addresses. See [RFC 3463](https://www.rfc-editor.org/rfc/rfc3463.html).
- Direct in-app chat with the property generally requires a reservation; without one, expect central chat, email, form, case or phone transfer instead.
- Phone fallback: the chain's central number in a country you can call, ask for transfer to the property's front desk or fitness centre. Agree the trigger with the user first (for example, no substantive answer in 12 hours) and only call properties still unanswered.

## Running several properties

- Different chains may be contacted in parallel only within the user's authorisation; do not automatically create duplicate cases. **Same chain one at a time**: chat widgets bind one session per browser profile, and parallel windows for several properties of one chain can all land in the first property's conversation. Confirm the agent names the right property before asking; answers attributed to the wrong hotel are worse than no answer.
- Keep one numbered question list identical across properties so answers compare directly, and report per property with provenance: confirmed by property staff, reported by bot or listing, contradicted, unknown, or no.
- When two answers about the same property disagree (email yes, chat no), cross-check with minimal relevant redacted original wording and labelled translation, only to verified authorised contacts for that property; do not share unrelated case IDs or full transcripts. The settling evidence at a hotel is usually a photo of the equipment label or console, a price list, or a staff member actually testing the feature.


## Standalone fallback (if `enquiry` is unavailable)

1. Research official property and equipment sources first. Name each property precisely; separate existence, access eligibility, opening hours on intended visit dates, prices, equipment model, enabled feature and actual test. Present the numbered questions and proposed verified channels to the user before initiating contact.
2. Only contact, share approved identifiers, open cases or schedule outreach within user authorisation. A user refusal stops all affected outreach; do not go around it. If the site imposes an explicit regional restriction, stop that route and use an authorised official alternative; no IP cycling. Obtain the user's approval of exact email/form content before sending. Avoid duplicate cases, keep separate property/topic IDs, and request closure or merger only with approval.
3. Keep permitted original-language evidence privately outside any repo, omitting secrets and irrelevant identifiers; record staff role, channel, date and timezone if known, and mark missing material. Redact and quote only relevant snippets when separately authorised.
4. Report per property with source and status: confirmed by responsible staff, independently tested, reported-unconfirmed, contradicted, unknown, or no. Record dates and exact access conditions; don't reinterpret a non-answer as no.
5. If no connector, browser, phone, private storage or scheduler is available, provide a verified official link, copyable enquiry or call script, and proposed date for follow-up. Never claim you contacted, saved, or scheduled something you did not. Ask before escalating beyond the authorised scope. See [synthetic review cases](references/review-cases.md).
