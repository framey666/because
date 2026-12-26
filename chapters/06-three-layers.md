# 6. Three layers

Ellen had asked the scanner company one question: if somebody stole one of your three logins, would anyone notice?

The reply was a certificate. It said *Cyber Essentials*, and it had a tick on it.

Ellen read it properly. Under the company's name, in small type, were the words *Partial organisation*. It took two phone calls to find out which part. The certificate covered head office. The support desk, which held the three logins, wasn't in it.

"Are they lying?" asked Blue.

"No. It's all true. It's just the answer to something else."

"Have we got one?" asked the finance manager.

There was a pause. The venue took thousands of card payments a week, and knew the names and addresses of everybody who had ever bought a ticket.

"We've got a wall," said Blue.

## Three different questions

A business that takes cards and keeps customers' details has three questions to answer.

| Layer | The question it answers | Where it comes from |
|---|---|---|
| The basics | Have we locked the doors and windows? | Cyber Essentials |
| The cards | Is card data safe, or better still, not here? | PCI DSS, the card industry's rules |
| The people | Are we looking after what we know about our customers? | UK data protection law (UK GDPR) |

The first is usually your choice, unless a customer insists. The second is in the contract with whoever handles your card payments. The third is the law. Bigger organisations add more layers on top,[^1] but nobody gets to skip these.

## The basics

Cyber Essentials is a scheme backed by the UK government. It asks for five things, and none of them will surprise you:

1. **Firewalls.** Put a barrier between your computers and the internet.
2. **Secure settings.** Change the passwords things came with, and remove what you don't use.
3. **Updates.** Fix serious holes within 14 days of the fix coming out.
4. **Access.** Give logins only to people who need them, and ask for a second step, such as a code on a phone, wherever a cloud service offers one.
5. **Malware protection.** Stop harmful software from running.

You answer a set of questions, somebody senior signs to say the answers are true, and an assessor marks them. It costs from £320 plus VAT for the smallest firms, and lasts a year. The questions are free to read, so you can find out what you'd fail before you pay anyone.[^2]

Ellen started that afternoon. One question asked whether every account was still needed. Of the scanner company's three logins, one had last been used on the day the scanners were installed. Ellen switched it off. The cheapest login to protect is one you haven't got.

"And who looks after the other two?" asked Blue. The scanner company thought the venue did. The venue thought the scanner company did.

"We let them in," said the finance manager. "They're ours."

Ellen's name went on the card.

Another question asked whether signing in took a second step. The venue's system offered one. It was on the same settings page as the alert Ellen had found switched off, and it was switched off too.

Ellen read that twice. The fake page in the week of the gig had stolen one password, and one password was all the thief needed. With the second step on, it wouldn't have been enough.[^3]

"So it wasn't just me," said Ellen.

"It was never just you," said Blue.

Ellen switched it on, and gave everybody until the end of the month to set it up. Most did it that day. The finance manager said they'd get round to it.

Then there were the scanners. When they went in, somebody had opened a second way in, just for them, to get the job finished. It would never have asked for a second step, and the venue's alert only watched the front door.

Ellen moved both logins to the front door and shut the other one. It took four clicks and one very nervous phone call.

## Somebody else tries the handles

So far, that's only the venue's word for it. Cyber Essentials Plus asks for the same five things, but somebody from outside comes and tests a sample of your computers to see whether they're true.

The first certificate says "it's on". Plus is the soundcheck. Start with the first, and pay for Plus when a customer asks for it, or when being wrong would cost you more than the test.

Both are a photograph of one day, so ask two things of any certificate, including your own: what did it cover, and when?

## Where the basics stop

"So if we pass," said the finance manager, "last month couldn't happen again?"

"The stolen password wouldn't have been enough," said Ellen. "But they'd have tried something else."

Ellen went back through the questions. Nothing asked whether a second person approves a new payout account. Nothing asked whether anything rings when a login behaves oddly. Backups were recommended, but you could pass without one.

That isn't a fault. The scheme is meant to stop common attacks, and it was written by people who have never met you. Your own worst risk may need something that isn't on the list, which is why you still need the wall.

## The cards

The next morning Ellen opened the bottom drawer of the box office and found a notebook.

It had been started by someone long gone, for bookings taken over the phone. It had names, card numbers, expiry dates and, in a neat column down the side, the three digits from the back.

"That's not a computer," said Blue, hopefully.

It didn't matter. The card rules cover card details wherever you put them, and those three digits must never be kept once the payment has gone through.[^4] The guard, who had some experience of ending books, took it to the shredder.

The best way to protect card details is not to have any. Let a payment company take the card on its own machine or its own web page, so that the number never touches yours. That makes your job much smaller, but it doesn't make it disappear. You still have to choose a company that follows the rules, check once a year that it still does, and make sure nobody has tampered with the card readers. There's a form to fill in as well. Your payment company will tell you which one, and may already have done, in an email you ignored.

## The people

You can hand over the cards. You can't hand over the customers. Names, addresses and what somebody came to see are yours to look after, even when they sit on another company's computers.

The law doesn't give you a list. It asks for security that suits the risk, which should sound familiar, and expects you to test that it works.[^5]

And there's a clock. If personal details are lost, stolen or seen by the wrong person, you have 72 hours from finding out to tell the regulator, unless it's unlikely to put anyone at risk.

"Did we tell them about my login?" asked Ellen.

Nobody had thought about it. Ellen went back through the records, which showed that the stranger had opened the payouts page and nothing else. No customers to warn, then. But they'd found that out weeks late, and by luck.

They wrote down what they'd checked and what they'd decided, because the law wants that as well. Then Blue added a line to the card on the back of the duty phone, under *lock the account*: *What could they see? Start the clock.*

Every Bond has an army of people behind the agent. One of them has to ring the people whose cars he borrowed.

## What this means for you

| If you are a... | Then... |
|---|---|
| Small business owner | Read the free Cyber Essentials questions and mark the ones you'd fail. Then look in your drawers for card numbers. |
| Security professional | Explain it like this: "An MOT says the van was roadworthy that day. It doesn't say who's looking after the parcels, and it can't stop you leaving the keys in it." |
| Risk owner | Ask which of the three questions a certificate answers, and what it left out. The gaps need your name on them. |
| Engineer | Turn on automatic updates and the second sign-in step everywhere you can. Write down where you can't. |
| Support team | When a secure setting stops people working, report it. Don't quietly switch it off. |
| Architect | Keep card details out of your systems altogether. What you never hold, you never have to protect. |

On Monday the scanner company's engineer pulled into a lay-by and, by arrangement, signed in with one login and then the other. The duty phone rang twice. Blue had each account locked within three minutes.

*45 of 45*, Ellen wrote on the set list.

By the rule on the wall, the alert was working. Blue looked at the drawer with the stickers in it, and left it shut.

"So that's every login," said the finance manager, "and every setting on every computer. Who's going to check they stay like that?"

Blue looked at Ellen. Ellen looked at the guard.

"Don't look at me," said the guard. "I've given up lists."

[^1]: Often ISO/IEC 27001, a standard for deciding who owns each risk and why each control is there. The CIS Controls and CIS Benchmarks then help with what to do first and exactly how to set it up.
[^2]: National Cyber Security Centre, [Cyber Essentials: Requirements for IT Infrastructure v3.3](https://www.ncsc.gov.uk/sites/default/files/2026-11/Cyber-Essentials-Requirements-for-IT-Infrastructure-v3-3.pdf), April 2026. Prices and the questions come from [IASME](https://iasme.co.uk/cyber-essentials/), which runs the scheme, as at December 2026. The 14 days apply to updates the supplier calls critical or high risk, or that score 7 or more out of 10 on the usual severity scale (CVSS v3).
[^3]: Usually. A fake page can ask for the code as well, and a quick thief can use it before it expires. Passkeys and security keys are much harder to trick, because they only work on the real site. The National Cyber Security Centre compares the options in [Recommended types of MFA](https://www.ncsc.gov.uk/collection/mfa-for-your-corporate-online-services/recommended-types-of-mfa). MFA, or multi-factor authentication, is the trade's name for a second step.
[^4]: PCI Security Standards Council, [FAQ 1319](https://www.pcisecuritystandards.org/faqs/1319/), on requirement 3.3.1.2 of PCI DSS, and [FAQ 1092](https://www.pcisecuritystandards.org/faqs/1092/), on businesses that hand all their card payments to somebody else.
[^5]: UK GDPR, [Article 32](https://www.legislation.gov.uk/eur/2016/679/article/32) on security and [Article 33](https://www.legislation.gov.uk/eur/2016/679/article/33) on telling the regulator. The regulator is the Information Commission, which took over from the Information Commissioner's Office in 2026.
