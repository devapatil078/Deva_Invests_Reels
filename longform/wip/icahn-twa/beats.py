"""Beat sheet, video 6: Carl Icahn, TWA and Icahn Enterprises. Every figure is from facts.md (row numbers in comments)."""
from engine import INK, RED, GOLD, TEAL, MUTED
GAPS = [0.0, 1.0, 2.6, 2.6, 2.6, 2.6, 2.6, 2.6, 2.6, 1.4]
CHAPTERS = {2: (1, "THE RAID"), 3: (2, "THE BUYOUT"), 4: (3, "THE BANKRUPTCY"), 5: (4, "THE TICKETS"),
            6: (5, "THE MACHINE"), 7: (6, "THE BILL"), 8: ("THE REVEAL", "WHO PAYS")}
TAIL = 16.0
K = lambda **kw: kw
Q10 = "Icahn Enterprises 10-Q, Sept 30, 2026"
UPI92 = "UPI, Jan 31, 1992"
PBGC = "PBGC Appeals Board decision (1993 settlement)"
SECR = "SEC press release 2024-99, Aug 19, 2024"

SECTIONS = [
 # 0 HOOK
 [(None, "kinetic", K(lines=[("\"Carl Icahn always wins.\"", 0.0, {"size": 104, "w": "black"})])),
  ("On January thirty-first", "cal_scene", K(top="JAN 1992", big="31", line1="TWA files for bankruptcy", line2="Chairman Carl Icahn: \"upbeat\"", color=RED)),  # 6
  ("Nine years later", "airliner", K(line1="2001: TWA pensions → government insurer", line2="≈36,500 workers and retirees", l2_at=0.6, src="PLANSPONSOR, Dec 18, 2000; PBGC")),  # 15,16
  ("Thirty-four years later", "headline", K(kicker="DECEMBER 4, 2026", big="HIS LENDERS HIRE LAWYERS", sub="Bondholders retain Davis Polk", sub_at=0.8, color=RED, src="Reuters; Bloomberg Law, Dec 4, 2026")),  # 33
  ("His company owes about", "big_number", K(value="$1.4B", label="due May 2027 at Icahn Enterprises", color=RED, src=Q10, when="one point four billion")),  # 29
  ("And eleven days later", "big_number", K(value="50¢", label="per dollar offered for its later bonds, Dec 15, 2026", sub="the range: 50–57 cents", color=GOLD, src="Icahn Enterprises 8-K, Dec 16, 2026", when="fifty cents")),  # 35
  ("So when the raider is the one who owes", "kinetic", K(lines=[("When the raider owes,", 0.0, {"size": 100, "w": "black"}), ("who loses?", "who loses this time", {"size": 140, "w": "black", "color": GOLD})]))],
 # 1 INTRO
 [(None, "title_card", K(title="THE RAIDER WHO OWES", sub="Carl Icahn · TWA · Icahn Enterprises", kicker="1985 → MAY 2027")),
  ("And then the same playbook", "tl_scene", K(title="FOLLOW THE DEBT", items=[("1988", "TWA: bought with debt", "This is the story", GOLD), ("1992", "TWA: bankrupt", "followed all the way", RED), ("2027", "Icahn's own debt due", "pointed back at the man", RED)])),
  ("We'll follow the debt", "bullets", K(title="THREE QUESTIONS", size=56, items=[("Who borrowed it?", "Who borrowed it"), ("Who got paid?", "who got paid"), ("Who was left holding it?", "who was left holding it")])),
  ("A few things up front", "bullets", K(title="UP FRONT", size=46, items=[("Icahn: not charged with any crime over this", "has not been charged"),
      ("Icahn Enterprises: no default; cash for 12+ months, it says", "His company has not defaulted"), ("TWA had other problems: fuel, a brutal decade", "TWA had other problems"),
      ("Short seller's claims: allegations, disputed", "the claims made by a short seller")])),
  ("Every number on screen", "kinetic", K(lines=[("Every number: a filing, a regulator,", 0.0, {"size": 62, "w": "black"}), ("a court record or a named report.", 0.6, {"size": 62, "w": "black"}), ("Sources in the description ↓", "The sources are", {"size": 46, "color": GOLD})]))],
 # 2 THE RAID
 [(None, "airliner", K(line1="Trans World Airlines, 1985", line2="London · Paris · Rome", l2_at="It flew to London")),
  ("And it was in play", "two_panels", K(title="THE FIGHT FOR TWA, 1985", lt="THE RAIDER", lv="Carl Icahn", rt="THE RESCUER", rv="Frank Lorenzo, Texas Air", rat="found Frank Lorenzo", lcol=RED, rcol=TEAL, src="Fortune, 1986; Time")),  # 1
  ("But TWA's unions had watched", "kinetic", K(lines=[("The unions didn't trust Lorenzo.", 0.0, {"size": 76, "w": "black"}), ("So they backed the raider.", "They backed the raider", {"size": 96, "w": "black", "color": GOLD})])),
  ("The pilots agreed", "big_number", K(value="−22%", label="pilots' salary cut, if Icahn won", color=RED, src="Christian Science Monitor, Aug 21, 1985", when="twenty-two percent")),  # 2
  ("In August nineteen eighty-five", "cal_scene", K(top="AUG 1985", big="20", line1="TWA's board turns down Lorenzo's higher offer", line2="Carl Icahn takes control", color=GOLD)),  # 1
  ("For a moment, it looked", "two_panels", K(lt="THE WORKERS", lv="Picked their owner.", rt="THE OWNER", rv="Promised to run the airline.", rat="The owner had promised", lcol=TEAL, rcol=GOLD)),
  ("Keep that picture", "kinetic", K(lines=[("Keep that picture.", 0.0, {"size": 110, "w": "black"}), ("Three years later…", "three years later", {"size": 80, "w": "black", "color": RED})]))],
 # 3 THE BUYOUT
 [(None, "cal_scene", K(top="1988", big="88", line1="Icahn takes TWA private", line2="A leveraged buyout", color=GOLD)),  # 3
  ("Here is how a leveraged buyout works", "lbo", K(debt_at="five hundred and forty million", cash_at="four hundred and sixty-nine million", src="Most widely cited account (Wikipedia, contemporary reports)")),  # 3
  ("Read those two numbers again", "two_panels", K(lt="THE AIRLINE GOT", lv="The debt.", rt="THE OWNER GOT", rv="The cash.", rat="The owner got the cash", lcol=RED, rcol=TEAL)),
  ("That is not illegal", "kinetic", K(lines=[("Not illegal. Not unusual.", 0.0, {"size": 86, "w": "black"}), ("The basic shape of a buyout.", "It is the basic shape", {"size": 86, "w": "black", "color": GOLD})])),
  ("If the business does well", "two_panels", K(lt="IF IT DOES WELL", lv="Debt paid down. Everyone wins.", rt="IF IT DOESN'T", rv="The debt is still there.", rat="If it doesn't", lcol=TEAL, rcol=RED)),
  ("Interest on the loans comes before", "bullets", K(title="WHAT GETS PAID FIRST", size=58, items=[("1. Interest on the loans", 0.0), ("then new planes", "before new planes"), ("then raises", "before raises"), ("then the pension fund", "before the pension fund")])),
  ("An airline is a business", "airliner", K(line1="Huge fixed costs. Thin margins.", tag="+ DEBT", tag_at="Now add a large debt bill")),
  ("Then the early nineties hit", "kinetic", K(lines=[("Early 1990s:", 0.0, {"size": 70, "color": MUTED}), ("Fuel prices jump.", "Fuel prices jumped", {"size": 96, "w": "black", "color": RED}), ("Airlines lose money.", "losing money", {"size": 96, "w": "black"})])),
  ("In December nineteen ninety, TWA agreed", "routes", K(sold_at="to American Airlines", src="TWA press release via UPI, Dec 16, 1990; UPI, May 2, 1991")),  # 4
  ("Icahn said the airline needed the cash", "quote", K(s="The airline needed the cash. Without the sale, Chapter 11 was likely.", attrib="Carl Icahn's position, as reported by AP, March 1991 (paraphrase)", size=70)),  # 5
  ("The routes went", "two_panels", K(lt="THE ROUTES", lv="Gone.", rt="THE DEBT", rv="Stayed.", rat="The debt stayed", lcol=MUTED, rcol=RED))],
 # 4 THE BANKRUPTCY
 [(None, "headline", K(kicker="JANUARY 31, 1992 · WILMINGTON, DELAWARE", big="TWA FILES FOR CHAPTER 11", sub="A prearranged plan, backed by its creditors", sub_at=0.8, color=RED, src=UPI92)),  # 6
  ("He predicted the airline", "two_panels", K(lt="ICAHN'S PREDICTION", lv="≈ 6 months", rt="WHAT IT TOOK", rv="22 months", rat="It took twenty-two", lcol=MUTED, rcol=RED, src=UPI92 + "; Airways")),  # 6,10
  ("Under the plan, TWA would swap", "big_number", K(value="≈$700M", label="TWA's debt after the plan", sub="debt swapped for shares", color=TEAL, src=UPI92, when="seven hundred million")),  # 7
  ("And here is a detail that matters", "donut", K(pct=50, title="TWA'S 12% BONDS, 1992", label="owned by Icahn", sub="\"about half\" per UPI", when="about half", color=GOLD, src=UPI92, rest_lab="other bondholders")),  # 7
  ("So in this bankruptcy", "kinetic", K(lines=[("The owner", 0.0, {"size": 100, "w": "black"}), ("was also a lender.", 0.4, {"size": 100, "w": "black", "color": GOLD})])),
  ("The biggest problem was the pensions", "kinetic", K(lines=[("A pension is a promise.", 0.0, {"size": 100, "w": "black"}), ("Work now. Get paid when you retire.", "work for us", {"size": 66, "w": "black", "color": GOLD})])),
  ("In October nineteen ninety-two", "big_number", K(value="$1.2B", label="TWA pension shortfall, per the government's insurer (PBGC)", color=RED, src="Washington Times, Oct 30, 1992", when="one point two billion")),  # 8
  ("And under federal pension law", "filing", K(header="AS DESCRIBED IN THE COURT RECORD", title="PBGC claim against TWA and Icahn", rows=[("Pension liability claim", "≈$1.124B", None), ("Reaches", "Icahn's companies", "can reach the companies")], caption="Controlled-group liability")),  # 39
  ("On January fifth, nineteen ninety-three", "deal_stack", K(title="THE DEAL · JANUARY 5, 1993", items=[("1", "Icahn lends TWA", "$200M", "lend TWA two hundred million", TEAL),
      ("2", "Pichin, his company, takes over the pensions", "PLANS", "would take over the pension plans", GOLD), ("3", "If the plans ever end: paid to the insurer over 8 years", "$240M", "two hundred and forty million", RED)], src=PBGC)),  # 9
  ("In November nineteen ninety-three", "donut", K(pct=45, title="TWA AFTER BANKRUPTCY, NOV 1993", label="of the stock to employees", sub="creditors: 55% · Icahn gives up control", when="forty-five percent", color=TEAL, src="Airways Magazine", rest_lab="creditors 55%")),  # 10
  ("But he was still owed that loan", "kinetic", K(lines=[("Out of control.", 0.0, {"size": 90, "w": "black", "color": MUTED}), ("Still owed the loan.", "still owed that loan", {"size": 110, "w": "black", "color": GOLD})]))],
 # 5 THE TICKETS
 [(None, "big_number", K(value="≈$190M", label="TWA's debt to Icahn's company Karabu, January 1995", color=GOLD, src="TWA SEC filing, 1996", when="one hundred and ninety million")),  # 11
  ("On June fourteenth", "bond_cert", K(issuer="TICKET AGREEMENT", title="TWA and Karabu Corp. · June 14, 1995", rows=[("Condition", "loans pushed to 2001", "pushing the loans out"), ("Karabu buys", "TWA tickets", "Karabu could buy"), ("Discount", "reported: 45%", "forty-five percent off"), ("Term", "about 8 years", "for about eight years")], caption="The price of more time", src="TWA SEC filing, 1996; Travel Weekly")),  # 12
  ("Think about what that means", "airliner", K(line1="Its own seats, sold against it", line2="at a discount, by its former owner", l2_at="at a discount", fly=False)),
  ("Every ticket sold that way", "kinetic", K(lines=[("A passenger who might have", 0.0, {"size": 76, "w": "black"}), ("paid TWA full price.", 0.4, {"size": 96, "w": "black", "color": RED}), ("Real cost to TWA: disputed. No number.", "How much it really cost", {"size": 50, "color": MUTED})])),
  ("But the shape is clear", "two_panels", K(lt="THE LENDER'S LOAN", lv="Got longer.", rt="THE LENDER", rv="Got a side deal.", rat="the lender got a side deal", lcol=GOLD, rcol=RED)),
  ("In December nineteen ninety-five, TWA sued", "headline", K(kicker="DECEMBER 1995 · ALLEGATIONS", big="TWA SUES KARABU AND ICAHN", sub="Over the ticket agreement · then a standstill", sub_at=0.8, color=GOLD, src="TWA SEC filing, 1996")),  # 14
  ("That same year", "tl_scene", K(title="THREE BANKRUPTCIES", items=[("1992", "First", 0.0, RED), ("1995", "Second", "a second time", RED), ("2001", "Third", "a third time", RED)])),  # 13,17
  ("In December two thousand", "big_number", K(value="36,500", label="TWA workers and retirees in the two pension plans", color=GOLD, src="PLANSPONSOR, Dec 18, 2000", when="thirty-six thousand five hundred")),  # 15
  ("The pilots' plan was short", "hbars", K(title="UNDERFUNDED, PER THE PBGC (DEC 2000)", bars=[("Pilots' plan", 200, "about two hundred million", RED), ("Employees' plan", 500, "more than five hundred million", RED)], prefix="$", unit="M", maxv=600, src="PLANSPONSOR, Dec 18, 2000", note="employees' plan: more than $500M")),  # 15
  ("The plans ended on January first", "cal_scene", K(top="JAN 2001", big="1", line1="TWA's pension plans end", line2="The government's insurer takes over", color=RED)),  # 16
  ("Nine days later", "cal_scene", K(top="JAN 2001", big="10", line1="TWA files for bankruptcy, a third time", line2="American Airlines buys what is left", color=RED)),  # 17
  ("A judge accepted its bid", "big_number", K(value="$742M", label="American's winning bid for TWA's assets, March 12, 2001", color=INK, src="CNN Money, Mar 12, 2001", when="seven hundred and forty-two")),  # 18
  ("TWA, the airline of London", "airliner", K(line1="TWA. 1925–2001.", line2="Gone.", l2_at="was gone", fly=False))],
 # 6 THE MACHINE
 [(None, "tower", K(line1="Icahn Enterprises", line2="A partnership. Its shares are called units.", l2_at="It is a partnership")),
  ("Inside it sat stakes", "bullets", K(title="INSIDE ICAHN ENTERPRISES", size=56, items=[("Oil refining", "oil refining"), ("Car parts", "car parts"), ("Real estate", "real estate"), ("Investment funds run by Icahn", "investment funds")], src="Icahn Enterprises 10-K")),  # 40
  ("Icahn owns most of the units", "two_panels", K(lt="OTHER HOLDERS", lv="Payout in cash", rt="CARL ICAHN", rv="Payout in new units", rat="for years he took", lcol=MUTED, rcol=GOLD)),
  ("By December twenty thirteen", "big_number", K(value="$26.1B", label="Carl Icahn's fortune, Bloomberg, Dec 2013 (peak)", color=TEAL, src="Bloomberg Billionaires Index", when="twenty-six point one billion")),  # 19
  ("Then the bets turned", "big_number", K(value="≈$9B", label="lost on bets the market would fall, 2017 – early 2023", color=RED, src="Financial Times analysis, via Fortune, May 19, 2023", when="about nine billion")),  # 21
  ("He admitted it", "quote", K(s="\"Maybe I made the mistake of not adhering to my own advice.\"", attrib="Carl Icahn to the Financial Times, May 2023", size=80)),  # 21
  ("On May second, twenty twenty-three", "headline", K(kicker="MAY 2, 2023 · ALLEGATIONS", big="\"PONZI-LIKE\"", sub="Hindenburg Research report on Icahn Enterprises", sub_at=0.8, color=RED, src="Hindenburg Research; Reuters via Al Jazeera")),  # 22
  ("The company called the report", "two_panels", K(lt="HINDENBURG ALLEGED", lv="New money paying old investors", rt="THE COMPANY SAID", rv="\"Self-serving\"", rat="The company called", lcol=RED, rcol=TEAL, src="Hindenburg; Icahn Enterprises statement, May 2023")),  # 22,23
  ("The units closed down twenty percent", "big_number", K(value="−20%", label="Icahn Enterprises units, May 2, 2023, closing at $40.36", color=RED, src="Reuters via Al Jazeera", when="twenty percent")),  # 22
  ("Within days, the company disclosed", "headline", K(kicker="MAY 10, 2023", big="FEDERAL PROSECUTORS ASK QUESTIONS", sub="Disclosed by Icahn Enterprises", sub_at=0.6, color=GOLD, src="Axios, May 10, 2023")),  # 37
  ("And the question underneath", "kinetic", K(lines=[("The boss borrowed against", 0.0, {"size": 80, "w": "black"}), ("most of the units.", 0.4, {"size": 100, "w": "black", "color": GOLD}), ("What happens when the price falls?", "when the price falls", {"size": 64, "w": "black", "color": RED})])),
  ("Three months later", "compare", K(title="QUARTERLY PAYOUT PER UNIT · AUG 4, 2023", lt="BEFORE", lv="$2", rt="AFTER", rv="$1", rat="to one", lcol=MUTED, rcol=RED, src="Bloomberg, Aug 4, 2023")),  # 24
  ("And in August twenty twenty-four", "headline", K(kicker="AUGUST 19, 2024 · SEC SETTLEMENT", big="UNDISCLOSED PLEDGES", sub="Icahn and Icahn Enterprises settle charges", sub_at=0.6, color=GOLD, src=SECR)),  # 25
  ("Its finding was that Icahn had pledged", "big_number", K(value="51–82%", label="of Icahn Enterprises units pledged for Icahn's personal loans", sub="from at least the end of 2018 · per the SEC", color=RED, src=SECR, when="fifty-one and eighty-two")),  # 25
  ("The company paid", "ledger", K(title="THE PENALTIES", rows=[("Icahn Enterprises", "$1.5M", 0.0, RED), ("Carl Icahn", "$500K", "Icahn paid five hundred", RED), ("Admitted or denied?", "NEITHER", "Neither admitted", MUTED)], src=SECR))],  # 25
 # 7 THE BILL
 [(None, "big_number", K(value="−$225M", label="Icahn Enterprises, third quarter of 2026", sub="mostly losses on refining hedges ($522M)", color=RED, src="Icahn Enterprises Q3 2026 results", when="two hundred and twenty-five million")),  # 26
  ("It sold the car-repair chain", "big_number", K(value="$645M", label="Pep Boys sale proceeds", color=TEAL, src="Icahn Enterprises Q3 2026 results", when="six hundred and forty-five million")),  # 28
  ("And it kept paying its payout", "deal_stack", K(title="Q3 2026 PAYOUT", items=[("PER UNIT", "50 cents", "$0.50", "fifty cents a unit", GOLD), ("IN A ROW", "quarterly payouts", "86th", "eighty-sixth quarter", GOLD),
      ("NEW THIS TIME", "No cash request by Dec 11? You get new units", "UNITS", "unless holders asked for cash", RED)], src="Icahn Enterprises 8-K, Nov 2026")),  # 27
  ("Then there is the bill", "bond_cert", K(issuer="ICAHN ENTERPRISES L.P.", title="5.250% SENIOR NOTES", rows=[("Amount", "≈ $1.4 billion", "one point four billion"), ("Interest", "5.25% a year", "five and a quarter"), ("Due", "May 2027", "come due in May")], caption="The first bill", src=Q10)),  # 29
  ("In its quarterly filing", "quote", K(s="\"There can be no assurance that we will be able to refinance the 2027 Notes on acceptable terms or at all.\"", attrib=Q10, size=60, color=GOLD)),  # 29
  ("At the end of September", "profit_split", K(total=1.4, part=0.921, total_lab="Due in May 2027", part_lab="Holding-company cash, Sept 30, 2026 ($921M)", part_at="nine hundred and twenty-one million", pct_lab="≈ two thirds · plus ≈$1.4B in its funds", pct_at="about two thirds", src=Q10)),  # 30, D2
  ("It says it expects to pay", "two_panels", K(lt="THE COMPANY", lv="Expects to pay on time.", rt="THE MARKET", rv="Less sure.", rat="The market was less sure", lcol=TEAL, rcol=RED, src=Q10)),  # 30
  ("That same week, Reuters reported", "big_number", K(value="40.4%", label="yield touched on the May 2027 notes", sub="priced for a real chance of not being paid in full", color=RED, src="Reuters, Dec 4, 2026", when="forty point four")),  # 34
  ("The filing also says", "filing", K(header="AS DESCRIBED IN THE 10-Q", title="Icahn Enterprises · debt rules", rows=[("New debt", "not permitted", "not allowed to take on new debt"), ("Except", "debt that refinances", "except debt that refinances")], caption="No borrowing its way out")),  # 38
  ("On December fourth, a group of bondholders", "headline", K(kicker="DECEMBER 4, 2026", big="BONDHOLDERS HIRE DAVIS POLK", sub="Units fall 20% to a record low", sub_at="The units fell", color=RED, src="Reuters, Dec 4, 2026")),  # 33
  ("And Bloomberg's index said", "line_chart", K(title="CARL ICAHN'S NET WORTH (BLOOMBERG)", pts=[("Dec 2013", 0.0, 26.1, "$26.1B", 0.0, TEAL), ("Dec 4, 2026", 1.0, 0.94, "≈$0.94B", "for the first time", RED)], lo=0, hi=30, ticks=[0, 10, 20, 30], prefix="$", unit="B", src="Bloomberg Billionaires Index via WealthManagement")),  # 19,20
  ("Then, on December fifteenth", "tender_scale", K(r_at="between fifty and fifty-seven", x_at="were not in the offer", src="Icahn Enterprises 8-K, Dec 16, 2026"))],  # 35
 # 8 WHO PAYS
 [(None, "kinetic", K(lines=[("So who pays?", 0.0, {"size": 140, "w": "black", "color": GOLD})])),
  ("As of September thirtieth", "pledge_bar", K(p_at="six hundred and fifty-eight point nine million", o_at="the people who own the rest", src=Q10)),  # 31, D1
  ("Those loans are measured", "two_panels", K(title="HOW HIS LOANS ARE MEASURED", lt="AGAINST", lv="The company's own value estimate", rt="NOT", rv="The market price", rat="not the market price", lcol=GOLD, rcol=MUTED, src=Q10)),  # 32
  ("and the filing warns", "quote", K(s="\"...a continued decline in the Company's indicative net asset value... could result in margin calls.\"", attrib=Q10, size=62, color=RED)),  # 32
  ("They hold about thirteen percent", "ledger", K(title="THE OUTSIDE UNITHOLDERS", rows=[("Share of all units", "≈13%", 0.0, TEAL), ("Payout", "MORE UNITS", "Their payout now arrives", GOLD), ("Unit price", "RECORD LOW", "record low", RED)], src="Q10 / Reuters")),  # D4, 27, 33
  ("Then the bondholders", "two_panels", K(title="NOT THE SAME SEAT", lt="MAY 2027 NOTES", lv="First in line, in time.", rt="2029 & 2030 BONDS", rv="Offered ≈50¢ now.", rat="Holders of the twenty twenty-nine", lcol=GOLD, rcol=RED, src="Q10; 8-K, Dec 16, 2026")),  # 29,35
  ("Every dollar spent on one group", "kinetic", K(lines=[("Same pot of cash.", 0.0, {"size": 100, "w": "black"}), ("That's why they have lawyers.", "That is why they have lawyers", {"size": 80, "w": "black", "color": GOLD})])),
  ("And remember the company's other options", "ledger", K(title="THE OPTIONS, AND WHO PAYS FOR EACH", rows=[("Refinance", "HIGHER RATE", "It can refinance", GOLD), ("Sell more businesses", "SMALLER CO.", "sell more businesses", GOLD), ("Swap into later bonds", "WAIT", "swap into new bonds", RED)])),
  ("Now put that next to TWA", "two_sides", K(r_at="This time, the debt sits")),
  ("For the first time, the raider", "kinetic", K(lines=[("For the first time,", 0.0, {"size": 80, "w": "black"}), ("the raider is on both sides", 0.3, {"size": 100, "w": "black", "color": GOLD}), ("of the table.", 0.6, {"size": 100, "w": "black", "color": GOLD})]))],
 # 9 CLOSE
 [(None, "tl_scene", K(title="WHAT HAPPENS NEXT", items=[("DEC 29", "early tender deadline", 0.0, GOLD), ("JAN 14", "tender offer closes", "The tender offer closes", GOLD), ("MAY 2027", "≈$1.4B due", "The May deadline", RED)])),  # 35,29
  ("But the lesson is already", "kinetic", K(lines=[("Debt doesn't disappear.", 0.0, {"size": 100, "w": "black"}), ("It moves to whoever is left holding it.", "It just moves", {"size": 70, "w": "black", "color": GOLD})])),
  ("For almost forty years", "kinetic", K(lines=[("For almost 40 years: someone else.", 0.0, {"size": 76, "w": "black", "color": MUTED}), ("Now it's his turn.", "Now it is his turn", {"size": 110, "w": "black", "color": RED})])),
  ("Next week, another buyout", "kinetic", K(lines=[("NEXT", 0.0, {"size": 50, "color": GOLD}), ("Toys \"R\" Us:", 0.2, {"size": 110, "w": "black"}), ("bought with borrowed money", 0.6, {"size": 80, "w": "black", "color": RED})])),
  ("So here is my question", "endscreen", K())],
]
