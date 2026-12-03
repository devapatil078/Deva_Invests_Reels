"""Beat sheet, video 4: Enron at 25, who actually lost the money. Every figure is from facts.md (row numbers in comments)."""
from engine import INK, RED, GOLD, TEAL, MUTED

GAPS = [0.0, 1.0, 2.6, 2.6, 2.6, 2.6, 2.6, 2.6, 2.6, 1.4]
CHAPTERS = {2: (1, "ONE STOCK"), 3: (2, "THE SUMMER"), 4: (3, "THE LOCKDOWN"), 5: (4, "THE LAST WEEKS"),
            6: (5, "THE BILL"), 7: (6, "WHAT CAME BACK"), 8: ("THE REVEAL", "THE REAL TRAP")}
TAIL = 16.0

K = lambda **kw: kw
H107 = "Senate Hearing 107-378, Feb 5, 2002"
CNN_SUIT = "Employee lawsuit, via CNN Money, Nov 26, 2001"
SECR = "SEC litigation release LR-18776 (2004); SEC press release 2004-94"
DOL = "US Department of Labor releases, Jul 11, 2005 and Feb 16, 2006"
TL = "CNN Money / AP Enron timelines"

SECTIONS = [
 # 0 HOOK
 [(None, "kinetic", K(lines=[("Your retirement falls by more than half.", 0.0, {"size": 76, "w": "black"}),
                             ("You're not allowed to sell.", "and not be allowed to sell", {"size": 96, "w": "black", "color": RED})])),
  ("In two thousand one", "tower", K(line1="ENRON · HOUSTON · 2001", line2="Over 20,000 employees in its retirement plans (GAO)", l2_at="found out how", src="GAO-02-480T")),  # 3
  ("In October that year", "lockdown", K(title="OCTOBER 2001: THE 401(k) PLAN IS FROZEN", steps=[("FROZEN FROM", "OCT 17, 2001", "October seventeenth"), ("UNTIL", "NOV 19, 2001", "November nineteenth")], sub="Dates per the employees' lawsuit", src=CNN_SUIT, show_price=False)),  # 15
  ("Over those weeks", "line_chart", K(title="ENRON SHARE PRICE DURING THE FREEZE (EMPLOYEES' LAWSUIT)", pts=[("Oct 17, 2001", 0.0, 30.72, "$30.72", 0.0, TEAL),
      ("Nov 19, 2001", 1.0, 11.69, "$11.69", "eleven dollars and sixty-nine", RED)], lo=0, hi=40, ticks=[0, 10, 20, 30, 40], src=CNN_SUIT)),  # 15
  ("And Enron stock made up", "donut", K(pct=62, title="ENRON 401(k) PLAN, DEC 31, 2000", label="in Enron stock", sub="of all the money in the plan, in one company", when=0.3, src="Congressional Research Service RL31282")),  # 4
  ("Two weeks after the freeze ended", "cal_scene", K(top="DEC 2001", big="2", line1="Enron files for bankruptcy", line2="Two weeks after the freeze ended", color=RED)),  # 1
  ("So who actually lost the money", "kinetic", K(lines=[("Who lost the money?", 0.0, {"size": 110, "w": "black"}),
                                                         ("Who kept it?", "who got to keep it", {"size": 120, "w": "black", "color": GOLD})]))],
 # 1 INTRO
 [(None, "title_card", K(title="ENRON AT 25", sub="Who actually lost the money", kicker="DEC 2, 2001 → DEC 2, 2026")),
  ("It was the largest corporate", "headline", K(kicker="DECEMBER 2, 2001", big="LARGEST US CORPORATE BANKRUPTCY", sub="at the time (until WorldCom, July 2002)", color=RED, src="Britannica; ABA Journal")),  # 1
  ("Most people remember", "bullets", K(title="WHAT PEOPLE REMEMBER", items=[("The partnerships", "The partnerships"), ("Off-balance-sheet debt", "the off-balance-sheet"), ("The trading floor", "the trading floor")])),
  ("This video follows something else", "tl_scene", K(title="FOLLOW THE MONEY", items=[("SAVINGS", "where workers' savings went", "Where the workers", GOLD),
                                                                                    ("THE TOP", "what insiders did", "what the people at the top", RED),
                                                                                    ("RECOVERY", "what came back", "how much ever came back", TEAL)])),
  ("Because the people who paid", "quote", K(s="The people who paid the most were not the people who ran it.", size=78)),
  ("One thing up front", "kinetic", K(lines=[("Some were charged and convicted.", 0.0, {"size": 70, "w": "black"}),
                                             ("Some numbers are estimates.", "Some numbers are estimates", {"size": 70, "w": "black", "color": GOLD}),
                                             ("Some dates conflict. We'll say so.", "some dates in the record", {"size": 70, "w": "black", "color": MUTED})])),
  ("Every number on screen", "kinetic", K(lines=[("Every number: a hearing, a filing,", 0.0, {"size": 62, "w": "black"}),
                                                 ("a regulator or a court record.", "a regulator", {"size": 62, "w": "black"}),
                                                 ("Sources in the description ↓", "The sources are", {"size": 46, "color": GOLD})]))],
 # 2 ONE STOCK
 [(None, "kinetic", K(lines=[("How Enron's workers saved", 0.0, {"size": 92, "w": "black"}), ("The 401(k)", "four oh one k plan", {"size": 120, "w": "black", "color": GOLD})])),
  ("Workers put in part of their pay", "compare", K(title="HOW A 401(k) MATCH WORKS", lt="YOU PUT IN", lv="$1", rt="THE COMPANY ADDS", rv="+ match", lcol=INK, rcol=TEAL, rat="If you put in a dollar", lsub="from your paycheck", rsub="free money, tax-deferred")),
  ("The only real question", "quote", K(s="What do you buy with it?", size=110)),
  ("But Enron paid its match", "headline", K(kicker="ENRON'S RULE", big="MATCH PAID IN ENRON STOCK", sub="Locked in that stock until the worker turned 50", sub_at=1.5, color=RED, src="GAO-02-480T; Senate Hearing 107-464")),  # 2
  ("More than twenty thousand employees", "big_number", K(value="20,000+", label="employees covered by Enron's plans", color=GOLD, src="GAO-02-480T", when=0.2)),  # 3
  ("In August two thousand", "big_number", K(kicker="AUGUST 2000", value="~$90", label="Enron share price at its peak", color=TEAL, src="Marketplace (2006); reported peak $90.75", when=0.2)),  # 7
  ("By the end of that year", "donut", K(pct=62, title="ENRON 401(k) PLAN ASSETS, DEC 31, 2000", label="in one stock: Enron", sub="Near the peak: \"about two-thirds\" (Sen. Lieberman)", when="sixty-two percent", src="CRS RL31282; Sen. Lieberman statement, Feb 5, 2002")),  # 4,5
  ("Here's the part most retellings skip", "donut", K(pct=89, title="ENRON STOCK IN THE PLAN: WHO BOUGHT IT?", label="bought by employees themselves", sub="not through the company match (Sen. Collins, Feb 5, 2002)", when="The match was not the main reason", color=GOLD, src=H107, rest_lab="the rest: the company match")),  # 6
  ("Nobody forced them", "tower", K(line1="They believed in it.", line2="Pipelines → a trading giant. The stock made ordinary employees feel rich.", l2_at="It had turned a gas pipeline")),
  ("Here's a simple example", "baskets", K(src="Illustration only: arithmetic, not a real account")),  # 35
  ("And that belief is exactly", "kinetic", K(lines=[("Belief made the next year", 0.0, {"size": 84, "w": "black"}), ("very expensive.", "so expensive", {"size": 110, "w": "black", "color": RED})]))],
 # 3 THE SUMMER
 [(None, "line_chart", K(title="ENRON SHARE PRICE, 2001", pts=[("Jan 25", 0.0, 81.38, "$81.38", 0.0, TEAL)], lo=0, hi=100, ticks=[0, 25, 50, 75, 100], src=H107)),  # 8
  ("On August fourteenth", "cal_scene", K(top="AUG 2001", big="14", line1="CEO Jeffrey Skilling resigns", line2="After about six months in the job. Kenneth Lay takes it back.")),  # 9
  ("The next day, an anonymous letter", "letter", K(header="Anonymous letter to K. Lay · Aug 15, 2001", lines=[
      ("Aug 15: anonymous letter", 0.0, INK, 56), ("Aug 22: Sherron Watkins meets Lay", "A week later", GOLD, 56),
      ("\"implode in a wave of accounting scandals\"", "She warned", RED, 52)], caption="Content shown as blurred lines; wording on the right is from news accounts of the warning.", src="NPR and CNN Enron timelines")),  # 10
  ("She was worried about deals", "bullets", K(title="HER WORRY", items=[("Outside partnerships", "outside partnerships"), ("Run by Enron's own finance team", "run by Enron's own"), ("Debt and losses kept off the books", "that kept debt")])),
  ("The workers knew none of this", "quote", K(s="The workers knew none of this.", color=MUTED, size=100)),
  ("Now watch what happened", "chat_window", K(lines=[("SEPT 26, 2001", "Kenneth Lay answers employees' questions online", 0.0, MUTED),
      ("K. LAY", "\"Enron is an incredible bargain.\"", "Enron is an incredible bargain", GOLD),
      ("K. LAY (as alleged by the SEC)", "\"The third quarter is looking great.\"", "third quarter was looking great", GOLD)], src="SEC LR-18776; Plansponsor (transcript in employee lawsuit)")),  # 11
  ("Here is what the employees could not see", "quote", K(s="What the employees could not see", color=GOLD, size=96)),
  ("When the boss of your company", "kinetic", K(lines=[("The boss says it's cheap.", 0.0, {"size": 86, "w": "black"}), ("You listen.", "you listen", {"size": 110, "w": "black", "color": GOLD})])),
  ("The S E C alleged that", "deal_stack", K(title="WHAT THE SEC ALLEGED (LAY DENIED WRONGDOING)", items=[
      ("JUL–SEP 2001", "Net stock sales, two months before the chat", "$20M+", "The S E C alleged", RED),
      ("2001", "Stock sold to Enron to repay a credit line", "$70M+", "And during two thousand one", RED)], src=SECR)),  # 12,13
  ("But on September twenty-eighth", "line_chart", K(title="ENRON SHARE PRICE, 2001", pts=[("Jan 25", 0.0, 81.38, "$81.38", 0.0, TEAL),
      ("Sep 28", 1.0, 27.23, "$27.23", "twenty-seven dollars", RED)], lo=0, hi=100, ticks=[0, 25, 50, 75, 100], src=H107)),  # 8
  ("It had lost about two thirds", "big_number", K(value="−67%", label="Jan 25 → Sep 28, 2001", sub="$81.38 → $27.23 (hearing record)", color=RED, src=H107, when=0.2))],
 # 4 THE LOCKDOWN
 [(None, "cal_scene", K(top="OCT 2001", big="16", line1="Q3 loss: $618 million", line2="Plus a $1.2 billion cut to shareholder equity, tied to CFO Andrew Fastow's partnerships", color=RED)),  # 14
  ("That was the moment the market", "quote", K(s="The market stopped trusting the numbers.", size=96)),
  ("On October twenty-second", "headline", K(kicker="OCTOBER 22, 2001", big="SEC ASKS ABOUT THE PARTNERSHIPS", sub="Shares fall more than 20% that afternoon", sub_at="The stock fell", color=RED, src="CNN Money, Oct 22, 2001")),  # 33
  ("And it was almost exactly the moment", "lockdown", K(title="THE 401(k) PLAN CHANGES ADMINISTRATOR", steps=[("ACCOUNTS", "FROZEN", 0.3), ("INVESTMENT CHANGES", "NOT ALLOWED", "Workers can't change")], show_price=False)),
  ("Freezes like this are routine", "kinetic", K(lines=[("Routine freeze.", 0.0, {"size": 100, "w": "black", "color": MUTED}), ("Collapsing price.", "This time, the price", {"size": 110, "w": "black", "color": RED})])),
  ("Here is where the record gets messy", "compare", K(title="WHEN DID THE FREEZE START? THE RECORD DISAGREES", lt="EMPLOYEES' LAWSUIT", lv="OCT 17", rt="NORTHERN TRUST OFFICIAL", rv="OCT 29", lcol=GOLD, rcol=GOLD, rat="A Northern Trust official", lsub="freeze ran to Nov 19", rsub="statement to the Senate", src="CNN Money, Nov 26, 2001; Senate testimony (Szathmary)")),  # 15,16
  ("Either way, look at the price", "lockdown", K(title="ENRON SHARE PRICE DURING THE FREEZE", steps=[("OCT 19, 2001", 26.05, "On October nineteenth"), ("OCT 30, 2001", 11.16, "On October thirtieth"),
      ("NOV 13, 2001", 9.98, "On November thirteenth")], src=H107)),  # 8
  ("The Congressional Research Service found", "big_number", K(value="> ⅓", label="of Enron's value lost during the lockdown", sub="Participants lost hundreds of millions of dollars", color=RED, src="CRS RL31282", when=0.2)),  # 17
  ("Now, the fair version", "line_chart", K(title="MOST OF THE FALL CAME BEFORE THE FREEZE", pts=[("Aug 2000", 0.0, 90, "~$90 peak", 0.0, TEAL),
      ("Oct 19, 2001", 0.75, 26.05, "$26.05", "Most of the fall", GOLD), ("Nov 13, 2001", 1.0, 9.98, "$9.98", "The freeze took weeks", RED)],
      lo=0, hi=100, ticks=[0, 25, 50, 75, 100], src="Marketplace; Senate Hearing 107-378")),  # 7,8
  ("The real trap was", "kinetic", K(lines=[("The real trap:", 0.0, {"size": 80, "color": MUTED, "w": "black"}), ("one company's stock.", "one company's stock", {"size": 110, "w": "black", "color": RED})]))],
 # 5 THE LAST WEEKS
 [(None, "kinetic", K(lines=[("When the freeze lifted…", 0.0, {"size": 90, "w": "black"}), ("not much left to save.", "there wasn't much left", {"size": 90, "w": "black", "color": RED})])),
  ("On November eighth", "cal_scene", K(top="NOV 2001", big="8", line1="Five years of results restated", line2="$586 million of reported profit wiped out", color=RED)),  # 18
  ("On November ninth", "cal_scene", K(top="NOV 2001", big="9", line1="Rival Dynegy agrees to buy Enron", line2="For a moment, workers hope for a rescue.", color=TEAL)),  # 19
  ("Then, on November twenty-eighth", "deal_stack", K(title="NOVEMBER 28, 2001", items=[
      ("CREDIT RATING", "Cut to junk", "JUNK", "credit rating was cut", RED), ("THE RESCUE", "Dynegy walks away", "OFF", "Dynegy walked away", RED),
      ("ENRON STOCK", "Falls below one dollar", "< $1", "That day, Enron stock", RED)], src=TL)),  # 19
  ("According to C N N's timeline", "headline", K(kicker="NOVEMBER 28, 2001", big="HEAVIEST TRADING DAY EVER", sub="for a stock on the NYSE or Nasdaq, at the time", color=GOLD, src="CNN Money Enron timeline")),  # 36
  ("Now look at the money that moved", "big_number", K(kicker="JUST BEFORE THE FILING", value="~$55M", label="retention payments to about 500 people", color=GOLD, src="CNN (Feb 10, 2002); Irish Times; Salon", when="fifty-five million")),  # 20
  ("Companies in trouble do sometimes", "compare", K(title="SAME WEEK, TWO VIEWS", lt="THE COMPANY", lv="Keep key staff", rt="THE WORKERS", rv="About to be laid off", lcol=TEAL, rcol=RED, rat="But to the workers")),
  ("On December second", "cal_scene", K(top="DEC 2001", big="2", line1="Enron files for Chapter 11", line2="Largest US corporate bankruptcy at the time", color=RED)),  # 1
  ("The next day, about four thousand", "tower", K(line1="~4,000 of 7,500 laid off", line2="Houston headquarters · promised $4,500 severance", l2_at="They were promised", dark_at="laid off", src="Fox News (Dec 2001)")),  # 21
  ("Many of them had their retirement", "big_number", K(value="< $1", label="what an Enron share was worth by then", color=RED, src=TL, when=0.2))],
 # 6 THE BILL
 [(None, "kinetic", K(lines=[("How much did they lose?", 0.0, {"size": 100, "w": "black"}), ("No single audited number.", "There's no single audited", {"size": 64, "color": MUTED})])),
  ("At a Senate hearing in February", "two_flows", K(title="THE SENATE'S FRAMING, FEB 7, 2002", top_lab="stock cashed out by executives", top_val="$1B+", bot_lab="lost from workers' 401(k) plans", bot_val="$1B+",
      top_at="the opening statement", bot_at="Enron's workers lost", src="Senate Hearing 107-464, opening statement")),  # 22
  ("Notice the shape of that", "kinetic", K(lines=[("Same amount.", 0.0, {"size": 100, "w": "black"}), ("Opposite directions.", "moving in opposite", {"size": 110, "w": "black", "color": GOLD})])),
  ("Behind those numbers were people", "cal_scene", K(top="DEC 18, 2001", big="18", line1="A retired Enron worker testifies", line2="Charles Prestwood · Senate Commerce Committee · ~33 years in the business")),  # 23
  ("He said he had lost about", "big_number", K(value="~$1.3M", label="what Charles Prestwood said he lost", color=RED, src="Senate Hearing 107-724; ThinkAdvisor, Dec 19, 2001", when="one point three million")),  # 23
  ("He still had all his shares", "quote", K(s="\"The most important thing about that stock is the ink on it.\"", attrib="Charles Prestwood, Senate testimony, Dec 18, 2001", size=72)),  # 23
  ("That is the difference", "scales", K(title="TWO SIDES OF THE SAME COLLAPSE", left=("CASH", "the people at the top"), right=("PAPER", "the people at the bottom"), l_at="The people at the top", r_at="The people at the bottom")),
  ("And remember who was hit hardest", "compare", K(title="WHO WAS HIT HARDEST", lt="YOUNG WORKER", lv="Decades", rt="NEAR RETIREMENT", rv="No time", lcol=TEAL, rcol=RED, rat="It was people near retirement", lsub="small balance, time to rebuild", rsub="matched stock locked until age 50"))],
 # 7 WHAT CAME BACK
 [(None, "kinetic", K(lines=[("What came back?", 0.0, {"size": 120, "w": "black", "color": GOLD})])),
  ("In two thousand four", "ledger", K(title="RECOVERIES FOR THE RETIREMENT PLANS", rows=[
      ("2004: officers, directors, plan committee members", "$86.85M", "In two thousand four", TEAL),
      ("Jul 2005: bankruptcy claim (a claim, not cash)", "$356.25M", "In July two thousand five", GOLD)], src=DOL)),  # 24,25
  ("In a bankruptcy, a claim is a ticket", "bullets", K(title="THE LINE OF CREDITORS", items=[("Banks", 0.3), ("Bondholders", "bondholders"), ("Suppliers", "suppliers"), ("Workers", "and workers")])),
  ("In two thousand six, the Labor Department", "ledger", K(title="RETIREMENT PLANS: LOST VS RECOVERED", rows=[
      ("Recovered for the plans by Feb 2006, before fees", "$220.8M", "In two thousand six", TEAL),
      ("Lost from 401(k) plans (Senate estimate)", "$1B+", "Compare that", RED)], src=DOL + "; Senate Hearing 107-464")),  # 22,26
  ("Shareholders did better", "big_number", K(value="$7.2B", label="shareholder class action recovery (Newby v. Enron)", sub="~$6.6B from JPMorgan Chase, Citigroup and CIBC", color=TEAL, src="NBC News; CFO.com; Stanford SCAC", when="seven point two")),  # 27
  ("Spread across about one point five million", "compare", K(title="PER SHARE", lt="AVERAGE PAYOUT", lv="$6.79", rt="PEAK PRICE, AUG 2000", rv="~$90", lcol=GOLD, rcol=MUTED, rat="Remember, the stock", lsub="~1.5 million eligible investors", rsub="", src="NBC News; Marketplace")),  # 27,7
  ("And the people at the top", "deal_stack", K(title="THE PEOPLE AT THE TOP", items=[
      ("MAY 2006", "Kenneth Lay: convicted; died July 5, 2006", "VACATED", "Kenneth Lay was convicted", GOLD),
      ("2006 / 2013", "Skilling: 24 years, cut to 14; out 2019", "14 YRS", "Jeffrey Skilling", RED),
      ("SEPT 2006", "Andrew Fastow, former CFO", "6 YRS", "Andrew Fastow got", RED)], src="DOJ; NPR; CBS News; Jurist")),  # 28,29
  ("Arthur Andersen", "headline", K(kicker="ENRON'S AUDITOR", big="ARTHUR ANDERSEN: GONE", sub="did not survive the scandal", color=MUTED, src="NBC/CNBC (Dec 2021)")),  # 34
  ("But punishment is not repayment", "kinetic", K(lines=[("Punishment", 0.0, {"size": 110, "w": "black"}), ("is not repayment.", "is not repayment", {"size": 110, "w": "black", "color": RED})]))],
 # 8 THE REVEAL
 [(None, "deal_stack", K(title="WHAT CONGRESS CHANGED", items=[
      ("2002", "SOX §306: no insider trades in blackouts", "SOX", "The Sarbanes Oxley Act", TEAL),
      ("2006", "PPA: right to diversify after 3 years", "PPA", "And the Pension Protection Act", TEAL)], src="SEC final rule 34-47225; IRS/DOL final rule, May 2010")),  # 30,31
  ("So the exact trap", "kinetic", K(lines=[("The October 2001 trap:", 0.0, {"size": 84, "w": "black", "color": MUTED}), ("mostly closed.", "mostly closed", {"size": 110, "w": "black", "color": TEAL})])),
  ("But here's the real lesson", "kinetic", K(lines=[("The freeze was the most dramatic part.", 0.0, {"size": 70, "w": "black", "color": MUTED}),
                                                    ("It was not the biggest.", "It was not the biggest", {"size": 100, "w": "black", "color": RED})])),
  ("Most of the money was lost", "line_chart", K(title="LOSSES: MOSTLY WHILE WORKERS COULD STILL SELL", pts=[("Aug 2000", 0.0, 90, "~$90", 0.0, TEAL),
      ("Oct 19, 2001", 0.7, 26.05, "$26.05", 0.0, GOLD), ("Nov 13, 2001", 1.0, 9.98, "$9.98", 0.3, RED)], lo=0, hi=100, ticks=[0, 25, 50, 75, 100], src="Marketplace; Senate Hearing 107-378")),
  ("Enron's people lost their retirement because", "compare", K(title="ONE COMPANY, TWO JOBS", lt="YOUR PAYCHECK", lv="ENRON", rt="YOUR RETIREMENT", rv="ENRON", lcol=RED, rcol=RED, rat="the same company")),
  ("Think about what that means", "tower", K(line1="Your job and your savings, gone the same month.", line2="The emergency fund collapsed with the employer.", l2_at="For thousands", dark_at="the day your employer collapses")),
  ("No law stops you", "kinetic", K(lines=[("The right to sell", 0.0, {"size": 100, "w": "black", "color": TEAL}), ("is not a duty to sell.", "They don't make anyone", {"size": 100, "w": "black"})])),
  ("Twenty-five years later", "title_card", K(title="25 YEARS LATER", sub="\"Enron\" is back in the headlines this fall, as a comparison for today's market", kicker="2026")),
  ("The lesson that cost the most", "kinetic", K(lines=[("Don't let one company be", 0.0, {"size": 84, "w": "black"}),
                                                       ("your paycheck", "your paycheck", {"size": 110, "w": "black", "color": GOLD}),
                                                       ("and your retirement.", "and your retirement", {"size": 110, "w": "black", "color": RED})]))],
 # 9 CLOSE
 [(None, "kinetic", K(lines=[("Does your 401(k) hold your employer's stock?", 0.0, {"size": 66, "w": "black"}), ("Roughly what share? Tell me ↓", "tell me in the comments", {"size": 66, "w": "black", "color": GOLD})])),
  ("Next, we're following", "endscreen", K())],
]
