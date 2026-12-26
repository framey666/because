# 6. Three layers

Ellen had asked the scanner company one question: if somebody stole one of your three logins, would anyone notice?

The reply was a certificate. It said *Cyber Essentials*, and it had a tick on it.

She read it properly. Under the company's name, in small type, it said *Partial organisation*. The certificate covered head office. The support desk, which held the three logins, wasn't in it.

"Are they lying?" asked Blue.

"No. It's all true. It's just the answer to something else."

"Have we got one?" asked the finance manager.

Nobody answered. The venue took thousands of card payments a week, and had the name and address of everybody who had ever bought a ticket.

"We've got a wall," said Blue.

## Three different questions

| Layer | The question it answers | Where it comes from |
|---|---|---|
| The basics | Have we locked the doors and windows? | Cyber Essentials. Your choice, unless a customer insists. |
| The cards | Is card data safe, or better still, not here? | PCI DSS, the card industry's rules. They're in your card payment contract. |
| The people | Are we looking after what we know about our customers? | UK GDPR. It's the law. |

Bigger organisations add more on top.[^1]

## The basics

Cyber Essentials is a scheme backed by the UK government. It asks for five things:

1. **Firewalls.** Keep a barrier between your computers and the internet.
2. **Secure settings.** Change the passwords things came with, and remove what you don't use.
3. **Updates.** Fix serious holes within 14 days of the fix coming out.
4. **Access.** Give logins only to people who need them. Ask for a second step, such as a code on a phone, wherever a cloud service offers one.
5. **Malware protection.** Stop harmful software from running.

You answer some questions, somebody senior signs to say it's all true, and an assessor marks them. It costs from £320 plus VAT for the smallest firms, and lasts a year. The questions are free to read, so you can see what you'd fail before you pay. Funding for smaller businesses comes and goes too, so check whether you qualify for a discount before you buy.[^2]

With Cyber Essentials Plus, somebody from outside tests a sample of your computers to see whether your answers are true. Pay for it when a customer asks, or when being wrong would cost you more than the test.

Ellen started on the questions that afternoon. One asked whether every account was still needed. Of the scanner company's three logins, one had last been used on the day the scanners were installed. She switched it off. The cheapest login to protect is one you haven't got.

Nobody was looking after the other two. The scanner company thought the venue was, and the venue thought the scanner company was. Ellen's name went on the card.

Another asked whether signing in took a second step. The venue's system offered one, and it was switched off.

She read that twice. The fake page in the week of the gig had stolen one password, and one password was all the thief needed. With the second step on, it wouldn't have been enough.[^3]

"So it wasn't just me," said Ellen.

"It was never just you," said Blue.

She switched it on, and gave everybody until the end of the month to set it up. Most did it that day. The finance manager said they'd get round to it.

That left the scanners, which had a side door of their own. It never asked for a second step, and the venue's alert only watched the main sign-in. She moved both logins to the main sign-in and shut the side door. It took four clicks and one very nervous phone call.

## Where the basics stop

"So if we pass," said the finance manager, "we're safe?"

"From most of the common tricks," said Ellen.

Nothing in the questions asked whether a second person approves a new payout account, or whether anything rings when a login behaves oddly. Backups were recommended, but you could pass without one.

That isn't a fault. The scheme was written by people who have never met you. Your own worst risk may not be on their list, which is why you still need the wall.

And ask two things of any certificate, including your own: what did it cover, and when?

## The cards

The next morning Ellen opened the bottom drawer of the box office and found a notebook.

Someone long gone had used it for phone bookings. It had names, card numbers, expiry dates and, in a neat column down the side, the three digits from the back.

"That's not a computer," said Blue, hopefully.

It didn't matter. The card rules cover card details wherever you put them, and those three digits must never be kept once the payment has gone through.[^4] The guard, who had some experience of ending books, took it to the shredder.

The best way to protect card details is not to have any. Let a payment company take the card on its own machine or its own web page, so that the number never touches yours. You still have to check once a year that the company follows the rules, make sure nobody has tampered with your card readers, and fill in a form. Your payment company may already have told you which one, in an email you ignored.

## The people

You can hand over the cards. You can't hand over the customers. Their details are yours to look after, even on another company's computers.

The law doesn't give you a list. It asks for security that suits the risk, and expects you to test that it works.[^5] It also has a clock. If personal details are lost, stolen or seen by the wrong person, you have 72 hours from finding out to tell the regulator, unless it's unlikely to put anyone at risk.

"Did we tell them about my login?" asked Ellen.

Nobody had thought about it. The records showed that the stranger had opened the payouts page and nothing else, so there were no customers to warn. But they'd found that out weeks late, and by luck.

They wrote down what they'd checked and decided, because the law wants that too. Then Blue added a line to the card on the back of the duty phone, under *lock the account*: *What could they see? Start the clock.*

## What this means for you

| If you are a... | Then... |
|---|---|
| Small business owner | Read the free Cyber Essentials questions and mark the ones you'd fail. Then look in your drawers for card numbers. |
| Security professional | Explain it like this: "An MOT says the van was roadworthy that day. It doesn't say who's looking after the parcels, and it can't stop you leaving the keys in it." |
| Risk owner | Ask which of the three questions a certificate answers, and what it left out. |
| Engineer | Turn on automatic updates and the second sign-in step everywhere you can. Write down where you can't. |
| Support team | When a secure setting stops people working, report it. Don't quietly switch it off. |
| Architect | Keep card details out of your systems altogether. |

On Monday the scanner company's engineer pulled into a lay-by and, by arrangement, signed in with one login and then the other. The duty phone rang twice. Blue had each account locked within three minutes.

*45 of 45*, Ellen wrote on the set list.

By the rule on the wall, the alert was working.

"So that's every login," said the finance manager, "and every setting on every computer. Who's going to check they stay like that?"

Blue looked at Ellen. Ellen looked at the guard.

"Don't look at me," said the guard. "I've given up lists."

[^1]: Often ISO/IEC 27001, for deciding who owns each risk and why each control is there. The CIS Controls and CIS Benchmarks help with what to do first and how to set it up.
[^2]: National Cyber Security Centre, [Cyber Essentials: Requirements for IT Infrastructure v3.3](https://www.ncsc.gov.uk/sites/default/files/2026-11/Cyber-Essentials-Requirements-for-IT-Infrastructure-v3-3.pdf), April 2026. Prices and questions are from [IASME](https://iasme.co.uk/cyber-essentials/), which runs the scheme, as at December 2026. At that date, the government's [First Step Fund](https://www.gov.uk/government/publications/cyber-essentials-funding-package/cyber-essentials-funding-package) was taking 75% off for UK organisations with fewer than 250 staff that hadn't held a certificate in the last four years. That cut the smallest price to £80 plus VAT. It was due to end on 31 March 2027, or sooner if the money ran out. IASME has [the rules and the application](https://firststep.iasme.co.uk/). The 14 days apply to updates the supplier calls critical or high risk, that score 7 or more on the CVSS v3 severity scale, or that come with no details of how serious the problem is.
[^3]: Usually. A fake page can ask for the code too. Passkeys and security keys (the guidance below calls them FIDO2) are much harder to trick, because they only work on the real site. See the National Cyber Security Centre's [Recommended types of MFA](https://www.ncsc.gov.uk/collection/mfa-for-your-corporate-online-services/recommended-types-of-mfa). MFA (multi-factor authentication) is the trade's name for a second step.
[^4]: PCI Security Standards Council, [FAQ 1319](https://www.pcisecuritystandards.org/faqs/1319/), on requirement 3.3.1.2 of PCI DSS, and [FAQ 1092](https://www.pcisecuritystandards.org/faqs/1092/), on businesses that hand all their card payments to somebody else.
[^5]: UK GDPR, [Article 32](https://www.legislation.gov.uk/eur/2016/679/article/32) on security and [Article 33](https://www.legislation.gov.uk/eur/2016/679/article/33) on telling the regulator, which is the Information Commission (until 30 September 2026, the Information Commissioner's Office).
