---
name: hotel-price-match
description: Find a lower rate for a hotel stay booked directly with a chain (Hilton, Marriott, Hyatt, IHG and others) and help file its price-match claim. Use when the user just booked a hotel, saw it cheaper on another site, mentions a price match or best rate guarantee, or shares a hotel confirmation to save money, even without saying price match. Not for finding or booking a new hotel.
---

# Hotel Price Match

Hotel chains match a lower price for the identical stay found elsewhere and add a bonus, but only for direct bookings and only within a short window, usually 24 hours. Find out fast whether a claim is possible, find a rate that truly qualifies, and help file it in time.

Each chain's policy links, deadlines, rewards and rules are in `references/hotel-chains.md`. Read it once you know the chain. The third-party sites to search, and which have a connector, are in `references/booking-sites.md`. Read it before you search.

## 1. Check the booking

Work from what the user already gave you, and ask only for what's missing. If they have nothing handy, ask them to paste or screenshot the confirmation, or search their mail if a mail connector is connected.

You need: hotel and city, dates, room type exactly as named, guests, rate terms (refundable or not, breakfast, member rate), total price and whether it includes tax, confirmation number, and when and where it was booked.

Stop early if no claim is possible, and say why:

- **Booked on a third-party site** (Expedia, Booking.com, a travel agent): chains only cover direct bookings. Go to "Booked through a third party" below.
- **Deadline passed:** work it out as below.
- **Excluded hotel or rate:** check the chain's exclusions.

**Deadline:** for most chains it's the earlier of 24 hours after booking and 24 hours before check-in. Give it as a clock time in the user's time zone, like "You can file until 9:40 PM tomorrow." If the booking time is missing, ask for it. If under 3 hours remain, say so and search only a few strong sites.

## 2. Search for a lower identical rate

Search for the exact hotel, dates, guests, room and rate terms. Run searches side by side, because prices move and the clock is running.

1. **The chain's own site.** If the user's rate is refundable and the same room is now cheaper there, rebooking is simpler than a claim.
2. **Travel connectors**, all at once: every site in `references/booking-sites.md` with a Claude connector whose tools you have. Use the price comparison connectors to see which sellers are cheapest, then the seller connectors for room-level details. If a useful connector is missing and there's time, offer it once and carry on without it.
3. **The browser**, to check leads and cover the rest: the core sites in `references/booking-sites.md`, plus the regional ones for where the hotel is. On a price comparison site, open the seller's own page before you trust a rate. Search signed out and in the hotel's currency. Save a screenshot of any rate that qualifies.

A connector price is a lead, not proof, because it may be a member or app price. The chain checks the public website.

**A rate doesn't qualify if it's:** member or sign-in only (like Booking.com Genius), app-only, a coupon or package, a hidden-hotel deal, a corporate, AAA, senior or group rate, a different room, meal plan or cancellation terms, a different currency, or only part of the stay. When unsure, treat it as not qualifying and say why.

Compare whole-stay totals, with tax handled the way the chain's rules say.

## 3. Give the verdict

Start with one sentence: whether there's a qualifying rate, the likely result and the deadline. For example: "Booking.com has your exact room for $612 against your $684, so Hilton should match it and take 25% off, bringing you to about $459. You can file until 9:40 PM tomorrow."

Then list the rates that matter, each with its total and whether it qualifies. If nothing qualifies, say so and name the closest one. If everything costs more, say they already have a good rate and suggest keeping the booking.

## 4. Help file the claim

Suggest filing soon, because the chain must still see the price when it reviews the claim.

- Show the user what you'll enter in the form and wait for their yes.
- The user signs in themselves. Never type their password.
- Describe the competing rate precisely in the comments: room, cancellation terms, tax, and that it was public without signing in.
- Ask which reward they want where the form offers a choice.
- Agreeing to terms and pressing Submit are the user's steps.
- Afterwards, note the claim number and when to expect an answer, and suggest not changing the booking, because some chains cancel the benefit.

## Booked through a third party

The chain won't match it, but the user may still save:

- **Rebook direct**, only if the current booking cancels for free. Compare totals with tax on both sides, because chain sites often show prices before tax. Book direct first, then cancel the old booking. The chain's guarantee then covers the new booking.
- **The booking site's own price promise:** mention one only after reading its current terms, because these change and end. Expedia's ended on July 28, 2026.
