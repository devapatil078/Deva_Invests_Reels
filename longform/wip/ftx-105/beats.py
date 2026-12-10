"""Beat sheet, video 5: FTX paid 105% and customers still lost. Every figure is from facts.md (row numbers in comments)."""
from engine import INK, RED, GOLD, TEAL, MUTED
ICE = (150, 205, 235)

GAPS = [0.0, 1.0, 2.6, 2.6, 2.6, 2.6, 2.6, 2.6, 2.6, 1.4]
CHAPTERS = {2: (1, "THE RUN"), 3: (2, "THE HOLE"), 4: (3, "THE FROZEN PRICE"), 5: (4, "WHERE THE MONEY CAME FROM"),
            6: (5, "THE PAYOUTS"), 7: (6, "ONE COIN"), 8: ("THE REVEAL", "TWO COURTS")}
TAIL = 16.0

K = lambda **kw: kw
DOJ = "US Department of Justice, Mar 28, 2024"
TRUST = "FTX Recovery Trust announcements and reports"
TB = "The Block"

SECTIONS = [
 # 0 HOOK
 [(None, "kinetic", K(lines=[("Paid back 105%.", 0.0, {"size": 120, "w": "black"}),
                             ("Still lost almost ⅔.", "you still lost almost two thirds", {"size": 110, "w": "black", "color": RED}),
                             ("(if you held bitcoin)", "you still lost almost two thirds", {"size": 50, "color": MUTED})])),
  ("In November twenty twenty-two, FTX", "headline", K(kicker="NOVEMBER 8, 2022", big="WITHDRAWALS HALTED", sub="One of the world's biggest crypto exchanges", sub_at=0.8, color=RED, src="The Block, Nov 8, 2022")),  # 5
  ("Three days later it was bankrupt", "cal_scene", K(top="NOV 2022", big="11", line1="FTX files for bankruptcy", line2="Chapter 11 · Delaware · case 22-11068", color=RED)),  # 7
  ("Its founder was later sentenced", "big_number", K(value="25 YEARS", label="prison sentence for FTX's founder, March 28, 2024", color=RED, src=DOJ, when=0.2, size=170)),  # 11
  ("The money came back", "big_number", K(value="$11B+", label="paid on creditors' claims since January 2025", color=TEAL, src=TRUST + " (Q2/Q3 2026)", when="More than eleven billion")),  # 23,24
  ("The headlines said customers were made whole", "two_panels", K(lt="THE HEADLINES", lv="\"Made whole.\"", rt="THE COURT RECORD", rv="It depends on what you held.", rat="The court record says", lcol=MUTED, rcol=GOLD)),
  ("So who actually lost the money", "kinetic", K(lines=[("So who actually", 0.0, {"size": 100, "w": "black"}), ("lost the money?", 0.4, {"size": 130, "w": "black", "color": GOLD})]))],
 # 1 INTRO
 [(None, "title_card", K(title="FTX PAID 105%", sub="Who actually lost the money", kicker="NOV 11, 2022 → DEC 2026")),
  ("This is the story of the payout", "kinetic", K(lines=[("Not the story of one man.", 0.0, {"size": 84, "w": "black", "color": MUTED}),
                                                       ("The story of the payout.", 0.5, {"size": 100, "w": "black", "color": GOLD})])),
  ("How a coin in your account", "tl_scene", K(title="FOLLOW ONE COIN", items=[("THE COIN", "becomes a number in a table", "How a coin", GOLD),
                                                                             ("THE DATE", "who froze the price", "Who chose the day", TEAL),
                                                                             ("THE PAYOUT", "who got paid, and when", "Who got paid first", RED)])),
  ("A few things up front", "bullets", K(title="UP FRONT", size=50, items=[("Convicted; appeal lost; he disputes the verdict", "Bankman-Fried was convicted"),
                                                                       ("This recovery is unusually high", "The recovery is genuinely"),
                                                                       ("Frozen prices: ordinary bankruptcy law", "And the rule that froze")])),
  ("We'll show both sides", "kinetic", K(lines=[("Both sides.", 0.0, {"size": 130, "w": "black", "color": GOLD})])),
  ("Every number on screen", "kinetic", K(lines=[("Every number: a court record,", 0.0, {"size": 62, "w": "black"}),
                                                 ("a regulator or a named report.", 0.6, {"size": 62, "w": "black"}),
                                                 ("Sources in the description ↓", "The sources are", {"size": 46, "color": GOLD})]))],
 # 2 THE RUN
 [(None, "coin_claim", K(line1="An exchange holds your coins.", line2="For most customers: the coins are yours, and you can take them out.", l2_at="The coins in your account are yours")),
  ("Next door sat Alameda", "two_panels", K(title="SAME FOUNDER", lt="FTX", lv="The exchange", rt="ALAMEDA RESEARCH", rv="The trading firm", rat="a trading firm", lcol=GOLD, rcol=RED)),
  ("On November second", "cal_scene", K(top="NOV 2022", big="2", line1="CoinDesk publishes a leaked balance sheet", line2="Alameda Research's assets, as of June 30, 2022")),  # 1
  ("It showed fourteen point six billion", "big_number", K(value="$14.6B", label="Alameda's assets, June 30, 2022", sub="A big part: FTT, a token FTX itself created", color=GOLD, src="CoinDesk, Nov 2, 2022", when=0.2)),  # 1
  ("One line alone said", "filing", K(header="AS REPORTED BY COINDESK · NOV 2, 2022", title="Alameda balance sheet (leaked)", rows=[("Unlocked FTT", "$3.66B", "three point six six"), ("FTT collateral", "$2.16B", None)], caption="A token printed by its sister company")),  # 1
  ("Alameda's chief executive, Caroline Ellison", "quote", K(s="\"...a subset of our corporate entities\"", attrib="Caroline Ellison, Alameda CEO, Nov 2022 (via The Block)", size=80)),  # 2
  ("Four days later", "headline", K(kicker="NOVEMBER 6, 2022", big="\"LIQUIDATE ANY REMAINING FTT\"", sub="Changpeng Zhao, CEO of rival exchange Binance", sub_at=0.8, color=GOLD, src="CoinDesk, Nov 6, 2022")),  # 3
  ("That was the spark", "kinetic", K(lines=[("The spark.", 0.0, {"size": 140, "w": "black", "color": RED}), ("Customers start pulling money out.", "Customers started pulling", {"size": 66, "w": "black"})])),
  ("According to an internal memo", "outflow", K(v_at="about six billion dollars", src="Internal FTX memo, as reported by Reuters")),  # 4
  ("On November eighth, the withdrawals stopped", "chat_window", K(title="FTX CUSTOMER SUPPORT · NOV 8, 2022", lines=[("FTX SUPPORT", "\"Any transfers besides fiat are halted.\"", 0.0, RED), ("ON-CHAIN DATA (THE BLOCK)", "Withdrawals from FTX's main wallets appear to stop", 2.0, MUTED)], src="The Block, Nov 8, 2022")),  # 5
  ("The same day, Binance signed", "deal_stack", K(title="THE RESCUE THAT WASN'T", items=[("NOV 8, 2022", "Binance signs a non-binding letter of intent", "LOI", "The same day", TEAL),
      ("NOV 9, 2022", "Binance walks away from the deal", "OFF", "The next day it walked away", RED)], src="CoinDesk; Fortune, Nov 9, 2022")),  # 6
  ("On November eleventh, FTX filed", "cal_scene", K(top="NOV 2022", big="11", line1="FTX files for Chapter 11", line2="District of Delaware · case 22-11068", color=RED)),  # 7
  ("Remember that date", "kinetic", K(lines=[("NOVEMBER 11, 2022", 0.0, {"size": 130, "w": "black", "color": GOLD}),
                                             ("The most important number in this story.", "It is the most important number", {"size": 58, "w": "black"})]))],
 # 3 THE HOLE
 [(None, "headline", K(kicker="NOVEMBER 2022 · THE NEW CEO", big="JOHN J. RAY III", sub="Earlier ran Enron's bankruptcy", sub_at="He had cleaned up after Enron", color=INK)),  # 7
  ("Six days in", "quote", K(s="\"Never in my career have I seen such a complete failure of corporate controls...\"", attrib="John J. Ray III, sworn declaration, Nov 17, 2022", size=66)),  # 8
  ("A month later he told Congress", "quote", K(s="\"...an utter failure of corporate controls at every level of an organization\"", attrib="Testimony to the House Financial Services Committee, Dec 13, 2022", size=62, color=GOLD)),  # 33
  ("Here's the short version", "bullets", K(title="WHERE CUSTOMER MONEY WENT", size=54, items=[("To Alameda Research", "had gone to Alameda"),
                                                                                   ("Trading and venture investments", "into trading"),
                                                                                   ("Real estate and political donations", "real estate")], src=DOJ + "; trial record")),
  ("The Justice Department says", "big_number", K(value="$8B+", label="of customers' money stolen, per the Justice Department", color=RED, src=DOJ, when="over eight billion")),  # 11
  ("On December twelfth", "deal_stack", K(title="THE CRIMINAL CASE", items=[("DEC 12, 2022", "Arrested in the Bahamas", "ARREST", 0.0, GOLD),
      ("NOV 2, 2023", "Jury: guilty on all seven counts", "7 OF 7", "a jury found him guilty", RED),
      ("MAR 28, 2024", "25 years, $11 billion forfeiture", "25 YRS", "sentenced to twenty-five years", RED)], src="NPR; " + DOJ)),  # 9,10,11
  ("Caroline Ellison pleaded guilty", "big_number", K(value="2 YEARS", label="Caroline Ellison: pleaded guilty, cooperated, testified", sub="Released January 21, 2026, after about 14 months in custody", color=GOLD, src="The Block; CoinMarketCap", when=0.2, size=170)),  # 12
  ("That is the part the dramas tell", "kinetic", K(lines=[("The dramas end here.", 0.0, {"size": 100, "w": "black", "color": MUTED}),
                                                           ("Customers had a colder question.", "It was a much colder question", {"size": 80, "w": "black"})])),
  ("If the money is gone", "kinetic", K(lines=[("If the money is gone,", 0.0, {"size": 90, "w": "black"}), ("what is my claim worth?", "what is my claim worth", {"size": 110, "w": "black", "color": GOLD}),
                                               ("It came down to a date.", "a decision about time", {"size": 60, "color": ICE})]))],
 # 4 THE FROZEN PRICE
 [(None, "kinetic", K(lines=[("A claim must be a number.", 0.0, {"size": 96, "w": "black"}), ("In dollars.", "A number, in dollars", {"size": 130, "w": "black", "color": GOLD})])),
  ("And the usual rule", "headline", K(kicker="THE USUAL RULE IN US BANKRUPTCY", big="VALUE IT ON THE FILING DATE", sub="For FTX: November 11, 2022", sub_at="For FTX", color=ICE, src="Judge Dorsey, opinion of June 26, 2024")),  # 13,15
  ("So the estate built", "conv_table", K(hl_at="One bitcoin", stamp_at="One bitcoin, sixteen thousand", src="Digital Assets Conversion Table, as reported by Cryptonews")),  # 13
  ("That was near the bottom", "coin_claim", K(line1="Bitcoin, frozen at", big="$16,871", big_at=0.2, ice_at=0.3, color=ICE, line2="Near the bottom of a crash, the week FTX itself collapsed", l2_at=0.8, src="Conversion table (Cryptonews); Reuters")),  # 13,14
  ("Many customers objected", "two_panels", K(title="THE ARGUMENT (PARAPHRASED)", lt="MANY CUSTOMERS", lv="I deposited a bitcoin. Give me back a bitcoin.", rt="THE ESTATE", rv="Buying coins back at later prices: impossible.", rat="The estate's lawyers argued", lcol=GOLD, rcol=ICE, src="ABI; court summaries")),  # 16
  ("On June twenty-sixth", "quote", K(s="\"I conclude that debtor's use of the petition date ... is appropriate.\"", attrib="Judge John T. Dorsey, US Bankruptcy Court, Delaware, June 26, 2024", size=70)),  # 15
  ("It was the first time", "headline", K(kicker="JUNE 26, 2024", big="A FIRST", sub="First US bankruptcy-court estimate of crypto claims", color=GOLD, src="American Bankruptcy Institute")),  # 15
  ("And some customers did worse", "hbars", K(title="THREE THINLY TRADED TOKENS: CUT FROM THEIR FILING-DAY MARKET PRICE", bars=[("Token A", 100, "by one hundred percent", RED),
      ("Token B", 99.9, "by ninety-nine point nine", RED), ("Token C", 18.6, "by eighteen point six", GOLD)], unit="%", dec=1, maxv=100, src="ABI; Squire Patton Boggs")),  # 35
  ("It's worth being fair here", "two_panels", K(title="THE SAME RULE, TWO KINDS OF CLAIM", lt="A DOLLAR CLAIM", lv="Frozen. A dollar sits still.", rt="A BITCOIN CLAIM", rv="Frozen. The coin keeps moving.", rat="A bitcoin doesn't", lcol=TEAL, rcol=ICE)),
  ("From the moment the price froze", "coin_claim", K(line1="After November 11, 2022:", big="NOT THEIRS", big_at=0.5, ice_at=0.0, color=RED, line2="Whatever the market did next", l2_at=1.2)),
  ("One group of creditors", "quote", K(s="\"...decidedly not the same as a full economic recovery\"", attrib="Creditors' objection to a 129% recovery at petition-date value (2024)", size=74))],  # 17
 # 5 WHERE THE MONEY CAME FROM
 [(None, "kinetic", K(lines=[("Now the surprise.", 0.0, {"size": 120, "w": "black", "color": GOLD}), ("The estate found a lot.", "it found a lot", {"size": 80, "w": "black"})])),
  ("Some of it was crypto", "bullets", K(title="WHAT THE ESTATE FOUND", items=[("Crypto still in wallets", 0.0), ("Investments made with money that wasn't theirs", "investments that"),
                                                                            ("Money paid out before the collapse", "Anthropic")], size=52)),
  ("The best known", "compare", K(title="ONE INVESTMENT: A STAKE IN AN AI START-UP", lt="BOUGHT IN 2021 (~8%)", lv="$500M", rt="SOLD BY THE ESTATE", rv="$1.3B", rat="the estate sold that stake", lsub="Anthropic", rsub="about, in total", lcol=MUTED, rcol=TEAL, src="The Block; Decrypt")),  # 26
  ("It sold locked Solana", "big_number", K(value="$64", label="per locked Solana token, sold to investment funds", sub="≈ $1.9 billion raised", color=TEAL, src="Bloomberg, via news reports (2024)", when=0.2)),  # 27
  ("And it went after money", "headline", K(kicker="CLAWBACKS", big="SUING TO GET IT BACK", sub="Lawsuits over money paid out before the collapse", color=GOLD)),
  ("In other words, some of the bets", "kinetic", K(lines=[("Bets made with customers' money", 0.0, {"size": 80, "w": "black"}), ("paid off.", "paid off", {"size": 140, "w": "black", "color": TEAL})])),
  ("In May twenty twenty-four", "big_number", K(kicker="MAY 2024 · THE PLAN", value="~118%", label="of allowed claims, for 98% of creditors by number", sub="Plus interest at a 9% \"consensus rate\", if money is left", color=TEAL, src="NPR; Credit Slips; FTX plan (May 2024)", when="one hundred and eighteen")),  # 18
  ("Above one hundred percent, because", "kinetic", K(lines=[("Above 100%?", 0.0, {"size": 120, "w": "black"}), ("Interest: a 9% \"consensus rate\"", "nine percent consensus rate", {"size": 76, "w": "black", "color": TEAL}),
                                                         ("only if money is left after the principal", "if money was left", {"size": 50, "color": MUTED})])),
  ("In October twenty twenty-four", "tl_scene", K(title="THE PLAN", items=[("OCT 7, 2024", "Plan confirmed by the judge", 0.0, GOLD), ("JAN 3, 2025", "Plan takes effect", "It took effect", TEAL)])),  # 19
  ("That's where the headlines came from", "kinetic", K(lines=[("\"All their money back, and more.\"", 0.0, {"size": 72, "w": "black"}), ("On paper.", "On paper, that was true", {"size": 150, "w": "black", "color": GOLD})]))],
 # 6 THE PAYOUTS
 [(None, "big_number", K(kicker="FEBRUARY 2025 · FIRST ROUND", value="~$1.2B", label="to claims of $50,000 or less", color=TEAL, src="The Block; Decrypt", when="About one point two billion")),  # 20
  ("The big one came", "bar_chart", K(title="MAY 30, 2025 · SECOND ROUND: MORE THAN $5 BILLION", bars=[("Intl customers", 72, "seventy-two", GOLD), ("US customers", 54, "fifty-four", GOLD),
      ("Small claims", 120, "one hundred and twenty", TEAL)], maxv=130, src="FTX Recovery Trust release, May 2025")),  # 21
  ("More rounds followed", "bar_chart", K(title="AFTER THE 5TH ROUND (JULY 31, 2026): TOTAL PAID", bars=[("Customers 5A", 105, "one hundred and five", RED), ("Customers 5B", 105, "one hundred and five", RED),
      ("Creditors 6A/6B", 103, "one hundred and five", MUTED), ("Small claims 7", 120, "one hundred and five", TEAL)], maxv=130, src="FTX announcement, July 17, 2026")),  # 22
  ("By the trust's own reports", "big_number", K(value="$11B+", label="paid on claims since January 2025", sub="Q2 2026 report: $10.31B to June 30 · then ~$900M on July 31", color=TEAL, src="FTX Recovery Trust Q2 & Q3 2026 reports", when="more than eleven billion")),  # 23,24
  ("For a collapse this size", "kinetic", K(lines=[("Remarkable.", 0.0, {"size": 130, "w": "black", "color": TEAL}), ("Most fraud victims never see this.", "Most fraud victims", {"size": 64, "w": "black"})])),
  ("Lawyers and advisers had billed", "big_number", K(value="~$950M", label="professional fees by early 2025", sub="\"Among the costliest since Lehman\" (Bloomberg)", color=RED, src="BNN Bloomberg, Feb 26, 2025", when="nine hundred and fifty")),  # 28
  ("Customers had to pass", "bullets", K(title="BEFORE YOU COULD BE PAID", items=[("Identity checks", 0.0), ("Sign up: BitGo, Kraken or Payoneer", "BitGo, Kraken or Payoneer"), ("Miss a record date: wait a round", "Miss a record date")], src=TRUST)),  # 22
  ("And in July twenty twenty-five", "world_restricted", K(n_at="forty-nine countries", src="The Block, Jul 4 and Nov 3, 2025; Cointelegraph"))],  # 29
 # 7 ONE COIN
 [(None, "coin_claim", K(line1="One customer. One bitcoin.", line2="ILLUSTRATION, not a real account", l2_at=0.6, big="NOV 11, 2022", big_at="On November eleventh", color=GOLD)),
  ("Their claim was frozen", "coin_claim", K(line1="Claim, frozen at", big="$16,871", big_at=0.2, ice_at=0.3, color=ICE, line2="per the conversion table", l2_at=0.8)),  # 13
  ("So far they have been paid", "big_number", K(value="$17,715", label="paid so far: 105% of $16,871", sub="On the court's scorecard: made whole, plus 5%", color=TEAL, src="Arithmetic on " + TRUST, when="About seventeen thousand")),  # derived
  ("Now look at the coin", "gap_bars", K(c_at="one bitcoin traded", g_at="two point seven times", src="Payout: FTX Recovery Trust; price: Fortune, Dec 10, 2026, 8 a.m. ET")),  # 32, derived
  ("Their payout is about thirty-seven", "donut", K(pct=37, title="PAYOUT AS A SHARE OF THE COIN'S VALUE TODAY", label="of one bitcoin's value", sub="$17,715 ÷ $48,235 (Dec 10, 2026)", when=0.2, color=TEAL, src="Arithmetic; Fortune, Dec 10, 2026", rest_lab="the rest: the upside after Nov 11, 2022")),
  ("The gap is about thirty thousand", "kinetic", K(lines=[("≈ $30,000", 0.0, {"size": 170, "w": "black", "color": RED}), ("for one coin.", "For one coin", {"size": 80, "w": "black"})])),
  ("Now flip it around", "compare", K(title="SAME RULE, DIFFERENT CUSTOMER (ILLUSTRATION)", lt="HELD ONE BITCOIN", lv="37%", rt="HELD $10,000 IN CASH", rv="$10,500", rat="Picture a second customer", lcol=RED, rcol=TEAL, lsub="of the coin's value today", rsub="paid so far: 105%")),
  ("They really did come out ahead", "kinetic", K(lines=[("Cash holders came out ahead,", 0.0, {"size": 86, "w": "black", "color": TEAL}), ("just late.", "just late", {"size": 110, "w": "black"})])),
  ("So the loss wasn't shared evenly", "kinetic", K(lines=[("The loss fell hardest on", 0.0, {"size": 74, "w": "black"}), ("people who trusted FTX", "It fell hardest", {"size": 90, "w": "black", "color": GOLD}),
                                                          ("to hold the coin itself.", "hold the asset itself", {"size": 90, "w": "black", "color": GOLD})])),
  ("And remember, the price is a snapshot", "bullets", K(title="THE PRICE IS A SNAPSHOT", size=52, items=[("Bitcoin falls further: the gap shrinks", "If bitcoin falls further"),
      ("Bitcoin back at $16,871: no gap at all", "If it had stayed"), ("The real question: who kept the upside?", "who got to keep the upside")]))],
 # 8 THE REVEAL
 [(None, "kinetic", K(lines=[("The part that surprised me.", 0.0, {"size": 96, "w": "black", "color": GOLD})])),
  ("Bankman-Fried has long argued", "two_panels", K(title="HIS ARGUMENT (HE DISPUTES THE VERDICT)", lt="SHORT OF", lv="Cash", rt="NOT SHORT OF", rv="Assets", rat="not short of assets", lcol=MUTED, rcol=GOLD, src="Crypto Briefing (Nov 2026); trial and appeal record")),  # 34
  ("On June twelfth", "headline", K(kicker="JUNE 12, 2026 · US COURT OF APPEALS, SECOND CIRCUIT", big="APPEAL REJECTED", sub="Conviction, 25-year sentence and $11B forfeiture upheld", sub_at="It upheld the conviction", color=RED, src="Bloomberg Law; Al Jazeera; The Block")),  # 30
  ("And it said two things", "bullets", K(title="WHAT THE APPEALS COURT SAID", size=50, items=[("No need to prove he meant customers to lose money", "did not have to prove"),
      ("Later rise in the assets' value: irrelevant to fraud", "whether the assets he bought")], src="Second Circuit opinion, No. 24-961, via Bloomberg Law")),  # 30
  ("Put that next to", "two_panels", K(title="TWO COURTS, ONE PICTURE", lt="CRIMINAL COURT", lv="Later gains don't erase the taking.", rt="BANKRUPTCY COURT", rv="Later gains don't belong to the customers.", rat="The bankruptcy court says", lcol=RED, rcol=ICE)),
  ("Together, they mean", "kinetic", K(lines=[("The upside went into the estate,", 0.0, {"size": 70, "w": "black"}), ("and to everyone paid out of it.", "from there to everyone", {"size": 70, "w": "black", "color": GOLD}),
                                              ("Lawyers and advisers included.", "including the lawyers", {"size": 60, "color": MUTED})])),
  ("So who actually lost?", "ledger", K(title="SO WHO ACTUALLY LOST?", rows=[("Customers who held coins: the rise", "UPSIDE", "Customers who held coins", RED),
      ("Customers: the wait for the big payout", "~2.5 YRS", "Customers waited", GOLD), ("Customers in \"restricted\" countries", "AT RISK", "Customers in countries", RED),
      ("Every creditor: fees from the same pot", "~$950M", "And every dollar of fees", RED)])),
  ("Bankman-Fried has asked the Supreme Court", "headline", K(kicker="US SUPREME COURT · NO. 26-349", big="PETITION PENDING", sub="Whatever it decides, the bankruptcy math won't change.", sub_at="Whatever it decides", color=GOLD, src="Supreme Court docket 26-349 (filed Sept 10, 2026)"))],  # 31
 # 9 CLOSE
 [(None, "two_panels", K(lt="THE DRAMAS", lv="The people at the top.", rt="THE COURT RECORD", rv="One date.", rat="The court record tells it", lcol=MUTED, rcol=GOLD)),
  ("November eleventh, twenty twenty-two. Everything", "kinetic", K(lines=[("NOV 11, 2022", 0.0, {"size": 140, "w": "black", "color": ICE}), ("Everything after belonged to someone else.", "Everything that happened after", {"size": 60, "w": "black"})])),
  ("When you leave an asset", "kinetic", K(lines=[("Leave an asset with a middleman,", 0.0, {"size": 74, "w": "black"}), ("you own a promise.", "you own a promise", {"size": 120, "w": "black", "color": GOLD})])),
  ("Next, one private equity", "kinetic", K(lines=[("NEXT", 0.0, {"size": 50, "color": GOLD}), ("One private equity deal:", 0.2, {"size": 86, "w": "black"}), ("buyout → bankruptcy", 0.6, {"size": 86, "w": "black", "color": RED})])),
  ("But first, I want to hear", "endscreen", K(next_title="ONE PRIVATE EQUITY DEAL,\nFROM BUYOUT TO BANKRUPTCY"))],
]
