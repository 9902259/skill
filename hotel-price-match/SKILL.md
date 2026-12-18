---
name: hotel-price-match
description: Check whether an existing direct hotel booking qualifies for a chain’s best-rate guarantee, verify an equivalent lower rate, and prepare a claim and submit it after the traveler approves, when the hotel form permits. Use for hotel price-match questions, policy and exclusion checks, or savings on a specific existing booking. A policy-only question does not require a reservation. Not for finding or booking a new hotel.
---

# Hotel Price Match

Apply the chain’s current official terms, not a universal rule. The goal is an actionable verdict before the actual claim deadline, not the lowest headline price.

## 1. Establish eligibility and the deadline

- Start with what the traveler already provided: property, stay dates, occupancy, room and bed type, inclusions, cancellation deadline and penalty, payment terms, currency, booked total and tax breakdown, booking channel, and booking timestamp with time zone. Look up a specific confirmation in a connected inbox only when the traveler asks or authorizes it. Ask only for fields needed for the next decision. Do not request a confirmation number or account details for price searches.
- Use [hotel-chains.md](references/hotel-chains.md) to find and open the chain’s live official terms. Check booking channels, property/brand/region exclusions, member requirements, award or cash-plus-points rates, currency and minimum price difference, and deadline. Do not categorically reject points bookings; check the chain's rule and whether an adjustment could change or cancel the booking. Live terms take precedence over reference summaries and common examples. An unreadable policy or missing fact is unverified, not a reason to reject the claim.
- Calculate the filing deadline in the workflow: start with the verified booking or confirmation time specified by the official policy, plus its filing window. If the policy also requires filing a set number of hours before scheduled arrival or check-in, subtract those hours from the property’s local arrival or check-in timestamp. If the policy ends eligibility at actual check-in, including digital check-in, check that separately. Use the correct UTC offset for each recorded timestamp, compare the cutoffs as instants across time zones and daylight-saving changes, and report the earliest applicable deadline in both hotel and traveler time. If an essential timestamp is missing, label the deadline provisional and do not auto-file; never use forwarding time as booking time. An authorized late-filing trigger applies only if it falls before the actual deadline.
- Check repeat-claim limits before recommending a new filing. Distinguish a better rate on the same seller, a different seller, a separate room or reservation, and consecutive bookings that the chain may treat as one stay. Check whether the prior claim is pending, denied, or approved and whether editing or resubmitting is allowed under the live terms. Distinguish permission to file from permission to receive two rewards; never promise stacking. If no amendment route is documented, suggest asking the official claims team about the existing claim instead of assuming a new filing is allowed. Do not contact it without authorization or recommend splitting stays to get around limits.
- If definitively ineligible or expired, explain the official rule and the consequence. If less than three hours remain, lead with the deadline and prioritize a few strong sellers.

## 2. Confirm a comparable rate

- Use [booking-sites.md](references/booking-sites.md) to choose a few useful sources for the hotel’s market, and use the [comparison worksheet](references/comparison-worksheet.md) for promising candidates. Use whichever search tools are actually available; check rates in parallel where useful. Metasearch and connector quotes are leads, not proof.
- Check the chain’s rate and confirm candidates on the seller’s own booking page, preferably through the last step before providing personal or payment information. Match the entire stay, occupancy, room category, bed, view, inclusions, cancellation cutoff and penalty, deposit and payment terms. Similar room names alone do not establish equivalence.
- Start with public, signed-out prices. Keep sign-in-only, app-only, coupon, package, and cross-currency leads separate until the live terms resolve them. For example, Marriott can consider some cross-currency comparisons at a stricter threshold; Hilton requires the hotel’s currency. Never send reservation identifiers, guest names, payment details, or login credentials through rate-search tools.
- Record the seller URL, date/time checked and time zone, match details, currency, room subtotal, taxes and mandatory fees, payable total, and any access restriction. Save a screenshot of the public offer and terms when available, with no account or payment details. A screenshot supports the claim but does not replace the chain’s own availability check.

- Keep the strongest verified public offer and, if another independently qualifies, one backup. Record the seller, URL, comparable total, terms, and verification timestamp for each. Mark a blocked seller as unverified, not ineligible. If the selected rate disappears or changes after the traveler approves it, do not silently swap in the backup; reverify it and ask for approval of the revised claim.

## 3. Report the result

Lead with the best verified candidate and filing deadline, or the exact blocker. Say which sellers were checked, which were inaccessible, and when the strongest rate was last verified. Label each lead:
- **Appears to qualify:** publicly bookable or otherwise allowed by the policy, equivalent terms verified, threshold met. Approval is not guaranteed.
- **Does not qualify:** name the verified mismatch or exclusion.
- **Couldn’t verify:** identify what could not be checked, such as checkout price, cancellation terms, room equivalence, or availability. Do not imply that no lower rate exists.

Separate the price basis the chain compares from the traveler’s all-in totals. Include a short tax and fee notice for each quoted rate: what is already included, what is mandatory and payable separately (and to whom), what the chain excludes from the claim comparison, and any unverified charges. Use the [comparison worksheet](references/comparison-worksheet.md#tax-and-fee-notice) to avoid double-counting. Apply any percentage reward only to the component named in the policy. Example: a $600 matched room subtotal with a 25% room discount becomes $450 before taxes and fees; only calculate an estimated payable total or savings if the taxes and fees can be determined. List points separately, not as cash savings unless the traveler asks for a valuation. Cite the live policy and applicable seller page.

### Check filing readiness early

As soon as there is a plausible eligible claim, open the official filing route in parallel with rate verification. Read the live form without submitting data, starting a claim, or accepting terms. Identify required booking fields, account sign-in, personal consent or attestations, uploads, and any action the traveler must take. Use the [claim-form field checklist](references/claim-form-fields.md) as a lead, not proof that the form works today.

Report readiness separately from rate eligibility:
- **Ready for approval:** The form and its required fields are visible or verified, necessary evidence and authorized booking details are available, and no unresolved personal step is known. No approval or submission is implied.
- **Needs your input:** Name the exact field or personal step and the actual deadline. Raise it as soon as it is known. Ask for only the minimum missing information in private.
- **Form unavailable or unverified:** Name the observed blocker and any verified official alternate route. A bare page shell, HTTP success, or a first screen hiding later steps does not prove readiness.

## 4. Prepare and submit with one approval

Use the [claim-form field checklist](references/claim-form-fields.md) to prepare only what the chain needs and identify any manual step before the deadline. Verify the live fields; the checklist does not establish that an agent can submit.

- Draft the claim before sending any booking details to the form. In the traveler’s private conversation, provide a single claim packet: deadline, official form, booking and stay, seller URL and verification timestamp, quoted and all-in price breakdown, rate terms, selected reward, exact fields and copy-ready claim text, and any attachment or personal information that would be sent. Ask for the required confirmation number or other missing fields only at this stage. Never ask for passwords or payment details.
- Ask once for approval of that specific packet and destination. Approval is for one claim, not standing permission, rebooking, cancellation, other contact, or future filings. Use the required approval mechanism if the platform provides one; do not take generic approval of this workflow as permission to file a real claim. A separately saved and applicable authorization may permit a precisely scoped exception only when the platform also permits it. This skill creates no such permission or timer. Never wait for a late trigger when the actual cutoff comes first; seek an earlier approval if useful. Never treat silence alone as approval.
- Before any authorized submission, recheck that the live competing rate, deadline, reward, information to be shared, official destination, and repeat-claim eligibility still match. If any material detail changes, stop and ask for approval of the revised packet. If the rate cannot be verified, stop rather than substituting another rate.
- Prefill and submit once using the approved content only if the chain's form and the platform permit agent submission. Hand off sign-in, acceptance of terms, personal attestations, or any other step the traveler must perform. If the traveler must submit personally, leave the form ready for them. Do not bypass a required control. If the traveler returns control after a handoff, check whether they already submitted before taking further action.
- Verify a receipt, confirmation number, or confirmed claim status. Report submitted separately from approved. If a timeout leaves submission uncertain, check the existing claim or confirmation first; do not submit a duplicate. If tracking is requested, follow the claim through approval to the actual booking adjustment or posted points; keep claim identifiers private. Do not start monitoring or contact the hotel based on this skill alone.

## When the direct price drops

For Hilton, Marriott, Hyatt, IHG and Accor, a price drop on the chain’s own site is not a best-rate guarantee claim by itself. Check for a qualifying third-party offer only if useful. In particular, IHG compares that outside offer with its current lowest comparable direct rate, not merely the higher rate the traveler originally booked.

- If the original booking can be canceled for free, verify the cancellation cutoff, replacement room and benefits, payment/cancellation terms, and both all-in totals. Recommend a direct rate adjustment or a refundable rebooking if worthwhile. If the traveler separately authorizes rebooking and cancellation, confirm the replacement before canceling the original, provided the chain permits overlapping reservations. Never book or cancel under claim approval alone.
- If the original booking is nonrefundable or carries a penalty, compare net savings only after including what would be forfeited. A courtesy rate adjustment is discretionary; draft a request if helpful, and do not send it without authorization.

If the original reservation was booked through a third party or is otherwise ineligible, check the seller’s current price promise or compare a refundable direct replacement separately. Do not confuse these with a chain claim.

For maintenance, use the [dry-run scenarios](references/dry-run-scenarios.md). Never submit a mock claim to a hotel.
