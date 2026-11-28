import json


def art(intro, offer, consider, best):
    def paras(t):
        return "".join(f"<p>{p}</p>" for p in t.split("\n\n"))
    return (
        paras(intro)
        + "<h3>What they offer</h3>" + paras(offer)
        + "<h3>Why you should consider them</h3>" + paras(consider)
        + "<h3>Why they are the best</h3>" + paras(best)
    )


DATA = [
    {
        "keyword": "best chiropractor albuquerque",
        "slug": "best-chiropractor-albuquerque",
        "businesses": [
            {
                "name": "Edwards Chiropractic: Injury and Wellness",
                "article": art(
                    """Edwards Chiropractic sits on the west side of Albuquerque at 5300 Sequoia Rd NW, and it has earned a 4.9 star rating from 330 Google reviews. The practice is led by Dr. Alex, and the thing people mention most in reviews is how clearly she explains what she is doing and why. That matters when you are trusting someone with your spine, and it is a big reason this clinic lands at the top of the list.""",
                    """The clinic focuses on corrective care, not just quick relief. Chiropractic BioPhysics, or CBP, is the core of what they do, and it aims to improve posture and spinal alignment over time rather than only easing pain for a day. Alongside that they offer spinal adjustments and therapeutic laser therapy. They treat back and neck pain, headaches and migraines, sciatica, and whiplash from auto injuries. They also see pregnant patients and children, so the care covers the whole family.""",
                    """If you have been in a car accident or you have dealt with back pain for months, this is a practical choice. Reviewers say Dr. Alex is patient, the staff is thorough, and nobody feels rushed through the visit. One patient wrote that Dr. Alex is very patient and knowledgeable, with bedside manner that is top tier, and that she will definitely go back. Another said Dr. Alex explains everything she is doing and why, and that they have been feeling much better since starting care. That kind of communication is worth a lot when treatment takes several visits.""",
                    """The numbers back it up. A 4.9 star rating across 330 reviews is hard to earn in health care, and the reviews keep coming back to the same points: clear explanations, a kind team, and real results. Add in CBP corrective care and laser therapy, which many smaller clinics do not offer, and you get a practice that treats the cause instead of only the symptoms. That is why it ranks first.""",
                ),
            },
            {
                "name": "Anderson Family Chiropractic",
                "article": art(
                    """Anderson Family Chiropractic is a family practice on Montgomery Blvd NE, run by Drs. Travis and Taylor Anderson. It holds a perfect 5.0 star rating from 146 Google reviews, which is rare for any clinic. People come here for everything from a sore back to prenatal care, and the reviews read like notes from friends recommending a neighbor.""",
                    """The practice offers chiropractic adjustments for all ages, from kids to grandparents. They are Webster certified for prenatal chiropractic, which focuses on comfort and balance during pregnancy, and they also offer pediatric chiropractic. Muscle therapy is part of the visit too, including scraping and cupping, plus intersegmental traction and cranial adjustments. It is a full menu for a family that wants one place for everyone.""",
                    """The Andersons are known for listening first. One reviewer said Travis cured her sciatica pain for the second time and called him personable and easy to work with. Another said they have seen Travis and Taylor for years, and the two always listen and actually address the issue instead of rushing through. If you are pregnant, have a child who needs care, or you simply want a chiropractor who remembers your name and your history, this is an easy place to try.""",
                    """A perfect 5.0 from 146 reviews says a lot, and it is backed by a clear focus. Prenatal and pediatric care done well is hard to find, and the Andersons built their name on it. Gentle adjustments, honest listening, and results that bring people back for years. That combination is why this small family clinic ranks second in the city.""",
                ),
            },
            {
                "name": "Body Balance Chiropractic",
                "article": art(
                    """Body Balance Chiropractic has been part of Albuquerque since 2001, and Dr. Alfred Swedberg has built a loyal following over the years. The practice holds a 5.0 star rating from 138 Google reviews. Patients describe quick visits, a doctor who listens, and pain that actually eases. It is the kind of place people keep coming back to for regular care.""",
                    """Dr. Swedberg uses several adjustment styles, including Diversified, Gonstead, Impulse IQ, and Torque Release, so care can be matched to what your body needs. He also does extremity adjustments for shoulders, knees, and other joints, not just the spine. Sports chiropractic is a specialty here, along with pulsed energy therapy, massage therapy, functional medicine, and digital X rays when a closer look is needed.""",
                    """This is a good fit if you play sports or you want steady maintenance care instead of waiting until pain gets bad. One reviewer said regular treatments are part of their physical maintenance and they always feel great afterwards. Another said the doctor listened to their concerns and the pain came down, with a quick in and out visit. If you like a no fuss appointment that still feels personal, this is worth a visit.""",
                    """Two decades in practice and a perfect 5.0 rating tell the story. The range of techniques means the doctor can adjust the approach instead of giving everyone the same treatment. Sports and extremity certifications add to that. For steady, skilled, straightforward chiropractic care, Body Balance earns its place near the top.""",
                ),
            },
            {
                "name": "Illumin8 Chiropractic - Westside",
                "article": art(
                    """Illumin8 Chiropractic Westside sits on Eagle Ranch Rd NW, and it has earned a 4.9 star rating from 124 Google reviews. The practice is led by Dr. Rod Justice, and the reviews that stand out most come from people who suffered with migraines. One patient said she had tried almost everything for two years and found relief within the first couple of visits. She wrote that she feels like she has her life back.""",
                    """The focus here is structural spinal restoration, which means looking at how the spine is shaped and working to correct it, not just easing pain for a day. They offer spinal adjustments, posture correction, migraine relief, and sciatica treatment. They also treat back and neck pain, offer pregnancy and pediatric chiropractic, help with sports injury recovery, and manage vertigo. It is a wide range, all built around finding the cause.""",
                    """If you spend long hours at a desk, this practice is worth a look. One reviewer who sits at a desk eight to ten hours a day said Dr. Rod takes the time to understand the underlying issues instead of rushing to a quick fix. Another said Dr. Rod quickly understood the problem and gave the treatment needed to relieve the pain. People who have tried other routes without luck often end up here.""",
                    """A 4.9 rating from 124 reviews, with migraine patients reporting real relief, puts Illumin8 near the top. The structural approach is different from a clinic that only chases symptoms. When patients say they got their life back after two years of pain, that is the kind of result that earns a high ranking.""",
                ),
            },
            {
                "name": "Blessing Chiropractic",
                "article": art(
                    """Blessing Chiropractic is on Osuna Rd NE, led by Dr. Lindsey Blessing. It holds a 4.9 star rating from 305 Google reviews, one of the largest review counts on this list. Patients describe gentle care, a doctor who truly listens, and a team that treats people with warmth. It is a calm place to go when you are in pain and feeling nervous about it.""",
                    """The clinic offers gentle chiropractic adjustments, which suit people who want care without forceful cracking. Cold laser therapy is available too, along with prenatal and postnatal care for new and expecting mothers. They also offer spinal rehabilitation, auto accident injury care, and manual therapy. The mix covers everyday back pain as well as recovery after a crash.""",
                    """This is a strong choice if you want a gentle touch or you are new to chiropractic. One reviewer wrote that after three weeks and five chiropractors, this was the place that finally fixed it, and she is finally out of pain. Another said Dr. Blessing takes the time to listen and it is obvious she really cares and knows what she is doing. That trust matters when you are handing your health to someone new.""",
                    """A 4.9 rating across 305 reviews is not luck. It comes from steady, gentle, careful work and from patients who keep recommending the clinic to friends. The prenatal and postnatal focus adds something many clinics skip. For gentle care that still gets results, Blessing earns its spot in the top five.""",
                ),
            },
            {
                "name": "ABQ Family Chiropractic",
                "article": art(
                    """ABQ Family Chiropractic is a family practice on Masthead St NE, led by Dr. Phil Uphold. It has a 4.9 star rating from 345 Google reviews. The clinic is known across the city for prenatal and pediatric care, and the reviews often mention a warm room, a doctor who teaches as he treats, and families who have come for years.""",
                    """The practice offers prenatal chiropractic for expecting mothers and pediatric chiropractic for kids, plus neurological focused care supported by INSiGHT neurological scans. Family wellness care is the heart of the practice, along with treatment for back and neck pain and headaches. The idea is simple: one place where the whole family can get care that fits each person.""",
                    """If your back has hurt for years, the reviews here are encouraging. One patient said she came in with little to no hope after years of pain, and now she can get up in the mornings without extreme pain. Another said they have gone for many years and Dr. Phil has done an amazing job with their adjustments. People who want a doctor who explains things and takes time with each visit will feel at home here.""",
                    """A 4.9 rating from 345 reviews makes this one of the most reviewed and best loved clinics in the city. The prenatal and pediatric focus sets it apart, and the neurological scans show a practice that measures progress instead of guessing. For family care that covers babies, mothers, and grandparents, this is hard to beat.""",
                ),
            },
            {
                "name": "Atchley Chiropractic",
                "article": art(
                    """Atchley Chiropractic has served Albuquerque since 1967, and it is still a family business. Drs. Lyman and Derek Atchley, father and son, run the practice on Pennsylvania Cir NE. It holds a 4.9 star rating from 384 Google reviews. Few clinics in the city can point to that kind of history, and the reviews show patients who have trusted the family for years.""",
                    """The clinic offers chiropractic care and spinal decompression, which helps people with disc problems and long term back pain. Wellness and recovery care is part of the picture too, along with hyperbaric oxygen therapy, sports chiropractic, and auto injury care. It is a broad practice, but decompression is the specialty that draws many patients in.""",
                    """This is a good pick if you feel nervous about seeing a chiropractor for the first time. One reviewer said she was hesitant to go, but once she stepped inside, all her worries were put at ease. Reviewers praise the father and son team for explaining treatment, personalizing care plans, and keeping visits quick and efficient. People also mention returning to sports after back injuries, which says a lot about the recovery care here.""",
                    """Serving the city since 1967 and holding a 4.9 rating from 384 reviews is a rare combination. The decompression specialty fills a real need, and the family feel keeps patients coming back. History, volume, and results all point the same way, which is why Atchley ranks among the best.""",
                ),
            },
            {
                "name": "Network Chiropractic of Albuquerque",
                "article": art(
                    """Network Chiropractic of Albuquerque is different from most clinics on this list, and that is the point. Led by Dr. Trey Stiles on Pennsylvania St NE, the practice uses a gentle method called NetworkSpinal, with no twisting or forceful cracking. It holds a 4.9 star rating from 160 Google reviews, and the reviews sound more like stories of personal change than notes about a sore back.""",
                    """The main service is NetworkSpinal chiropractic care, a light touch approach that works with the nervous system. They also offer Somato Respiratory Integration, known as SRI, plus BEMER therapy, AlchemE Mentor sessions, and Core Synchronism. The focus is on how the body holds tension and how breathing and gentle contact can help it let go. It is a calm, quiet style of care.""",
                    """This is worth trying if forceful adjustments are not for you, or if you have tried standard chiropractic and want something else. One reviewer said Dr. Trey is amazing and that after a few months she noticed a huge difference in her body, energy, and spirit. Another said the team creates space for healing and there is space and feeling in her body where there was not before. If that language speaks to you, this is your clinic.""",
                    """A 4.9 rating from 160 reviews for such a different approach is impressive. The practice does not try to be everything to everyone. It does one gentle method very well, and the patients who connect with it stay loyal. For people who want care that feels different, Network Chiropractic earns its place on this list.""",
                ),
            },
            {
                "name": "Albuquerque Neck & Back Pain Center",
                "article": art(
                    """Albuquerque Neck and Back Pain Center sits on University Blvd NE, close to the university area, and it is built for people who need help fast. It holds a 4.7 star rating from 125 reviews. Patients talk about getting in the same week they call, being seen on time, and walking out feeling better. For a busy person with a sore neck or a bad back, that counts for a lot.""",
                    """The center offers spinal manipulation, X rays taken in the office, and physical therapy modalities alongside adjustments. Auto injury care is a big part of the work, including whiplash and neck and back pain treatment after a crash. Having X rays and therapy in the same place means fewer trips and a clearer picture of what is going on.""",
                    """If your migraines have become a regular problem, the reviews here are worth reading. One patient said her migraines have stayed much more manageable since she started coming, and that Dr. Vawtner keeps her moving. Another said she has not had this much pain free time in years and credited Dr. Denbigh for his expertise and caring advice. The sessions are thorough too, with massage of tight muscles and stretching exercises to do at home.""",
                    """A 4.7 rating from 125 reviews, with patients reporting long pain free stretches, puts this center in the top ten. It is not flashy. It is practical, on time, and thorough, and it gets people in when they need it. For straightforward neck and back care near the university, it is a solid pick.""",
                ),
            },
            {
                "name": "CareMore Chiropractic Centers - South Valley",
                "article": art(
                    """CareMore Chiropractic Centers South Valley is on Bridge Blvd SW, serving the South Valley with a 4.9 star rating from 113 Google reviews. Drs. Vanderloop and Reza Hatami lead the care here, and the reviews keep coming back to one thing: the doctors explain every treatment completely before they do it. Patients say that honesty builds trust fast.""",
                    """The clinic treats back and neck pain, auto accident injuries, and chronic pain that has lingered for months. Physical therapy and rehabilitation are part of the care, along with massage therapy, trigger point treatment, and nutritional counseling. It is a broad mix, so a patient can get adjusted, do rehab exercises, and get a massage without going to three different places.""",
                    """This is a good fit if you have dealt with back or neck trouble for a long time and you want someone to walk you through the plan. One reviewer said Dr. Vanderloop did wonders for back and neck issues that had bothered him for the past year. Another said Dr. Hatami is the best and explains completely all treatments being done. A third said Dr. Vanderloop is the only person she trusts to help with her back issues. That kind of loyalty is earned one visit at a time.""",
                    """A 4.9 rating from 113 reviews, with clear explanations and lasting relief, earns CareMore its spot on this list. The South Valley location matters too, because good chiropractic care should be close to home. Thorough doctors, a wide range of rehab services, and patients who trust them with their backs. That is a strong combination.""",
                ),
            },
        ],
    },
    {
        "keyword": "best eye doctor in albuquerque",
        "slug": "best-eye-doctor-in-albuquerque",
        "businesses": [
            {
                "name": "Giron Family Vision Gallery",
                "article": art(
                    """Giron Family Vision Gallery is on Menaul Blvd NE, and Dr. Jessica Giron leads the practice. It holds a 4.9 star rating from 188 reviews. The word that comes up most in reviews is explanation. Patients say Dr. Giron takes the time to explain each test and what the results mean, and the staff gets the same praise for being awesome and helpful.""",
                    """The practice offers comprehensive eye exams, along with glasses and contact lens fittings. They also do diabetic eye exams, which matter a lot for people managing diabetes, and red eye exams and treatment for sudden irritation or infection. It is a focused menu that covers the everyday eye care most families need.""",
                    """If you have ever left an eye exam feeling confused about your own eyes, this is a good place to try. One reviewer wrote that she appreciates how Dr. Giron takes the time to explain the purpose of certain tests and the results, and that the staff was awesome and very helpful. An eye exam should leave you understanding your vision better than when you walked in, and that is clearly the standard here.""",
                    """A 4.9 rating from 188 reviews, built on clear explanations and a friendly team, puts Giron at the top of this list. Good eye care is partly about the equipment and partly about the conversation. Dr. Giron does both well, and patients notice. And when an eye doctor explains things in plain language, patients come back year after year.""",
                ),
            },
            {
                "name": "Albuquerque Vision Care and Advanced Eyewear",
                "article": art(
                    """Albuquerque Vision Care and Advanced Eyewear sits on Wyoming Blvd NE, led by Dr. Steven Berry. It holds a 4.9 star rating from 819 Google reviews, the largest review volume among the top optometry practices in the city. That many reviews at that rating means a lot of people walked out happy, and the comments keep pointing to the same thing: a thorough exam from a doctor who listens.""",
                    """The practice offers comprehensive eye exams, emergency eye care for sudden problems, and eyewear including advanced eyewear options. The emergency care matters, because eye trouble rarely waits for a convenient time. Having the exam and the glasses under one roof keeps things simple too.""",
                    """One reviewer said she had the most comprehensive eye exam she has ever had, with a welcoming and friendly team, and that she would highly recommend Dr. Berry. Another said Dr. Berry is by far the best eye doctor she has ever seen, because he actually cares and takes the time to listen to all of her concerns. If you want an exam that does not feel rushed, this is a strong choice.""",
                    """A 4.9 rating from 819 reviews is the biggest vote of confidence on this list. Volume like that, kept at a high rating over years, is hard to fake. Dr. Berry and his team earn it one careful exam at a time, which is why this practice ranks second. If you want the exam done right the first time, this is the place to book.""",
                ),
            },
            {
                "name": "Taylor Family Eyecare",
                "article": art(
                    """Taylor Family Eyecare is on Golf Course Rd NW, on the west side, and it holds a 4.9 star rating from 130 reviews. It is also one of the few practices here open on Saturday morning, which helps families who cannot get away during the week. The reviews describe a joyful staff and a doctor who explains things extremely well.""",
                    """The practice offers comprehensive eye exams and contact lens fittings, plus dry eye treatment for people whose eyes feel gritty or tired. They also offer myopia control, which can help slow worsening eyesight in kids, and they coordinate LASIK care with surgeons. Diabetic eye care rounds out the list, so the practice covers both routine visits and ongoing conditions.""",
                    """If your child needs glasses or your own eyes have been getting worse each year, this is worth a visit. One reviewer said Dr. Taylor was really nice and explained things extremely well, and that the staff are very friendly and joyful all the time. Another theme in the reviews is the smiling team and the unhurried feel of the visit. Eye care for kids works best when the child feels at ease, and that seems to happen here.""",
                    """A 4.9 rating from 130 reviews, with a real strength in kids eye care and dry eye treatment, earns Taylor its place in the top three. The Saturday hours are a practical bonus. For a family eye doctor who explains things well and treats kids with patience, this is an easy recommendation.""",
                ),
            },
            {
                "name": "Casey Optical Too LLC",
                "article": art(
                    """Casey Optical Too is a locally owned optical shop on Menaul Blvd NE, and it holds a 4.5 star rating from 346 Google reviews. It also carries a BBB rating of A plus. The thing people praise most is speed. Exams and glasses fitted within an hour, same day glasses, and emergency care when something goes wrong with your eyes. That is the kind of service a local shop can offer when the owner is in the building.""",
                    """The shop offers comprehensive eye exams, glasses, and contact lenses, plus emergency eye care and pediatric eye exams for kids. Dry eye treatment is available too. It is a full optical service, from the exam chair to the frames on the wall, all in one place.""",
                    """If you need glasses fast, this is the place to call. One new patient said she was very impressed, found the location easily, did not wait long, and had her exam done and glasses fitted within an hour. Another reviewer praised how the team took care of her elderly friend with kindness, respect, and patience. Reviewers also mention prompt emergency care, including help with metal in the eye. Kind staff and fast service is a good mix.""",
                    """A 4.5 rating from 346 reviews, an A plus BBB rating, and same day glasses put Casey Optical Too in the top five. It is not the highest rating on this list, but the review volume is large and the praise is consistent. For a local shop that gets you in, seen, and fitted quickly, it earns its spot.""",
                ),
            },
            {
                "name": "Viking Vision / Dennis B. Kehoe, OD",
                "article": art(
                    """Viking Vision is on Montgomery Blvd NE, led by Dr. Dennis Kehoe, who has practised comprehensive eye care since 1985. That is forty years of looking after eyes in Albuquerque. The practice holds a 4.8 star rating from 642 reviews, and the comments read like letters from people who finally found their eye doctor.""",
                    """The practice offers comprehensive eye exams, glasses, and contact lenses, plus eye disease care including glaucoma, macular degeneration, and diabetic retinopathy. That last part matters, because many optical shops only handle glasses. Here, ongoing eye disease gets watched and managed by the same doctor who does your exam.""",
                    """One reviewer called it the best experience she has ever had getting glasses, and said the staff is top notch, both knowledgeable and friendly, and the doctor is amazing. Another visited for some fairly specific eyewear and said the staff including Dr. Kehoe were great. If you need something beyond a standard pair of glasses, or you have an eye condition that needs steady attention, this is a practice that can handle it.""",
                    """A 4.8 rating from 642 reviews, built over decades of practice since 1985, speaks for itself. Experience like that is hard to replace, and patients clearly value it. For thorough eye care from a doctor who has seen it all, Viking Vision belongs in the top five. The review count alone shows how many people trust this practice with their eyes, and the rating shows they keep earning that trust.""",
                ),
            },
            {
                "name": "Precision Eye Center",
                "article": art(
                    """Precision Eye Center is on Alameda Blvd NE, led by Dr. Robert Lavoie. It holds a 4.7 star rating from 599 Google reviews. The practice says it provides family eye care for ages 2 to 102, and the reviews show patients who have stayed loyal for the better part of a decade. That kind of loyalty usually means the care feels personal, not rushed.""",
                    """The center offers comprehensive eye care, eye exams, glasses, and contact lenses including specialty contact lenses for hard to fit eyes. Dry eye treatment is available, along with pediatric eye care for kids, and they coordinate LASIK care with surgeons for patients who want laser vision correction. It is a full service practice for the whole family.""",
                    """One reviewer said the experience is great as always, and called Dr. LaVoie and his staff the best, efficient, professional, friendly, and so knowledgeable. Another said Dr. L is awesome to work with and has kept him a loyal patient for the greater part of a decade. If you want one eye doctor for your kids, yourself, and your parents, this is a practical choice.""",
                    """A 4.7 rating from 599 reviews, with care from age 2 to 102 and specialty lenses on offer, puts Precision in the top ten. The loyal patients say it best. When people stay with the same eye doctor for ten years, the practice is doing something right. That is the kind of steady, reliable care a family can count on for years.""",
                ),
            },
            {
                "name": "ABQ Eye Care, PC",
                "article": art(
                    """ABQ Eye Care is a family practice on Wyoming Blvd NE, led by Dr. Mamie Chan, and it has served New Mexico for over 65 years. That history alone sets it apart. It holds a 4.7 star rating from 222 Google reviews, and the reviews describe thorough exams, an efficient and friendly staff, and a doctor who takes her time.""",
                    """The practice offers comprehensive eye exams, contact lens fittings, and prescription eyewear. Vision therapy is available for patients who need it, along with emergency eye care and pediatric eye care for children. It is a complete family practice, from a child's first pair of glasses to an urgent visit when something goes wrong.""",
                    """If you ever need an eye doctor in a hurry, this is a good number to keep. One reviewer said she got a same day appointment for her emergency, and Dr. Chan's exam was thorough and reassuring. Another said Dr. Chan is very thorough when checking all aspects of eye health and her staff is efficient and friendly. Quick access plus a careful exam is a rare mix.""",
                    """A 4.7 rating from 222 reviews, backed by more than 65 years serving New Mexico families, earns ABQ Eye Care its place on this list. Long history, a careful doctor, and same day help in an emergency. That is the kind of practice people recommend to their neighbors. It is rare for a practice to keep that level of trust for so long, and the reviews show it is still earning it today.""",
                ),
            },
            {
                "name": "Lovato Eyecare",
                "article": art(
                    """Lovato Eyecare is on San Antonio Dr NE, led by Dr. Alfred Lovato Jr, a board certified ophthalmologist. That means this is a medical and surgical eye practice, not just an optical shop. It holds a 4.6 star rating from 596 Google reviews, and patients describe a pleasant, professional team that runs an efficient routine without making anyone feel rushed.""",
                    """The practice offers LASIK and laser vision correction, cataract surgery, and comprehensive eye care. Both ophthalmology and optometry are available under one roof, along with optical and contact lens services and care for glaucoma and diabetic eye disease. If your eyes need more than glasses, this is the kind of practice that can handle it.""",
                    """One reviewer said the staff is very pleasant and professional to work with, and that while they are very efficient and have a routine, they make time to answer questions and do not make anyone feel rushed. That balance matters, especially when you are thinking about surgery like LASIK or cataract removal. You want a team that is organized and still willing to talk.""",
                    """A 4.6 rating from 596 reviews, led by a board certified ophthalmologist, puts Lovato in the top ten. The range is the selling point: routine exams, laser correction, cataract surgery, and ongoing disease care in one place. For eyes that need medical attention as well as glasses, this is a strong choice. The mix of routine care and surgery in one place saves patients time and worry, and the reviews show the team handles both well.""",
                ),
            },
            {
                "name": "LasikPlus",
                "article": art(
                    """LasikPlus is on Jefferson St NE, and it is the only LASIK focused center on this list. It holds a perfect 5.0 star rating from 348 reviews. It is also open on Saturday, which is unusual for a laser center and handy for people who work weekdays. Dr. Alfred Lovato Jr is among its surgeons, so the medical side is in experienced hands.""",
                    """The center offers LASIK laser vision correction and PRK laser vision correction, the two main forms of laser eye surgery. That focus is the point. The team does these procedures all day, every day, instead of fitting them around general eye exams. Consultations walk you through whether you are a candidate and what to expect.""",
                    """One reviewer said her first consultation was with David, and he was awesome, kind, and informative. Another said she is extremely satisfied with her LASIK experience, and that from the moment she walked in, the front desk ladies were friendly, welcoming, and helpful. Laser eye surgery is a big decision, and a team that explains things clearly makes it feel manageable.""",
                    """A perfect 5.0 rating from 348 reviews for a surgery center is remarkable. People do not hand out five stars lightly after laser eye surgery. The Saturday hours, the long weekday hours starting at 6 in the morning, and a focused team all add up. For LASIK in Albuquerque, LasikPlus earns its high ranking. For anyone thinking about laser vision correction, a focused team with a perfect rating is a reassuring place to start.""",
                ),
            },
            {
                "name": "Eye Associates of New Mexico - Promenade",
                "article": art(
                    """Eye Associates of New Mexico Promenade is on Eubank Blvd NE, and it is one of the largest eye care providers in the country. The practice was founded in 1976, so it has nearly fifty years of history in New Mexico. It holds a 4.8 star rating from 1,733 Google reviews, the largest review count of any eye doctor on this list.""",
                    """The practice offers comprehensive eye care, LASIK, and cataract surgery, with multiple doctors on staff. Online booking makes it easy to get an appointment, and the optical shop means you can pick up glasses in the same visit. The size of the practice is a practical advantage: more doctors, more appointment times, and more services under one roof.""",
                    """One reviewer said the staff was extremely helpful and friendly, with a professional, clean atmosphere, and that she was well informed during her visit. Another said every time she has gone, she has received courteous, friendly, professional, competent, timely, and kind service. Big practices can feel cold, but the reviews here describe the opposite.""",
                    """A 4.8 rating from 1,733 reviews is the strongest signal on this list. That many patients, over nearly fifty years, rating their care that highly is not an accident. Size, history, and consistent service all come together here, which is why Eye Associates closes out the top ten. With online booking and several doctors to choose from, getting an appointment is easy too, which matters when life gets busy.""",
                ),
            },
        ],
    },
]

with open("/home/hatch/workspace/thebestalbuquerque/data/articles-batch-d.json", "w") as f:
    json.dump(DATA, f, indent=2, ensure_ascii=True)

print("wrote", sum(len(k["businesses"]) for k in DATA), "articles")
