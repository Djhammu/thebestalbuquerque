import json

# Load the dicts built so far (derm has 3 cardio businesses wrongly appended at the end)
ns = {}
with open("/home/hatch/workspace/thebestalbuquerque/data/build-articles-b.py") as f:
    exec(f.read(), ns)

derm = ns["derm"]
cardio = ns["cardio"]

# Move the 3 misplaced cardio businesses out of derm and into cardio, in rank order
misplaced = derm["businesses"][-3:]
assert [b["name"] for b in misplaced] == [
    "Lovelace Medical Center",
    "Dr. Michael Adjei-Poku, MD",
    "Dr. Mark Bieniarz, MD, FACC, FSCAI",
], [b["name"] for b in misplaced]
derm["businesses"] = derm["businesses"][:-3]
cardio["businesses"].extend(misplaced)

cardio["businesses"].extend([
    {
        "name": "Presbyterian Heart Group",
        "article": """<p>Presbyterian Heart Group is the main cardiology practice inside Presbyterian Healthcare Services, with offices on Cedar Street in the southeast part of downtown. It has 36 providers across 9 specialties. There is no Google rating or practice level review to quote, because its cardiologists are reviewed individually rather than as a group.</p><h3>What they offer</h3><p>Cardiology, interventional cardiology, electrophysiology, cardiothoracic surgery, and vascular medicine and surgery. That is the full range, from checkups to surgery, inside one of the biggest health systems in New Mexico. The office is open weekdays 8 to 5.</p><h3>Why you should consider them</h3><p>If you are already a Presbyterian patient, staying in the same system makes life easier. Your records, your referrals and your follow up care all stay in one place. And with 36 providers, you can usually find a specialist for your exact problem, and get seen without a long wait. The tradeoff is that you are choosing a system rather than one named doctor with public reviews.</p><h3>Why they are the best</h3><p>This practice ranks lower than the rated ones, and it should, because there is no public rating to judge it by. It still belongs on the list because of its size and its place in the Presbyterian system. For patients who want an integrated team with surgeons and specialists under one roof, it is the biggest cardiology group of its kind in Albuquerque.</p>""",
    },
    {
        "name": "Presbyterian Hospital",
        "article": """<p>Presbyterian Hospital on Central Avenue is one of the two big hospital systems in Albuquerque. It holds 2.8 stars across 853 Google reviews, which is low, and this article will not hide that. At the same time, its heart care has been named High Performing in heart attack and heart failure by US News. Both facts matter.</p><h3>What they offer</h3><p>Cardiology, heart attack care, heart failure care, emergency care and cardiothoracic surgery. It is a full hospital with a cardiac program, open around the clock, and it handles emergencies as well as planned care.</p><h3>Why you should consider them</h3><p>The reviews that praise the hospital praise the people. One patient said it is modern, clean, and has very professional and caring staff, and that her mother got great care there during an emergency procedure. Others praised the professionalism in patient care and the great nursing staff. But the low overall rating means many patients had bad experiences too, often around waits and communication rather than the medical care itself.</p><h3>Why they are the best</h3><p>Presbyterian Hospital is on this list because its cardiac care, judged on its own, is strong. US News calls it High Performing for heart attack and heart failure care, and that is a serious measure. The hospital wide rating is low, and you should know that before you go. But if you need heart attack or heart failure care, the cardiac team here is rated among the best in the region.</p>""",
    },
    {
        "name": "UNM Hospital — UNM Heart & Vascular Center",
        "article": """<p>UNM Hospital is the academic medical center for New Mexico, on Lomas Boulevard. Its Heart and Vascular Center holds 2.7 stars across 951 Google reviews, the lowest rating on this list. That number needs context, because academic hospitals treat the hardest cases, and they do it while training the next generation of doctors.</p><h3>What they offer</h3><p>Cardiology, a heart failure clinic, cardiac catheterization, cardiac rehabilitation, echocardiography and vascular care. As the teaching hospital for the University of New Mexico, it handles complex and unusual heart problems that smaller hospitals send its way. The office is open weekdays 8 to 5.</p><h3>Why you should consider them</h3><p>The reviews are mixed, in a familiar pattern. Many praise dedicated, compassionate staff in critical situations. Others report long waits and poor communication. That is common at big academic hospitals, where the care can be excellent and the experience can still frustrate you. If your case is straightforward, a smaller practice may suit you better. If it is complex, this is where the experts are.</p><h3>Why they are the best</h3><p>UNM Hospital is the best place in New Mexico for the hardest heart problems. Academic centers see the cases nobody else wants, they run the research, and they train the specialists. The Google rating reflects the experience of a huge, busy public hospital, not the quality of the cardiac expertise. For complex heart and vascular care, there is no better address in the state.</p>""",
    },
])

out = [derm, cardio]
with open("/home/hatch/workspace/thebestalbuquerque/data/articles-batch-b.json", "w") as f:
    json.dump(out, f, indent=2, ensure_ascii=False)

print("derm businesses:", len(derm["businesses"]))
print("cardio businesses:", len(cardio["businesses"]))
print("wrote articles-batch-b.json")
