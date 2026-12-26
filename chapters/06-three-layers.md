# 6. Three layers

Ellen had asked the scanner company one question: if somebody stole one of your three logins, would anyone notice?

The first reply was a certificate. It had a gold border and said the company met ISO/IEC 27001.

Ellen asked again. The second reply was a spreadsheet of 56 security measures from something called the CIS Controls, every one of them ticked.

Ellen asked again, in shorter words. The third reply was an 800-page report comparing the company's computers with something called the CIS Benchmarks. They scored 94%.

"So would anyone notice?" asked Blue.

"It doesn't say."

"Are they lying?"

Ellen had read all 800 pages, and was in a position to know. "No. It's all true. It's just the answer to something else."

## Three different questions

Security standards look like rivals until you ask what each one is for. These three do different jobs.

| Layer | The question it answers | Where to look |
|---|---|---|
| Govern | Who decides, and why? | ISO/IEC 27001 |
| Prioritise | What should we do first? | CIS Controls |
| Configure | How exactly should it be set? | CIS Benchmarks |

The stack is my arrangement, not something the standards ask for, and they overlap at the edges. What matters is having an answer to all three questions, and knowing which one you've just been given.

Every Bond has an army of people behind the agent. M decides whether the mission is worth it, and answers for it afterwards. Somebody works out which three gadgets will fit in the car. Q makes sure the ejector seat is wired to the right button.

So Blue put the three logins on the wall and took them down through the layers.

## Govern: who decides, and why?

ISO/IEC 27001 is a standard for running security, not a shopping list. It asks you to work out your risks, decide what to do about each one, give it an owner and keep checking. It does come with a list of 93 controls, but as a prompt, in case you've forgotten something. You must write down why you need each control you've chosen, and why you've left out any of the 93.[^1]

"That's the wall," said Blue, rather pleased.

It is, near enough. You can also use the standard without ever buying the certificate.

If somebody sends you theirs, read the scope, which says what was looked at. This one covered designing scanners at head office. The support desk, which held the three logins, wasn't mentioned.

Then came the awkward part. The scanner company thought the venue looked after those logins. The venue thought the scanner company did.

"We let them in," said the finance manager. "They're ours."

Ellen's name went on the card.

## Prioritise: what first?

The CIS Controls are published by the Center for Internet Security, a non-profit. They break down into 153 smaller jobs. Nobody can do 153 things first, so 56 are marked as the place to start, for organisations of any size.[^2]

Two of those 56 fitted Ellen's problem. Keep a list of every account. Switch off any that nobody has used for 45 days.

One of the three logins had last been used on the day the scanners were installed. Ellen switched it off. No alert, no budget, no meeting. The cheapest login to protect is one you haven't got.

That order is still somebody else's guess at your risks. It's a good guess, but they've never met you. Keeping logs, the records of who did what, is in the 56. Reading them for signs of trouble comes later. The venue's alert had jumped that queue, because a stranger had already spent a day inside Ellen's login. If you haven't got a reason like that, start with the 56.

## Configure: how exactly?

"Lock down the laptops" is not an instruction. Lock what, after how long, on which version?

The CIS Benchmarks go down to that level. Each one covers a particular product and goes through it setting by setting. The ones for Windows, for example, say that a computer left alone should lock itself within 15 minutes.[^3]

Blue liked that so much that every Windows computer in the building had it by lunchtime. At ten to eight that night, the screen by the stage that shows the running order locked itself. The support act, who had been told to stop when the screen said so, played for another quarter of an hour. They said it was their best gig yet.

A benchmark is a very good default, written by people who don't know which of your computers is a clock. So take the setting unless you have a reason not to, and treat each exception like any other decision:

> *Stage screen doesn't lock. It has to be readable all night. It shows the running order and can't open anything else. Owner: Blue. Look again if we use it for anything more.*

A list of exceptions like that tells you more than 94% does. The scanner company couldn't say what was in its missing 6%.

The two logins left on the wall came down to a setting as well. When the scanners went in, somebody had opened a second way to sign in, just for them, to get the job finished. It was meant to last a week. The alert only watched the front door, and this was round the side.

Ellen moved both logins to the front door and shut the other one. It took four clicks and one very nervous phone call.

## All the way down

Each layer can look perfect while the one below it is empty. The scanner company had a certificate on the wall and a login nobody had touched since installation.

It fails the other way up, too. You can set every computer by the book and still have nobody who can say which ones matter.

So take one real thing, such as a login, a laptop or a supplier, and follow it down. Who owns it, and what's the risk? What comes first? What is it actually set to? Then come back up. If the setting changed tonight, would the owner find out?

## What this means for you

| If you are a... | Then... |
|---|---|
| Small business owner | Start with a list, not a certificate. Write down every account the business has and close the ones nobody uses. Ask your IT company which of the rest they look after. Don't assume. |
| Security professional | Explain it like this: "Somebody decides who can drive the van. You fix the brakes before the radio. The handbook gives the tyre pressure. Being insured won't pump up the tyres." |
| Risk owner | Ask to see the exceptions, not the score. Each needs a reason and a name, and some of the names will be yours. |
| Engineer | Start from the benchmark, not a blank page. Test it somewhere that isn't the stage. |
| Support team | When a secure setting stops people working, report it. Don't quietly switch it off. |
| Architect | For each important system, be able to name the owner, the priorities and the settings. Look for the layer nobody claims. |

On Monday the scanner company's engineer pulled into a lay-by and, by arrangement, signed in with one login and then the other. The duty phone rang twice. Blue had each account locked within three minutes.

*45 of 45*, Ellen wrote on the set list.

By the rule on the wall, the alert was working. Blue looked at the drawer with the stickers in it, and left it shut.

"So that's every login," said the finance manager, "and every setting on every computer. Who's going to check they stay like that?"

Blue looked at Ellen. Ellen looked at the guard.

"Don't look at me," said the guard. "I've given up lists."

[^1]: ISO/IEC 27001:2022, *Information security management systems: Requirements*, clause 6.1.3 and Annex A.
[^2]: Center for Internet Security, [CIS Critical Security Controls Implementation Group 1](https://www.cisecurity.org/controls/implementation-groups/ig1). The figures are for version 8.1. The two jobs (CIS calls them safeguards) are 5.1 and 5.3; collecting and reviewing logs are 8.2 and 8.11.
[^3]: Center for Internet Security, [CIS Benchmarks FAQ](https://www.cisecurity.org/cis-benchmarks/cis-benchmarks-faq). The Windows setting is "Interactive logon: Machine inactivity limit", 900 seconds or fewer.
