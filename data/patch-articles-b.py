import json

path = "/home/hatch/workspace/thebestalbuquerque/data/articles-batch-b.json"
data = json.load(open(path))


def patch(name, old, new):
    for kw in data:
        for b in kw["businesses"]:
            if b["name"] == name:
                assert old in b["article"], (name, old[:60])
                b["article"] = b["article"].replace(old, new, 1)
                return
    raise AssertionError("business not found: " + name)


# 1. Chang: 235 words -> expand
patch("Dr. Michael Chang, MD (UNM Health Dermatology)",
      "The office is open weekdays 8 to 5.",
      "The office is open weekdays 8 to 5. Being part of UNM Health also means your care connects with a larger medical center, so if a skin problem turns out to need more than dermatology, the referral stays in the same system.")

# 2. New Mexico Heart Institute: 214 words -> expand
patch("New Mexico Heart Institute / Lovelace Medical Group",
      "which is unusual, so check the hours before you go.",
      "which is unusual, so check the hours before you go. The practice is easy to reach from downtown and the northeast heights, and the Elm Street location puts it close to the Heart Hospital of New Mexico, which matters if your care ever needs hospital level treatment. You are not dealing with a small office that has to send you elsewhere for the serious stuff.")

# 3. Heart Hospital of New Mexico: 240 words -> expand
patch("Heart Hospital of New Mexico at Lovelace Medical Center",
      "If you need hospital level heart care, this is the best rated place to get it in Albuquerque.",
      "If you need hospital level heart care, this is the best rated place to get it in Albuquerque. And because every bed and every team in the building is focused on the heart, you are not competing for attention with other kinds of patients.")

# 4. Lovelace Westside Hospital: 206 words -> expand
patch("Lovelace Westside Hospital",
      "It is a full community hospital with a real cardiology program, so west side patients do not have to cross town for heart care.",
      "It is a full community hospital with a real cardiology program, so west side patients do not have to cross town for heart care. The hospital also has an emergency department, so if chest pain or a heart scare sends you to the hospital at night, the cardiac team is already in the building. That matters more than most people think until they need it.")

# 5. Lovelace Medical Center: 248 words -> expand
patch("Lovelace Medical Center",
      "For serious heart care downtown, it remains one of the main options in Albuquerque.",
      "For serious heart care downtown, it remains one of the main options in Albuquerque. It is the hospital most Albuquerque families already know, and its cardiac program is the reason many of them stay with Lovelace.")

# 6. Adjei-Poku: 246 words -> expand, and drop the hyphen from the surname in article prose
patch("Dr. Michael Adjei-Poku, MD",
      "Dr. Michael Adjei-Poku is a cardiologist at the New Mexico Heart Institute on Elm Street.",
      "Dr. Michael Adjei Poku is a cardiologist at the New Mexico Heart Institute on Elm Street.")
patch("Dr. Michael Adjei-Poku, MD",
      "and even caught a problem she was not seeing him for.",
      "and even caught a problem she was not seeing him for. He practices at the New Mexico Heart Institute, so if your care needs tests or procedures, the rest of the team is right there.")

# 7. Bieniarz: 210 words -> expand
patch("Dr. Mark Bieniarz, MD, FACC, FSCAI",
      "If you need a stent or a procedure to open a blocked artery, this is the kind of specialist you want.",
      "If you need a stent or a procedure to open a blocked artery, this is the kind of specialist you want. He also oversees cardiac rehabilitation, which helps patients rebuild strength safely after a procedure. That matters, because a stent fixes an artery, but it does not rebuild your fitness on its own.")
patch("Dr. Mark Bieniarz, MD, FACC, FSCAI",
      "For procedures, he is one of the best names in town.",
      "For procedures, he is one of the best names in town. Patients who need a procedure want a doctor with steady hands and a clear plan, and that is what his record shows.")

# 8. Presbyterian Heart Group: 233 words -> expand
patch("Presbyterian Heart Group",
      "The tradeoff is that you are choosing a system rather than one named doctor with public reviews.",
      "The tradeoff is that you are choosing a system rather than one named doctor with public reviews. The group is open weekdays 8 to 5, and being part of Presbyterian means your primary care doctor, your cardiologist and your hospital records can all talk to each other.")

# 9. Presbyterian Hospital: 245 words -> expand
patch("Presbyterian Hospital",
      "But if you need heart attack or heart failure care, the cardiac team here is rated among the best in the region.",
      "But if you need heart attack or heart failure care, the cardiac team here is rated among the best in the region. It is also one of the easiest hospitals in town to reach, right on Central Avenue, with emergency care open around the clock.")

# 10. UNM Hospital: 239 words -> expand
patch("UNM Hospital — UNM Heart & Vascular Center",
      "For complex heart and vascular care, there is no better address in the state.",
      "For complex heart and vascular care, there is no better address in the state. It is also where New Mexico trains its future heart doctors, which means the people treating you are teaching the next generation at the same time.")

with open(path, "w") as f:
    json.dump(data, f, indent=2, ensure_ascii=False)

print("patched and rewrote", path)
