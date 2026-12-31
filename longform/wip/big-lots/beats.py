"""Beat sheet, video 8: Big Lots, the promise. Figures: facts.md."""
from engine import INK, RED, GOLD, TEAL, MUTED
GAPS = [0.0, 1.0, 2.6, 2.6, 2.6, 2.6, 2.6, 2.6, 2.6, 1.4]
CHAPTERS = {2: (1, "THE SCAVENGER"), 3: (2, "THE STORE"), 4: (3, "THE GOOD YEAR"), 5: (4, "THE PROMISE"),
            6: (5, "SIX DAYS TO CHRISTMAS"), 7: (6, "NEW YEAR'S EVE"), 8: ("THE REVEAL", "WHO GOT PAID")}
TAIL = 16.0
K = lambda **kw: kw
BIG = lambda s, at=0.0, sz=100, col=INK: (s, at, {"size": sz, "w": "black", "color": col})
FAQ = "Big Lots vendor FAQ, Sept 2024 (wording); page shown is a recreation"
EF = "ElevenFlo docket analysis, case 24-11967 (order of Dec 16, 2026)"
SH = "Modern Retail, citing the New York Times obituary, 1994"
BB = "Bloomberg, Dec 31, 2024 - Jan 1, 2025"
RN = "Restructuring Newsletter; Bloomberg"
SECTIONS = [
 # 0 HOOK
 [(None, "warehouse", K(line1="The stuff nobody else wanted", tag="CLOSEOUT", tag_at=1.0)),
  ("But on December nineteenth", "bigbox", K(line1="December 19, 2024", line2="Six days before Christmas", l2_at="six days before", banner="GOING OUT OF BUSINESS", b_at="going-out-of-business", dark_at="at the stores it had left", src="CBS News, Dec 19, 2024")),
  ("There were nine hundred", "store_grid", K(n=963, big="963", sub="stores left. Closing sales at all of them.", off_at=0.8, src="CBS News, Dec 19, 2024")),
  ("Three months earlier, the company", "promise", K(hl_at="Whatever they delivered", src=FAQ)),
  ("Then, in December twenty twenty-six", "bill_check", K(p_at="The first payment", src=EF)),
  ("So what happened", "kinetic", K(lines=[BIG("What happened", 0.0, 130), BIG("to the promise?", 0.4, 130, GOLD)]))],
 # 1 INTRO
 [(None, "title_card", K(title="THE PROMISE", sub="How Big Lots became one of the companies it used to buy", kicker="1967 → 2026")),
  ("Big Lots got rich by buying", "warehouse", K(line1="It bought what was left of other companies", line2="Then it became one of them", l2_at="Then it became", tag="NOW FOR SALE", tag_at="Then it became")),
  ("We'll go in three steps", "steps", K(items=[("1", "A business built on other people's bad luck", "How one man"), ("2", "How it forgot what it was", "How that business forgot"), ("3", "≈$250 million in bills, and who was left holding them", "And then the bill")])),
  ("Two things up front", "bullets", K(title="UP FRONT", size=54, items=[("High prices and interest rates really did hurt", "High prices and"), ("Today's Big Lots stores have a different owner", "And the Big Lots stores open"), ("Every number has a named source", "Every number has")]))],
 # 2 THE SCAVENGER
 [(None, "cal_scene", K(top="BORN", big="1911", line1="Sol Shenk", line2="From what is now Belarus to Ohio, and into auto parts")),
  ("And he worked out something simple", "warehouse", K(line1="Good things that need to be gone by Friday", line2="Too many made, or the company went under", l2_at=2.5)),
  ("The seller is not asking", "two_panels", K(lt="NOT ASKING FOR", lv="A good price.", rt="ASKING FOR", rv="An end to the problem.", rat="The seller is asking for an end")),
  ("So Shenk bought problems", "kinetic", K(lines=[BIG("So Shenk bought problems.", 0.0, 110, GOLD)])),
  ("In nineteen seventy-five", "wedge_car", K(line1="1975: a sports car company fails", line2="Shenk buys what is left of Bricklin", l2_at="and Shenk bought", tag="LEFTOVER", tag_at="and Shenk bought", src="DeLorean Directory; Akron Beacon Journal, 1980s")),
  ("In nineteen eighty-two, it happened", "wedge_car", K(line1="1982: DeLorean goes bankrupt", line2="Shenk's business buys the cars and the parts", l2_at="Shenk's business bought", door_at="doors that opened", tag="SOLD", tag_at="so we won't give", src=SH)),
  ("That same year, his company", "bigbox", K(line1="1982: Columbus, Ohio", line2="The first store, filled with leftovers", l2_at="and filled it", sign="ODD LOTS", src="FundingUniverse company history")),
  ("The pitch was a treasure hunt", "shelves", K(line1="A treasure hunt", empty_at="gone tomorrow", line2="Gone tomorrow", l2_at="gone tomorrow")),
  ("For the shopper it was", "ledger", K(title="THREE WAYS TO LOOK AT THE SAME BOX", rows=[("For the shopper", "A bargain", "For the shopper", TEAL), ("For the factory", "A relief", "For the factory", GOLD), ("For Shenk", "A delivery", "And for Shenk", RED)]))],
 # 3 THE STORE
 [(None, "tl_scene", K(title="THE COMPANY KEEPS BUYING", items=[("1994", "Sol Shenk dies", 0.0, MUTED), ("1996", "Buys K B Toys".replace("K B", "KB"), "In nineteen ninety-six", TEAL), ("$995M", "Buys its West Coast rival, in stock", "It bought its biggest", GOLD)])),
  ("In two thousand, it sold", "tl_scene", K(title="GETTING OUT IN TIME", items=[("DEC 2000", "Sells KB Toys", 0.0, TEAL), ("JAN 2004", "KB Toys files for bankruptcy", "Just over three years", RED)])),
  ("In two thousand one, it took", "store_grid", K(n=1335, big="1,335", sub="stores by February 2002, now under one name: Big Lots", sub_at=0.8, src="Company 10-K, fiscal 2001")),
  ("But a treasure hunt is hard", "warehouse", K(line1="How do you fill 1,300 stores with accidents?", tag="1,300 STORES?", tag_at="at that size")),
  ("Shoppers want to know", "two_panels", K(lt="A TREASURE HUNT", lv="You never know what's there.", rt="A NORMAL STORE", rv="The sofa is there on Saturday.", rat="the sofa will be there")),
  ("The company's own bankruptcy filings", "ledger", K(title="2013 TO 2018: AWAY FROM CLOSEOUTS", rows=[("Average prices", "UP", "Its average prices", RED), ("Shoppers through the door", "DOWN", "Fewer people", RED), ("Sales", "FLAT", "And sales stopped", MUTED)], src="Company bankruptcy filings, via Retail Dive")),
  ("In twenty nineteen, it launched", "two_panels", K(title="THE BET", lt="LESS", lv="Treasure hunt.", rt="MORE", rv="Living room.", rat="more living room")),
  ("And then, a few months later", "kinetic", K(lines=[BIG("Then everyone was told", 0.0, 110), BIG("to go home.", "to go home", 150, RED)]))],
 # 4 THE GOOD YEAR
 [(None, "hbars", K(title="FISCAL 2020", bars=[("Sales", 6.2, "Sales jumped", TEAL), ("Profit", 0.629, "Profit was", GOLD)], prefix="$", unit="B", dec=2, maxv=7.2, y0=340, gap=230, src="Company earnings release, Mar 5, 2021")),
  ("But look at where some", "leaseback", K(v_at="The price was seven hundred", flip_at="And then it rented", src="Company 8-K, June 2020; 10-Q, fiscal 2020")),
  ("It is like selling your house", "two_panels", K(lt="YESTERDAY", lv="Your house.", rt="TODAY", rv="Your landlord's house.", rat="and becoming the tenant", rcol=RED)),
  ("Two investment funds", "bullets", K(title="WHERE THE PUSH CAME FROM", size=54, items=[("Two funds owned about 11% of the company", "Two investment"), ("They said the board would have refused without them", "They said the board"), ("Cash first to a credit line, then up to $500M for its own shares", "The plan was to pay")], src="Investor group statement, Apr 2020; company releases")),
  ("In two years, Big Lots spent", "ledger", K(title="BUYING BACK ITS OWN SHARES", rows=[("Fiscal 2020", "$172.8M", 0.2, GOLD), ("Fiscal 2021", "$417.7M", 0.9, GOLD), ("Two years", "$590.5M", 1.6, RED)], src="Company 10-Ks, fiscal 2020 and 2021")),
  ("That is legal, it is common", "kinetic", K(lines=[BIG("Legal. Common.", 0.0, 100, MUTED), BIG("And gone when you need it.", "It is also money", 100, INK)])),
  ("And later came fast", "bullets", K(title="LATER CAME FAST", size=64, items=[("Prices jumped", "Prices jumped"), ("Interest rates jumped", "Interest rates jumped"), ("Nobody needed a second new couch", "Nobody needed"), ("The main Broyhill supplier shut down, Nov 2022", "In November twenty twenty-two")], src="Retail Dive, 2022; company filings")),
  ("That year, Big Lots lost", "hbars", K(title="NET LOSSES", bars=[("Fiscal 2022", 211, 0.2, RED), ("Fiscal 2023", 482, "four hundred and eighty-two", RED), ("Three months to May 4, 2024", 205, "Then two hundred and five", RED)], prefix="−$", unit="M", maxv=560, y0=280, gap=200, src="Company release; 10-K (via TradingView); 10-Q, May 2024")),
  ("Nearly nine hundred million", "big_number", K(value="≈$900M", label="lost in nine quarters", color=RED, src="$210.7M + $481.9M + $205.0M")),
  ("It stopped its dividend", "ledger", K(title="RUNNING OUT OF THINGS TO SELL", rows=[("Dividend", "STOPPED", "It stopped", RED), ("One more warehouse, 20+ stores", "≈$300M", "It sold and rented", GOLD)], src="Company 10-Qs, 2023")),
  ("And in June twenty twenty-four", "quote", K(s="\"...substantial doubt about our ability to continue as a going concern\"", attrib="Big Lots, quarterly report, June 2024 (CBS News; Fortune)", size=80))],
 # 5 THE PROMISE
 [(None, "ledger", K(title="AUGUST 12, 2024: BONUSES TO STAY", rows=[("Four executives, together", "≈$5.2M", "About five point two", GOLD), ("Of which: chief executive Bruce Thorn", "$3.15M", "Three point one five", GOLD), ("Leave within a year: pay it back", "", "If they quit", MUTED)], src="Retail Dive, citing an SEC filing")),
  ("Four weeks later, on September", "cal_scene", K(top="SEPT 2024", big="9", line1="Big Lots files for bankruptcy", line2="1,300+ stores · about 27,700 employees · about $556M owed to lenders", color=RED)),
  ("And it had a rescue ready", "kinetic", K(lines=[BIG("The rescue: Nexus,", 0.0, 100), BIG("a private equity firm.", 0.3, 100, TEAL)])),
  ("But there was a problem", "trucks", K(line1="Why would you send the truck?", l2_at="to a company that has just told", line2="They just told a judge they can't pay their bills", go_at=99)),
  ("So Big Lots published", "promise", K(hl_at="We will pay vendors", caption="In writing.", cap_at="after the filing", src=FAQ)),
  ("That was not a strange thing", "two_panels", K(title="HOW BANKRUPTCY IS MEANT TO WORK", lt="BILLS FROM BEFORE", lv="Frozen. Back of the line.", rt="BILLS FROM DURING", rv="Moved up. Paid first.", rat="But if you help a company", lcol=RED, rcol=TEAL)),
  ("Think of a restaurant", "two_panels", K(lt="THE OLD BILLS", lv="Go in a drawer.", rt="TODAY'S BREAD", rv="Paid today, or no bread tomorrow.", rat="But whoever brings", rcol=TEAL)),
  ("So the suppliers looked", "trucks", K(line1="They loaded the trucks", go_at=1.0)),
  ("There was one line in front", "ledger", K(title="THE LINE FOR MONEY", rows=[("1. The bankruptcy lenders", "FIRST", "The lenders who were", GOLD), ("2. Bills from during the bankruptcy", "NEXT", "came first", TEAL)], src="Restructuring Newsletter (financing order)"))],
 # 6 SIX DAYS
 [(None, "ledger", K(title="THE RESCUE, ON PAPER", rows=[("Higher offers", "NONE", "Nobody made", MUTED), ("Judge approves the sale, Nov 22", "≈$760M", "On November", TEAL), ("Due to close", "EARLY DEC", "It was due", GOLD)], src="Law360; Bloomberg Law; company release, Nov 2024")),
  ("Early December came", "kinetic", K(lines=[BIG("It didn't close.", 0.0, 150, RED)])),
  ("On December fourteenth", "cal_scene", K(top="DEC 2024", big="14", line1="The lenders declare a default", color=RED)),
  ("Then a committee", "hbars", K(title="GOODS THAT ARRIVED JUST BEFORE THE FILING", bars=[("Budgeted to pay", 51.9, "had budgeted", TEAL), ("Actually paid", 23.0, "and had paid", RED)], prefix="$", unit="M", dec=1, maxv=60, y0=340, gap=230, src="Creditors' committee motion, Dec 2024, via Pulse Ratings")),
  ("It wanted about eighty-nine", "big_number", K(value="≈$89M", label="demanded now: rent and supplier bills", color=GOLD, src="Bloomberg Law, Dec 2024")),
  ("The rescue depended", "shelf_count", K(v_at="that number came in", src="Bloomberg, Dec 19, 2024, citing people familiar")),
  ("This company was built", "kinetic", K(lines=[BIG("It knew the price of", 0.0, 92), BIG("everybody's leftovers.", 0.5, 92, GOLD), BIG("Except its own.", "it was sunk", 110, RED)])),
  ("On December nineteenth", "quote", K(s="\"I recognize this is difficult news for all of us.\"", attrib="Bruce Thorn, email to staff, Dec 19, 2024 (The Hill / Nexstar)", size=78)),
  ("Up to five hundred", "hbars", K(title="JOB CUTS IN THE NOTICES", bars=[("Headquarters, Columbus (up to)", 555, 0.1, RED), ("Two warehouses, Alabama and Pennsylvania", 996, "At two warehouses", RED)], maxv=1200, y0=340, gap=230, note="Severance: not confirmed", src="State layoff notices, via ABC6 and Sourcing Journal")),
  ("And across the country", "bigbox", K(line1="Everything must go", banner="EVERYTHING MUST GO", b_at=0.3, dark_at="Everything must go"))],
 # 7 NYE
 [(None, "big_number", K(value="≤ $495M", label="offered by Gordon Brothers, a liquidator", color=INK, when=0.3, src="The Real Deal, Dec 27, 2024")),
  ("It would pass a few hundred", "store_grid", K(n=963, lit=300, big="200-400", sub="stores to Variety Wholesalers. The rest close.", off_at="The rest would close", src="Company release, Dec 27, 2024")),
  ("But then the suppliers read", "ledger", K(title="WHERE THE MONEY WOULD GO", rows=[("Bankruptcy lenders", "REPAID", "It would repay", TEAL), ("Unpaid rent and other costs", "≤ $17M", "It would cover", GOLD), ("Other bills from the bankruptcy", "≈$250M", "And by the creditors", RED)], total="Largely unpaid", total_at="largely unpaid", src=BB)),
  ("Those were the trucks", "trucks", K(line1="Those were the trucks", go_at=0.0, bills=True, b_at=0.6)),
  ("A lawyer for the mattress", "headline", K(kicker="WHAT SERTA'S LAWYER ARGUED IN COURT", big="IT KEPT ORDERING", sub="...even after it realized it would not have the money", sub_at="even after it realized", src="Reuters via CNBC, Jan 1, 2025")),
  ("And on New Year's Eve", "judge_choice", K(n_at="Say no", y_at="Say yes", src=BB)),
  ("She said neither", "kinetic", K(lines=[BIG("Neither choice was ideal.", 0.0, 90, MUTED), BIG("The sale was the best available.", "But this was the best", 90), BIG("Approved.", "She approved it", 130, TEAL)], src=BB)),
  ("In January, a group", "ledger", K(title="THE APPEAL, FILED JANUARY 16, 2025", rows=[("The suppliers asked: take it back, share it equally", "", "They asked for", INK), ("The court: the sale has closed", "TOO LATE", "The court said", RED)], src="Peak Living v. Big Lots, opinion (CourtListener)"))],
 # 8 WHO GOT PAID
 [(None, "paid_table", K(stage=0, at="Repaid in full", src=RN)),
  ("Second, the lawyers", "paid_table", K(stage=1, at="paid in full too", src=RN)),
  ("Third, some of the landlords", "paid_table", K(stage=2, at=0.2, src=RN)),
  ("Fourth, the liquidator", "ledger", K(title="THE LIQUIDATOR", rows=[("The assets to sell", "YES", "Gordon Brothers got", TEAL), ("Headquarters sold for", "$36M", "for thirty-six million", INK), ("Claimed from that sale", "$10M", "It even claimed", GOLD)], total="Ended in a deal. Terms not seen.", total_at="That fight ended", src="Bloomberg Law; Law360, 2025")),
  ("And then the suppliers. More", "crowd", K(big="1,000+", sub="suppliers with unpaid bills", sub_at=0.6, src="Bloomberg, Feb 28, 2025")),
  ("According to one summary", "hbars", K(title="BY LATE 2025", bars=[("Claims still being checked", 300, "The claims still being", RED), ("Paid out so far, in three rounds", 60, "about sixty million", TEAL)], prefix="≈$", unit="M", maxv=360, y0=340, gap=230, src="Case summaries of the Oct 2025 conversion motion")),
  ("That October, there was", "cents27", K(lit=3, big="$6.5M", title="THE DIRECTORS' AND OFFICERS' SETTLEMENT, PER DOLLAR OF THE ≈$250M", v_at="Six and a half", sub="Less than 3¢ on the dollar. The claim was settled.", src="Law360, Oct 9, 2025; $6.5M ÷ $250M")),
  ("A month later, the case", "cal_scene", K(top="NOV 2025", big="10", line1="The case becomes a plain liquidation", line2="Trustee: Alfred T. Giuliano (Kroll case site)")),
  ("And that brings us back", "bill_check", K(p_at="And for now", foot="27.15% so far", f_at="twenty-seven point one five", src=EF)),
  ("We don't know what its bill", "cents27", K(title="OF EACH DOLLAR OWED FROM THE BANKRUPTCY, SO FAR", v_at=0.3, sub="More only if the trustee finds more money", src=EF)),
  ("And remember who these people", "paid_table", K(stage=3, at=0.3, src=EF + "; " + RN)),
  ("Those people, like Ashley", "paid_table", K(stage=4, at=0.3, src="Home News Now (Ashley: $12.3M); case summaries")),
  ("These are the ones", "kinetic", K(lines=[BIG("These are the ones", 0.0, 90, MUTED), BIG("who were told it was safe.", 0.4, 110, RED)])),
  ("So was the promise a lie", "promise", K(q_at=0.0, hl_at=99, caption="No court has said it was a lie.", cap_at="and no court", src=FAQ)),
  ("When it was written", "bullets", K(title="WHEN IT WAS WRITTEN", size=66, items=[("There was a buyer", "there was a buyer"), ("There was a loan", "and there was a loan"), ("It was only as good as the rescue", "But the promise was")])),
  ("The lenders had their", "two_panels", K(lt="THE LENDERS", lv="Had a contract.", rt="THE SUPPLIERS", rv="Had a web page.", rat="The suppliers had", lcol=TEAL, rcol=RED))],
 # 9 CLOSE
 [(None, "bigbox", K(line1="There is still a Big Lots", line2="219 stores reopened in 2025, back to closeouts", l2_at="reopened two hundred", src="Southern Living, June 2025; Placer.ai")),
  ("But last summer the count", "tl_scene", K(title="THE COUNT", items=[("219", "June 2025", 0.0, TEAL), ("217", "Summer 2026", 0.3, GOLD), ("OCT 2026", "More closings", "more closings", RED), ("JAN 2027", "One in North Carolina", "and another store", RED)])),
  ("Shenk's business bought", "kinetic", K(lines=[BIG("He bought what was left", 0.0, 90), BIG("of other companies.", 0.4, 90), BIG("Somebody else did the same to his.", "In the end", 90, RED)])),
  ("Next week, a company", "kinetic", K(lines=[("NEXT", 0.0, {"size": 50, "color": GOLD}), BIG("$5.6 billion", 0.8, 130, TEAL), BIG("Hostess, and the Twinkie", "Hostess", 90)], src="ABC News, Sept 2023")),
  ("So here is my question", "endscreen", K())],
]
