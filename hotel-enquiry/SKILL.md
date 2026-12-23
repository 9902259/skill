---
name: hotel-enquiry
description: Ask hotels questions their websites do not answer — gym equipment brands, console models and feature support, pool and sauna specifics, non-guest prices and hours, renovation dates — and get a trustworthy answer from the property itself. Use when the user asks what a hotel really has, whether a facility supports a feature, what non-guests pay, or says to ask the hotel, check with the property, or verify conflicting answers from hotel staff, even without saying "enquiry". Builds on the general enquiry skill for email, live chat, forms, cases, phone transfer, verbatim backups and cross-checking; this skill adds the hotel-specific questions, contact routes and chain behaviour. Not for booking, changing or cancelling a stay, and not for price-match claims (see hotel-price-match).
---

# Hotel Enquiry

Follow the general method in [`../enquiry/SKILL.md`](../enquiry/SKILL.md) — numbered questions, graded contact routes, parallel channels, verbatim live-chat backups, case and phone escalation, cross-checking contradictions with original wording, reporting with provenance. This skill adds what is specific to hotels. Read `references/channels.md` before contacting a chain: which chains route chat to the property and which keep it central, region restrictions, and the traps found in practice. Chain behaviour changes; re-verify anything you rely on.

## Questions hotels conflate — ask them separately

- **Equipment brand vs console model vs feature enabled.** "Technogym" or "Life Fitness" is not an answer. The feature usually lives on the console or SKU, and can be present but switched off. Ask: brand, exact console model as printed, year installed, whether the feature is enabled today, and a photo of the console label. For Apple GymKit specifically: the test is the "Connects to Apple Watch" label with an NFC reader beside it, and whether tapping a watch actually starts a session — ask if anyone at the fitness centre has tested it, because staff can sincerely confirm a feature that was never switched on.
- **Facility exists vs included vs open.** A pool, sauna or gym can exist, cost extra, open only certain hours, or close for renovation. Ask existence, price inclusion and hours as separate numbered items. Sauna means dry sauna and steam room separately; listings and bots use the word loosely.
- **Guests vs non-guests.** Membership in the loyalty programme usually does not include gym or pool access without a stay. Ask non-guest single-visit and monthly prices, whether pool and sauna are included in that price, and the hours for non-guests, which may be shorter than for guests.
- **Renovation claims.** "Recently renovated" on a listing may mean rooms only, one wing, or a decade ago. Ask which room types and floors, and what year, and treat bot or platform dates as reported-unconfirmed until property staff confirm.
- **Who operates the facility.** Hotel gyms and spas are often partner-operated. The hotel may only confirm guest access and deflect everything else. That is a non-answer: ask for the operator's direct contact (email or company name), or that they forward your original email. Do not record the facility's features as no.

State plainly in every message: general pre-booking enquiry, no reservation, dates or confirmation number — unless the user has a booking, in which case give the property what it needs and nothing more.

## Contact routes at hotels

- Property page first: phone always, sometimes a general or general-manager email. A reply from a named manager's address makes that the working contact.
- Central chat and forms are verified channels but often cannot answer property questions; their value is the property's direct email and opening a case. See `references/channels.md` per chain.
- Emails from booking platforms or map listings are unverified until a reply or bounce settles them. Record verified-invalid addresses so they are not retried.
- Direct in-app chat with the property generally requires a reservation; without one, expect central chat, email, form, case or phone transfer instead.
- Phone fallback: the chain's central number in a country you can call, ask for transfer to the property's front desk or fitness centre. Agree the trigger with the user first (for example, no substantive answer in 12 hours) and only call properties still unanswered.

## Running several properties

- Different chains in parallel is fine. **Same chain one at a time**: chat widgets bind one session per browser profile, and parallel windows for several properties of one chain can all land in the first property's conversation. Confirm the agent names the right property before asking; answers attributed to the wrong hotel are worse than no answer.
- Keep one numbered question list identical across properties so answers compare directly, and report per property with provenance: confirmed by property staff, reported by bot or listing, contradicted, unknown, or no.
- When two answers about the same property disagree (email yes, chat no), cross-check with original wording per the enquiry skill, quoting the local-language original with a labelled translation. The settling evidence at a hotel is usually a photo of the equipment label or console, a price list, or a staff member actually testing the feature.
