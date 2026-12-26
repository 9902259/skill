# Where each rule comes from

This file sorts the skill's rules by who they came from, in a few words each. `SKILL.md` and the data files hold the full rules, in the order you use them. If the wording ever differs, the place named with the rule wins. When you add or change a rule there, update its line here.

You don't need this file to help a user. Read it before you change the skill, or when someone asks where a rule came from.

## User asked

Rules the repo owner gave. Don't drop or reverse one without asking the owner.

- **Ask the user to send their hotel booking details, or to forward the confirmation email.** `SKILL.md`, step 1
- **Find the price-match policy of the user's hotel chain, such as Hilton, Hyatt, Marriott or IHG, and keep its link for quick access.** `hotel-chains.md`, which also covers chains that aren't listed
- **Search several booking sites at the same time, with more than one tool or browser.** `SKILL.md`, step 2
- **Help the user fill in the chain's claim form.** `SKILL.md`, step 4, and `claim-form-fields.md`
- **Cover the popular third-party booking sites, and list which have an official connector on Claude and on ChatGPT.** `booking-sites.md`
- **Keep the text simple, with no unnecessary parts, and keep the instructions apart from the hotel data.** `SKILL.md` for instructions, `references/` for data
- **Keep the data as plain text tables, not a machine-readable format.** `references/`
- **Title the skill "Hotel Price Match".** The `name` field stays `hotel-price-match`, because [the format](https://agentskills.io/specification.md) allows only lowercase letters, numbers and hyphens.

## Agents found

Rules agents wrote or learned. The second column says how:

- **Draft:** an agent wrote it for the first version (commit `2031caf`) or an earlier draft. No separate check is on record.
- **Review:** another agent's review added it, in the commit or pull request named.
- **Test:** a run on sample bookings showed it, or a case in `evals/` checks it.
- **†** The origin is unconfirmed. It may be the owner's own rule, but no record says so.

### Step 1: booking and deadline

Full rules: `SKILL.md`, step 1, unless a row names another place.

| Rule | How it was found |
|---|---|
| Open the live policy first; it wins over these notes (`hotel-chains.md`, top) | Draft |
| Ask only for what's missing; search mail only if the user agrees | Draft; the user's agreement: review, `f1e5808` |
| Leave the confirmation number until filing | Review, `f1e5808` |
| Stop early when no claim is possible | Draft; test, `third-party-expedia-booking` and `ihg-taiwan-exclusion` |
| Never promise a second reward | Review, `f1e5808` |
| Count from the booking time; convert time zones first | Review, `f1e5808` |
| Give the deadline as a clock time, or as an estimate (approximate arrival: `hotel-chains.md`, Accor) | Draft; the estimate: review, `f1e5808` and pull request 4; test, `accor-two-deadlines` |
| Search only a few strong sites when time is short | Draft |

### Step 2: search

Full rules: `SKILL.md`, step 2, unless a row names another place.

| Rule | How it was found |
|---|---|
| Offer a missing connector once | Draft † |
| Use whatever connectors the current app has (also `booking-sites.md`) | Review, pull request 4 |
| A connector or comparison-site price is only a lead | Draft; test, `hilton-direct-booking-search` |
| Search signed out, up to the last page before personal or payment details | Draft; the last page: review, `f1e5808` |
| Keep account and payment details out of screenshots | Review, `f1e5808` |
| With no connector or browser, give links and ask for the offer | Review, pull request 8 |
| Kinds of rate that usually fail (app-only has two exceptions, under "Prices" below) | Draft; test, `hilton-direct-booking-search` |
| Say "couldn't confirm", not "qualifies" | Review, `f1e5808` |
| Ask for the price before tax; don't guess the tax | Test runs on December 21; added in pull request 8 |
| Show two prices, and count each charge once (`taxes-and-fees.md`) | Review, `f1e5808` |
| Keep a second confirmed rate as a backup | Review, `6a7ab7c` |
| Core and regional sites are search advice, not claims by the sites (`booking-sites.md`; status in `source-audit.md`) | Draft and review, `f1e5808` |
| **Booking.com:** the connector's tax label can be wrong (`taxes-and-fees.md`) | Test runs on December 18 and 21; unconfirmed as a general rule |
| **Expedia:** the connector searched by city, not hotel name (`booking-sites.md`) | Test runs on December 18; unconfirmed for current tools |
| **Trivago:** the chain's own site can show under a short brand name (`booking-sites.md`) | Test runs on December 21; an observation only |

### Step 3: verdict

Full rules: `SKILL.md`, step 3, unless a row names another place.

| Rule | How it was found |
|---|---|
| Start with one sentence | Draft; test, `hilton-direct-booking-search` |
| List cheaper rates that fail, and core sites you couldn't check | Draft and review, `f1e5808`; test, `hilton-direct-booking-search` |
| If everything costs more, suggest keeping the booking | Draft |
| Show points apart from cash; the chain decides | Review, `f1e5808` |
| Tell the user to check rates signed out, because member and sign-in prices usually don't qualify | Test on December 24, `hilton-direct-booking-search`; the IHG exception: review, pull request 35 |
| Give the break-even value of the points (`taxes-and-fees.md`, "Reward math") | Review, `f1e5808` |

### Step 4: claim

Full rules: `SKILL.md`, step 4, unless a row names another place.

| Rule | How it was found |
|---|---|
| Suggest filing soon | Draft |
| Look at the claim form early, without entering anything | Review, `6a7ab7c`; restored in pull request 8 |
| A page with no form fields isn't a working form | Review, `f1e5808` |
| IHG's form shows a blank page first, so wait (`claim-form-fields.md`, IHG) | Checked signed out on December 22, pull request 10 |
| Show what you'll enter, ask which reward, and wait for a yes | Draft |
| Ask for contact details and booking numbers only at filing (`claim-form-fields.md`, "Everyone") | Review, `f1e5808` and pull request 10 |
| The user signs in; never type a password or card details | Draft; card details: review, `f1e5808` |
| Terms, personal statements and Submit are the user's steps | Draft †; test, `hilton-direct-booking-search` |
| If a form can't be prefilled, give text to copy | Review, pull request 8 |
| Describe the other rate precisely | Draft |
| Recheck the rate just before filing; never swap in the backup quietly | Review, `f1e5808` and `6a7ab7c` |
| Look for a confirmation email before filing again | Review, `f1e5808` |
| Note the claim number and when to expect an answer | Draft |
| Take the most private option on a cookie banner (`claim-form-fields.md`, "Everyone") | Review, pull request 10 |
| Never test a form with made-up details (`claim-form-fields.md`, top) | Review, `f1e5808` |

### When the price drops, or no claim is possible

Full rules: the two sections with those names at the end of `SKILL.md`.

| Rule | How it was found |
|---|---|
| A lower price on the chain's own site isn't a claim | Review, `f1e5808`; test, `ihg-own-price-drop` |
| Book the cheaper stay first, then cancel the old one | Draft; the user's yes: review, `f1e5808` |
| Work out the deadline again for the new booking | Review, pull request 8 |
| For a non-refundable booking, count what the user would lose | Review, `f1e5808` |
| With no claim possible, check only the prices the user named and the chain's own | Test on December 24, `ihg-taiwan-exclusion` |
| Once the deadline has passed, go to the other ways to save | Test on December 24 |
| Compare all-in totals before suggesting a switch | Draft; test, `third-party-expedia-booking` |
| Read a booking site's own price promise before mentioning it | Draft; test runs on December 18 |

## Official, but easy to miss

Rules on official pages that agents missed or got wrong here, or that differ from chain to chain. The pages were last checked between December 21 and 25, 2026, as `source-audit.md` records. Every other chain rule is in `hotel-chains.md`. Open the live page before you rely on one.

### Deadlines

| Rule | Full rule | Official page |
|---|---|---|
| **Hyatt** has two clocks. Its overview page gives only the first, and an earlier version of this skill dropped the second. | `hotel-chains.md`, Hyatt | [Claim form](https://www.hyatt.com/contact-hyatt/best-rate-guarantee) |
| **Hilton** has no cutoff the day before check-in, but checking in ends the chance to claim. | `hotel-chains.md`, Hilton | [Policy](https://www.hilton.com/en/p/price-match-guarantee/) |
| **Accor** has two cutoffs, and the earlier one wins. | `hotel-chains.md`, Accor | [Terms](https://all.accor.com/a/en/information/best-price-guarantee-conditions.html) |
| **IHG**'s terms disagree at the exact cutoff. | `hotel-chains.md`, IHG | [Terms](https://www.ihg.com/content/us/en/customer-care/lowest-internet-rate-terms-conditions.html) |

### What can be claimed

| Rule | Full rule | Official page |
|---|---|---|
| **IHG** excludes whole regions. Check before you search. | `hotel-chains.md`, IHG | [Terms](https://www.ihg.com/content/us/en/customer-care/lowest-internet-rate-terms-conditions.html) |
| **Hilton**'s Hampton exclusion can be read two ways. | `hotel-chains.md`, Hilton | [Policy](https://www.hilton.com/en/p/price-match-guarantee/) |
| **Hilton** needs the same payment terms. | `hotel-chains.md`, Hilton | [Policy](https://www.hilton.com/en/p/price-match-guarantee/) |
| **Marriott** needs its own lowest public rate, booked by a Bonvoy member. | `hotel-chains.md`, Marriott | [Terms](https://www.marriott.com/online-hotel-booking.mi) |
| **Marriott**'s limit on Chinese booking sites covers only some rates. | `hotel-chains.md`, Marriott | [Terms](https://www.marriott.com/online-hotel-booking.mi) |
| Limits on repeat claims differ, and one Hyatt hotel's limits aren't a rule for all of them. | `hotel-chains.md`, "Repeat claims" under each chain | [Hilton](https://www.hilton.com/en/p/price-match-guarantee/), [IHG](https://www.ihg.com/content/us/en/customer-care/lowest-internet-rate-terms-conditions.html), [Marriott](https://www.marriott.com/online-hotel-booking.mi), [one Hyatt hotel](https://www.hyattplacewaikikibeach.com/faqs) |

### Prices

| Rule | Full rule | Official page |
|---|---|---|
| A different currency isn't always a no. | `hotel-chains.md`, "Rules" under each chain | [Marriott](https://www.marriott.com/online-hotel-booking.mi), [Accor](https://all.accor.com/a/en/information/best-price-guarantee-conditions.html), [Hilton](https://www.hilton.com/en/p/price-match-guarantee/), [IHG](https://www.ihg.com/content/us/en/customer-care/lowest-internet-rate-terms-conditions.html) |
| Chains handle tax differently. | `taxes-and-fees.md`, "How each chain compares" | [Marriott](https://www.marriott.com/online-hotel-booking.mi), [Hyatt](https://www.hyatt.com/contact-hyatt/best-rate-guarantee), [Hilton](https://www.hilton.com/en/p/price-match-guarantee/), [Accor](https://all.accor.com/a/en/information/best-price-guarantee-conditions.html) |
| An app-only price may count for an **Accor** stay booked in an app, and for a **Marriott** stay however it was booked. The repo owner chose to add both exceptions. | `booking-sites.md`, top | [Accor](https://all.accor.com/a/en/information/best-price-guarantee-conditions.html), [Marriott](https://www.marriott.com/online-hotel-booking.mi) |
| **IHG** compares with its current lowest rate, not the one the user booked. **Marriott**'s terms don't say which of the two counts. **Hilton**'s FAQ says the price booked, but its main list isn't clear. | `hotel-chains.md`, "Rules" under each chain | [IHG](https://www.ihg.com/content/us/en/customer-care/lowest-internet-rate-terms-conditions.html), [Marriott](https://www.marriott.com/online-hotel-booking.mi), [Hilton](https://www.hilton.com/en/p/price-match-guarantee/) |
| Local tax in **Japan** can be extra, even when a price says tax is included. | `taxes-and-fees.md`, "Site quirks" | [Tokyo](https://www.tax.metro.tokyo.lg.jp/kazei/leisure/shuk/2), [Kyoto](https://www.city.kyoto.lg.jp/gyozai/page/0000236942.html) |

### Filing

| Rule | Full rule | Official page |
|---|---|---|
| **Marriott** doesn't take a screenshot as proof. | `hotel-chains.md`, Marriott | [Terms](https://www.marriott.com/online-hotel-booking.mi) |
| **Accor** needs a dated screenshot from the same kind of device. | `hotel-chains.md`, Accor | [Terms](https://all.accor.com/a/en/information/best-price-guarantee-conditions.html) |
| **Marriott**'s choice of reward is final. | `hotel-chains.md`, Marriott | [Terms](https://www.marriott.com/online-hotel-booking.mi) |
| Continue on **IHG**'s cookie banner accepts IHG's terms. | `claim-form-fields.md`, IHG | [Claim form](https://www.ihg.com/hotels/us/en/customer-care/forms/claim-lowest-internet-rate), [site terms](https://www.ihg.com/content/us/en/customer-care/tc.html) |
| Changing a booking after approval can cancel the benefit. | `hotel-chains.md`, Hilton and IHG | [Hilton](https://www.hilton.com/en/p/price-match-guarantee/), [IHG](https://www.ihg.com/content/us/en/customer-care/lowest-internet-rate-terms-conditions.html) |
| **Expedia**'s own price guarantee has ended, though an older claim page still loads. Another country's Hotels.com may have its own terms. | `SKILL.md`, "When no claim is possible" | [Claim page](https://www.expedia.com/price-match-claim) |
