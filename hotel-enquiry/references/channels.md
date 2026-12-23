# Hotel enquiry channels: observed behaviour

How the main chains' enquiry channels behaved when used for property-level
facility questions (equipment models, feature support, non-guest prices).
Observed in December 2026; operational behaviour is a dated prior observation, not a verified universal policy. Chain contact pages identify entry points but do not establish every observation below. Re-verify per property, channel and session. Source recheck 2026-12-24: Marriott contact page reachable; Marriott Help returned a CSS error; Hilton directory could not be fetched. Live routing, case SLA, confirmation emails and session behaviour remain unconfirmed in this recheck.

## Hilton — chat reaches the property

- The live chat on a property page (start from the property, e.g.
  <https://www.hilton.com/en/hotels/> and pick the hotel) can connect to
  that property's front desk, after a bot greeting. Ask for the
  front desk; the bot alone answers from generic facility text.
- Front desk can often answer equipment brand, model and feature questions,
  or check with the facility team and reply later in the same chat. They
  cannot answer for other hotels or transfer the chat to one.
- Session trap: the chat widget kept one session per browser profile.
  Parallel windows for several Hilton properties could all land in the first
  property's conversation, with the agent seeing questions meant for other
  hotels. Run Hilton properties one at a time (`enquiry` section 4).
- Property pages sometimes list a general or general-manager email.
  Replies may come from a named manager's address; treat it as a lead
  (`enquiry` section 2).
- Central phone agents could not see property equipment details; what they
  could do was transfer the call to the property (`enquiry` section 6).

## Marriott — chat stays central, human chat is region-restricted

- Help chat starts at <https://help.marriott.com/s/>. The virtual
  assistant answers from a property fact sheet: listed facts (pool hours,
  "sauna: not available") are leads, and anything not listed — equipment
  brand, console, feature support, non-guest prices — comes back as not
  listed.
- In the December 2026 observation, human associates were offered only to customers located in the United States (apparent IP/location). A non-US exit refusal persisted even with name and reply email; a US exit succeeded within a minute and the same browser differed between sessions. These are historical observations, not a verified universal eligibility rule or a procedure to bypass it. If a service explicitly restricts access by location, stop that route; use an authorised official form, email or phone. Do not cycle exits or profiles to evade the restriction.
- Central human agents still cannot answer property facility questions and
  cannot call the property from chat. What they can do: give the property's
  direct email (often a welcome-desk or named staff address), and confirm
  support cases.
- The virtual assistant can open concierge/property-specific cases that
  forward a written enquiry to the property, replying by email, typically
  quoted as a few business days in the earlier observation; no confirmation email was observed. SLA and confirmation behaviour are unconfirmed as general rules. Verify
  bot-issued case numbers and ask about duplicates (`enquiry` section 5).
- Chat cannot be transferred directly to the hotel's own staff.
- The contact form at <https://www.marriott.com/marriott/contact.mi>
  (topic "Hotel Information (Service, Amenities)", pick the property)
  accepts the same written enquiry and shows a thank-you page with no
  case number.

## Hyatt — property email, facility may be partner-operated

Official public contact route: <https://newsroom.hyatt.com/contacts> (checked 2026-12-24); not evidence of facility ownership or property-level access. The following observations are property-specific.

- Some properties publish no email. A reply may come from a named staff
  address at the chain domain.
- Fitness centres were partner-operated in some prior enquiries (frequency
  across the chain unconfirmed). The hotel may reply only that the facility
  is complimentary for guests and direct you to the operator, without
  answering equipment or non-guest price questions. See "Who operates the
  facility" in [`SKILL.md`](../SKILL.md).
