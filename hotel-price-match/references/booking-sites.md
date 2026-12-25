# Booking site data

Checked on December 18, 2026. Connectors come and go, so your own tool list is what counts when you run: use a connector only if its tools are there.

## How to use this list

- **Sellers** take the booking themselves. A public rate on a seller's site can qualify for a price match.
- **Price comparison sites** only show other sellers' prices. Use them to spot the cheapest seller quickly, then open that seller's own page and check the rate there, because the chain judges the seller's page, not the comparison site.
- **Always search** the sites marked "core". Add the regional sites that fit where the hotel is. With under 3 hours left, search only Google Hotels, Booking.com, Expedia and, for hotels in Asia, Agoda or Trip.com.
- **Search signed out.** Most sellers show lower member prices once you sign in (Booking.com Genius, Expedia and Hotels.com member prices, Agoda insider deals, Priceline VIP). Those almost never qualify.
- **Hidden-hotel deals never qualify**, where you only see the hotel after paying, such as Hotwire Hot Rates and Priceline Express Deals. Prices shown only in a phone app don't count either, apart from the two exceptions below; a public rate that also shows in the app is fine.
- **Exception, Accor stays booked in an app:** Accor compares prices on the same kind of device as the booking, so an app price may count. Check [Accor's live terms](https://all.accor.com/a/en/information/best-price-guarantee-conditions.html) first (last checked December 21, 2026).
- **Exception, Marriott stays:** Marriott also accepts a public price in another company's app, however the stay was booked. Marriott must be able to find and book that price itself, and a screenshot isn't proof, so call it "worth filing", not "qualifies". Prices that need a promo code, coupon or paid membership still don't count. Check [Marriott's live terms](https://www.marriott.com/online-hotel-booking.mi) first (last checked December 25, 2026).

The Claude and ChatGPT columns preserve the earlier directory check. A Yes is a listing lead, not proof that the host has a hotel search tool; No, region labels, and any specific tool fields not reverified in the dated source audit are unconfirmed. Use whatever tools your current host actually has, then confirm on the seller's public site.

## Sellers

| Site | Where it's strongest | Core? | Claude connector | ChatGPT app | Notes |
|---|---|---|---|---|---|
| Booking.com | Worldwide | Core | Yes | Yes | Search signed out to avoid restricted Genius rates. A connector label can disagree with the total; reconcile base and mandatory included/excluded charges before adding or subtracting tax. See the tax reference. |
| Expedia | Worldwide, US | Core | Yes | Yes | Member prices need sign-in. A prior connector searched by city, not hotel name; current tool inputs are unconfirmed. If city is the only input, use it to find leads or try a comparison search, then locate the exact hotel on the seller’s page. Confirm on Expedia's own room page. |
| Hotels.com | Worldwide, US | Core | No | No | Expedia Group; matching prices are unconfirmed until compared. |
| Agoda | Asia | Core for Asia | No | No | Some markets show prices before tax; compare the final total. |
| Priceline | US | Core for US | No | No | Skip Express Deals; they're hidden-hotel. |
| Trip.com | Asia, worldwide | Core for Asia | No | Yes | Marriott doesn't accept its prepaid or non-refundable rates. |
| Orbitz | US | Regional | No | No | Expedia Group. |
| Travelocity | US | Regional | No | No | Expedia Group. |
| lastminute.com | UK and Europe | Regional | Yes | Yes | Use hotel-only search; packages don't qualify. |
| MakeMyTrip | India | Regional | No | Yes | |
| Traveloka | Southeast Asia | Regional | No | No | |
| Hopper | US | Optional | No | No | Many deals are app-only and don't qualify, apart from the exceptions above. |
| HotelTonight | US | Optional | No | No | Mostly same-day, app-first deals. |
| CheapOair | US | Optional | No | Yes | |

## Price comparison sites

| Site | Where it's strongest | Core? | Claude connector | ChatGPT app | Notes |
|---|---|---|---|---|---|
| Google Hotels | Worldwide | Core | No | No | Shows most sellers at once, including the chain itself. |
| Kayak | US, worldwide | Core | No | No | Booking Holdings. |
| Trivago | Worldwide | Regional | Yes | Yes | Connector shows multiple advertisers, sometimes including the chain’s direct site under a short brand label (observed, not guaranteed). Follow the link and confirm the destination and rate. |
| Tripadvisor | Worldwide | Regional | Yes | Yes (US only) | Connector shows prices and reviews. |
| Skyscanner | UK and Europe | Optional | No | Flights only | |
| Momondo | Europe | Optional | No | No | Booking Holdings. |
| Wego | Middle East, Asia | Regional | No | Yes | |
| Vio.com | Worldwide | Optional | No | Yes | |

The ChatGPT column was checked against ChatGPT's own app directory on December 18, 2026. Its listings can differ by country, which is why Tripadvisor shows as US only.

## Regional sites

Pick two or three that fit; you don't need all of them. None has a Claude connector.

- **Japan:** [Rakuten Travel](https://travel.rakuten.co.jp/), [Jalan](https://www.jalan.net/), [Ikyu](https://www.ikyu.com/), [Yahoo! Travel](https://travel.yahoo.co.jp/). Compare in yen. Check whether the price is per person or per room, room-only or with meals, and whether local accommodation tax is extra (see `taxes-and-fees.md`).
- **Taiwan:** ezTravel, Lion Travel, plus Trip.com, Klook and Agoda. IHG excludes hotels here.
- **Hong Kong and mainland China:** Trip.com/Ctrip, Klook, Agoda; for mainland China also Qunar, Fliggy, Meituan Travel, eLong. IHG excludes hotels here; Marriott rejects prepaid or non-refundable rates on the Chinese sites. Many of these need an app or sign-in, which usually rules the rate out.
