---
name: hotel-price-match
description: Find a lower rate for a hotel stay booked directly with a chain (Hilton, Marriott, Hyatt, IHG and others) and help file its price-match claim. Use when the user just booked a hotel, saw it cheaper on another site, mentions a price match or best rate guarantee, or shares a hotel confirmation to save money, even without saying price match. Not for finding or booking a new hotel.
---

# Hotel Price Match

Hotel chains match a lower price for the identical stay found elsewhere and add a bonus, but only for direct bookings and only within a short window, usually 24 hours. Find out fast whether a claim is possible, find a rate that truly qualifies, and help file it in time.

The data this skill relies on sits after the instructions: "Hotel chain data" has each chain's links, deadlines, rewards and rules, and "Booking site data" lists the sites to search and which have a connector.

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
2. **Travel connectors**, all at once: every site in Booking site data with a Claude connector whose tools you have. Use the price comparison connectors to see which sellers are cheapest, then the seller connectors for room-level details. If a useful connector is missing and there's time, offer it once and carry on without it.
3. **The browser**, to check leads and cover the rest: the core sites in Booking site data, plus the regional ones for where the hotel is. On a price comparison site, open the seller's own page before you trust a rate. Search signed out and in the hotel's currency. Save a screenshot of any rate that qualifies.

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

---

# Hotel chain data

Checked on the chains' own sites on December 18, 2026. Terms change, so reopen the live policy page before filing. For a chain not listed, search "<chain> best rate guarantee" and use only the chain's own website.

### Hilton
- Policy: https://www.hilton.com/en/p/price-match-guarantee/
- Claim form: https://www.hilton.com/en/hilton-honors/price-match-guarantee/start-claim/
- Deadline: within 24 hours of booking; same-day claims allowed, none after check-in. If the form fails, call Hilton.
- Reward: matches the price plus 25% off the room rate.
- Rules: at least 1% lower, in the hotel's currency. Compared before tax, except tax-inclusive Hilton rates are compared with tax-inclusive rates. Exchange-rate differences don't count. No membership needed.

### Marriott
- Policy and claim form: https://www.marriott.com/online-hotel-booking.mi
- Deadline: within 24 hours of booking and at least 24 hours before check-in.
- Reward: matches the price plus 25% off (20% at Design Hotels) or 5,000 Bonvoy points. The choice is final.
- Rules: compared before tax. More than 1% lower, or at least 2% if currencies differ. Excludes hidden-hotel and auction rates, packages, member, corporate, senior and government rates, and part-stay claims. Excluded properties include Vacation Club, Homes & Villas, all-inclusive resorts, MGM Collection, Elegant Hotels and some Ritz-Carlton hotels. Up to three rooms.

### Hyatt
- Policy: https://www.hyatt.com/info/best-rate-guarantee
- Claim form: https://www.hyatt.com/contact-hyatt/best-rate-guarantee
- Deadline: within 24 hours of booking on Hyatt.com, and not within 24 hours of check-in.
- Reward: matches the price plus 20% off or 5,000 World of Hyatt points.
- Rules: must be lower, public, bookable now, room-only and the same stay. Booking must be on Hyatt.com (or its Inclusive Collection or Bahia Principe sites).

### IHG
- Policy: https://www.ihg.com/content/us/en/customer-care/lowest-internet-rate-terms-conditions
- Claim form: linked from https://www.ihg.com/content/us/en/customer-care/main/billing/best-price-guarantee
- Deadline: within 24 hours of booking and at least 24 hours before check-in.
- Reward: matches the price plus 5x points on the room rate, up to 40,000, after checkout.
- Rules: at least 1% lower, same currency and cancellation terms, needs payment details and instant confirmation. Excludes Mainland China, Macau, Hong Kong and Taiwan hotels, Iberostar Beachfront Resorts, and member, corporate, group, package, auction and resold rates. Changing the booking after approval cancels the benefit.

---

# Booking site data

Checked on December 18, 2026. Connectors come and go, so your own tool list is what counts when you run: use a connector only if its tools are there.

### How to use this list

- **Sellers** take the booking themselves. A public rate on a seller's site can qualify for a price match.
- **Price comparison sites** only show other sellers' prices. Use them to spot the cheapest seller quickly, then open that seller's own page and check the rate there, because the chain judges the seller's page, not the comparison site.
- **Always search** the sites marked "core". Add the regional sites that fit where the hotel is. With under 3 hours left, search only Google Hotels, Booking.com, Expedia and, for hotels in Asia, Agoda.
- **Search signed out.** Most sellers show lower member prices once you sign in (Booking.com Genius, Expedia and Hotels.com member prices, Agoda insider deals, Priceline VIP). Those never qualify.
- **Never qualifies:** hidden-hotel deals where you only see the hotel after paying, such as Hotwire Hot Rates and Priceline Express Deals, and prices shown only in a phone app.

The Claude connector column says whether the site has its own connector in Claude's directory. The ChatGPT column is for reference only and doesn't change how you search.

### Sellers

| Site | Where it's strongest | Core? | Claude connector | ChatGPT app | Notes |
|---|---|---|---|---|---|
| Booking.com | Worldwide | Core | Yes | Yes | Search signed out to avoid Genius prices. The stay total already includes the taxes listed with it; subtract them for the price before tax. |
| Expedia | Worldwide, US | Core | Yes | Yes | Member prices need sign-in. Its connector can't look up one hotel by name, so get Expedia's price from Tripadvisor or Trivago instead. |
| Hotels.com | Worldwide, US | Core | No | No | Expedia Group; prices often match Expedia's. |
| Agoda | Asia | Core for Asia | No | No | Some markets show prices before tax; compare the final total. |
| Priceline | US | Core for US | No | No | Skip Express Deals; they're hidden-hotel. |
| Trip.com | Asia, worldwide | Core for Asia | No | Yes | |
| Orbitz | US | Regional | No | No | Expedia Group. |
| Travelocity | US | Regional | No | No | Expedia Group. |
| lastminute.com | UK and Europe | Regional | Yes | Yes | Use hotel-only search; packages don't qualify. |
| MakeMyTrip | India | Regional | No | Yes | |
| Traveloka | Southeast Asia | Regional | No | No | |
| Hopper | US | Optional | No | No | Many deals are app-only and don't qualify. |
| HotelTonight | US | Optional | No | No | Mostly same-day, app-first deals. |
| CheapOair | US | Optional | No | Yes | |

### Price comparison sites

| Site | Where it's strongest | Core? | Claude connector | ChatGPT app | Notes |
|---|---|---|---|---|---|
| Google Hotels | Worldwide | Core | No | No | Shows most sellers at once, including the chain itself. |
| Kayak | US, worldwide | Core | No | No | Booking Holdings. |
| Trivago | Worldwide | Regional | Yes | Yes | Connector shows prices from several sellers. |
| Tripadvisor | Worldwide | Regional | Yes | Yes (US only) | Connector shows prices and reviews. |
| Skyscanner | UK and Europe | Optional | No | Flights only | |
| Momondo | Europe | Optional | No | No | Booking Holdings. |
| Wego | Middle East, Asia | Regional | No | Yes | |
| Vio.com | Worldwide | Optional | No | Yes | |

The ChatGPT column was checked against ChatGPT's own app directory on December 18, 2026. Its listings can differ by country, which is why Tripadvisor shows as US only.
