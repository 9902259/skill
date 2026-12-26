---
name: hotel-price-match
description: Find a lower rate for a hotel stay booked directly with a chain (Hilton, Marriott, Hyatt, IHG, Accor and others) and help file its price-match claim (also called a best rate guarantee, best price guarantee or lowest internet rate guarantee) before the deadline. Use when the user just booked a hotel, saw it cheaper on another site, shares a hotel confirmation to save money, says the chain's own price dropped, or asks whether a rate or booking qualifies for a chain's guarantee, even without saying "price match". Not for finding or booking a new hotel.
---

# Hotel Price Match

Hotel chains match a lower public price for the identical stay found on another site, then add a bonus (a discount or points). It only works for bookings made directly with the chain, and only for a short time, usually 24 hours after booking. Find out fast whether a claim is possible, find a rate that truly qualifies, and get the claim ready in time. A clear "no claim, and here's why" is a good answer too.

Read these when you need them:

- `references/hotel-chains.md`: each chain's policy links, deadline, reward, rules, exclusions and repeat-claim limits, and what to do when the chain isn't listed. Read it once you know the chain. Terms change, so open the live policy before you tell the user a claim qualifies.
- `references/booking-sites.md`: which sites to search for the hotel's region, which have connectors, and each site's quirks. Read it before you search.
- `references/taxes-and-fees.md`: how each chain compares prices, how to read taxes, and the math for rewards and points.
- `references/claim-form-fields.md`: what each chain's claim form asks for and which steps are the user's.
- `references/source-audit.md`: dated sources and unresolved or historical claims; use it when a rule or form is unclear.

`references/test-scenarios.md` holds tricky cases for whoever maintains this skill; you don't need it to help a user.

`references/rule-groups.md` sorts the rules by where they came from: the repo owner, agents' own work, or official pages. Read it before you change this skill, or when someone asks where a rule came from.

## 1. Check the booking and the deadline

Work from what the user already gave you, and ask only for what's missing. If they have nothing handy, ask them to forward the confirmation email if you can receive one, paste it or send a screenshot, or search their mail if a mail connector is connected and they agree.

You need: hotel and city, dates, guests, room type exactly as named, rate terms (refundable or not, breakfast, member rate), total price and whether it includes tax, where it was booked, and when, with the time zone. Leave the confirmation number until filing; the search doesn't need it.

Stop early if no claim is possible, and say why:

- **Booked on a third-party site** (Expedia, Booking.com, a travel agent): chains only cover direct bookings. Go to "When no claim is possible" below; there's often still a saving.
- **Excluded hotel, brand, region or rate:** check the chain's exclusions, then go to "When no claim is possible".
- **Deadline passed:** work it out as below. If it has passed, go to "When no claim is possible".
- **Only the chain's own price dropped:** go to "When the chain's own price drops" below.
- **Already claimed for this booking:** check the chain's repeat-claim limit before suggesting another, and never promise a second reward.

**Deadline:** open the chain's section in `references/hotel-chains.md` and use the deadline rule there. Look for two cutoffs, not one: most chains count forward from the booking and also back from check-in or arrival, and the earlier cutoff wins. The check-in time they mean differs too (standard, first available or actual).

Start from the booking time on the confirmation, never the time it was forwarded. Convert times in different time zones before comparing them. Give the result as a clock time in the user's time zone, like "You can file until 9:40 PM tomorrow." If the booking time is missing, ask, and call the deadline an estimate until you have it. If under 3 hours remain, say so first and search only a few strong sites.

## 2. Search for a lower identical rate

Search for the exact hotel, dates, guests, room and rate terms. Run searches side by side, because prices move and the clock is running.

1. **The chain's own site.** Note the current direct price. If it has dropped, see "When the chain's own price drops".
2. **Travel connectors**, all at once: every site in `references/booking-sites.md` that has a connector in your current tool list, whatever app you're running in. Use the price comparison connectors to see which sellers are cheapest, then the seller connectors for room-level details. If a useful connector is missing and there's time, offer it once and carry on without it.
3. **The browser**, to check leads and cover the rest: the core sites plus the regional ones for where the hotel is. Open the seller's own page before you trust a rate, and go as far as the last page before personal or payment details so you see the full price. Search signed out and in the hotel's currency. Keep a dated screenshot if the policy requires or accepts it, without account or payment details. [Marriott](https://www.marriott.com/online-hotel-booking.mi) uses a screenshot to help its review but not as proof; it checks the live price itself.
4. **No search connector or browser:** give the traveler links to two or three suitable sources and ask for the public room offer, final price breakdown, terms and time checked (paste or redacted screenshot). If a connector returns a lead but you cannot open the seller page, ask the traveler to verify it in their browser. Mark the rate and filing route unconfirmed rather than promising eligibility or asking for account credentials.

A connector or comparison-site price is a lead, not proof, because it may be a member or app price, or a different room. The chain checks the seller's public website.

**A rate usually doesn't qualify if it's:** member or sign-in only (like Booking.com Genius), app-only (except for Marriott stays, and Accor stays booked in an app; see `references/booking-sites.md`), a coupon or package, a hidden-hotel deal, a corporate, AAA, senior, government or group rate, a different room, bed or meal plan, different cancellation or payment terms (pay now against pay at the hotel), or only part of the stay. A refundable rate never matches a non-refundable booking, and the other way round. Currency rules differ by chain. Check the chain's terms when a case is borderline. When you can't confirm a rate, call it "couldn't confirm" and say what's missing, rather than "qualifies".

Compare prices the way the chain does (see `references/taxes-and-fees.md`), and also show the user's all-in totals. If the chain needs a pre-tax price and you have only an all-in total, ask for the pre-tax room subtotal or an itemized breakdown; don’t guess or assume the whole difference is tax. For each rate worth keeping, note the seller, link, time checked, room and terms, and the price with and without tax. Keep the best qualifying rate and, if there is one, a second one you've also confirmed as a backup.

## 3. Give the verdict

Start with one sentence: whether there's a qualifying rate, the likely result and the deadline. For example: "Booking.com has your exact room for $612 against your $684, so Hilton should match it and take 25% off, bringing you to about $459. You can file until 9:40 PM tomorrow."

Then list the rates that matter, one line each: seller, total, and whether it qualifies, doesn't (and why) or couldn't be confirmed (and what's missing). Include cheaper rates that fail, like a refundable rate against a non-refundable booking, so the user sees why. If nothing qualifies, say so and name the closest one. If everything costs more, say they already have a good rate and suggest keeping the booking. Name any core site you couldn't check, Google Hotels and Kayak included. When you ask the user to check a rate, tell them to look while signed out, because another seller's member and sign-in prices usually don't qualify. The exception is IHG's narrow one for some sites based in China (`references/hotel-chains.md`). The chain's own member rate is different: Marriott expects the user to have booked it if it was the lowest. Show points separately from cash savings, and say the chain decides, so approval isn't guaranteed.

## 4. Help file the claim

Suggest filing soon, because the chain must still see the lower price when it reviews the claim.

- As soon as a claim looks plausible, inspect the official form read-only while you verify the rate. Flag sign-in, personal steps, and required fields early; don't enter data or accept anything. If you can't browse, give the traveler the official claim link and ask what fields they see, and say you couldn't confirm the form works. A page that loads with no form fields, or that needs a real booking before it shows the next step, doesn't prove the form works.
- Show the user what you'll enter: their booking details, the competing seller and link, its price with and without tax, room and terms, when you checked it, and their reward choice. Ask for the confirmation number now if the form needs it. Wait for their yes before typing anything into the form.
- Describe the competing rate precisely in the comments: room, cancellation terms, tax, and that it was public without signing in.
- The user signs in themselves. Never type their password or card details.
- Ask which reward they want where the form offers a choice (Marriott's choice is final).
- Signing in, accepting terms, making personal statements, and pressing Submit are the traveler's steps. Leave it ready for them; if a form can’t be prefilled, give them a copy-ready claim packet, official URL and deadline. Do not submit for the traveler.
- Recheck the rate just before they submit. If it's gone, tell them and offer the backup rate as a new claim for their yes; never swap it in quietly.
- Afterwards, note the claim number and when to expect an answer, and suggest not changing the booking, because some chains cancel the benefit. If a submission seemed to fail, look for a confirmation email before filing again, so there's no duplicate.

## When the chain's own price drops

A lower price on the chain's own site isn't a price-match claim; the guarantee compares other sites. The user may still save:

- **Free cancellation:** book the cheaper direct rate first, check it's the same room and terms, then cancel the old booking. Each step needs the user's yes. Recalculate the filing deadline for the new booking against the live policy. Rebooking can restart the booking-time window but doesn’t move a separate arrival or check-in cutoff. File on the booking they'll keep, because some chains cancel the benefit if the booking changes after approval.
- **Non-refundable:** the saving has to beat what they'd lose. At most, offer to draft a request to the hotel for a goodwill rate change.
- **Which direct price to beat:** IHG compares an outside rate with its current lowest direct rate, so the outside rate must beat the new lower price, not the original one. Marriott and Hilton don't settle it: Marriott's terms name only its "direct channel", and Hilton's FAQ says the price booked but its main list isn't clear. If the outside rate beats the booked price but not the current one, call it "couldn't confirm". For other chains, check the live terms.

## When no claim is possible

The chain won't match a booking made on a third-party site, one at an excluded hotel, or one whose deadline has passed, but the user may still save. Check only the prices the user named and the chain's own current price, because a wide search can't lead to a claim; offer one if they'd like to rebook.

- **Switch to the cheaper booking**, only if the current one cancels for free. Compare all-in totals on both sides, because chain sites often show prices before tax and booking sites often include it: a $200 direct price before 15% tax is $230, more than a $220 booking-site total. Check the room, cancellation and payment terms match. Book the new one first, then cancel the old one. Direct booking may be eligible for chain points; third-party bookings usually aren’t. Check the applicable loyalty terms and recalculate both filing cutoffs before suggesting a claim on a new booking.
- **The booking site's own price promise:** mention one only after reading its current terms, because these change and end. Expedia's Hotel Price Guarantee ended on July 28, 2026, and so did Hotels.com's where it uses the One Key rewards program; only bookings made before then still qualify ([Expedia's claim page](https://www.expedia.com/price-match-claim), checked Dec 21, 2026). On another country's Hotels.com, check the local terms. An older Expedia claim page still loads, so don't take it as a sign the guarantee is still running.
