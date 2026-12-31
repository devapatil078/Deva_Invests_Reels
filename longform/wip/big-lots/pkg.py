import json,sys,os; sys.path.insert(0,'/tmp/ytw/engine')
import render as R; from beats import SECTIONS
tl=R.Timeline(); D=os.path.dirname(os.path.abspath(__file__))
names=["What happened to the promise?","How Big Lots became what it used to buy","The scavenger: Sol Shenk, Bricklin and DeLorean","The store: from closeouts to couches","The good year: $725M in warehouses, $590M in buybacks","The promise: the September 2024 bankruptcy","Six days to Christmas: the Nexus deal collapses","New Year's Eve: the judge's choice","Who got paid: 27 cents on the dollar, so far","What is left, and what's next"]
ch="\n".join(f"{int(x)//60}:{int(x)%60:02d} {n}" for x,n in zip(tl.sec_start,names))
desc=f"""Big Lots went bankrupt in September 2024 and told its suppliers in writing that it would pay them in full for anything they delivered after the filing. By creditors' count, about $250 million of those bills was left largely unpaid. Here is what happened to Big Lots, who got paid, and why some creditors have received 27 cents on the dollar so far.

CHAPTERS
{ch}

KEY SOURCES
- Big Lots vendor FAQ, Sept 2024: https://cdn.prod.website-files.com/66c741bffcbdefa71ddd84c8/66e2fed64ab102c1a7aac3b9_BIG%20Vendor%20FAQ.pdf
- Docket analysis, 27.15% interim payment: https://elevenflo.com/cases/big-lots-inc-2391/analysis
- CBS News, closing sales at all stores: https://www.cbsnews.com/news/big-lots-stores-near-me-closing
- Bloomberg, sale approved, about $250M unpaid: https://www.bloomberg.com/news/articles/2025-01-01/big-lots-wins-approval-of-rescue-deal-after-creditor-backlash
- Reuters via CNBC, the hearing: https://www.cnbc.com/2025/01/01/big-lots-approved-for-last-minute-sale-of-200-to-400-stores.html
- Bloomberg, 1,000+ vendors: https://www.bloomberg.com/news/articles/2025-02-28/big-lots-lacks-cash-to-pay-bankruptcy-bills-angering-suppliers
- Company 10-K, fiscal 2021 (buybacks): https://www.sec.gov/Archives/edgar/data/768835/000076883522000038/big-20220129.htm
- Retail Dive, retention bonuses: https://www.retaildive.com/news/big-lots-52-million-retention-bonuses-executives-bankruptcy-potential/725352
- Restructuring Newsletter, who was repaid: https://restructuringnewsletter.com/p/big-lots-discounted-into-bankruptcy
- Suppliers' appeal, court opinion: https://www.courtlistener.com/opinion/10831030/
- Law360, $6.5M settlement: https://www.law360.com/articles/2397863
- Modern Retail, Sol Shenk and DeLorean: https://www.modernretail.co/operations/they-struggle-to-find-their-place-what-went-wrong-at-big-lots/
- Fast Company, 2026 closings: https://www.fastcompany.com/91580745/big-lots-closing-stores-again-list-doomed-locations-2026

This video is for education only. It is not financial, investment or legal advice. Most source documents were read through news reports and search excerpts, not in the original. Inflation and high interest rates were real causes too. The $250 million figure comes from creditors' lawyers. The 27.15% is an interim rate from two court-approved settlements and may rise. No court has found that the promise to suppliers was false. The claim about the board was settled. The total paid to advisers was not found. Today's Big Lots stores belong to Variety Wholesalers, a separate company from the one that went bankrupt. Current as of Dec 31, 2026. Documents and checks on screen are labelled recreations. Names are used for identification only; no logos are shown.
Narration: Piper text-to-speech, LibriTTS voice model (CC BY 4.0). Music and sound effects: original.

#BigLots #Bankruptcy #Documentary"""
open(D+'/description.txt','w').write(desc)
tags=["big lots","what happened to big lots","big lots bankruptcy","big lots documentary","big lots collapse","why big lots failed","why big lots went bankrupt","big lots closing","big lots comeback","rise and fall of big lots","sol shenk","delorean","variety wholesalers","gordon brothers","chapter 11","retail bankruptcy","private equity","who got paid","business documentary","finance documentary","deva invests"]
json.dump(tags,open(D+'/tags.json','w')); n=sum(len(t)+(2 if ' ' in t else 0) for t in tags)+len(tags)-1
open(D+'/pinned_comment.txt','w').write("Big Lots told its suppliers in writing: \"We will pay vendors in full for goods delivered and services provided after the filing.\" Some creditors have received about 27 cents on the dollar so far. If a bankrupt store promised you that in writing, would you send the truck?")
print(len(desc),n,len(tags)); print(ch)
S=json.load(open(D+'/narration_sections.json')); o=["# Script: Big Lots, the promise (video 8)\n","Title: Big Lots Went Bankrupt, Then Ran Up $250 Million in Bills",f"Runtime {tl.total/60:.2f} min, {sum(len(s['text'].split()) for s in S)} words. Figures: facts.md.\n","## Hooks scored (hookscore.py; the tool rates all five WEAK)","1. 45 \"You think Big Lots sold junk nobody wanted. Then why...\" -> used, adapted (opening line, then dated moment and named person)","2. 42 \"Six days before Christmas...\" -> used for the second line","3. 39 \"Big Lots promised in writing to pay its suppliers in full. Why did one get 27 cents...\"","4. 38 \"How does a store that got rich buying bankrupt companies go bankrupt itself?\"","5. 28 \"You've heard Big Lots died because of Amazon...\"\n"]
for i,(s,b) in enumerate(zip(S,SECTIONS),1):
    o+=[f"\n## {i}. {s['section']}\n",s['text']+"\n"]+[f"- [ON SCREEN @ \"{a or 'section start'}\": {f} | {k.get('line1') or k.get('title') or k.get('big') or k.get('value') or ''} | {k.get('src') or ''}]" for a,f,k in b]
open(D+'/script.md','w').write("\n".join(o))
