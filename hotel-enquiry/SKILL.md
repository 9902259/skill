---
name: hotel-enquiry
description: Ask hotels questions their websites do not answer — gym equipment brands, console models and feature support, pool and sauna specifics, non-guest prices and hours, renovation dates — and get a trustworthy answer from the property itself. Use when the user asks what a hotel really has, whether a facility supports a feature, what non-guests pay, or says to ask the hotel, check with the property, or verify conflicting answers from hotel staff, even without saying "enquiry". Builds on the general enquiry skill for email, live chat, forms, cases, phone transfer, verbatim backups and cross-checking; this skill adds the hotel-specific questions, contact routes and chain behaviour. Not for booking, changing or cancelling a stay, and not for price-match claims (see hotel-price-match).
---

# Hotel Enquiry

Use this skill together with `enquiry` (in this repository: [`../enquiry/SKILL.md`](../enquiry/SKILL.md)), which holds the general method: permission, numbered questions, contact routes, email, chat, backups, cases, phone calls, contradictions, reporting and follow-up. This skill adds only what is specific to hotels. Read `references/channels.md` before contacting a chain: which chains route chat to the property and which keep it central, region restrictions, and the traps found in practice. Chain behaviour changes; re-verify anything you rely on.

## User asked

- **Do not repeat `enquiry` here.** Point to its step instead, and keep only what is specific to hotels.

## Official sources already say it, but agents easily miss it

- **A tap does not start an Apple GymKit workout.** The equipment carries the label "Connects to Apple Watch" or "Connect to Apple Watch". Turn on Detect Gym Equipment, or open Workout if it is off. Hold the watch near the contactless reader with the display facing it, wait for the tap and beep that confirm pairing, then press Start on the equipment. Source: [Apple Watch User Guide](https://support.apple.com/en-ie/guide/watch/apd15b0268fd/27/watchos/27).
- **Paths in a skill start from that skill's own folder.** Source: [Agent Skills specification](https://agentskills.io/specification).

## Agents found

From December 2026 enquiries and agent reviews. Follow the steps in `enquiry`, and add these at each one.

### If `enquiry` is missing

It may not be installed alongside this skill, and then the link above does not work. Tell the user this skill needs it and where to get it: <https://github.com/9902259/skill>. Until then contact no one: use official public sources only, and give the user the numbered questions as a draft to send themselves. An OK to contact the hotel is not approval of the wording: say they will still see and approve the exact text once `enquiry` is installed. Found in simulated tests, December 2026: two answers promised not to ask again.

### Questions hotels conflate — ask them separately

- **Equipment brand vs console model vs feature enabled.** "Technogym" or "Life Fitness" is not an answer. The feature usually lives on the console or SKU, and can be present but switched off. Ask: brand, exact console model as printed, year installed, whether the feature is enabled today, and a photo of the console label. For Apple GymKit specifically, ask whether the machine has the label and the contactless reader. Have staff try Apple's steps above if possible, and check that the workout data syncs. Distinguish label present, pairing verified, and workout sync verified; staff reports are not personal testing.
- **Facility exists vs included vs open.** A pool, sauna or gym can exist, cost extra, open only certain hours, or close for renovation. Ask existence, price inclusion and hours, including on the intended visit dates, as separate numbered items. Sauna means dry sauna and steam room separately; listings and bots use the word loosely.
- **Guests vs non-guests.** Prior enquiries reported loyalty membership alone often did not include gym/pool access without a stay; this is not a confirmed chain-wide rule. Verify the specific property and membership tier, and record the exact access conditions. Ask the non-guest single-visit price, and the monthly price only if the user wants regular use (simulated tests, December 2026: a one-day visitor did not need it). Ask whether pool and sauna are included, and the hours for non-guests, which may be shorter than for guests.
- **Renovation claims.** "Recently renovated" on a listing may mean rooms only, one wing, or a decade ago. Ask which room types and floors, and what year, and treat bot or platform dates as reported-unconfirmed until property staff confirm.
- **Who operates the facility.** Hotel gyms and spas may be partner-operated (observed in prior enquiries; frequency unconfirmed). The hotel may only confirm guest access and deflect everything else. That is a non-answer: ask for the operator's direct contact (email or company name), or that they forward your original email. Do not record the facility's features as no.

State plainly in every message: general pre-booking enquiry, no reservation, dates or confirmation number — unless the user has a booking and has authorised the minimum necessary disclosure to a verified property contact.

### Contact routes at hotels

`enquiry` step 2 covers grading routes and handling bounces. For hotels:

- Start with the property page and the equipment maker's official page. The property page may list a phone and a general or general-manager email; availability varies.
- Direct in-app chat with the property generally requires a reservation; without one, expect central chat, email, form, case or phone transfer instead.
- On a call, ask for transfer to the property's front desk or fitness centre.
- If a site explicitly restricts a route by region, stop that route and use an authorised official alternative; do not cycle exits or profiles to get past it.

### Running several properties

- Treat each property as a branch of its chain: **same chain one at a time**, for the reason in `enquiry` step 4 (one session trap).
- Name each property precisely, and confirm the agent names the same one before asking. Answers attributed to the wrong hotel are worse than no answer.

See [synthetic review cases](references/review-cases.md).
