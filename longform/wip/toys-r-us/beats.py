"""Beat sheet, video 7: Toys "R" Us, who got paid. Every figure is from facts.md (row numbers in comments)."""
from engine import INK, RED, GOLD, TEAL, MUTED
GAPS = [0.0, 1.0, 2.6, 2.6, 2.6, 2.6, 2.6, 2.6, 2.6, 1.4]
CHAPTERS = {2: (1, "THE STORE"), 3: (2, "THE BUYOUT"), 4: (3, "THE SQUEEZE"), 5: (4, "THE LAST CHRISTMAS"),
            6: (5, "THE LINE"), 7: (6, "THE BILL"), 8: ("THE REVEAL", "WHO GOT PAID")}
TAIL = 16.0
K = lambda **kw: kw
WAR = "Sen. Elizabeth Warren, letters to investors, Oct 16, 2018"
MOT = "Debtors' wind-down motion, Mar 15, 2018 (E.D. Va., 17-34665)"
RD = "Retail Dive"
KE = "Bloomberg Law; The American Lawyer, June 2019"
BIG = lambda s, at=0.0, sz=100, col=INK: (s, at, {"size": sz, "w": "black", "color": col})

SECTIONS = [
 # 0 HOOK
 [(None, "kinetic", K(lines=[BIG("\"Amazon killed", 0.0, 120), BIG("Toys \"R\" Us.\"", 0.2, 120)])),
  ("But on March fifteenth", "store", K(line1="March 15, 2018", line2="Permission to close every U.S. store", l2_at="let it close every store", banner="STORE CLOSING", b_at="let it close every store", dark_at="there was a line of people", src=MOT)),
  ("there was a line of people", "queue", K(stage=3, s_at="near the back", title="WAITING TO BE PAID")),
  ("She had worked there for seven years", "check_hour", K(k_at="In the end", h_at="lead law firm billed", src="Retail Dive, Jan 2019; Bloomberg Law, June 2019 (average calculated)")),
  ("This Christmas, the name is back", "store", K(line1="Christmas 2026: the name is back", line2="Announced plan: 160 U.S. stores", l2_at="a hundred and sixty stores", src="WHP Global release, Sept 17, 2026 (plan)")),
  ("So when Toys R Us died", "kinetic", K(lines=[BIG("When Toys \"R\" Us died,", 0.0, 92), BIG("who actually got paid?", "who actually got paid", 120, GOLD)]))],
 # 1 INTRO
 [(None, "title_card", K(title="WHO GOT PAID?", sub="The buyout, the bankruptcy and the bill at Toys \"R\" Us", kicker="2005 → 2026")),
  ("We'll follow the money in three steps", "steps", K(items=[("1", "How it ended up owing almost $8 billion", "How the company ended up"), ("2", "Why one bad Christmas finished it", "Why one bad Christmas"), ("3", "Who stood where in the line to be paid", "And then the part most videos skip")])),
  ("the line of people waiting to be paid", "queue", K()),
  ("A few things up front", "bullets", K(title="UP FRONT", size=50, items=[("Amazon, Walmart and Target were real problems", "Amazon, Walmart"), ("The owners lost money too", "The owners lost"), ("Today's Toys \"R\" Us is a different company", "And the company using the name")])),
  ("Every number on screen", "kinetic", K(lines=[BIG("Every number has a named source.", 0.0, 76), ("Links in the description.", "and the links are", {"size": 48, "color": GOLD})]))],
 # 2 THE STORE
 [(None, "cal_scene", K(top="WASHINGTON", big="1948", line1="Charles Lazarus, 25, opens a children's furniture shop", line2="Children's Bargain Town")),
  ("Parents kept asking him", "shelves", K(line1="Parents wanted toys")),
  ("A family buys one crib", "two_panels", K(lt="CRIBS", lv="One per family.", rt="TOYS", rv="They break. Kids grow. Parents come back.", rat="But toys break")),
  ("In nineteen fifty-seven", "store", K(line1="1957: a store with nothing but toys", line2="For decades, America's biggest toy seller", l2_at="for decades", src="History.com")),
  ("Then, in nineteen ninety-eight", "hbars", K(title="SHARE OF U.S. TOY SALES, 1998", bars=[("Walmart", 17.4, "Walmart sold seventeen", RED), ("Toys \"R\" Us", 16.8, "Toys R Us sold sixteen", TEAL)], unit="%", maxv=20, dec=1, y0=380, gap=210, src="NPD Group via AP, Mar 1999")),
  ("Walmart could sell toys cheaply", "two_panels", K(lt="WALMART", lv="Cheap toys bring you in. The rest of the cart pays.", rt="TOYS \"R\" US", rv="Only had the toys.", rat="Toys R Us only had")),
  ("Two years later, it made a deal", "tl_scene", K(title="THE AMAZON DEAL", items=[("2000", "10-year online deal", 0.0, GOLD), ("2004", "The two are in court", "By two thousand four", RED), ("2006", "Toys \"R\" Us wins the ruling", "Toys R Us won the ruling", TEAL), ("2009", "Amazon pays $51M", "fifty-one million", TEAL)])),
  ("But it had handed", "kinetic", K(lines=[BIG("Its first years online,", 0.0, 90), BIG("handed to its future rival.", "to its future rival", 90, RED)])),
  ("So yes, the competition was real", "kinetic", K(lines=[BIG("The competition was real.", 0.0, 100)])),
  ("What it needed was money", "two_panels", K(lt="WHAT IT NEEDED", lv="Money and time.", rt="WHAT IT GOT", rv="A buyout.", rat="What it got", rcol=RED))],
 # 3 THE BUYOUT
 [(None, "deal_stack", K(title="MARCH 17, 2005 · THE BUYERS", items=[("PRIVATE EQUITY", "Bain Capital", "1/3", "Bain Capital", INK), ("PRIVATE EQUITY", "KKR", "1/3", "K K R", INK), ("REAL ESTATE", "Vornado Realty Trust", "1/3", "And Vornado", INK)], src="CNN/Money, Mar 17, 2005 (equal stakes)")),
  ("The price was twenty-six", "big_number", K(value="$6.6B", label="$26.75 a share", sub="plus the debt it already had", color=INK, when="about six point six billion", src="Company release, Mar 17, 2005 (SEC 8-K)")),
  ("But they did not pay six", "profit_split", K(total=6.6, part=1.3, total_lab="The price", part_lab="Put in by the buyers and partners", part_at="about one point three billion", pct_lab="Most of the rest: borrowed", pct_at="Most of the rest was borrowed", title="WHERE THE MONEY CAME FROM", src="Bloomberg, Sept 19, 2017")),
  ("And here is the part that matters", "debt_move", K(move_at="Toys R Us did.", src=WAR)),
  ("Think of it like this", "two_panels", K(lt="THE BUYER", lv="Buys your house with a mortgage", rt="YOU", rv="Your name is on the mortgage", rat="and then puts the mortgage", rcol=RED)),
  ("Now look at what that did", "blocks", K(title="INTEREST PER YEAR · EACH BLOCK = $10M", left=("last year before the buyout", 130), right=("average of the next 12 years", 467), r_at="it averaged four hundred", src="Company 10-K, fiscal 2004; " + WAR)),
  ("More than three times as much", "big_number", K(value=">3x", label="the interest bill, every year", color=RED, src="$467M ÷ $130M")),
  ("The owners had a reason", "bullets", K(title="WHY THE OWNERS THOUGHT IT WOULD WORK", size=56, items=[("Steady toy sales", "Toy sales were steady"), ("Stores on valuable land", "the stores sat on"), ("Growth would shrink the debt", "and if the business grew")])),
  ("Then they could sell it", "tl_scene", K(title="THE EXIT", items=[("2005", "Bought", 0.0, INK), ("MAY 2010", "Files to go public: up to $800M", "In May twenty ten", GOLD), ("MAR 2013", "Withdrawn", "In March twenty thirteen", RED)])),
  ("The next year, the company still owed", "big_number", K(value="≈$5B", label="total debt, early 2014", sub="more than 8x its cash flow (Moody's)", color=RED, src="McClatchy, 2014, citing Moody's")),
  ("And the interest was still due", "kinetic", K(lines=[BIG("The interest was still due.", 0.0, 104, RED)]))],
 # 4 THE SQUEEZE
 [(None, "hbars", K(title="TOYS \"R\" US, FISCAL 2015", bars=[("Stores, website, systems (capital spending)", 219, "two hundred and nineteen", TEAL), ("Interest", 429, "four hundred and twenty-nine", RED)], prefix="$", unit="M", maxv=480, y0=340, gap=230, src="Company earnings release and 10-K, year ended Jan 30, 2016")),
  ("Almost two dollars to lenders", "two_panels", K(lt="INTO ITSELF", lv="$1", rt="TO LENDERS", rv="Almost $2", rat=0.6, rcol=RED, src="$429M ÷ $219M")),
  ("Meanwhile, its rivals", "bullets", K(title="MEANWHILE, THE RIVALS", size=64, items=[("Faster delivery", "faster delivery"), ("Lower prices", "lower prices")])),
  ("The strange part is", "store", K(line1="Not a dead business", line2="Before interest, it made money", l2_at="Before interest")),
  ("By the senator's figures", "in_out", K(out_at="And its debt payments", left_at="That left three million", src=WAR)),
  ("So was it Amazon", "two_panels", K(title="AMAZON, OR THE DEBT? BOTH.", lt="COMPETITION", lv="Shrank the profit.", rt="THE DEBT", rv="Took what was left.", rat="The debt took", rcol=RED)),
  ("A company with no debt", "two_panels", K(lt="NO DEBT", lv="Bad year. Close some stores. Try again.", rt="THIS COMPANY", rv="Cannot afford one surprise.", rat="A company in this position", rcol=RED)),
  ("In September twenty seventeen, it got one", "kinetic", K(lines=[BIG("September 2017", 0.0, 130, RED)]))],
 # 5 THE LAST CHRISTMAS
 [(None, "cal_scene", K(top="SEPT 2017", big="6", line1="A news report: Toys \"R\" Us may file for bankruptcy", line2="That was all it took", color=INK)),
  ("Toy makers ship in the fall", "tl_scene", K(title="HOW TOY MAKERS GET PAID", items=[("FALL", "Toys are shipped", 0.0, TEAL), ("≈60 DAYS", "The gap", "about sixty days later", GOLD), ("THEN", "The store pays", "they may never be paid", RED)])),
  ("So within days, about forty percent", "donut", K(pct=40, title="SUPPLIERS WITHIN DAYS", label="demanded cash up front or strict terms", when=0.3, src="CEO David Brandon's court declaration, via Supply Chain Dive", rest_lab="other suppliers")),
  ("The chief executive, David Brandon", "dominos", K(title="\"A dangerous game of dominos\"", items=["News report", "Suppliers stop", "$1B+ needed", "Shelves at risk", "Bankruptcy"], fall_at="a dangerous game", src="CEO David Brandon, court declaration, Sept 2017")),
  ("On September eighteenth, it filed", "compare", K(title="CHAPTER 11 · RICHMOND, VIRGINIA · SEPT 18, 2017", lt="DEBT", lv="$7.9B", rt="ASSETS", rv="$6.6B", lcol=RED, rcol=TEAL, rat="Six point six billion", src=WAR)),
  ("Chapter eleven is supposed", "bullets", K(title="WHAT CHAPTER 11 IS FOR", size=62, items=[("Keep the doors open", "You keep the doors"), ("Cut the debt", "you cut the debt"), ("Come back smaller", "and you come back")])),
  ("New lenders put up", "big_number", K(value="≈$3B", label="in new loans to get through the holidays", color=TEAL, src="Licensing International; Retail Dive, Sept 2017")),
  ("And according to a filing", "ledger", K(title="EXECUTIVE PAY, 2017", rows=[("Retention bonuses, 5 executives, pre-filing", "$8.2M", "five executives", GOLD), ("Incentive plan, 17 executives, if targets hit", "≥$14M", "That December", GOLD)], src="U.S. Trustee objection via Reuters; NPR, Dec 7, 2017")),
  ("Then Christmas came", "shelves", K(line1="Christmas 2017", empty_at=1.0, line2="Holiday sales: \"well below worst case\" projections", l2_at="well below its worst case", src=MOT)),
  ("Profit came in about", "shortfall", K(a_at="two hundred and fifty", src=MOT)),
  ("On March fourteenth", "quote", K(s="\"We worked as hard and as long as we could to turn over every rock.\"", attrib="CEO David Brandon to staff, Mar 14, 2018 (Associated Press)", size=74)),
  ("The next day, the company asked", "big_number", K(value="735", label="remaining U.S. stores to close", color=RED, src=MOT, when=0.2)),
  ("The filing says whose decision", "letter", K(header="WIND-DOWN MOTION · MARCH 15, 2018", lines=[("Whose decision?", 0.0, INK, 70), ("A group of lenders", "A group of lenders", GOLD, 76), ("More money back by selling everything", "they would get more money", RED, 60)], src=MOT)),
  ("One week later, Charles Lazarus", "cal_scene", K(top="MARCH 2018", big="22", line1="Charles Lazarus dies at 94", line2="The closing sales begin the next day")),
  ("On June twenty-ninth", "store", K(line1="June 29, 2018", line2="The last 200 U.S. stores lock their doors", l2_at=0.8, banner="STORE CLOSED", b_at=0.8, dark_at="locked their doors", src="CNN; iHeart, June 29, 2018"))],
 # 6 THE LINE
 [(None, "queue", K(title="A PILE OF MONEY, AND A LINE")),
  ("It is a little like boarding", "kinetic", K(lines=[BIG("Like boarding a plane:", 0.0, 90), BIG("it can fill up before", "except the plane", 90, GOLD), BIG("your group is called.", "before your group", 90, GOLD)])),
  ("Near the front are the people", "queue", K(stage=0, s_at=0.2)),
  ("In May twenty eighteen, the company said", "hbars", K(title="PROFESSIONAL FEES, COMPANY FIGURES, MAY 2018", bars=[("Could reach, by the end of the case (projection)", 348, "three hundred and forty-eight", GOLD), ("Already paid", 108, "a hundred and eight million", TEAL)], prefix="$", unit="M", maxv=400, y0=340, gap=230, src="New York Times via WRAL, May 2018", note="Final total: not found")),
  ("But we do know some", "ledger", K(title="TWO OF THE BILLS THE COURT APPROVED", rows=[("Kirkland & Ellis, lead law firm", "≈$56M", "Kirkland and Ellis", GOLD), ("57,237 hours · 105 partners · 131 associates", "", "more than fifty-seven thousand", MUTED), ("Alvarez & Marsal, consultants", "$44M", "Alvarez and Marsal", GOLD)], src=KE + "; Law360")),
  ("To be fair, Kirkland", "bullets", K(title="TO BE FAIR", size=60, items=[("Under its own budget", "came in under"), ("Reviewed by an independent examiner", "an independent examiner"), ("No objections", "and nobody objected")], src=KE)),
  ("Nothing here was hidden", "kinetic", K(lines=[BIG("Nothing was hidden.", 0.0, 90), BIG("That is where they stand in the line.", "That is simply", 72, GOLD)])),
  ("Next, the lenders who had", "queue", K(stage=1, s_at=0.2, notes={1: ("≥50% of ≈$1B", "at least half")}, src="Retail Insight Network, July 2018")),
  ("They also ended up with something else", "kinetic", K(lines=[BIG("...and something else.", 0.0, 100, GOLD)])),
  ("Behind them stood", "queue", K(stage=2, s_at=0.2))],
 # 7 THE BILL
 [(None, "quote", K(s="\"You need to keep shipping.\"", attrib="What Toys \"R\" Us told suppliers, according to Jay Foreman, CEO of Basic Fun (Retail Dive)", size=104)),
  ("He was already owed", "big_number", K(value="$1M", label="already owed to Basic Fun from before the filing", color=RED, when=0.2, src="Retail Dive, 2018")),
  ("Goods shipped during a bankruptcy", "compare", K(title="GOODS SHIPPED DURING THE BANKRUPTCY", lt="SUPPLIERS CLAIMED", lv="≈$800M", rt="SET ASIDE", rv="$180M", lcol=INK, rcol=RED, rat="a hundred and eighty million", src="Settlement FAQ, July 25, 2018")),
  ("The estimate was about", "cents", K(v_at=0.3, src="Settlement FAQ, July 25, 2018 (estimate)")),
  ("More than fifty suppliers", "big_number", K(value="50+", label="suppliers objected, Mattel among them", color=GOLD, src="Reuters, 2018")),
  ("A trust for those creditors", "ledger", K(title="THE CREDITORS' LAWSUIT: ALLEGATIONS", rows=[("Alleged: goods ordered on credit in the last months", "≈$600M", "about six hundred million", RED), ("The defense: \"baseless and irresponsible\"", "", "Their lawyer called", TEAL), ("June 2022: parts can go to trial", "", "In twenty twenty-two", INK), ("October 2022: settled, amount sealed", "", "A few months later", GOLD)], src="Retail Dive; Forbes; Bloomberg Law, 2020-2022")),
  ("And then, at the very back", "queue", K(stage=3, s_at="the workers")),
  ("More than thirty thousand people", "crowd", K(big="30,000+", sub="jobs lost. No severance.", sub_at="They were not given severance", gray_at="They were not given severance", src="CNN, Nov 20, 2018 (reports range from 30,000 to 33,000)")),
  ("Worker groups put what", "big_number", K(value="$75M", label="severance owed, by worker groups' estimate", color=RED, src="CBS News; CNN, Nov 2018")),
  ("Some of them, including Ann Marie", "kinetic", K(lines=[BIG("Ann Marie Reinhart", 0.0, 100), BIG("29 years at the company", 0.5, 70, GOLD), ("She joined the protests.", "spent the summer", {"size": 50, "color": MUTED})], src="Fast Company; Money, 2018")),
  ("And that November, two of the three", "deal_stack", K(title="NOVEMBER 20, 2018 · A VOLUNTARY FUND", items=[("OWNER", "KKR", "$10M", "K K R and Bain", TEAL), ("OWNER", "Bain Capital", "$10M", "Bain put in", TEAL)], total="$20M for everyone who qualified", total_at="A twenty million dollar fund", src="KKR and Bain Capital joint release, Nov 20, 2018"))],
 # 8 WHO GOT PAID
 [(None, "queue", K(stage=3, title="THE FULL COUNT", s_at="Start with the workers")),
  ("Under the fund's formula", "big_number", K(value="≈$2,400", label="$50,000 a year, 10 years of service", color=GOLD, when="two thousand four hundred", src="CBS News, Nov 2018")),
  ("Sarah Woodhams worked", "check_hour", K(k_at=0.2, h_at="Now take the law firm's fees", src="Retail Dive, Jan 2019; Bloomberg Law, June 2019 (average calculated)")),
  ("Then, in June twenty nineteen", "ledger", K(title="THE WORKERS' SETTLEMENT, JUNE 2019 · $2M IN TOTAL", rows=[("Full-time worker", "≈$60", "About sixty dollars", RED), ("Part-time worker", "$34", "Thirty-four dollars", RED)], src="Retail Dive, June 2019")),
  ("Add the fund and the settlement", "hbars", K(title="WHAT THEY GOT", bars=[("30,000+ workers: fund + settlement", 22, "twenty-two million", RED), ("One law firm", 56, "One law firm got", GOLD)], prefix="$", unit="M", maxv=64, y0=340, gap=230, src="KKR/Bain release; Retail Dive; Bloomberg Law. $20M + $2M = $22M")),
  ("Here is another way", "days", K(d_at="about sixteen days", src="$20M ÷ $467M a year (average, Warren letters)")),
  ("Now the owners", "queue", K(stage=4, s_at=0.2, notes={4: ("−$1.3B", "was wiped out")}, src="Bloomberg, Sept 19, 2017")),
  ("Along the way, Forbes counted", "ledger", K(title="WHAT THE OWNERS COLLECTED ALONG THE WAY", rows=[("Advisory fees recorded (Forbes)", "$183M", "a hundred and eighty-three", GOLD), ("Fees plus loan interest (advocacy-group estimate)", "$464M", "four hundred and sixty-four", GOLD)], src="Forbes, Sept 19, 2017; Private Equity Stakeholder Project")),
  ("This was not a heist", "kinetic", K(lines=[BIG("Not a heist that worked.", 0.0, 90, MUTED), BIG("A bet that failed.", "It was a bet", 120, INK)])),
  ("But look at who carried", "two_panels", K(title="WHO CARRIED THE RISK?", lt="THE INVESTORS", lv="Chose the bet. Dozens of companies.", rt="A STORE WORKER", rv="One job. Never saw the loan documents.", rat="A store worker had one job", rcol=RED)),
  ("One thing did change", "headline", K(kicker="NEW JERSEY · JANUARY 2020", big="A SEVERANCE LAW", sub="Mass layoffs at big employers: one week of pay per year worked", sub_at="must pay a week", color=TEAL, src="NPR, Jan 22, 2020")),
  ("And that something else", "store", K(line1="What the lenders kept", line2="The name", l2_at="It was the name", dark_at=99, body_at="The stores were gone", src="Retail Dive, Oct 2018")),],
 # 9 CLOSE
 [(None, "tl_scene", K(title="THE NAME, AFTER THE STORES", items=[("2018", "Lenders keep the brand", 0.0, GOLD), ("2021", "WHP Global takes control", 0.6, INK), ("≈400", "Toy shops in Macy's", "about four hundred Macy's", TEAL), ("160", "Stores planned, 2026", "make a hundred and sixty", TEAL)])),
  ("That was the plan", "kinetic", K(lines=[BIG("A plan.", 0.0, 120), ("How many opened, or will stay: not confirmed.", "We could not confirm", {"size": 50, "color": MUTED})], src="WHP Global release, Sept 17, 2026")),
  ("In Japan, a separate company", "cal_scene", K(top="OCT 2026", big="1", line1="Toys \"R\" Us Japan enters bankruptcy protection", line2="A separate company. 154 stores passed to a new owner.", color=INK)),
  ("And ten days ago", "headline", K(kicker="DECEMBER 15, 2026", big="BRIGHTSPEED · CHAPTER 11", sub="≈$12B of debt · bought by Apollo in 2022 · still operating", sub_at="about twelve billion", color=RED, src="Light Reading; Bondoro, Dec 2026")),
  ("Different business. Same line.", "queue", K(title="DIFFERENT BUSINESS, SAME LINE")),
  ("Next week, another store", "kinetic", K(lines=[("NEXT", 0.0, {"size": 50, "color": GOLD}), BIG("Big Lots", 0.2, 130), BIG("It had everything. Until it didn't.", 0.5, 66, RED)])),
  ("So here is my question", "endscreen", K())],
]
