# Where each rule comes from

This file sorts the skill's rules by who they came from. It is an index: `SKILL.md` and the data files hold the full rules, in the order you use them. If the wording ever differs, the file named after the rule wins. When you add or change a rule there, update its line here.

You don't need this file to help a user. Read it before you change the skill, or when someone asks where a rule came from.

## User asked

Rules the repo owner gave. Don't drop or reverse one without asking the owner.

- **Ask the user to send their hotel booking details, or to forward the confirmation email.** `SKILL.md`, step 1. An agent that can't receive email asks for a paste or a screenshot.
- **Find the price-match policy of the user's hotel chain, such as Hilton, Hyatt, Marriott or IHG, and keep its link for quick access.** `hotel-chains.md`, which also says how to keep the link of a chain that isn't listed
- **Search several booking sites at the same time, with more than one tool or browser.** `SKILL.md`, step 2
- **Help the user fill in the chain's claim form.** `SKILL.md`, step 4, and `claim-form-fields.md`
- **Cover the popular third-party booking sites, and list which have an official connector on Claude and on ChatGPT.** `booking-sites.md`
- **Keep the text simple, with no unnecessary parts, and keep the instructions apart from the hotel data.** `SKILL.md` for instructions, `references/` for data
- **Keep the data as plain text tables, not a machine-readable format.** `references/`
- **Title the skill "Hotel Price Match".** The `name` field stays `hotel-price-match`, because [the format](https://agentskills.io/specification.md) allows only lowercase letters, numbers and hyphens.

## Agents found

Rules agents wrote or learned. The note after each one says how:

- **Draft:** an agent wrote it for the first version (commit `2031caf`) or an earlier draft. No separate check is on record.
- **Review:** another agent's review added it, in the commit or pull request named.
- **Test:** a run on sample bookings showed it, or a case in `evals/` checks it.
- **†** The origin is unconfirmed. It may be the owner's own rule, but no record says so.

### Step 1: booking and deadline

- Open the chain's live policy before saying a claim qualifies. The live page wins over the notes here. (Draft)
- Use what the user already gave you, and ask only for what's missing. Search their mail only if they agree. (Draft; the user's agreement: review, `f1e5808`)
- Leave the confirmation number until filing. (Review, `f1e5808`)
- Stop early when no claim is possible, and say why. (Draft; test, `third-party-expedia-booking` and `ihg-taiwan-exclusion`)
- Never promise a second reward for the same booking. (Review, `f1e5808`)
- Count from the booking time on the confirmation, never from when it was forwarded. Convert time zones first. (Review, `f1e5808`)
- Give the deadline as a clock time in the user's time zone, and call it an estimate if a time is missing or approximate. (Draft; the estimate: review, `f1e5808` and pull request 4; test, `accor-two-deadlines`)
- With under 3 hours left, say so first and search only a few strong sites. (Draft)

### Step 2: search

- Offer a missing connector once, then carry on without it. (Draft †)
- Use whatever connectors the current app has. The Claude and ChatGPT columns are only a guide. (Review, pull request 4)
- Treat a connector or comparison-site price as a lead. Confirm it on the seller's own page. (Draft; test, `hilton-direct-booking-search`)
- Search signed out and in the hotel's currency, up to the last page before personal or payment details. (Draft; the last page: review, `f1e5808`)
- Keep account and payment details out of screenshots. (Review, `f1e5808`)
- With no connector or browser, give the user links and ask for the offer, price breakdown, terms and time checked. (Review, pull request 8)
- Rates that usually fail: member, sign-in or app only, coupons, packages, hidden hotels, corporate or group rates, a different room or terms, or part of the stay. App-only prices have one exception, under "Prices" below. (Draft; test, `hilton-direct-booking-search`)
- Say "couldn't confirm" when something is missing, not "qualifies". (Review, `f1e5808`)
- If you have only an all-in total, ask for the price before tax. Don't guess the tax. (Test runs on December 21; added in pull request 8)
- Show both prices, the one the chain compares and the all-in total, and count each charge once. (Review, `f1e5808`)
- Keep a second confirmed rate as a backup. (Review, `6a7ab7c`)
- Core sites, regional sites and where each is strongest are search advice, not claims by the sites. (Draft and review, `f1e5808`; status in `source-audit.md`)
- **Booking.com:** a connector may say taxes are "not included" when its total already has them. (Test runs on December 18 and 21; unconfirmed as a general rule)
- **Expedia:** its connector searched by city, not by hotel name. (Test runs on December 18; unconfirmed for current tools)
- **Trivago:** the chain's own site can appear under a short brand name. (Test runs on December 21; an observation only)

### Step 3: verdict

- Start with one sentence: the result, the likely outcome and the deadline. (Draft; test, `hilton-direct-booking-search`)
- List cheaper rates that fail and why, and name any core site you couldn't check. (Draft and review, `f1e5808`; test, `hilton-direct-booking-search`)
- If everything costs more, suggest keeping the booking. (Draft)
- Show points apart from cash, and say the chain decides. (Review, `f1e5808`)
- When the user must choose, give the break-even value of the points. (Review, `f1e5808`)

### Step 4: claim

- Suggest filing soon, because the chain must still see the lower price. (Draft)
- Look at the claim form early, without entering anything. (Review, `6a7ab7c`; restored in pull request 8)
- A page with no form fields isn't a working form. (Review, `f1e5808`) IHG's form shows a blank page first, so wait. (Checked signed out on December 22, pull request 10)
- Show the user what you'll enter, ask which reward they want, and wait for their yes. (Draft)
- Ask for the name, email, street address, phone and booking numbers only at filing. (Review, `f1e5808` and pull request 10)
- The user signs in. Never type their password or card details. (Draft; card details: review, `f1e5808`)
- Accepting terms, personal statements and pressing Submit are the user's steps. (Draft †; test, `hilton-direct-booking-search`)
- If a form can't be prefilled, give the user text to copy, the official link and the deadline. (Review, pull request 8)
- Describe the other rate precisely: room, cancellation terms, tax, and that it was public. (Draft)
- Recheck the rate just before filing. Never swap in the backup quietly. (Review, `f1e5808` and `6a7ab7c`)
- Look for a confirmation email before filing again. (Review, `f1e5808`)
- After filing, note the claim number and when to expect an answer. (Draft)
- On any cookie banner, take the most private option. Never press a button that accepts the site's terms. (Review, pull request 10)
- Never test a form with made-up details. (Review, `f1e5808`)

### When the price drops, or no claim is possible

- A lower price on the chain's own site isn't a claim. (Review, `f1e5808`; test, `ihg-own-price-drop`)
- Book the cheaper stay first, then cancel the old one, and only if it cancels free. Each step needs the user's yes. (Draft; the user's yes: review, `f1e5808`)
- Work out the deadline again for the new booking. Rebooking doesn't move a cutoff tied to check-in or arrival. (Review, pull request 8)
- For a non-refundable booking, count what the user would lose. At most, offer to draft a request to the hotel. (Review, `f1e5808`)
- Compare all-in totals before suggesting a switch. (Draft; test, `third-party-expedia-booking`)
- Mention a booking site's own price promise only after reading its current terms. (Draft; test runs on December 18)

## Official, but easy to miss

Rules on official pages that agents missed or got wrong here, or that differ from chain to chain. The pages were last checked on December 21 or 22, 2026, as `source-audit.md` records. Every other chain rule is in `hotel-chains.md`. Open the live page before you rely on one.

### Deadlines

- **Hyatt has two clocks:** 24 hours after booking, and at least 24 hours before first available check-in. The overview page gives only the first, and an earlier version of this skill dropped the second. [Hyatt claim form](https://www.hyatt.com/contact-hyatt/best-rate-guarantee)
- **Hilton has no 24-hours-before-check-in rule.** A claim is due within 24 hours of booking and before actual check-in, digital check-in included. Checking in before the review is complete can prevent the adjustment. [Hilton policy](https://www.hilton.com/en/p/price-match-guarantee/)
- **Accor uses the earlier cutoff:** 24 hours after the confirmation or 48 hours before planned arrival. [Accor terms](https://all.accor.com/a/en/information/best-price-guarantee-conditions.html)
- **IHG's terms disagree at the exact boundary:** one clause says more than 24 hours before check-in, another says at least 24. File before it. [IHG terms](https://www.ihg.com/content/us/en/customer-care/lowest-internet-rate-terms-conditions.html)

### What can be claimed

- **IHG excludes hotels in mainland China, Macau, Hong Kong and Taiwan.** Check this before you search. [IHG terms](https://www.ihg.com/content/us/en/customer-care/lowest-internet-rate-terms-conditions.html)
- **Hilton's Hampton exclusion can be read two ways:** every Hampton, or only those in mainland China. Elsewhere, say "couldn't confirm". [Hilton policy](https://www.hilton.com/en/p/price-match-guarantee/)
- **Marriott needs its own lowest public comparable rate**, booked by a Bonvoy member and linked to their account. [Marriott terms](https://www.marriott.com/online-hotel-booking.mi)
- **Marriott's limit on Chinese booking sites** covers prepaid, advance-purchase and non-refundable rates only. Other rates there can count. [Marriott terms](https://www.marriott.com/online-hotel-booking.mi)
- **Hilton needs the same payment terms.** Paying in advance doesn't match paying later. [Hilton policy](https://www.hilton.com/en/p/price-match-guarantee/)
- **Repeat claims differ.** Hilton allows [one per booking](https://www.hilton.com/en/p/price-match-guarantee/), IHG [one per room confirmation](https://www.ihg.com/content/us/en/customer-care/lowest-internet-rate-terms-conditions.html), and Marriott [one per comparison site per reservation](https://www.marriott.com/online-hotel-booking.mi). One [Hyatt hotel's page](https://www.hyattplacewaikikibeach.com/faqs) has its own limits, which aren't a rule for all Hyatt hotels.

### Prices

- **A different currency isn't always a no.** [Marriott](https://www.marriott.com/online-hotel-booking.mi) needs at least 2% lower and [Accor](https://all.accor.com/a/en/information/best-price-guarantee-conditions.html) the greater of 5% or €5, though its own example disagrees. [Hilton](https://www.hilton.com/en/p/price-match-guarantee/) and [IHG](https://www.ihg.com/content/us/en/customer-care/lowest-internet-rate-terms-conditions.html) need the same currency.
- **Tax is handled differently.** [Marriott](https://www.marriott.com/online-hotel-booking.mi) and [Hyatt](https://www.hyatt.com/contact-hyatt/best-rate-guarantee) compare before tax. [Hilton](https://www.hilton.com/en/p/price-match-guarantee/) does too, unless its own rate includes tax, and it counts the other site's booking fees. [Accor](https://all.accor.com/a/en/information/best-price-guarantee-conditions.html) compares the whole stay with the same taxes and services.
- **An app-only price may count for an Accor stay booked in an app,** because Accor compares the same kind of device. Check the live terms first. Everywhere else, app-only prices don't count. The repo owner chose to add this exception. [Accor terms](https://all.accor.com/a/en/information/best-price-guarantee-conditions.html)
- **IHG compares with its current lowest rate,** not the one the user booked. [IHG terms](https://www.ihg.com/content/us/en/customer-care/lowest-internet-rate-terms-conditions.html)
- **Local tax in Japan can be extra,** even when a price says tax is included. [Tokyo](https://www.tax.metro.tokyo.lg.jp/kazei/leisure/shuk/2), [Kyoto](https://www.city.kyoto.lg.jp/gyozai/page/0000236942.html)

### Filing

- **Marriott uses screenshots to help its review, not as proof.** It checks the live price itself. [Marriott terms](https://www.marriott.com/online-hotel-booking.mi)
- **Accor needs a dated screenshot** from the same kind of device as the booking. [Accor terms](https://all.accor.com/a/en/information/best-price-guarantee-conditions.html)
- **Marriott's choice of reward is final.** [Marriott terms](https://www.marriott.com/online-hotel-booking.mi)
- **Continue on IHG's cookie banner accepts IHG's terms.** Choose Opt-Out or leave it alone. [IHG claim form](https://www.ihg.com/hotels/us/en/customer-care/forms/claim-lowest-internet-rate), [IHG site terms](https://www.ihg.com/content/us/en/customer-care/tc.html)
- **Changing a booking after approval can cancel the benefit** at [Hilton](https://www.hilton.com/en/p/price-match-guarantee/) and [IHG](https://www.ihg.com/content/us/en/customer-care/lowest-internet-rate-terms-conditions.html).
- **Expedia's Hotel Price Guarantee ended on July 28, 2026.** Bookings made before then still qualify, and an older claim page still loads. [Expedia claim page](https://www.expedia.com/price-match-claim)
