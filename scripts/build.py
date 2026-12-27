#!/usr/bin/env python3
"""Build the static site for thebestalbuquerque.com into public/.

Reads data/batch-a.json .. batch-j.json (researched JSON, never modified)
and data/articles-batch-*.json (per business articles), and generates:
homepage, one page per keyword, category hub pages, essential pages,
assets/style.css and assets/search.js. Run: python3 scripts/build.py
"""
import json
import math
import re
import sys
import html as htmlmod
from datetime import date, datetime
from pathlib import Path
import hashlib

try:
    from zoneinfo import ZoneInfo
    _BUILD_TODAY = datetime.now(ZoneInfo("Asia/Karachi")).date()
except Exception:
    _BUILD_TODAY = date.today()
BUILD_DATE_STR = _BUILD_TODAY.strftime("%B %d, %Y").replace(" 0", " ")

ROOT = Path(__file__).resolve().parent.parent
DATA_DIR = ROOT / "data"
OUT = ROOT / "public"
BATCHES = ["batch-%s" % c for c in "abcdefghijklmnopqrstuvwxyz"] + ["batch-aa", "batch-ab", "batch-ac", "batch-ad", "batch-ae", "batch-af", "batch-ag", "batch-ah", "batch-ai", "batch-aj", "batch-ak", "batch-al", "batch-am", "batch-an", "batch-ao", "batch-ap", "batch-aq", "batch-ar", "batch-as", "batch-at", "batch-au", "batch-av", "batch-aw", "batch-ax", "batch-ay", "batch-az", "batch-ba", "batch-bb", "batch-bc", "batch-bd", "batch-be", "batch-bf", "batch-bg", "batch-bh", "batch-bi", "batch-bj", "batch-bk", "batch-bl", "batch-bm", "batch-bn", "batch-bo", "batch-bp", "batch-bq", "batch-br", "batch-bs", "batch-bt", "batch-bu", "batch-bv", "batch-bw", "batch-bx", "batch-by", "batch-bz", "batch-ca", "batch-cb", "batch-cc", "batch-cd", "batch-ce", "batch-cf", "batch-cg", "batch-ch", "batch-ci", "batch-cj", "batch-ck", "batch-cl", "batch-cm", "batch-cn", "batch-co", "batch-cp", "batch-cq", "batch-cr", "batch-cs", "batch-ct", "batch-cu", "batch-cv", "batch-cw", "batch-cx", "batch-cy", "batch-cz", "batch-da", "batch-db", "batch-dc", "batch-dd", "batch-de", "batch-df", "batch-dg", "batch-dh", "batch-di", "batch-dj", "batch-dk", "batch-dl", "batch-dn", "batch-do", "batch-dp", "batch-dq", "batch-dr", "batch-ds-a", "batch-ds-b", "batch-dt", "batch-du", "batch-dv-a", "batch-dv-b", "batch-dw", "batch-dx-a"]
SITE_NAME = "The Best Albuquerque"
DOMAIN = "https://thebestalbuquerque.com"
UPDATED = "November 2026"
CONTACT_EMAIL = "meetdjhammu@gmail.com"
# Hero photo: Hotel Chaco, resized to 1600px and hosted on R2. It used to be
# a 1 MB 3840px hotlink from the hotel's own site, the homepage's slowest
# element (mobile LCP 9.9s in PageSpeed). Now 217 KB on R2, preloaded.
HERO_PHOTO = "https://pub-dc669bd1e6bf4574818b6df3ec05b0b1.r2.dev/hero-hotel-chaco.jpg"
HERO_PHOTO_WIDTH = 1600
HERO_PHOTO_HEIGHT = 1070

CATEGORIES = [
    {"slug": "cars-and-dealerships", "name": "Cars and Dealerships",
     "tag": "Find a car you can trust",
     "desc": ("Buying a car is stressful enough. These are the Albuquerque "
              "dealerships customers actually trust, ranked by real reviews."),
     "keywords": ["best used car dealerships albuquerque reviews",
                  "best ford dealerships albuquerque reviews",
                  "best car rental albuquerque airport",
                  "best car wash in albuquerque",
                  "best car dealerships albuquerque",
                  "best auto repair shops in albuquerque",
                  "best car detailing in albuquerque"]},
    {"slug": "trucks-and-commercial-vehicles", "name": "Trucks and Commercial Vehicles",
     "tag": "Rigs, work trucks and the shops that keep them running",
     "desc": ("Work trucks, box trucks and heavy duty rigs. The dealers and "
              "service shops Albuquerque businesses rely on every day."),
     "keywords": ["best commercial truck dealerships albuquerque",
                  "best commercial vehicle dealerships albuquerque",
                  "best used truck dealerships albuquerque",
                  "best truck repair in albuquerque"]},
    {"slug": "doctors-and-health", "name": "Doctors and Health",
     "tag": "Care you can feel good about",
     "desc": ("Doctors, dentists and specialists, ranked by what patients "
              "say. Finding good care should not feel like a gamble."),
     "keywords": ["best dermatologist in albuquerque",
                  "best cardiologist in albuquerque nm",
                  "best dentist albuquerque",
                  "best chiropractor albuquerque",
                  "best eye doctor in albuquerque",
                  "best orthopedic doctors in albuquerque",
                  "best audiologists in albuquerque nm",
                  "best gynecologist in albuquerque",
                  "best podiatrist in albuquerque",
                  "best neurologist in albuquerque",
                  "best bariatric surgeons in albuquerque",
                  "best cataract surgeon in albuquerque",
                  "best breast augmentation surgeons in albuquerque",
                  "best breast surgeon in albuquerque",
                  "best colon and rectal surgeons in albuquerque",
                  "best cosmetic dentist albuquerque",
                  "best dental implant surgeon albuquerque",
                  "best dermatologist in albuquerque for acne",
                  "best dentist albuquerque 87111",
                  "best doctors for osteoporosis in albuquerque",
                  "best doctors in albuquerque",
                  "best ent doctors in albuquerque",
                  "best facial plastic surgeon in albuquerque",
                  "best family dentist albuquerque",
                  "best family doctors in albuquerque",
                  "best general surgeons in albuquerque",
                  "best hand surgeon in albuquerque",
                  "best hip replacement surgeons in albuquerque",
                  "best infectious disease doctors in albuquerque",
                  "best internal medicine doctors in albuquerque",
                  "best kids dentist in albuquerque",
                  "best lasik surgeon in albuquerque",
                  "best oral surgeons in albuquerque",
                  "best orthopedic hand surgeons in albuquerque",
                  "best orthopedic surgeon in albuquerque",
                  "best pain medicine doctors in albuquerque",
                  "best plastic surgeon in albuquerque",
                  "best primary care doctors in albuquerque",
                  "best rhinoplasty surgeon in albuquerque",
                  "best sedation dentist albuquerque",
                  "best spine surgeon in albuquerque",
                  "best vascular surgeons in albuquerque",
                  "best ways to find heart doctors in albuquerque",
                  "best aba therapy provider in albuquerque",
                  "best acupuncture in albuquerque",
                  "best allergists in albuquerque",
                  "best assisted living in albuquerque",
                  "best cancer hospital in albuquerque",
                  "best rheumatologist in albuquerque",
                  "best marriage counselors in albuquerque",
                  "best clinical psychologists in albuquerque",
                  "best gastroenterologist in albuquerque",
                  "best heart hospital in albuquerque",
                  "best endocrinologist in albuquerque",
                  "best pulmonologist in albuquerque",
                  "best nursing homes in albuquerque",
                  "best urologist in albuquerque",
                  "best pediatrician in albuquerque",
                  "best urgent care in albuquerque",
                  "best physical rehab centers in albuquerque",
                  "best hospital in albuquerque",
                  "best ophthalmologist in albuquerque",
                  "best obgyn in albuquerque",
                  "best psychiatrist albuquerque",
                  "best therapist in albuquerque",
                  "best neuropsychologists in albuquerque",
                  "best orthodontist in albuquerque"]},
    {"slug": "home-services", "name": "Home Services",
     "tag": "Pros who show up and do it right",
     "desc": ("When something breaks at home, you want someone who shows up "
              "and does it right. These are the pros locals recommend most."),
     "keywords": ["best plumbers in albuquerque",
                  "best roofing albuquerque",
                  "best hotel pool in albuquerque",
                  "best storage units in albuquerque",
                  "best internet provider in albuquerque",
                  "best pest control albuquerque",
                  "best carpet cleaners in albuquerque",
                  "best solar companies in albuquerque",
                  "best dry cleaner in albuquerque",
                  "best hvac companies in albuquerque",
                  "best water damage restoration in albuquerque",
                  "best appliance repair albuquerque",
                  "best fence companies in albuquerque",
                  "best carpet cleaning in albuquerque"]},
    {"slug": "restaurants-and-hotels", "name": "Restaurants and Hotels",
     "tag": "Eat well, sleep well",
     "desc": ("From green chile breakfasts to date night dinners, and a good "
              "night's sleep after. The places Albuquerque keeps coming back to."),
     "keywords": ["best restaurants in albuquerque",
                  "best hotels in albuquerque",
                  "best tacos in albuquerque",
                  "best breakfast burrito albuquerque",
                  "best donuts in albuquerque",
                  "best happy hour albuquerque",
                  "best tamales in albuquerque",
                  "best coffee in albuquerque",
                  "best ice cream in albuquerque",
                  "best salads in albuquerque",
                  "best biscochitos in albuquerque",
                  "best dessert in albuquerque",
                  "best chicken fried steak in albuquerque",
                  "best cupcakes in albuquerque",
                  "best green chili cheeseburger in albuquerque",
                  "best gay bars in albuquerque",
                  "best gluten free albuquerque",
                  "best hotels in albuquerque for families",
                  "best nightclub in albuquerque",
                  "best places to eat in albuquerque",
                  "best steakhouse in albuquerque",
                  "best chicken wings albuquerque",
                  "best bars in albuquerque",
                  "best restaurants in old town albuquerque",
                  "best authentic mexican food in albuquerque",
                  "best mexican food in albuquerque",
                  "best sandwich in albuquerque",
                  "best fast food albuquerque",
                  "best seafood in albuquerque",
                  "best buffet in albuquerque",
                  "best food trucks in albuquerque",
                  "best pancakes in albuquerque",
                  "best downtown albuquerque restaurants",
                  "best menudo in albuquerque",
                  "best restaurants in albuquerque with a view",
                  "best cafe in albuquerque",
                  "best bbq in albuquerque",
                  "best coffee roasters in albuquerque",
                  "best ramen in albuquerque",
                  "best vietnamese in albuquerque",
                  "best new restaurants in albuquerque",
                  "best thai in albuquerque",
                  "best hamburger in albuquerque",
                  "best sunday brunch albuquerque",
                  "best diners albuquerque",
                  "best chinese food in albuquerque",
                  "best restaurants in albuquerque nob hill",
                  "best breakfast in albuquerque old town",
                  "best breweries in albuquerque",
                  "best bed and breakfast in albuquerque",
                  "best breakfast albuquerque",
                  "best italian restaurants albuquerque",
                  "best hotels in albuquerque old town",
                  "best mexican breakfast in albuquerque",
                  "best resorts albuquerque",
                  "best bakery albuquerque",
                  "best boba in albuquerque",
                  "best new mexican restaurants albuquerque",
                  "best pho in albuquerque",
                  "best hotels near albuquerque airport",
                  "best romantic restaurants albuquerque",
                  "best sushi in albuquerque",
                  "best asian food in albuquerque",
                  "best winery in albuquerque",
                  "best pizza albuquerque",
                  "best indian food in albuquerque",
                  "best rv parks in albuquerque",
                  "best burgers in albuquerque",
                  "best breweries with food in albuquerque",
                  "best brunch albuquerque",
                  "best street tacos in albuquerque",
                  "best local food in albuquerque"]},
    {"slug": "legal-services", "name": "Legal Services",
     "tag": "Lawyers with strong client reviews",
     "desc": ("When you need a lawyer, you need a good one. These firms have "
              "the strongest client reviews in the city."),
     "keywords": ["best lawyers in albuquerque",
                  "best motorcycle accident lawyer albuquerque",
                  "best slip and fall lawyer albuquerque",
                  "best employment lawyers in albuquerque",
                  "best disability lawyer in albuquerque",
                  "best truck accident lawyers albuquerque",
                  "best malpractice attorney in albuquerque",
                  "best immigration lawyer in albuquerque",
                  "best civil lawyers in albuquerque",
                  "best divorce attorney albuquerque"]},
    {"slug": "shopping-and-gifts", "name": "Shopping and Gifts",
     "tag": "Local shops, thoughtful gifts",
     "desc": ("Flowers and thoughtful gifts from local shops. Small "
              "businesses, real reviews, easy choices."),
     "keywords": ["best florist in albuquerque",
                 "best jewelry stores albuquerque",
                 "best thrift stores albuquerque",
                 "best mattress store in albuquerque",
                 "best adult stores in albuquerque",
                 "best shops in old town albuquerque",
                 "best pawn shop in albuquerque"]},
    {"slug": "beauty-and-wellness", "name": "Beauty and Wellness",
     "tag": "Look good, feel good",
     "desc": ("Salons, spas, barbers and wellness studios, ranked by what "
              "real customers say. The best places in Albuquerque to look and feel good."),
     "keywords": ["best asian massage albuquerque",
                  "best spa in albuquerque",
                  "best barber in albuquerque",
                  "best gyms in albuquerque",
                  "best massage therapist albuquerque",
                  "best tattoo artist in albuquerque",
                  "best microblading albuquerque",
                  "best pedicure in albuquerque",
                  "best hair salon albuquerque",
                  "best med spa in albuquerque",
                  "best massage albuquerque"]},
    {"slug": "education", "name": "Education",
     "tag": "Learn and grow in Albuquerque",
     "desc": ("Daycares, schools and learning centers in Albuquerque, ranked "
              "by what real parents and families say."),
     "keywords": ["best daycare in albuquerque",
                  "best cosmetology schools in albuquerque",
                  "best preschools in albuquerque"]},
    {"slug": "real-estate", "name": "Real Estate",
     "tag": "Find your place in Albuquerque",
     "desc": ("Real estate agents, agencies and apartment communities in "
              "Albuquerque, ranked by real client reviews. "
              "Find someone you can trust with your next move."),
     "keywords": ["best affordable apartments in albuquerque",
                  "best apartments albuquerque",
                  "best realtors albuquerque",
                  "best property management companies in albuquerque"]},
    {"slug": "events-and-entertainment", "name": "Events and Entertainment",
     "tag": "Get out and enjoy Albuquerque",
     "desc": ("Golf courses, venues and things to do around the city, ranked "
              "by real customer reviews."),
     "keywords": ["best public golf courses in albuquerque",
                  "best event venues in albuquerque",
                  "best movie theater albuquerque",
                  "best hot air balloon rides in albuquerque",
                  "best casino in albuquerque",
                  "best golf courses albuquerque"]},
    {"slug": "financial-services", "name": "Financial Services",
     "tag": "Banks and money, ranked by real reviews",
     "desc": ("Banks, credit unions and financial services in Albuquerque, "
              "ranked by what real customers say."),
     "keywords": ["best bank in albuquerque",
                  "best credit union in albuquerque"]},
    {"slug": "pets-and-animals", "name": "Pets and Animals",
     "tag": "Everything your pet needs",
     "desc": ("Pet stores, vets and groomers in Albuquerque, ranked by what "
              "local pet owners say."),
     "keywords": ["best pet stores in albuquerque",
                  "best dog boarding in albuquerque",
                  "best dog training albuquerque",
                  "best dog groomers in albuquerque",
                  "best vet in albuquerque"]},
    {"slug": "business-services", "name": "Business Services",
     "tag": "Help for your business",
     "desc": ("IT support, accountants and business services in Albuquerque, "
              "ranked by what local businesses say."),
     "keywords": ["best managed it services in albuquerque",
                  "best temp agencies in albuquerque",
                  "best seo services albuquerque",
                  "best movers albuquerque",
                  "best driving school albuquerque"]},
]

# Day 1 bank publish wiring (2026-12-26): DN+DO+DP+DQ+DR+first 2 DS = 50 pages.
# batch-ds-b.json holds the remaining 8 DS pages for Day 2; never wire batch-ds whole.
if not any(c["slug"] == "other-services" for c in CATEGORIES):
    CATEGORIES.append({"slug": "other-services", "name": "Other Services",
                       "tag": "More local services, ranked by real reviews",
                       "desc": "Other Albuquerque services ranked by what real customers say.",
                       "keywords": []})
_DAY1_WIRING = [
    ('best electricians albuquerque', 'home-services'),
    ('best handyman albuquerque', 'home-services'),
    ('best landscapers in albuquerque', 'home-services'),
    ('best tree services in albuquerque', 'home-services'),
    ('best yoga studios in albuquerque', 'beauty-and-wellness'),
    ('best bookstore in albuquerque', 'shopping-and-gifts'),
    ('best antique stores in albuquerque', 'shopping-and-gifts'),
    ('best bike shop in albuquerque', 'shopping-and-gifts'),
    ('best bankruptcy lawyer in albuquerque', 'legal-services'),
    ('best criminal defense lawyers in albuquerque', 'legal-services'),
    ('best tire shops in albuquerque', 'cars-and-dealerships'),
    ('best oil change in albuquerque', 'cars-and-dealerships'),
    ('best nephrologist in albuquerque', 'doctors-and-health'),
    ('best oncologist in albuquerque', 'doctors-and-health'),
    ('best periodontist albuquerque', 'doctors-and-health'),
    ('best pharmacy in albuquerque', 'doctors-and-health'),
    ('best physical therapy in albuquerque', 'doctors-and-health'),
    ('best estate attorney albuquerque', 'legal-services'),
    ('best dialysis centers in albuquerque', 'doctors-and-health'),
    ('best hospice care in albuquerque', 'doctors-and-health'),
    ('best imaging centers in albuquerque', 'doctors-and-health'),
    ('best sleep clinics in albuquerque', 'doctors-and-health'),
    ('best weight loss clinics in albuquerque', 'doctors-and-health'),
    ('best elder law attorneys in albuquerque', 'legal-services'),
    ('best house cleaners in albuquerque', 'home-services'),
    ('best garage door repair albuquerque', 'home-services'),
    ('best painters albuquerque', 'home-services'),
    ('best funeral homes in albuquerque', 'other-services'),
    ('best computer repair in albuquerque', 'business-services'),
    ('best locksmith in albuquerque', 'home-services'),
    ('best home inspectors in albuquerque', 'home-services'),
    ('best rated junk removal in albuquerque', 'home-services'),
    ('best window replacement companies albuquerque', 'home-services'),
    ('best flooring companies albuquerque', 'home-services'),
    ('best mortgage lenders in albuquerque', 'business-services'),
    ('best commercial cleaning companies albuquerque', 'business-services'),
    ('best concrete contractors albuquerque', 'home-services'),
    ('best foundation repair in albuquerque', 'home-services'),
    ('best stucco contractors albuquerque', 'home-services'),
    ('best bathroom remodelers in albuquerque', 'home-services'),
    ('best kitchen remodelers in albuquerque', 'home-services'),
    ('best countertop installers in albuquerque', 'home-services'),
    ('best air duct cleaning in albuquerque', 'home-services'),
    ('best insulation companies in albuquerque', 'home-services'),
    ('best deck builders in albuquerque', 'home-services'),
    ('best interior designers in albuquerque', 'home-services'),
    ('best pool builders in albuquerque', 'home-services'),
    ('best drywall contractors in albuquerque', 'home-services'),
    ('best boxing gyms in albuquerque', 'beauty-and-wellness'),
    ('best jiu jitsu albuquerque', 'beauty-and-wellness'),
]
for _kw, _hub in _DAY1_WIRING:
    next(c for c in CATEGORIES if c["slug"] == _hub)["keywords"].append(_kw)

# Day 2 bank publish wiring (2026-12-26): DS-b8+DT12+DU12+DV first 18 = 50 pages.
# batch-dv-b.json holds the remaining 7 DV pages for Day 3; never wire batch-dv whole.
_DAY2_WIRING = [
    ('best mma gyms in albuquerque', 'beauty-and-wellness'),
    ('best pilates in albuquerque', 'beauty-and-wellness'),
    ('best personal trainer in albuquerque', 'beauty-and-wellness'),
    ('best eyelash extensions albuquerque', 'beauty-and-wellness'),
    ('best brazilian wax albuquerque', 'beauty-and-wellness'),
    ('best tanning salons in albuquerque', 'beauty-and-wellness'),
    ('best animal shelters in albuquerque', 'pets-and-animals'),
    ('best pet sitters in albuquerque', 'pets-and-animals'),
    ('best grocery store in albuquerque', 'shopping-and-gifts'),
    ('best liquor store albuquerque', 'shopping-and-gifts'),
    ('best marijuana store albuquerque', 'shopping-and-gifts'),
    ('best gun stores in albuquerque', 'shopping-and-gifts'),
    ('best garden centers in albuquerque', 'shopping-and-gifts'),
    ('best sporting goods stores in albuquerque', 'shopping-and-gifts'),
    ('best bridal shop in albuquerque', 'shopping-and-gifts'),
    ('best comic book stores in albuquerque', 'shopping-and-gifts'),
    ('best wedding venues in albuquerque', 'events-and-entertainment'),
    ('best art galleries in albuquerque', 'events-and-entertainment'),
    ('best farmers markets in albuquerque', 'events-and-entertainment'),
    ('best photographers albuquerque', 'events-and-entertainment'),
    ('best car insurance albuquerque', 'financial-services'),
    ('best cpa in albuquerque', 'financial-services'),
    ('best home insurance albuquerque', 'financial-services'),
    ('best medicare insurance agents in albuquerque', 'financial-services'),
    ('best gold buyers in albuquerque', 'financial-services'),
    ('best check cashing in albuquerque', 'financial-services'),
    ('best print shops in albuquerque', 'business-services'),
    ('best sign companies in albuquerque', 'business-services'),
    ('best coworking spaces in albuquerque', 'business-services'),
    ('best equipment rental companies in albuquerque', 'business-services'),
    ('best security guard services in albuquerque', 'business-services'),
    ('best shredding services in albuquerque', 'business-services'),
    ('best hearing aids in albuquerque', 'doctors-and-health'),
    ('best home care albuquerque', 'doctors-and-health'),
    ('best iv therapy albuquerque', 'doctors-and-health'),
    ('best midwives in albuquerque', 'doctors-and-health'),
    ('best doulas in albuquerque', 'doctors-and-health'),
    ('best hypnotherapy in albuquerque', 'doctors-and-health'),
    ('best occupational therapists in albuquerque', 'doctors-and-health'),
    ('best speech therapists in albuquerque', 'doctors-and-health'),
    ('best rehabs in albuquerque', 'doctors-and-health'),
    ('best sports medicine specialists in albuquerque', 'doctors-and-health'),
    ('best hormone therapy clinics in albuquerque', 'doctors-and-health'),
    ("best men's health clinics in albuquerque", 'doctors-and-health'),
    ('best dentures in albuquerque', 'doctors-and-health'),
    ('best dental implants albuquerque', 'doctors-and-health'),
    ('best workers compensation lawyer albuquerque', 'legal-services'),
    ('best nursing home abuse lawyer albuquerque', 'legal-services'),
    ('best real estate lawyers in albuquerque', 'legal-services'),
    ('best tax attorneys in albuquerque', 'legal-services'),
]
for _kw, _hub in _DAY2_WIRING:
    next(c for c in CATEGORIES if c["slug"] == _hub)["keywords"].append(_kw)

# Day 3 bank publish wiring (2026-12-28): DV-b7+DW24+DX first 19 = 50 pages.
# batch-dx-b.json holds remaining 5 DX pages for Day 4; never wire batch-dx whole.
# Slug typos fixed before wiring: physician assistants, best auto glass.
_DAY3_WIRING = [
    ('best adoption lawyers in albuquerque', 'legal-services'),
    ('best business lawyers in albuquerque', 'legal-services'),
    ('best civil rights lawyers in albuquerque', 'legal-services'),
    ('best landlord tenant lawyers in albuquerque', 'legal-services'),
    ('best mediation services in albuquerque', 'legal-services'),
    ('best private investigators in albuquerque', 'legal-services'),
    ('best physician assistants in albuquerque', 'doctors-and-health'),
    ('best auto body shop albuquerque', 'cars-and-dealerships'),
    ('best auto paint shop albuquerque', 'cars-and-dealerships'),
    ('best auto parts stores in albuquerque', 'cars-and-dealerships'),
    ('best brake repair albuquerque', 'cars-and-dealerships'),
    ('best car audio shops in albuquerque', 'cars-and-dealerships'),
    ('best car wrap shop albuquerque', 'cars-and-dealerships'),
    ('best fleet services in albuquerque', 'trucks-and-commercial-vehicles'),
    ('best heavy equipment rental in albuquerque', 'trucks-and-commercial-vehicles'),
    ('best heavy equipment repair in albuquerque', 'trucks-and-commercial-vehicles'),
    ('best junkyards in albuquerque', 'cars-and-dealerships'),
    ('best mobile mechanic albuquerque', 'cars-and-dealerships'),
    ('best motorcycle dealers in albuquerque', 'cars-and-dealerships'),
    ('best motorcycle repair in albuquerque', 'cars-and-dealerships'),
    ('best muffler shop albuquerque', 'cars-and-dealerships'),
    ('best paintless dent repair in albuquerque', 'cars-and-dealerships'),
    ('best rv dealers in albuquerque', 'trucks-and-commercial-vehicles'),
    ('best rv repair albuquerque', 'cars-and-dealerships'),
    ('best tint shop in albuquerque', 'cars-and-dealerships'),
    ('best towing service albuquerque', 'cars-and-dealerships'),
    ('best trailer repair in albuquerque', 'trucks-and-commercial-vehicles'),
    ('best trailer sales in albuquerque', 'trucks-and-commercial-vehicles'),
    ('best transmission repair in albuquerque', 'cars-and-dealerships'),
    ('best trucking companies in albuquerque', 'trucks-and-commercial-vehicles'),
    ('best auto glass albuquerque', 'cars-and-dealerships'),
    ('best luxury apartments in albuquerque', 'real-estate'),
    ('best 55 plus communities in albuquerque', 'real-estate'),
    ('best commercial real estate brokers in albuquerque', 'real-estate'),
    ('best land surveyors in albuquerque', 'real-estate'),
    ('best mobile home parks in albuquerque', 'real-estate'),
    ('best new home builders in albuquerque', 'real-estate'),
    ('best real estate appraisers in albuquerque', 'real-estate'),
    ('best title companies in albuquerque', 'real-estate'),
    ('best real estate photographers albuquerque', 'real-estate'),
    ('best catholic church in albuquerque', 'other-services'),
    ('best tailor in albuquerque', 'other-services'),
    ('best laundromats in albuquerque', 'other-services'),
    ('best libraries in albuquerque', 'other-services'),
    ('best notary services in albuquerque', 'other-services'),
    ('best recycling centers in albuquerque', 'other-services'),
    ('best martial arts school in albuquerque', 'education'),
    ('best art classes in albuquerque', 'education'),
    ('best colleges in albuquerque', 'education'),
    ('best cooking classes in albuquerque', 'education'),
]
for _kw, _hub in _DAY3_WIRING:
    next(c for c in CATEGORIES if c["slug"] == _hub)["keywords"].append(_kw)

FEATURED_KEYWORDS = ["best restaurants in albuquerque",
                     "best dentist albuquerque",
                     "best hotels in albuquerque",
                     "best used car dealerships albuquerque reviews"]
LATEST_KEYWORDS = ["best commercial truck dealerships albuquerque",
                   "best commercial vehicle dealerships albuquerque",
                   "best orthopedic doctors in albuquerque",
                   "best audiologists in albuquerque nm",
                   "best used truck dealerships albuquerque",
                   "best florist in albuquerque",
                   "best gynecologist in albuquerque",
                   "best lawyers in albuquerque",
                   "best podiatrist in albuquerque",
                   "best neurologist in albuquerque",
                   "best bariatric surgeons in albuquerque",
                   "best cataract surgeon in albuquerque",
                   "best breast augmentation surgeons in albuquerque",
                   "best breast surgeon in albuquerque",
                   "best colon and rectal surgeons in albuquerque",
                   "best cosmetic dentist albuquerque",
                   "best dental implant surgeon albuquerque",
                   "best dermatologist in albuquerque for acne",
                   "best dentist albuquerque 87111",
                   "best doctors for osteoporosis in albuquerque",
                   "best doctors in albuquerque",
                   "best ent doctors in albuquerque",
                   "best facial plastic surgeon in albuquerque",
                   "best family dentist albuquerque",
                   "best family doctors in albuquerque",
                   "best general surgeons in albuquerque",
                   "best hand surgeon in albuquerque",
                   "best hip replacement surgeons in albuquerque",
                   "best infectious disease doctors in albuquerque",
                   "best internal medicine doctors in albuquerque",
                   "best kids dentist in albuquerque",
                   "best lasik surgeon in albuquerque",
                   "best oral surgeons in albuquerque",
                   "best orthopedic hand surgeons in albuquerque",
                   "best orthopedic surgeon in albuquerque",
                   "best pain medicine doctors in albuquerque",
                   "best plastic surgeon in albuquerque",
                   "best primary care doctors in albuquerque",
                   "best rhinoplasty surgeon in albuquerque",
                   "best sedation dentist albuquerque",
                   "best spine surgeon in albuquerque",
                   "best vascular surgeons in albuquerque",
                   "best ways to find heart doctors in albuquerque",
                   "best aba therapy provider in albuquerque",
                   "best acupuncture in albuquerque",
                   "best allergists in albuquerque",
                   "best asian massage albuquerque",
                   "best affordable apartments in albuquerque",
                   "best assisted living in albuquerque",
                   "best cancer hospital in albuquerque",
                   "best tacos in albuquerque",
                   "best breakfast burrito albuquerque",
                   "best donuts in albuquerque",
                   "best happy hour albuquerque",
                   "best jewelry stores albuquerque",
                  "best furniture store in albuquerque",
                   "best tamales in albuquerque",
                   "best thrift stores albuquerque",
                   "best coffee in albuquerque",
                   "best ice cream in albuquerque",
                   "best rheumatologist in albuquerque",
                   "best marriage counselors in albuquerque",
                   "best roofing albuquerque",
                   "best salads in albuquerque",
                   "best biscochitos in albuquerque",
                   "best public golf courses in albuquerque",
                   "best motorcycle accident lawyer albuquerque",
                   "best dessert in albuquerque",
                   "best slip and fall lawyer albuquerque",
                   "best car rental albuquerque airport",
                   "best mattress store in albuquerque",
                   "best hotel pool in albuquerque",
                   "best chicken fried steak in albuquerque",
                   "best bank in albuquerque",
                   "best credit union in albuquerque",
                   "best spa in albuquerque",
                   "best gastroenterologist in albuquerque",
                   "best realtors albuquerque",
                   "best heart hospital in albuquerque",
                   "best cupcakes in albuquerque",
                   "best green chili cheeseburger in albuquerque",
                   "best endocrinologist in albuquerque",
                   "best truck repair in albuquerque",
                   "best pet stores in albuquerque",
                   "best managed it services in albuquerque",
                   "best event venues in albuquerque",
                  "best museums albuquerque",
                   "best gay bars in albuquerque",
                   "best gluten free albuquerque",
                   "best hotels in albuquerque for families",
                   "best nightclub in albuquerque",
                   "best places to eat in albuquerque",
                   "best adult stores in albuquerque",
                   "best employment lawyers in albuquerque",
                   "best steakhouse in albuquerque",
                   "best pulmonologist in albuquerque",
                   "best nursing homes in albuquerque",
                   "best chicken wings albuquerque",
                   "best bars in albuquerque",
                   "best restaurants in old town albuquerque",
                   "best authentic mexican food in albuquerque",
                   "best storage units in albuquerque",
                   "best mexican food in albuquerque",
                   "best internet provider in albuquerque",
                   "best shops in old town albuquerque",
                   "best car wash in albuquerque",
                   "best urologist in albuquerque",
                   "best sandwich in albuquerque",
                   "best food trucks in albuquerque",
                   "best new restaurants in albuquerque",
                   "best thai in albuquerque",
                   "best new mexican restaurants albuquerque",
                   "best pediatrician in albuquerque",
                   "best pho in albuquerque",
                   "best hotels near albuquerque airport",
                   "best disability lawyer in albuquerque",
                   "best romantic restaurants albuquerque",
                   "best urgent care in albuquerque",
                   "best fast food albuquerque",
                   "best seafood in albuquerque",
                   "best buffet in albuquerque",
                   "best pancakes in albuquerque",
                   "best downtown albuquerque restaurants",
                   "best physical rehab centers in albuquerque",
                   "best menudo in albuquerque",
                   "best restaurants in albuquerque with a view",
                   "best temp agencies in albuquerque",
                   "best cafe in albuquerque",
                   "best pest control albuquerque",
                   "best bbq in albuquerque",
                   "best car dealerships albuquerque",
                   "best truck accident lawyers albuquerque",
                   "best coffee roasters in albuquerque",
                   "best ramen in albuquerque",
                   "best vietnamese in albuquerque",
                   "best daycare in albuquerque",
                   "best barber in albuquerque",
                   "best pawn shop in albuquerque",
                   "best hospital in albuquerque",
                   "best hamburger in albuquerque",
                   "best sunday brunch albuquerque",
                   "best diners albuquerque",
                   "best chinese food in albuquerque",
                   "best obgyn in albuquerque",
                   "best malpractice attorney in albuquerque",
                   "best restaurants in albuquerque nob hill",
                   "best breakfast in albuquerque old town",
                   "best gyms in albuquerque",
                   "best breweries in albuquerque",
                   "best immigration lawyer in albuquerque",
                   "best carpet cleaners in albuquerque",
                   "best bed and breakfast in albuquerque",
                   "best breakfast albuquerque",
                   "best italian restaurants albuquerque",
                   "best hotels in albuquerque old town",
                   "best mexican breakfast in albuquerque",
                   "best resorts albuquerque",
                   "best bakery albuquerque",
                   "best boba in albuquerque",
                   "best clinical psychologists in albuquerque",
                   "best apartments albuquerque",
                   "best sushi in albuquerque",
                   "best solar companies in albuquerque",
                   "best massage therapist albuquerque",
                   "best dry cleaner in albuquerque",
                   "best hvac companies in albuquerque",
                   "best water damage restoration in albuquerque",
    "best tattoo artist in albuquerque", "best movie theater albuquerque",
    "best asian food in albuquerque", "best psychiatrist albuquerque",
    "best dog boarding in albuquerque", "best appliance repair albuquerque",
                   "best fence companies in albuquerque", "best civil lawyers in albuquerque", "best dog training albuquerque",
                   "best auto repair shops in albuquerque", "best winery in albuquerque", "best carpet cleaning in albuquerque",
                   "best seo services albuquerque", "best hot air balloon rides in albuquerque", "best cosmetology schools in albuquerque",
                   "best movers albuquerque", "best preschools in albuquerque", "best microblading albuquerque",
                   "best pizza albuquerque", "best therapist in albuquerque", "best driving school albuquerque",
                   "best rv parks in albuquerque", "best pedicure in albuquerque", "best hair salon albuquerque",
                   "best med spa in albuquerque", "best neuropsychologists in albuquerque", "best dog groomers in albuquerque",
                   "best property management companies in albuquerque", "best casino in albuquerque", "best divorce attorney albuquerque",
                   "best indian food in albuquerque", "best vet in albuquerque", "best orthodontist in albuquerque",
                   "best car detailing in albuquerque",
                   "best burgers in albuquerque", "best golf courses albuquerque", "best massage albuquerque",
                   "best breweries with food in albuquerque",
                   "best brunch albuquerque", "best street tacos in albuquerque",
                   "best local food in albuquerque",
                   'best electricians albuquerque',
                   'best handyman albuquerque',
                   'best landscapers in albuquerque',
                   'best tree services in albuquerque',
                   'best yoga studios in albuquerque',
                   'best bookstore in albuquerque',
                   'best antique stores in albuquerque',
                   'best bike shop in albuquerque',
                   'best bankruptcy lawyer in albuquerque',
                   'best criminal defense lawyers in albuquerque',
                   'best tire shops in albuquerque',
                   'best oil change in albuquerque',
                   'best nephrologist in albuquerque',
                   'best oncologist in albuquerque',
                   'best periodontist albuquerque',
                   'best pharmacy in albuquerque',
                   'best physical therapy in albuquerque',
                   'best estate attorney albuquerque',
                   'best dialysis centers in albuquerque',
                   'best hospice care in albuquerque',
                   'best imaging centers in albuquerque',
                   'best sleep clinics in albuquerque',
                   'best weight loss clinics in albuquerque',
                   'best elder law attorneys in albuquerque',
                   'best house cleaners in albuquerque',
                   'best garage door repair albuquerque',
                   'best painters albuquerque',
                   'best funeral homes in albuquerque',
                   'best computer repair in albuquerque',
                   'best locksmith in albuquerque',
                   'best home inspectors in albuquerque',
                   'best rated junk removal in albuquerque',
                   'best window replacement companies albuquerque',
                   'best flooring companies albuquerque',
                   'best mortgage lenders in albuquerque',
                   'best commercial cleaning companies albuquerque',
                   'best concrete contractors albuquerque',
                   'best foundation repair in albuquerque',
                   'best stucco contractors albuquerque',
                   'best bathroom remodelers in albuquerque',
                   'best kitchen remodelers in albuquerque',
                   'best countertop installers in albuquerque',
                   'best air duct cleaning in albuquerque',
                   'best insulation companies in albuquerque',
                   'best deck builders in albuquerque',
                   'best interior designers in albuquerque',
                   'best pool builders in albuquerque',
                   'best drywall contractors in albuquerque',
                   'best boxing gyms in albuquerque',
                   'best jiu jitsu albuquerque',
                   'best mma gyms in albuquerque',
                   'best pilates in albuquerque',
                   'best personal trainer in albuquerque',
                   'best eyelash extensions albuquerque',
                   'best brazilian wax albuquerque',
                   'best tanning salons in albuquerque',
                   'best animal shelters in albuquerque',
                   'best pet sitters in albuquerque',
                   'best grocery store in albuquerque',
                   'best liquor store albuquerque',
                   'best marijuana store albuquerque',
                   'best gun stores in albuquerque',
                   'best garden centers in albuquerque',
                   'best sporting goods stores in albuquerque',
                   'best bridal shop in albuquerque',
                   'best comic book stores in albuquerque',
                   'best wedding venues in albuquerque',
                   'best art galleries in albuquerque',
                   'best farmers markets in albuquerque',
                   'best photographers albuquerque',
                   'best car insurance albuquerque',
                   'best cpa in albuquerque',
                   'best home insurance albuquerque',
                   'best medicare insurance agents in albuquerque',
                   'best gold buyers in albuquerque',
                   'best check cashing in albuquerque',
                   'best print shops in albuquerque',
                   'best sign companies in albuquerque',
                   'best coworking spaces in albuquerque',
                   'best equipment rental companies in albuquerque',
                   'best security guard services in albuquerque',
                   'best shredding services in albuquerque',
                   'best hearing aids in albuquerque',
                   'best home care albuquerque',
                   'best iv therapy albuquerque',
                   'best midwives in albuquerque',
                   'best doulas in albuquerque',
                   'best hypnotherapy in albuquerque',
                   'best occupational therapists in albuquerque',
                   'best speech therapists in albuquerque',
                   'best rehabs in albuquerque',
                   'best sports medicine specialists in albuquerque',
                   'best hormone therapy clinics in albuquerque',
                   "best men's health clinics in albuquerque",
                   'best dentures in albuquerque',
                   'best dental implants albuquerque',
                   'best workers compensation lawyer albuquerque',
                   'best nursing home abuse lawyer albuquerque',
                   'best real estate lawyers in albuquerque',
                   'best tax attorneys in albuquerque',
                   'best adoption lawyers in albuquerque',
                   'best business lawyers in albuquerque',
                   'best civil rights lawyers in albuquerque',
                   'best landlord tenant lawyers in albuquerque',
                   'best mediation services in albuquerque',
                   'best private investigators in albuquerque',
                   'best physician assistants in albuquerque',
                   'best auto body shop albuquerque',
                   'best auto paint shop albuquerque',
                   'best auto parts stores in albuquerque',
                   'best brake repair albuquerque',
                   'best car audio shops in albuquerque',
                   'best car wrap shop albuquerque',
                   'best fleet services in albuquerque',
                   'best heavy equipment rental in albuquerque',
                   'best heavy equipment repair in albuquerque',
                   'best junkyards in albuquerque',
                   'best mobile mechanic albuquerque',
                   'best motorcycle dealers in albuquerque',
                   'best motorcycle repair in albuquerque',
                   'best muffler shop albuquerque',
                   'best paintless dent repair in albuquerque',
                   'best rv dealers in albuquerque',
                   'best rv repair albuquerque',
                   'best tint shop in albuquerque',
                   'best towing service albuquerque',
                   'best trailer repair in albuquerque',
                   'best trailer sales in albuquerque',
                   'best transmission repair in albuquerque',
                   'best trucking companies in albuquerque',
                   'best auto glass albuquerque',
                   'best luxury apartments in albuquerque',
                   'best 55 plus communities in albuquerque',
                   'best commercial real estate brokers in albuquerque',
                   'best land surveyors in albuquerque',
                   'best mobile home parks in albuquerque',
                   'best new home builders in albuquerque',
                   'best real estate appraisers in albuquerque',
                   'best title companies in albuquerque',
                   'best real estate photographers albuquerque',
                   'best catholic church in albuquerque',
                   'best tailor in albuquerque',
                   'best laundromats in albuquerque',
                   'best libraries in albuquerque',
                   'best notary services in albuquerque',
                   'best recycling centers in albuquerque',
                   'best martial arts school in albuquerque',
                   'best art classes in albuquerque',
                   'best colleges in albuquerque',
                   'best cooking classes in albuquerque']

# ---------------------------------------------------------------- helpers
def slugify(keyword: str) -> str:
    # Drop apostrophes first so "men's" slugs to "mens", matching the
    # slug stored in the batch/articles/emails files (dry run 2026-12-18:
    # without this the men's health page built at best-men-s-... with
    # 0 of 10 articles attached).
    s = keyword.lower().replace("'", "").replace("’", "")
    s = re.sub(r"[^a-z0-9]+", "-", s)
    return s.strip("-")

def norm_name(name: str) -> str:
    # punctuation-insensitive so "Otero-Lopez" matches "Otero Lopez"
    return re.sub(r"[^a-z0-9]+", " ", (name or "").lower()).strip()

def clean_dashes(text: str) -> str:
    """Remove AI style dash punctuation from data prose. Verbatim review
    quotes are left alone, this is only applied to our own summaries and
    article text."""
    if not text:
        return text
    text = text.replace(" \u2014 ", ", ").replace("\u2014", ",")
    text = text.replace(" \u2013 ", " to ").replace("\u2013", " to ")
    text = text.replace("_", " ")
    return text

def rank_score(b) -> float:
    """Ranking score: rating * log10(review_count + 1). A business with no
    public rating scores below every rated business and sorts last."""
    rating = b.get("rating")
    if rating is None:
        return -1.0
    rc = b.get("review_count") or 0
    return float(rating) * math.log10(rc + 1)

def topic_phrase(keyword: str) -> str:
    """Keyword minus location/filler words, for clean sentences, e.g.
    'best dermatologist in albuquerque' -> 'best dermatologist'."""
    drop = {"albuquerque", "nm", "in", "reviews"}
    return " ".join(w for w in keyword.lower().split() if w not in drop)

def plural_topic(keyword: str) -> str:
    """Plural topic noun for sentences like 'the top 10 dentists', e.g.
    'best dentist albuquerque' -> 'dentists'. Only the last word is
    pluralised, and only when it is not already plural."""
    words = [w for w in keyword.lower().split()
             if w not in {"best", "albuquerque", "nm", "in", "reviews"}]
    if words and not words[-1].endswith("s"):
        words[-1] = words[-1] + "s"
    return " ".join(words)

def title_case(keyword: str) -> str:
    words = keyword.split()
    out = []
    for w in words:
        if w.lower() == "nm":
            out.append("NM")
        elif w.lower() in ("in", "of"):
            out.append(w.lower())
        else:
            out.append(w.capitalize())
    return " ".join(out)

def esc(v) -> str:
    return htmlmod.escape(str(v), quote=True)

def tel_link(phone: str) -> str:
    digits = re.sub(r"\D", "", phone or "")
    if len(digits) == 10:
        digits = "1" + digits
    return "+" + digits if digits else ""

def web_url(url):
    if not url:
        return None
    u = url.strip()
    if not u.startswith(("http://", "https://")):
        u = "https://" + u
    return u

def rating_text(rating):
    if rating is None:
        return None
    return f"{float(rating):g}"

def stars_html(rating, review_count):
    if rating is None:
        return '<span class="no-rating">No rating yet</span>'
    r = float(rating)
    full = int(r + 0.5)
    full = max(0, min(5, full))
    stars = "★" * full + "☆" * (5 - full)
    rc = f" ({int(review_count):,} reviews)" if review_count else ""
    return (f'<span class="stars" aria-label="{r:g} out of 5 stars">{stars}</span>'
            f' <strong>{r:g}</strong>{esc(rc)}')

def initials(name: str) -> str:
    parts = re.findall(r"[A-Za-z0-9]+", name)
    return "".join(p[0] for p in parts[:2]).upper()

def paragraphs_from_plain(text: str) -> str:
    """Turn a plain text article (batch-g style, no HTML) into <p> blocks,
    splitting sentences into groups of three."""
    sentences = [s.strip() for s in re.split(r"(?<=[.!?])\s+", text.strip()) if s.strip()]
    paras = []
    for i in range(0, len(sentences), 3):
        chunk = " ".join(sentences[i:i + 3])
        paras.append(f"<p>{esc(clean_dashes(chunk))}</p>")
    return "".join(paras)

# ---------------------------------------------------------------- load data
keywords = []  # list of dicts: keyword, slug, title, businesses, category
for batch in BATCHES:
    path = DATA_DIR / f"{batch}.json"
    if not path.exists():
        continue
    with open(path, encoding="utf-8") as f:
        data = json.load(f)
    for entry in data:
        kw = entry["keyword"]
        cat = next((c for c in CATEGORIES if kw in c["keywords"]), None)
        # Rank by the one stated formula, never by the stored rank order:
        # score = rating * log10(review_count + 1), null rating sorts last.
        ranked = sorted(
            entry["businesses"],
            key=lambda b: (-rank_score(b), norm_name(b.get("name") or "")),
        )
        for i, b in enumerate(ranked, start=1):
            b["rank"] = i
        keywords.append({
            "keyword": kw,
            "slug": slugify(kw),
            "title": title_case(kw),
            "businesses": ranked,
            "category": cat["name"] if cat else "All Lists",
            "category_slug": cat["slug"] if cat else "",
        })

by_slug = {k["slug"]: k for k in keywords}
TOTAL_BUSINESSES = sum(len(k["businesses"]) for k in keywords)

# ---------------------------------------------------------------- load articles
# article_by_slug[kw_slug][normalized business name] = article HTML
# best_for_by_slug[kw_slug][normalized business name] = short "Best for" label
article_by_slug = {}
best_for_by_slug = {}
for path in sorted(DATA_DIR.glob("articles-batch-*.json")):
    with open(path, encoding="utf-8") as f:
        data = json.load(f)
    for entry in data:
        slug = entry.get("slug") or slugify(entry["keyword"])
        slot = article_by_slug.setdefault(slug, {})
        bf_slot = best_for_by_slug.setdefault(slug, {})
        for biz in entry.get("businesses", []):
            if biz.get("article"):
                slot[norm_name(biz.get("name"))] = clean_dashes(biz["article"])
            if biz.get("best_for"):
                bf_slot[norm_name(biz.get("name"))] = biz["best_for"]
# batch-g style: inline plain text article field on the business itself
for k in keywords:
    slot = article_by_slug.setdefault(k["slug"], {})
    for b in k["businesses"]:
        if norm_name(b.get("name")) not in slot and b.get("article"):
            slot[norm_name(b.get("name"))] = paragraphs_from_plain(b["article"])

def article_for(kw_slug, business_name):
    return article_by_slug.get(kw_slug, {}).get(norm_name(business_name))

def best_for_for(kw_slug, business_name):
    """Short 'Best for' label from the articles file, mirroring article_for().
    Returns None when the articles file has no label for this business yet."""
    return best_for_by_slug.get(kw_slug, {}).get(norm_name(business_name))

def best_for_display(kw_slug, b):
    """Best for label for a card or table row: the articles label when present,
    otherwise the business's first listed service, which is verified data.
    Returns None only when neither exists."""
    label = best_for_for(kw_slug, b.get("name"))
    if label:
        return clean_dashes(label)
    services = b.get("services") or []
    return clean_dashes(services[0]) if services else None

# ---------------------------------------------------------------- load image manifest
# image-manifest.json (written by the image pipeline) maps each remote photo
# URL to its self hosted copy: {"downloaded": {remote_url: "assets/images/x.jpg"
# or {"path": ..., "description": ...}}, "failed": [remote_url, ...]}.
# When the manifest is absent (not generated yet) we keep the previous
# behaviour and use the remote image_url. When it is present, a business
# uses its local copy, or the initials placeholder when its remote URL is
# missing from the manifest or listed as failed. Remote URLs are never
# hotlinked once the manifest exists.
IMAGE_LOCAL = {}   # remote_url -> local site relative path, e.g. assets/images/x.jpg
IMAGE_ALT = {}     # remote_url -> honest alt text from the manifest, if given
IMAGE_FAILED = set()
_manifest_path = DATA_DIR / "image-manifest.json"
if _manifest_path.exists():
    with open(_manifest_path, encoding="utf-8") as f:
        _manifest = json.load(f)
    for _remote, _entry in (_manifest.get("downloaded") or {}).items():
        if isinstance(_entry, dict):
            _local = _entry.get("path") or _entry.get("local") or _entry.get("file")
            if _entry.get("description"):
                IMAGE_ALT[_remote] = _entry["description"]
        else:
            _local = _entry
        if _local:
            IMAGE_LOCAL[_remote] = _local
    IMAGE_FAILED = set(_manifest.get("failed") or [])
    _MANIFEST_PRESENT = True
else:
    _MANIFEST_PRESENT = False

def display_image(b):
    """(src, alt) for a business photo, or (None, None) for the placeholder.
    src is a site relative path (local copy), an absolute hosted URL (R2),
    or the remote URL when no manifest exists yet."""
    url = b.get("image_url")
    if not url:
        return None, None
    if _MANIFEST_PRESENT:
        if url in IMAGE_FAILED or url not in IMAGE_LOCAL:
            return None, None
        local = IMAGE_LOCAL[url]
        # R2-hosted copies are stored as full https URLs in the manifest.
        src = local if local.startswith("http") else "/" + local.lstrip("/")
        alt = IMAGE_ALT.get(url)
        if not alt:
            alt = f"Photo of {b.get('name')} in Albuquerque, NM"
        return src, alt
    return url, f"Photo of {b.get('name')} in Albuquerque, NM"

def display_image_abs(b):
    """Absolute URL for schema markup, matching the displayed photo."""
    src, _alt = display_image(b)
    if not src:
        return None
    if src.startswith("http"):
        return src
    return DOMAIN + src

# ---------------------------------------------------------------- load emails
# email_by_slug[kw_slug][normalized business name] = public contact email or None
email_by_slug = {}
for path in sorted(DATA_DIR.glob("emails-batch-*.json")):
    with open(path, encoding="utf-8") as f:
        data = json.load(f)
    if isinstance(data, dict):
        data = [data]
    for entry in data:
        slug = entry.get("slug") or slugify(entry["keyword"])
        slot = email_by_slug.setdefault(slug, {})
        for biz in entry.get("businesses", []):
            slot[norm_name(biz.get("name"))] = biz.get("email")

def email_for(kw_slug, business_name):
    return email_by_slug.get(kw_slug, {}).get(norm_name(business_name))

def cat_photo(cat):
    """First real business photo in a category, for hub and homepage cards."""
    for kw in cat["keywords"]:
        k = by_slug.get(slugify(kw))
        if not k:
            continue
        for b in k["businesses"]:
            src, _alt = display_image(b)
            if src:
                return src, b["name"]
    return None, None

def top_pick(k):
    return k["businesses"][0] if k["businesses"] else None

# ---------------------------------------------------------------- CSS
CSS = """/* The Best Albuquerque — shared stylesheet.
   Warm New Mexico desert feel: terracotta and cream, deep teal accent,
   Poppins type throughout, generous whitespace. */
/* Poppins is self-hosted on R2 (was Google Fonts). The fonts.googleapis.com
   stylesheet plus the fonts.gstatic.com files were render-blocking
   third-party requests on every page load. woff2, latin subset only,
   font-display swap so text never blocks on the font. */
@font-face{font-family:'Poppins';font-style:normal;font-weight:400;font-display:swap;src:url(https://pub-dc669bd1e6bf4574818b6df3ec05b0b1.r2.dev/fonts/poppins-400.woff2) format('woff2')}
@font-face{font-family:'Poppins';font-style:normal;font-weight:500;font-display:swap;src:url(https://pub-dc669bd1e6bf4574818b6df3ec05b0b1.r2.dev/fonts/poppins-500.woff2) format('woff2')}
@font-face{font-family:'Poppins';font-style:normal;font-weight:600;font-display:swap;src:url(https://pub-dc669bd1e6bf4574818b6df3ec05b0b1.r2.dev/fonts/poppins-600.woff2) format('woff2')}
@font-face{font-family:'Poppins';font-style:normal;font-weight:700;font-display:swap;src:url(https://pub-dc669bd1e6bf4574818b6df3ec05b0b1.r2.dev/fonts/poppins-700.woff2) format('woff2')}
@font-face{font-family:'Poppins';font-style:normal;font-weight:800;font-display:swap;src:url(https://pub-dc669bd1e6bf4574818b6df3ec05b0b1.r2.dev/fonts/poppins-800.woff2) format('woff2')}
:root {
  --terra: #b4552d;
  --terra-dark: #8a3d1c;
  --terra-soft: #f6e3d7;
  --teal: #14524e;
  --teal-dark: #0d3835;
  --gold: #c07f16;
  --cream: #faf5ec;
  --sand: #f3ead9;
  --sand-dark: #e9dcc4;
  --ink: #2a211a;
  --muted: #6f5f4d;
  --line: #e3d6bf;
  --card: #ffffff;
  --radius: 16px;
  --serif: 'Poppins', 'Segoe UI', Roboto, Helvetica, Arial, sans-serif;
  --sans: 'Poppins', -apple-system, BlinkMacSystemFont, "Segoe UI", Roboto, Helvetica, Arial, sans-serif;
}
* { box-sizing: border-box; }
html { scroll-behavior: smooth; }
body {
  margin: 0;
  font-family: var(--sans);
  color: var(--ink);
  background: var(--cream);
  line-height: 1.65;
}
a { color: var(--terra); text-decoration: none; }
a:hover { text-decoration: underline; }
img { max-width: 100%; display: block; }
h1, h2, h3 { font-family: var(--serif); font-weight: 700; line-height: 1.25; }
h2 { font-size: 1.9rem; margin: 0 0 0.4rem; letter-spacing: -0.01em; }
h2 a { color: var(--ink); }
h2 a:hover { color: var(--terra); }

/* Nav */
.site-nav {
  position: sticky; top: 0; z-index: 50;
  background: rgba(250, 245, 236, 0.97);
  border-bottom: 1px solid var(--line);
  backdrop-filter: blur(4px);
}
.nav-inner {
  max-width: 1140px; margin: 0 auto; padding: 0.75rem 1.25rem;
  display: flex; align-items: center; justify-content: space-between; gap: 1rem;
}
.brand { display: flex; align-items: center; }
.brand-logo { height: 46px; width: auto; display: block; }
.brand:hover { text-decoration: none; }
.nav-links { display: flex; gap: 1.3rem; font-size: 0.95rem; }
.nav-links a { color: var(--muted); font-weight: 600; }
.nav-links a:hover { color: var(--terra); text-decoration: none; }

/* Layout */
.wrap { max-width: 1140px; margin: 0 auto; padding: 0 1.25rem 3rem; }
.wrap-narrow { max-width: 760px; margin: 0 auto; padding: 0 1.25rem 3rem; }
.section { padding: 3rem 0 0.5rem; }
.section-sub { color: var(--muted); margin: 0 0 1.4rem; font-size: 1.05rem; max-width: 680px; }
.eyebrow {
  font-size: 0.8rem; font-weight: 800; letter-spacing: 0.12em; text-transform: uppercase;
  color: var(--terra); margin: 0 0 0.5rem;
}

/* Hero: split layout on white, copy left, real photo right. The photo is a
   plain <img> with fetchpriority (preloaded in <head>), so it paints fast:
   it is the page's largest element and was the LCP bottleneck. */
.hero { background: #fff; border-bottom: 1px solid var(--line); }
.hero-inner {
  max-width: 1140px; margin: 0 auto; padding: 3.5rem 1.25rem 3rem;
  display: grid; grid-template-columns: 1.05fr 0.95fr; gap: 3rem; align-items: center;
}
.hero-eyebrow {
  font-size: 0.8rem; font-weight: 800; letter-spacing: 0.12em; text-transform: uppercase;
  color: var(--terra); margin: 0 0 0.7rem;
}
.hero h1 {
  margin: 0 0 0.9rem; font-size: 2.7rem; line-height: 1.12; letter-spacing: -0.015em;
}
.hero p.lede { margin: 0 0 1.6rem; font-size: 1.15rem; line-height: 1.6; color: var(--muted); max-width: 560px; }
.search-box { max-width: 520px; position: relative; }
.search-box input {
  width: 100%; padding: 0.95rem 1.3rem; font-size: 1.05rem;
  border: 1px solid var(--line); border-radius: 999px; outline: none;
  box-shadow: 0 2px 10px rgba(42, 33, 26, 0.08); background: #fff;
}
.search-box input:focus { border-color: var(--terra); box-shadow: 0 0 0 3px var(--terra-soft); }
.search-results {
  position: absolute; left: 0; right: 0; top: calc(100% + 0.5rem); z-index: 50;
  background: #fff; border: 1px solid var(--line); border-radius: 14px;
  box-shadow: 0 12px 32px rgba(42, 33, 26, 0.18); overflow: hidden;
  max-height: 320px; overflow-y: auto;
}
.search-results a {
  display: block; padding: 0.7rem 1.1rem; color: var(--ink);
  font-weight: 600; font-size: 0.98rem; text-decoration: none;
}
.search-results a:hover, .search-results a.active { background: var(--sand); color: var(--terra); }
.search-results .search-none { padding: 0.8rem 1.1rem; color: var(--muted); font-size: 0.95rem; }
.trust-line { font-size: 0.92rem; color: var(--muted); margin: 0.9rem 0 0; }
.trust-line strong { color: var(--ink); }
.hero-visual { margin: 0; }
.hero-visual img { width: 100%; height: auto; border-radius: var(--radius); box-shadow: 0 16px 40px rgba(42, 33, 26, 0.16); }
.hero-visual figcaption { font-size: 0.85rem; color: var(--muted); margin-top: 0.6rem; }

/* Stats strip: flat, sits under the hero on white, no overlapping card. */
.stats-band { max-width: 1140px; margin: 0 auto; padding: 0 1.25rem; background: #fff; }
.stats {
  display: grid; grid-template-columns: repeat(4, 1fr);
  padding: 1.3rem 0.5rem; text-align: center;
}
.stat strong { display: block; font-family: var(--serif); font-size: 2rem; color: var(--terra); line-height: 1.1; }
.stat span { font-size: 0.92rem; color: var(--muted); }
.stat + .stat { border-left: 1px solid var(--line); }

/* Grids and cards */
.grid { display: grid; grid-template-columns: repeat(auto-fill, minmax(320px, 1fr)); gap: 1.25rem; }
.cat-card, .guide-card {
  background: var(--card); border: 1px solid var(--line); border-radius: var(--radius);
  overflow: hidden; display: flex; flex-direction: column;
  transition: box-shadow 0.2s ease, transform 0.2s ease;
}
.cat-card:hover, .guide-card:hover { box-shadow: 0 12px 28px rgba(42, 33, 26, 0.12); transform: translateY(-2px); }
.cat-photo, .guide-photo { aspect-ratio: 16 / 9; overflow: hidden; background: var(--sand); }
.cat-photo img, .guide-photo img { width: 100%; height: 100%; object-fit: cover; }
.cat-body, .guide-body { padding: 1.1rem 1.25rem 1.3rem; display: flex; flex-direction: column; gap: 0.4rem; flex: 1; }
.cat-body h3, .guide-body h3 { margin: 0; font-size: 1.25rem; }
.cat-body h3 a, .guide-body h3 a { color: var(--ink); }
.cat-body h3 a:hover, .guide-body h3 a:hover { color: var(--terra); }
.cat-tag { font-size: 0.95rem; color: var(--muted); margin: 0; }
.cat-meta { font-size: 0.88rem; color: var(--muted); margin: auto 0 0; padding-top: 0.5rem; }
.cat-meta strong { color: var(--ink); }
.count-badge {
  display: inline-block; font-size: 0.78rem; font-weight: 700; color: var(--terra-dark);
  background: var(--terra-soft); border-radius: 999px; padding: 0.12rem 0.65rem;
}
.new-badge {
  display: inline-block; font-size: 0.75rem; font-weight: 800; color: #fff;
  background: var(--teal); border-radius: 999px; padding: 0.12rem 0.6rem;
  text-transform: uppercase; letter-spacing: 0.06em; vertical-align: middle;
}
.stars { color: var(--gold); letter-spacing: 0.05em; }
.no-rating { color: var(--muted); font-style: italic; }

/* Featured guides */
.featured-grid { display: grid; grid-template-columns: 1fr 1fr; gap: 1.25rem; }
.guide-card { flex-direction: row; }
.guide-photo { flex: 0 0 42%; aspect-ratio: auto; min-height: 190px; }
.guide-photo img { height: 100%; }
.guide-body .top-pick { font-size: 0.93rem; color: var(--muted); margin: 0; }
.guide-body .top-pick strong { color: var(--ink); }
.guide-body p { margin: 0; }

/* White full-width band (How We Rank) to break up the cream page. */
.section-band { background: #fff; border-top: 1px solid var(--line); border-bottom: 1px solid var(--line); margin-top: 3rem; }

/* How we rank steps */
.steps { display: grid; grid-template-columns: repeat(3, 1fr); gap: 1.25rem; }
.step {
  background: #fff; border: 1px solid var(--line); border-radius: var(--radius);
  padding: 1.4rem 1.3rem;
}
.step-num {
  display: inline-flex; align-items: center; justify-content: center;
  width: 44px; height: 44px; border-radius: 50%;
  background: var(--terra); color: #fff; font-family: var(--serif);
  font-size: 1.3rem; font-weight: 700; margin-bottom: 0.7rem;
}
.step h3 { margin: 0 0 0.4rem; font-size: 1.2rem; }
.step p { margin: 0; color: var(--muted); font-size: 0.98rem; }
.steps-cta { margin-top: 1.1rem; }

/* Latest guides */
.latest-list { list-style: none; margin: 0; padding: 0; columns: 2; column-gap: 2.5rem; }
.latest-list li { break-inside: avoid; padding: 0.45rem 0; border-bottom: 1px solid var(--line); }
.latest-list a { color: var(--ink); font-weight: 600; }
.latest-list a:hover { color: var(--terra); }
.latest-list .top-pick { display: block; font-size: 0.9rem; color: var(--muted); margin-top: 0.1rem; }

/* Searchable index */
.kw-index { list-style: none; margin: 0; padding: 0; columns: 2; column-gap: 2.5rem; }
.kw-index li { break-inside: avoid; padding: 0.35rem 0; }
.kw-index a { color: var(--ink); font-weight: 600; }
.kw-index a:hover { color: var(--terra); }
.no-results { color: var(--muted); font-style: italic; }

/* CTA band */
.cta-band {
  margin-top: 3.5rem; border-radius: var(--radius);
  background: linear-gradient(120deg, var(--teal-dark), var(--teal) 60%, #1a6b65);
  color: #fff; text-align: center; padding: 2.8rem 1.5rem;
}
.cta-band h2 { color: #fff; font-size: 2rem; margin: 0 0 0.5rem; }
.cta-band p { margin: 0 auto 1.4rem; max-width: 560px; opacity: 0.95; }
.btn {
  display: inline-block; background: #fff; color: var(--terra-dark);
  font-weight: 700; padding: 0.75rem 1.6rem; border-radius: 999px;
}
.btn:hover { text-decoration: none; background: var(--sand); }
.btn-teal { background: var(--teal); color: #fff; }
.btn-teal:hover { background: var(--teal-dark); }

/* Note boxes */
.note-box {
  background: #fff; border: 1px solid var(--line); border-left: 4px solid var(--terra);
  border-radius: 8px; padding: 1rem 1.2rem; margin: 2.5rem 0 0;
}
.note-box h2, .note-box h3 { margin-top: 0; font-size: 1.15rem; }
.note-box p { margin: 0.4rem 0; color: var(--muted); }
.note-box p:last-child { margin-bottom: 0; }

/* Page header (keyword and hub pages) */
.page-head { padding: 2.4rem 0 0.5rem; }
.crumbs { font-size: 0.9rem; color: var(--muted); margin-bottom: 0.6rem; }
.crumbs a { color: var(--muted); }
.page-head h1 { font-size: 2.2rem; line-height: 1.2; margin: 0 0 0.75rem; letter-spacing: -0.015em; }
.intro { font-size: 1.1rem; color: #4a3f33; max-width: 760px; }
.count-note { font-size: 0.95rem; color: var(--muted); }

/* Business cards */
.biz-list { display: flex; flex-direction: column; gap: 1.6rem; margin-top: 1.5rem; }
.biz {
  background: var(--card); border: 1px solid var(--line); border-radius: var(--radius);
  overflow: hidden; display: block;
  box-shadow: 0 4px 16px rgba(42, 33, 26, 0.05);
  scroll-margin-top: 130px;
}
.biz-photo {
  background: var(--sand-dark); width: 100%; height: 400px; overflow: hidden;
}
.biz-photo img { width: 100%; height: 100%; object-fit: cover; object-position: center 20%; display: block; }
/* Every photo shows whole and uncropped, at its original aspect:
   sharp at natural size, centered, on a blurred copy of itself
   filling the banner. Applies to portrait, square and landscape. */
.biz-photo--full { position: relative; display: flex; align-items: center; justify-content: center; }
.biz-photo--full::before {
  content: ""; position: absolute; inset: 0;
  background-image: inherit; background-size: cover; background-position: center;
  filter: blur(28px) brightness(0.82); transform: scale(1.15);
}
.biz-photo--full img {
  position: relative; z-index: 1; width: auto; height: auto;
  max-width: 100%; max-height: 100%; object-fit: contain; margin: 0 auto;
}
.biz-photo .placeholder {
  height: 100%; min-height: 0; display: flex; flex-direction: column;
  align-items: center; justify-content: center; gap: 0.4rem;
  background: linear-gradient(135deg, var(--sand-dark), #e8dcc8); color: var(--muted);
}
.biz-photo .placeholder .ph-initials {
  font-size: 2.4rem; font-weight: 800; color: var(--terra);
  border: 2px solid var(--terra); border-radius: 50%;
  width: 72px; height: 72px; display: flex; align-items: center; justify-content: center;
}
.biz-photo .placeholder small { font-size: 0.85rem; }
.biz-body { padding: 1.3rem 1.5rem 1.4rem; }
.biz-head { display: flex; gap: 0.7rem; align-items: baseline; flex-wrap: wrap; }
.rank-badge {
  flex: 0 0 auto; background: var(--terra); color: #fff; font-weight: 800;
  font-size: 0.95rem; border-radius: 8px; padding: 0.15rem 0.6rem;
}
.biz-head h2 { margin: 0; font-size: 1.4rem; }
.biz-rating { margin: 0.35rem 0 0.6rem; font-size: 0.98rem; }
.biz-rating .stars { font-size: 1.05rem; }
.best-for {
  display: inline-block; margin: 0 0 0.6rem; font-size: 0.92rem; font-weight: 700;
  color: var(--teal-dark); background: #e3efec; border-radius: 999px; padding: 0.15rem 0.75rem;
}
.limited-flag {
  display: inline-block; font-size: 0.8rem; font-weight: 700; color: #7a5b00;
  background: #fdf3d0; border: 1px solid #ecd27a; border-radius: 999px;
  padding: 0.1rem 0.6rem; margin-left: 0.5rem; vertical-align: middle;
}
.chips { display: flex; flex-wrap: wrap; gap: 0.35rem; margin: 0.5rem 0 0.8rem; padding: 0; list-style: none; }
.chips li {
  background: var(--sand); border: 1px solid var(--line); border-radius: 999px;
  padding: 0.15rem 0.7rem; font-size: 0.85rem; color: #4a3f33;
}
/* Key facts as a cute table: the one facts block on a card. Missing fields are hidden. */
table.key-facts { width: 100%; border-collapse: separate; border-spacing: 0; margin: 0 0 0.7rem; font-size: 0.96rem; border: 1px solid var(--line); border-radius: 12px; overflow: hidden; }
.key-facts th, .key-facts td { text-align: left; padding: 0.55rem 0.9rem; vertical-align: top; }
.key-facts th { width: 132px; color: var(--teal-dark); font-weight: 700; background: var(--sand); white-space: nowrap; }
.key-facts td { background: #fff; }
.key-facts tr + tr th, .key-facts tr + tr td { border-top: 1px solid var(--line); }
.key-facts tr:nth-child(even) td { background: var(--cream); }
.biz-actions { display: flex; flex-wrap: wrap; gap: 0.6rem; margin: 0.9rem 0 0; }
.biz-actions .btn {
  background: var(--terra); color: #fff; padding: 0.6rem 1.3rem; font-size: 0.95rem;
}
.biz-actions .btn:hover { background: var(--terra-dark); text-decoration: none; }
.biz-actions .btn-call { background: var(--teal); }
.biz-actions .btn-call:hover { background: var(--teal-dark); }
.reviews { margin: 0.9rem 0 0; border-top: 1px solid var(--line); padding-top: 0.8rem; }
.reviews h3 { font-size: 0.95rem; text-transform: uppercase; letter-spacing: 0.04em; color: var(--muted); margin: 0 0 0.6rem; font-family: var(--sans); }
.reviews blockquote {
  margin: 0 0 0.6rem; padding: 0 0 0 0.8rem; border-left: 3px solid var(--terra);
  font-style: italic; color: #4a3f33;
}
.reviews blockquote footer { font-style: normal; font-size: 0.85rem; color: var(--muted); margin-top: 0.2rem; }
.reviews .reviewer-note { font-size: 0.95rem; color: #4a3f33; margin: 0 0 0.6rem; }
.reviews .reviewer-note .src { font-size: 0.85rem; color: var(--muted); }

/* Full per business article */
.biz-article { border-top: 1px solid var(--line); margin-top: 1rem; padding-top: 0.9rem; }
.biz-article p { margin: 0.45rem 0; font-size: 0.98rem; }

/* Sticky jump to bar: anchor links to every business on the page */
.jump-bar {
  position: sticky; top: 57px; z-index: 40;
  display: flex; gap: 0.4rem; align-items: center;
  overflow-x: auto; white-space: nowrap;
  background: rgba(250, 245, 236, 0.97); border-bottom: 1px solid var(--line);
  padding: 0.55rem 1.25rem; margin: 0 -1.25rem;
  scrollbar-width: thin;
}
.jump-bar .jump-label { font-size: 0.85rem; font-weight: 800; color: var(--muted); text-transform: uppercase; letter-spacing: 0.06em; flex: 0 0 auto; }
.jump-bar a {
  flex: 0 0 auto; font-size: 0.9rem; font-weight: 600; color: var(--ink);
  background: #fff; border: 1px solid var(--line); border-radius: 999px; padding: 0.2rem 0.75rem;
}
.jump-bar a:hover { color: var(--terra); text-decoration: none; border-color: var(--terra); }

/* Quick comparison table: horizontally scrollable on small screens */
.table-scroll { overflow-x: auto; margin-top: 1.4rem; border: 1px solid var(--line); border-radius: var(--radius); background: #fff; }
table.compare { width: 100%; min-width: 620px; border-collapse: collapse; font-size: 0.95rem; }
.compare caption { text-align: left; font-family: var(--serif); font-size: 1.15rem; font-weight: 700; padding: 0.9rem 1rem 0.4rem; }
.compare th, .compare td { text-align: left; padding: 0.6rem 0.9rem; border-top: 1px solid var(--line); vertical-align: top; }
.compare thead th { background: var(--sand); color: var(--muted); font-size: 0.85rem; text-transform: uppercase; letter-spacing: 0.04em; border-top: none; }
.compare tbody tr:hover { background: var(--cream); }
.compare td a { color: var(--ink); font-weight: 600; }
.compare td a:hover { color: var(--terra); }
.compare .rank-cell { font-weight: 800; color: var(--terra-dark); white-space: nowrap; }
.compare .rating-cell { white-space: nowrap; }

/* FAQ */
.faq { margin-top: 2.5rem; }
.faq h2 { margin-bottom: 0.8rem; }
.faq-item { background: #fff; border: 1px solid var(--line); border-radius: 12px; padding: 1rem 1.2rem; margin-bottom: 0.7rem; }
.faq-item h3 { margin: 0 0 0.3rem; font-size: 1.08rem; font-family: var(--sans); }
.faq-item p { margin: 0; color: #4a3f33; }
.disclaimer { font-size: 0.95rem; color: var(--muted); }

/* More lists */
.more-lists { margin-top: 2.5rem; }
.more-lists ul { columns: 2; column-gap: 2rem; list-style: none; margin: 0; padding: 0; }
.more-lists li { break-inside: avoid; padding: 0.25rem 0; }

/* Prose pages (about, privacy, terms, how we rank) */
.prose h1 { font-size: 2.2rem; margin: 0 0 0.8rem; }
.prose h2 { font-size: 1.45rem; margin: 2rem 0 0.5rem; }
.prose p { margin: 0.6rem 0; }
.prose ul { margin: 0.6rem 0; padding-left: 1.3rem; }
.prose li { margin: 0.3rem 0; }
.prose .lede { font-size: 1.15rem; color: #4a3f33; }

/* Contact form */
.contact-form { background: #fff; border: 1px solid var(--line); border-radius: var(--radius); padding: 1.6rem; margin-top: 1.5rem; }
.contact-form label { display: block; font-weight: 700; font-size: 0.95rem; margin: 0 0 1rem; }
.contact-form input, .contact-form textarea {
  display: block; width: 100%; margin-top: 0.35rem; padding: 0.7rem 0.85rem;
  font-size: 1rem; font-family: var(--sans);
  border: 1px solid var(--line); border-radius: 10px; background: var(--cream);
}
.contact-form input:focus, .contact-form textarea:focus { outline: 2px solid var(--terra); outline-offset: 1px; background: #fff; }
.contact-form button {
  background: var(--terra); color: #fff; border: none; cursor: pointer;
  font-size: 1rem; font-weight: 700; padding: 0.75rem 1.6rem; border-radius: 999px;
}
.contact-form button:hover { background: var(--terra-dark); }
.form-note { font-size: 0.92rem; color: var(--muted); margin: 1rem 0 0; }
.form-success { display: none; background: #eef5ef; border: 1px solid #bcd8bf; border-radius: 10px; padding: 0.9rem 1.1rem; margin-top: 1rem; }

/* Footer */
footer.site-footer {
  background: var(--teal-dark); color: #cfe3de; margin-top: 3.5rem;
  padding: 2.5rem 1.25rem 2rem; font-size: 0.93rem;
}
.footer-inner { max-width: 1140px; margin: 0 auto; display: grid; grid-template-columns: 1.4fr 1fr 1fr; gap: 2rem; }
.footer-inner h3 { color: #fff; font-size: 1.05rem; margin: 0 0 0.6rem; font-family: var(--serif); }
.footer-inner p { margin: 0.3rem 0; }
.footer-inner ul { list-style: none; margin: 0; padding: 0; }
.footer-inner li { padding: 0.2rem 0; }
.footer-inner a { color: #cfe3de; }
.footer-inner a:hover { color: #fff; }
.footer-bottom {
  max-width: 1140px; margin: 2rem auto 0; padding-top: 1.2rem;
  border-top: 1px solid rgba(255,255,255,0.18);
  font-size: 0.85rem; color: #9dbfb6; text-align: center;
}
.footer-bottom a { color: #cfe3de; }

@media (max-width: 820px) {
  .hero h1 { font-size: 2.1rem; }
  .hero-inner { grid-template-columns: 1fr; gap: 1.5rem; padding: 2.5rem 1.25rem 2rem; }
  .stats { grid-template-columns: repeat(2, 1fr); row-gap: 1rem; }
  .stat:nth-child(3) { border-left: none; }
  .steps { grid-template-columns: 1fr; }
  .featured-grid { grid-template-columns: 1fr; }
  .guide-card { flex-direction: column; }
  .guide-photo { flex: none; aspect-ratio: 16 / 9; }
  .footer-inner { grid-template-columns: 1fr; }
  .latest-list, .kw-index, .more-lists ul { columns: 1; }
}
@media (max-width: 720px) {
  .page-head h1 { font-size: 1.7rem; }
  .biz-photo { height: 240px; }
  .biz-photo .placeholder { height: 100%; }
  .key-facts th { width: 104px; padding: 0.5rem 0.7rem; }
  .key-facts td { padding: 0.5rem 0.7rem; }
  .nav-links { display: none; }
  .jump-bar { top: 56px; }
}
"""
# Cache-buster for the stylesheet: the hash changes whenever the CSS
# changes, so browsers and CDNs fetch the new file instead of serving a
# stale cached copy (that is what hid the photo fix from users).
CSS_HASH = hashlib.md5(CSS.encode("utf-8")).hexdigest()[:8]

# ---------------------------------------------------------------- JS
JS = """// Homepage keyword search for thebestalbuquerque.com
(function () {
  var input = document.getElementById('kw-search');
  var list = document.getElementById('kw-index');
  var empty = document.getElementById('kw-no-results');
  var box = document.getElementById('kw-results');
  if (!input || !list) return;
  var items = list.querySelectorAll('li');
  var links = [];
  items.forEach(function (li) {
    var a = li.querySelector('a');
    if (a) links.push({ text: a.textContent.trim(), href: a.getAttribute('href') });
  });
  function hide() { if (box) box.hidden = true; }
  function render(q) {
    if (!box) return;
    box.innerHTML = '';
    if (!q) { hide(); return; }
    var found = links.filter(function (l) {
      return l.text.toLowerCase().indexOf(q) !== -1;
    }).slice(0, 8);
    if (!found.length) {
      var p = document.createElement('p');
      p.className = 'search-none';
      p.textContent = 'No lists match that search yet. Try another keyword.';
      box.appendChild(p);
    } else {
      found.forEach(function (l, i) {
        var a = document.createElement('a');
        a.href = l.href;
        a.textContent = l.text;
        if (i === 0) a.className = 'active';
        box.appendChild(a);
      });
    }
    box.hidden = false;
  }
  input.addEventListener('input', function () {
    var q = input.value.trim().toLowerCase();
    var visible = 0;
    items.forEach(function (li) {
      var match = !q || li.textContent.toLowerCase().indexOf(q) !== -1;
      li.style.display = match ? '' : 'none';
      if (match) visible++;
    });
    if (empty) empty.style.display = visible ? 'none' : '';
    render(q);
  });
  input.addEventListener('keydown', function (e) {
    if (e.key === 'Enter') {
      var first = box && box.querySelector('a');
      if (first) { e.preventDefault(); window.location.href = first.href; }
    } else if (e.key === 'Escape') {
      hide();
      input.blur();
    }
  });
  document.addEventListener('click', function (e) {
    if (box && !box.contains(e.target) && e.target !== input) hide();
  });
})();
"""

# ---------------------------------------------------------------- shared HTML
def nav():
    return """<header class="site-nav"><div class="nav-inner">
<a class="brand" href="/"><img class="brand-logo" src="https://pub-dc669bd1e6bf4574818b6df3ec05b0b1.r2.dev/logo-full-v2.png" alt="The Best Albuquerque" height="46"></a>
<nav class="nav-links">
<a href="/categories/">Categories</a>
<a href="/how-we-rank/">How We Rank</a>
<a href="/about/">About</a>
<a href="/contact/">Contact</a>
</nav>
</div></header>"""

def cat_links():
    return "".join(
        f'<li><a href="/categories/{c["slug"]}/">{esc(c["name"])}</a></li>'
        for c in CATEGORIES
    )

FOOTER = f"""<footer class="site-footer">
<div class="footer-inner">
<div>
<h3>The Best Albuquerque</h3>
<p>Honest, review based rankings of the top 10 businesses in Albuquerque, New Mexico. Real ratings, real customer reviews, real photos. No paid placement, ever. The site carries advertising, and ads never influence our rankings.</p>
<p>Questions or a business to suggest? Email us at <a href="mailto:{CONTACT_EMAIL}">{CONTACT_EMAIL}</a></p>
</div>
<div>
<h3>Categories</h3>
<ul>{cat_links()}</ul>
</div>
<div>
<h3>About the site</h3>
<ul>
<li><a href="/about/">About</a></li>
<li><a href="/how-we-rank/">How We Rank</a></li>
<li><a href="/contact/">Contact</a></li>
<li><a href="/privacy-policy/">Privacy Policy</a></li>
<li><a href="/terms-of-service/">Terms of Service</a></li>
</ul>
</div>
</div>
<div class="footer-bottom">
<p>Made with care in Albuquerque, New Mexico. Data from Google, Yelp and other review sites. Last updated {UPDATED}.</p>
<p><a href="/">Home</a> &middot; <a href="/categories/">All categories</a> &middot; <a href="/#all-lists">All top 10 lists</a></p>
</div>
</footer>"""
# Cache-buster for search.js, same idea as CSS_HASH: the hash changes when
# the script changes, so the long cache in _headers never serves stale JS.
JS_HASH = hashlib.md5(JS.encode("utf-8")).hexdigest()[:8]

REVIEW_DISCLAIMER = ("Rankings on this page are based on public reviews, not professional "
                     "endorsement. Use them as a starting point, and check credentials, "
                     "licensing and fit for your own needs before you decide.")

def how_we_rank_section():
    """Short 'How we rank' box for keyword pages: the one formula, in plain words."""
    return f"""<section class="note-box" aria-label="How we rank">
<h2>How we rank</h2>
<p>Every business on this page is scored with one formula: score equals its star rating times log10 of its review count plus one. A high rating backed by many reviews beats a perfect rating from a handful, and a business with no public rating sorts last. We never accept payment for placement.</p>
<p><a href="/how-we-rank/">Read the full method</a></p>
</section>"""

# AdSense: pages whose topic falls under the Google Publisher Restrictions
# (sexual merchandise, recreational drugs, guns, alcohol sale, gambling
# venues) carry no AdSense code at all. Restricted content may legally be
# monetized with limited demand, but keeping the code off these pages is
# the safest posture for site approval and costs little revenue.
# https://support.google.com/adsense/answer/10437795
ADSENSE_EXCLUDED_SLUGS = {
    "best-adult-stores-in-albuquerque",
    "best-marijuana-store-albuquerque",
    "best-gun-stores-in-albuquerque",
    "best-liquor-store-albuquerque",
    "best-casino-in-albuquerque",
    "best-bars-albuquerque",
    "best-gay-bars-in-albuquerque",
    "best-breweries-in-albuquerque",
    "best-breweries-with-food-in-albuquerque",
    "best-happy-hour-albuquerque",
    "best-nightclub-in-albuquerque",
    "best-winery-in-albuquerque",
    "best-cocktail-bars-albuquerque",
    "best-college-bars-in-albuquerque",
    "best-dive-bars-in-albuquerque",
    "best-hotel-bars-albuquerque",
    "best-rooftop-bars-albuquerque",
    "best-sports-bars-albuquerque",
}
ADSENSE_SCRIPT = ('<script async src="https://pagead2.googlesyndication.com/'
                  'pagead/js/adsbygoogle.js?client=ca-pub-3754629422589053" '
                  'crossorigin="anonymous"></script>\n')

def page_shell(title, description, slug_path, body_html, extra_head="",
               adsense=True):
    canon = f"{DOMAIN}/{slug_path}" if slug_path else DOMAIN + "/"
    ads = ADSENSE_SCRIPT if adsense else ""
    return f"""<!DOCTYPE html>
<html lang="en">
<head>
<meta charset="utf-8">
<meta name="viewport" content="width=device-width, initial-scale=1">
<title>{esc(title)}</title>
<meta name="description" content="{esc(description)}">
<link rel="canonical" href="{canon}">
<link rel="stylesheet" href="/assets/style.css?v={CSS_HASH}">
<link rel="icon" type="image/png" sizes="32x32" href="https://pub-dc669bd1e6bf4574818b6df3ec05b0b1.r2.dev/favicon-32-v2.png">
<link rel="apple-touch-icon" sizes="180x180" href="https://pub-dc669bd1e6bf4574818b6df3ec05b0b1.r2.dev/apple-touch-icon-180-v2.png">
{ads}{extra_head}</head>
<body>
{nav()}
<main>
{body_html}
</main>
{FOOTER}
</body>
</html>
"""

# ---------------------------------------------------------------- JSON-LD schema
# Structured data for Google and LLM search: one ItemList per keyword page
# (each ranked business as a typed LocalBusiness with its real rating),
# plus WebSite/Organization on the homepage and About/Contact pages.
# Only facts present in the research data are emitted. Nothing is invented.

def json_ld(data) -> str:
    text = json.dumps(data, ensure_ascii=False, indent=2)
    text = text.replace("</", "<\\/")  # never let data close the script tag
    return f'<script type="application/ld+json">\n{text}\n</script>'

def biz_schema_type(keyword: str) -> str:
    kw = keyword.lower()
    if "dentist" in kw:
        return "Dentist"
    if any(w in kw for w in ("dermatologist", "cardiologist", "orthopedic",
                             "gynecologist", "podiatrist", "neurologist",
                             "audiologist")):
        return "Physician"
    if "chiropractor" in kw:
        return "Chiropractic"
    if "eye doctor" in kw:
        return "Optometric"
    if "dealership" in kw:
        return "AutoDealer"
    if "restaurant" in kw:
        return "Restaurant"
    if "hotel" in kw:
        return "Hotel"
    if "plumber" in kw:
        return "Plumber"
    if "florist" in kw:
        return "Florist"
    if "lawyer" in kw:
        return "Attorney"
    return "LocalBusiness"

ADDR_RE = re.compile(r"^(.*?),\s*([^,]+),\s*([A-Z]{2})\s+(\d{5}(?:-\d{4})?)\s*$")
ADDR_NO_ZIP_RE = re.compile(r"^(.*?),\s*([^,]+),\s*([A-Z]{2})\s*$")
ADDR_CITY_RE = re.compile(r"^([^,]+),\s*([A-Z]{2})\s*$")

def address_schema(addr: str):
    # drop a trailing parenthetical note like "(Lovelace Women's Hospital)"
    clean = re.sub(r"\s*\([^)]*\)\s*$", "", addr.strip())
    m = ADDR_RE.match(clean)
    if m:
        return {
            "@type": "PostalAddress",
            "streetAddress": m.group(1).strip(),
            "addressLocality": m.group(2).strip(),
            "addressRegion": m.group(3),
            "postalCode": m.group(4),
            "addressCountry": "US",
        }
    m = ADDR_NO_ZIP_RE.match(clean)
    if m:
        return {
            "@type": "PostalAddress",
            "streetAddress": m.group(1).strip(),
            "addressLocality": m.group(2).strip(),
            "addressRegion": m.group(3),
            "addressCountry": "US",
        }
    m = ADDR_CITY_RE.match(clean)
    if m:
        return {
            "@type": "PostalAddress",
            "addressLocality": m.group(1).strip(),
            "addressRegion": m.group(2),
            "addressCountry": "US",
        }
    return None  # not a real street address (e.g. "Telehealth only"), omit it

def business_schema(b, keyword: str, email=None):
    node = {
        "@type": biz_schema_type(keyword),
        "name": b.get("name"),
    }
    site = web_url(b.get("website"))
    if site:
        node["url"] = site
    img_abs = display_image_abs(b)
    if img_abs:
        node["image"] = img_abs
    if b.get("phone"):
        node["telephone"] = b["phone"]
    if email:
        node["email"] = email
    if b.get("address"):
        parsed = address_schema(b["address"])
        if parsed:
            node["address"] = parsed
    if b.get("price_range"):
        node["priceRange"] = b["price_range"]
    rating = b.get("rating")
    rc = b.get("review_count")
    if rating is not None and rc is not None:
        node["aggregateRating"] = {
            "@type": "AggregateRating",
            "ratingValue": float(rating),
            "reviewCount": int(rc),
            "bestRating": 5,
        }
    return node

def keyword_schema(k):
    items = []
    for i, b in enumerate(k["businesses"], start=1):
        entry = {
            "@type": "ListItem",
            "position": i,
            "name": b.get("name"),
            "item": business_schema(b, k["keyword"],
                                    email_for(k["slug"], b.get("name"))),
        }
        site = web_url(b.get("website"))
        if site:
            entry["url"] = site
        items.append(entry)
    return {
        "@context": "https://schema.org",
        "@type": "ItemList",
        "name": k["title"],
        "url": f"{DOMAIN}/{k['slug']}/",
        "numberOfItems": len(k["businesses"]),
        "itemListElement": items,
    }

def homepage_schema():
    return {
        "@context": "https://schema.org",
        "@graph": [
            {
                "@type": "WebSite",
                "name": SITE_NAME,
                "url": f"{DOMAIN}/",
                "description": ("The Best Albuquerque ranks the top 10 businesses in "
                                "Albuquerque, NM in every category, real ratings, customer "
                                "reviews, addresses and photos."),
                "potentialAction": {
                    "@type": "SearchAction",
                    "target": {
                        "@type": "EntryPoint",
                        "urlTemplate": f"{DOMAIN}/?q={{search_term_string}}",
                    },
                    "query-input": "required name=search_term_string",
                },
            },
            {
                "@type": "Organization",
                "name": SITE_NAME,
                "url": f"{DOMAIN}/",
                "email": CONTACT_EMAIL,
                "description": ("Independent local business rankings for Albuquerque, New "
                                "Mexico. Real ratings, real reviews, no paid placement."),
            },
        ],
    }

def about_schema():
    return {
        "@context": "https://schema.org",
        "@type": "Organization",
        "name": SITE_NAME,
        "url": f"{DOMAIN}/",
        "email": CONTACT_EMAIL,
        "description": ("The Best Albuquerque is an independent local business review "
                        "directory for Albuquerque, New Mexico. It ranks the top 10 "
                        "businesses in each category from real customer ratings and "
                        "reviews. No business can pay to be ranked or to move up a list."),
    }

def contact_schema():
    return {
        "@context": "https://schema.org",
        "@type": "ContactPage",
        "name": f"Contact | {SITE_NAME}",
        "url": f"{DOMAIN}/contact/",
    }

# ---------------------------------------------------------------- business card
def biz_card(b, kw_slug, rank, biz_id):
    """One listing card. Each fact appears once: rating in the header, the
    address/phone/website/hours/email/price in the single key facts block,
    services only as chips, the write up only as the article paragraph.
    Missing fields are hidden, never printed as a placeholder."""
    name = b.get("name") or "Business name unavailable"
    name_e = esc(name)
    rating = b.get("rating")
    rc = b.get("review_count")
    src, alt = display_image(b)
    if src:
        photo = (f'<div class="biz-photo biz-photo--full" '
                 f'style="background-image:url(\'{esc(src)}\')">'
                 f'<img src="{esc(src)}" alt="{esc(alt)}" '
                 f'loading="lazy"></div>')
    else:
        photo = (f'<div class="biz-photo"><div class="placeholder">'
                 f'<span class="ph-initials">{esc(initials(name))}</span>'
                 f'<small>Photo not available</small></div></div>')
    best_for = best_for_display(kw_slug, b)
    best_for_html = (f'<p class="best-for">Best for {esc(best_for)}</p>'
                     if best_for else "")
    limited = (f'<span class="limited-flag">Limited reviews</span>'
               if rc is not None and rc < 20 else "")
    rating_html = (f'<p class="biz-rating">{stars_html(rating, rc)}{limited}</p>')
    facts = []
    if b.get("address"):
        facts.append(f'<tr><th>Address</th><td>'
                     f'{esc(clean_dashes(b["address"]))}</td></tr>')
    if b.get("phone"):
        facts.append(f'<tr><th>Phone</th><td>'
                     f'<a href="tel:{esc(tel_link(b["phone"]))}">{esc(b["phone"])}</a></td></tr>')
    if b.get("website"):
        site = web_url(b["website"])
        facts.append(f'<tr><th>Website</th><td>'
                     f'<a href="{esc(site)}" rel="nofollow noopener" target="_blank">'
                     f'{esc(re.sub(r"^https?://(www\.)?", "", site).rstrip("/"))}</a></td></tr>')
    if b.get("hours"):
        facts.append(f'<tr><th>Hours</th><td>'
                     f'{esc(clean_dashes(b["hours"]))}</td></tr>')
    email = email_for(kw_slug, b.get("name"))
    if email:
        facts.append(f'<tr><th>Email</th><td>'
                     f'<a href="mailto:{esc(email)}">{esc(email)}</a></td></tr>')
    if b.get("price_range"):
        facts.append(f'<tr><th>Price range</th><td>'
                     f'{esc(b["price_range"])}</td></tr>')
    facts_html = (f'<table class="key-facts">{"".join(facts)}</table>' if facts else "")
    services = (b.get("services") or [])[:8]
    chips = (f'<ul class="chips">{"".join(f"<li>{esc(clean_dashes(s))}</li>" for s in services)}</ul>'
             if services else "")
    rev_html = ""
    reviews = [r for r in (b.get("reviews") or []) if (r.get("text") or "").strip()][:2]
    if reviews:
        parts = ['<div class="reviews"><h3>Customer reviews</h3>']
        for r in reviews:
            text = r.get("text") or ""
            src_name = esc(clean_dashes(r.get("source") or "Review site"))
            if r.get("summary"):
                parts.append(f'<p class="reviewer-note"><strong>What reviewers say:</strong> '
                             f'{esc(clean_dashes(text))} '
                             f'<span class="src">, a summary of reviews on {src_name}</span></p>')
            else:
                parts.append(f'<blockquote>&ldquo;{esc(text)}&rdquo;'
                             f'<footer>via {src_name}</footer></blockquote>')
        parts.append("</div>")
        rev_html = "".join(parts)
    article_html = article_for(kw_slug, b.get("name"))
    article_block = (f'<div class="biz-article">{article_html}</div>'
                     if article_html else "")
    actions = []
    if b.get("website"):
        actions.append(f'<a class="btn" href="{esc(web_url(b["website"]))}" '
                       f'rel="nofollow noopener" target="_blank">Visit website</a>')
    if b.get("phone"):
        actions.append(f'<a class="btn btn-call" href="tel:{esc(tel_link(b["phone"]))}">'
                       f'Call {esc(b["phone"])}</a>')
    actions_html = (f'<div class="biz-actions">{"".join(actions)}</div>'
                    if actions else "")
    return f"""<article class="biz" id="{biz_id}">
{photo}
<div class="biz-body">
<div class="biz-head"><span class="rank-badge">#{rank}</span><h2>{name_e}</h2></div>
{rating_html}
{best_for_html}
{facts_html}
{chips}
{article_block}
{rev_html}
{actions_html}
</div>
</article>"""

# ---------------------------------------------------------------- keyword pages
_SOURCE_KEYWORDS = ["Google", "Healthgrades", "DealerRater", "Yelp", "WebMD",
                    "TripAdvisor", "CARFAX", "Birdeye", "RealSelf", "Vitals",
                    "RateMDs", "BBB", "Zola", "The Knot", "WeddingWire",
                    "TrustReviewers", "Facebook", "Groupon", "DoorDash",
                    "Tebra", "Manta", "Healthline"]

def data_sources(k):
    """Canonical review source names actually present in this list's reviews,
    most frequent first, capped at four. Used for the intro line only."""
    from collections import Counter
    counts = Counter()
    for b in k["businesses"]:
        for r in b.get("reviews") or []:
            src = (r.get("source") or "").lower()
            for canon in _SOURCE_KEYWORDS:
                if canon.lower() in src:
                    counts[canon] += 1
                    break
    return [s for s, _c in counts.most_common(4)]

def _join_and(items):
    items = list(items)
    if not items:
        return ""
    if len(items) == 1:
        return items[0]
    return ", ".join(items[:-1]) + " and " + items[-1]

def biz_anchor_id(name, seen):
    """Unique in page anchor id for a business card, e.g. biz-drivetime-used-cars."""
    base = "biz-" + slugify(name or "business")
    slug = base
    n = 2
    while slug in seen:
        slug = f"{base}-{n}"
        n += 1
    seen.add(slug)
    return slug

def comparison_table(k, biz_ids):
    """Quick comparison table. The extra column uses price_range when any
    business on the list has one, otherwise the business's first service
    as 'Known for'. Every value comes from the data, nothing is invented."""
    has_price = any(b.get("price_range") for b in k["businesses"])
    col_label = "Price range" if has_price else "Known for"
    rows = []
    for i, b in enumerate(k["businesses"], start=1):
        if b.get("rating") is not None:
            rc = b.get("review_count")
            rating_cell = (f"{float(b['rating']):g} "
                           f"({int(rc):,} reviews)" if rc is not None
                           else f"{float(b['rating']):g}")
        else:
            rating_cell = "No rating yet"
        if has_price:
            col_value = b.get("price_range") or ""
        else:
            services = b.get("services") or []
            col_value = clean_dashes(services[0]) if services else ""
        best_for = best_for_display(k["slug"], b) or ""
        rows.append(
            f'<tr><td class="rank-cell">#{i}</td>'
            f'<td><a href="#{biz_ids[i - 1]}">{esc(b.get("name") or "")}</a></td>'
            f'<td class="rating-cell">{esc(rating_cell)}</td>'
            f'<td>{esc(col_value)}</td>'
            f'<td>{esc(best_for)}</td></tr>'
        )
    return (f'<div class="table-scroll"><table class="compare">'
            f'<caption>Quick comparison</caption>'
            f'<thead><tr><th scope="col">Rank</th><th scope="col">Name</th>'
            f'<th scope="col">Rating (review count)</th>'
            f'<th scope="col">{esc(col_label)}</th>'
            f'<th scope="col">Best for</th></tr></thead>'
            f'<tbody>{"".join(rows)}</tbody></table></div>')

def _price_key(value):
    """Sort key for price_range strings: nightly dollar amounts numerically,
    bare $ symbols by how many there are, so $ sorts before $$ before $$$."""
    m = re.search(r"(\d+)", value or "")
    if m:
        return (1, int(m.group(1)))
    return (0, (value or "").count("$"))

def faq_for(k):
    """(question, answer) pairs computed only from this list's data.
    A question is only asked when the data can answer it."""
    from collections import Counter
    n = len(k["businesses"])
    topic = plural_topic(k["keyword"])
    top = k["businesses"][0] if k["businesses"] else None
    faqs = []
    q = f"How many {topic} did you rank in Albuquerque?"
    a = f"We ranked {n} {topic} in Albuquerque for this list."
    if n < 10:
        a += (" That is every business in this category with enough verified "
              "review data to rank.")
    faqs.append((q, a))
    if top:
        name = top.get("name")
        rating = top.get("rating")
        rc = top.get("review_count")
        q = "Who ranks first on this list?"
        if rating is not None and rc is not None:
            a = (f"{name} ranks first, with a {float(rating):g} star rating "
                 f"from {int(rc):,} reviews.")
        elif rating is not None:
            a = f"{name} ranks first, with a {float(rating):g} star rating."
        else:
            a = (f"{name} ranks first on this list. No public star rating "
                 f"was available for it.")
        faqs.append((q, a))
    rated = [b for b in k["businesses"] if b.get("review_count")]
    if rated:
        most = max(rated, key=lambda b: b.get("review_count") or 0)
        faqs.append((
            "Which business on this list has the most reviews?",
            f"{most.get('name')} has the most reviews on this list, "
            f"{int(most['review_count']):,}.",
        ))
    prices = sorted({b["price_range"] for b in k["businesses"] if b.get("price_range")},
                    key=_price_key)
    if prices:
        if len(prices) == 1:
            a = f"Every business on this list that shows a price shows {prices[0]}."
        else:
            a = (f"Listed prices on this page run from {prices[0]} "
                 f"to {prices[-1]}.")
        faqs.append(("What price range should I expect?", a))
    else:
        with_hours = sum(1 for b in k["businesses"] if b.get("hours"))
        faqs.append((
            f"Do the businesses on this list show their hours?",
            f"{with_hours} of {n} businesses on this list show their hours "
            f"on this page.",
        ))
    svc_counts = Counter()
    for b in k["businesses"]:
        for s in set(b.get("services") or []):
            svc_counts[s] += 1
    if svc_counts:
        svc, count = svc_counts.most_common(1)[0]
        faqs.append((
            "What services come up most often?",
            f"The most common service on this list is {clean_dashes(svc)}, "
            f"listed by {count} of {n} businesses.",
        ))
    return [(q, clean_dashes(a)) for q, a in faqs]

def faq_schema(faqs):
    return {
        "@context": "https://schema.org",
        "@type": "FAQPage",
        "mainEntity": [
            {"@type": "Question", "name": q,
             "acceptedAnswer": {"@type": "Answer", "text": a}}
            for q, a in faqs
        ],
    }

def keyword_page(k):
    n = len(k["businesses"])
    title = k["title"]
    desc = (f"The top {n} {plural_topic(k['keyword'])} in Albuquerque, NM, real ratings, customer "
            f"reviews, addresses, phone numbers and photos. Updated {BUILD_DATE_STR}.")
    sources = data_sources(k)
    sources_text = _join_and(sources) if sources else "public review sites"
    intro = (f"We ranked the top {n} {plural_topic(k['keyword'])} in Albuquerque, New Mexico, "
             f"using public reviews from {sources_text}.")
    intro2 = (f"Last updated {BUILD_DATE_STR}. Rankings use one formula, rating times "
              f"log10 of review count plus one, so a high rating backed by many reviews ranks first.")
    seen_ids = set()
    biz_ids = [biz_anchor_id(b.get("name"), seen_ids) for b in k["businesses"]]
    cards = "\n".join(
        biz_card(b, k["slug"], i + 1, biz_ids[i])
        for i, b in enumerate(k["businesses"])
    )
    jump_links = "".join(
        f'<a href="#{biz_ids[i]}">#{i + 1} {esc(b.get("name") or "")}</a>'
        for i, b in enumerate(k["businesses"])
    )
    jump_bar = (f'<nav class="jump-bar" aria-label="Jump to a business">'
                f'<span class="jump-label">Jump to</span>{jump_links}</nav>')
    disclaimer_html = ""
    if k["category_slug"] in ("doctors-and-health", "legal-services"):
        disclaimer_html = (f'<p class="disclaimer">{esc(REVIEW_DISCLAIMER)}</p>')
    faqs = faq_for(k)
    faq_html = ""
    if faqs:
        items = "".join(
            f'<div class="faq-item"><h3>{esc(q)}</h3><p>{esc(a)}</p></div>'
            for q, a in faqs
        )
        faq_html = (f'<section class="faq" aria-label="Frequently asked questions">'
                    f'<h2>Frequently asked questions</h2>{items}</section>')
    # Related lists only, capped: linking every keyword page from every
    # other page made this section ~20 KB / 218 links at 219 pages and
    # would reach ~56 KB / 615 links at 616 pages, diluting internal
    # linking and bloating every page. Same-category lists (max 12)
    # plus the category hub keep discovery via hubs and the sitemap.
    others = [o for o in keywords
              if o["slug"] != k["slug"]
              and k["category_slug"]
              and o["category_slug"] == k["category_slug"]][:12]
    more = "".join(
        f'<li><a href="/{o["slug"]}/">{esc(o["title"])}</a></li>' for o in others
    )
    if k["category_slug"]:
        more += (f'<li><a href="/categories/{k["category_slug"]}/">'
                 f'All {esc(k["category"])} lists</a></li>')
    cat_crumb = (f'<a href="/categories/{k["category_slug"]}/">{esc(k["category"])}</a>'
                 if k["category_slug"] else f'<a href="/categories/">{esc(k["category"])}</a>')
    body = f"""<div class="wrap">
<div class="page-head">
<p class="crumbs"><a href="/">Home</a> &rsaquo; {cat_crumb} &rsaquo; {esc(title)}</p>
<h1>{esc(title)}</h1>
<p class="intro">{esc(clean_dashes(intro))}</p>
<p class="intro">{esc(clean_dashes(intro2))}</p>
{disclaimer_html}
</div>
{jump_bar}
{comparison_table(k, biz_ids)}
<div class="biz-list">
{cards}
</div>
{how_we_rank_section()}
{faq_html}
<section class="more-lists"><h2>More top 10 lists in Albuquerque</h2>
<ul>{more}</ul></section>
</div>"""
    extra = json_ld(keyword_schema(k))
    if faqs:
        extra += "\n" + json_ld(faq_schema(faqs))
    return page_shell(f"{title} | {SITE_NAME}", desc, f"{k['slug']}/", body,
                      extra_head=extra,
                      adsense=k["slug"] not in ADSENSE_EXCLUDED_SLUGS)

# ---------------------------------------------------------------- homepage
def category_card(cat):
    img, img_name = cat_photo(cat)
    n_lists = len(cat["keywords"])
    first_kw = by_slug.get(slugify(cat["keywords"][0])) if cat["keywords"] else None
    top_line = ""
    if first_kw:
        top = top_pick(first_kw)
        if top:
            top_line = (f'<p class="cat-meta">Top pick: <strong>{esc(top["name"])}</strong> '
                        f'{stars_html(top.get("rating"), top.get("review_count"))}</p>')
    photo_html = ""
    if img:
        photo_html = (f'<div class="cat-photo"><img src="{esc(img)}" '
                      f'alt="Photo of {esc(img_name)} in Albuquerque" loading="lazy" '
                      f'referrerpolicy="no-referrer"></div>')
    badge = "Coming soon" if n_lists == 0 else f"{n_lists} top 10 {'list' if n_lists == 1 else 'lists'}"
    return f"""<article class="cat-card">
{photo_html}
<div class="cat-body">
<span class="count-badge">{badge}</span>
<h3><a href="/categories/{cat["slug"]}/">{esc(cat["name"])}</a></h3>
<p class="cat-tag">{esc(cat["tag"])}</p>
{top_line}
</div>
</article>"""

def guide_card(k):
    top = top_pick(k)
    img = None
    if top:
        img, _alt = display_image(top)
    top_line = ""
    if top:
        top_line = (f'<p class="top-pick">#1: <strong>{esc(top["name"])}</strong> '
                    f'{stars_html(top.get("rating"), top.get("review_count"))}</p>')
    photo_html = ""
    if img:
        photo_html = (f'<div class="guide-photo"><img src="{esc(img)}" '
                      f'alt="Photo of {esc(top["name"])}" loading="lazy"></div>')
    return f"""<article class="guide-card">
{photo_html}
<div class="guide-body">
<span class="count-badge">Top {len(k["businesses"])}</span>
<h3><a href="/{k["slug"]}/">{esc(k["title"])}</a></h3>
{top_line}
<p><a href="/{k["slug"]}/">Read the full top 10 &rsaquo;</a></p>
</div>
</article>"""

def homepage():
    cat_cards = "".join(category_card(c) for c in CATEGORIES)
    featured = "".join(guide_card(by_slug[slugify(kw)]) for kw in FEATURED_KEYWORDS
                       if slugify(kw) in by_slug)
    latest_items = ""
    for kw in reversed(LATEST_KEYWORDS[-8:]):
        k = by_slug.get(slugify(kw))
        if not k:
            continue
        top = top_pick(k)
        top_line = ""
        if top:
            top_line = (f'<span class="top-pick">#1: {esc(top["name"])} '
                        f'{stars_html(top.get("rating"), top.get("review_count"))}</span>')
        latest_items += (f'<li><span class="new-badge">New</span> '
                         f'<a href="/{k["slug"]}/">{esc(k["title"])}</a>{top_line}</li>')
    index_items = "".join(
        f'<li><a href="/{k["slug"]}/">{esc(k["title"])}</a> '
        f'<span class="count-badge">Top {len(k["businesses"])}</span></li>'
        for k in keywords
    )
    body = f"""<section class="hero">
<div class="hero-inner">
<div class="hero-copy">
<p class="hero-eyebrow">Albuquerque&rsquo;s independent business directory</p>
<h1>Find the best businesses in Albuquerque.</h1>
<p class="lede">Independent top 10 rankings built from real ratings and real customer reviews. Every business is researched by hand. No ads, no paid placements, no shortcuts.</p>
<div class="search-box">
<label for="kw-search" class="sr-only" style="position:absolute;left:-9999px">Search lists</label>
<input type="search" id="kw-search" placeholder="Search, try &lsquo;dentist&rsquo;, &lsquo;plumber&rsquo;, &lsquo;restaurants&rsquo;&hellip;" autocomplete="off">
<div class="search-results" id="kw-results" hidden></div>
</div>
<p class="trust-line"><strong>{len(keywords)} top 10 lists</strong> &middot; <strong>{TOTAL_BUSINESSES} businesses reviewed</strong> &middot; Updated November 2026</p>
</div>
<figure class="hero-visual">
<img src="{HERO_PHOTO}" alt="Hotel Chaco in Albuquerque" width="{HERO_PHOTO_WIDTH}" height="{HERO_PHOTO_HEIGHT}" fetchpriority="high">
<figcaption>Hotel Chaco, Albuquerque</figcaption>
</figure>
</div>
</section>
<div class="stats-band"><div class="stats">
<div class="stat"><strong>{len(keywords)}</strong><span>top 10 lists live</span></div>
<div class="stat"><strong>{TOTAL_BUSINESSES}</strong><span>businesses reviewed</span></div>
<div class="stat"><strong>100%</strong><span>independent, no paid spots</span></div>
<div class="stat"><strong>Nov 2026</strong><span>last updated</span></div>
</div></div>
<div class="wrap">
<section class="section" id="categories">
<p class="eyebrow">Browse by category</p>
<h2>What are you looking for?</h2>
<p class="section-sub">Every list is ranked from real ratings and real customer reviews. Pick a category and start with the top 10.</p>
<div class="grid">{cat_cards}</div>
</section>
<section class="section" id="featured">
<p class="eyebrow">Featured guides</p>
<h2>Most read this week</h2>
<p class="section-sub">The lists Albuquerque locals open first, with full write ups on every business.</p>
<div class="featured-grid">{featured}</div>
</section>
</div>
<section class="section-band"><div class="wrap">
<section class="section" id="how-we-rank">
<p class="eyebrow">How we rank</p>
<h2>Three steps, no shortcuts</h2>
<p class="section-sub">Here is the whole method, in plain words. <a href="/how-we-rank/">Read the full method</a></p>
<div class="steps">
<div class="step"><span class="step-num">1</span><h3>We check the numbers</h3><p>We look at real ratings and review counts on Google, Yelp and other review sites. A place needs real customers behind it, not just a pretty website.</p></div>
<div class="step"><span class="step-num">2</span><h3>We read what people actually wrote</h3><p>Star counts only tell part of the story, so we read the reviews. We look for the same praise and the same complaints coming up again and again.</p></div>
<div class="step"><span class="step-num">3</span><h3>We rank, and no one can pay to move up</h3><p>The order comes from the data. Businesses cannot pay for a better spot, and we say so plainly when a list is short because the data is thin.</p></div>
</div>
</section>
</div></section>
<div class="wrap">
<section class="section" id="latest">
<p class="eyebrow">Fresh off the list</p>
<h2>Latest guides</h2>
<p class="section-sub">New top 10 lists, researched and published this month.</p>
<ul class="latest-list">{latest_items}</ul>
<p><a href="#all-lists">View all {len(keywords)} top 10 lists &rsaquo;</a></p>
</section>
<section class="section" id="all-lists">
<p class="eyebrow">Every list on the site</p>
<h2>All top 10 lists</h2>
<p class="section-sub">Search every ranking, or scroll the full list.</p>
<ul class="kw-index" id="kw-index">{index_items}</ul>
<p class="no-results" id="kw-no-results" style="display:none">No lists match that search yet. Try another keyword.</p>
</section>
<section class="cta-band">
<h2>Looking for something specific?</h2>
<p>Search the full list of top 10 rankings, or browse by category to find the best rated businesses near you.</p>
<p><a class="btn" href="/categories/">Browse all categories</a></p>
</section>
</div>
<script src="/assets/search.js?v={JS_HASH}" defer></script>"""
    return page_shell(
        f"{SITE_NAME} | Top 10 Businesses in Albuquerque, NM",
        "The Best Albuquerque ranks the top 10 businesses in Albuquerque, NM in every category, "
        "real ratings, customer reviews, addresses and photos. Updated November 2026.",
        "",
        body,
        extra_head='<link rel="preload" as="image" href="' + HERO_PHOTO + '" fetchpriority="high">\n<link rel="describedby" href="https://thebestalbuquerque.com/llms.txt">\n<meta name="msvalidate.01" content="6F82529CB426F0484D612088516C5AC5" />\n' + json_ld(homepage_schema()),
    )

# ---------------------------------------------------------------- category hubs
def category_hub_page(cat):
    cards = []
    for kw in cat["keywords"]:
        k = by_slug.get(slugify(kw))
        if not k:
            continue
        top = top_pick(k)
        img = None
        if top:
            img, _alt = display_image(top)
        photo_html = ""
        if img:
            photo_html = (f'<div class="cat-photo"><img src="{esc(img)}" '
                          f'alt="Photo of {esc(top["name"])}" loading="lazy"></div>')
        top_line = ""
        if top:
            top_line = (f'<p class="cat-meta">Top pick: <strong>{esc(top["name"])}</strong> '
                        f'{stars_html(top.get("rating"), top.get("review_count"))}</p>')
        cards.append(f"""<article class="cat-card">
{photo_html}
<div class="cat-body">
<span class="count-badge">Top {len(k["businesses"])}</span>
<h3><a href="/{k["slug"]}/">{esc(k["title"])}</a></h3>
{top_line}
<p class="cat-meta"><a href="/{k["slug"]}/">Read the full top 10 &rsaquo;</a></p>
</div>
</article>""")
    other_cats = "".join(
        f'<li><a href="/categories/{c["slug"]}/">{esc(c["name"])}</a></li>'
        for c in CATEGORIES if c["slug"] != cat["slug"]
    )
    body = f"""<div class="wrap">
<div class="page-head">
<p class="crumbs"><a href="/">Home</a> &rsaquo; <a href="/categories/">Categories</a> &rsaquo; {esc(cat["name"])}</p>
<h1>{esc(cat["name"])}</h1>
<p class="intro">{esc(cat["desc"])}</p>
</div>
<div class="grid" style="margin-top:1.5rem">{"".join(cards) if cards else '<p class="intro">Top 10 lists for this category are coming soon. We are researching the best rated businesses now.</p>'}</div>
<section class="more-lists"><h2>Browse other categories</h2>
<ul>{other_cats}</ul></section>
</div>"""
    desc = (f"Top 10 {cat['name'].lower()} in Albuquerque, NM, ranked by real customer "
            f"reviews. Updated {UPDATED}.")
    return page_shell(f"{cat['name']} in Albuquerque | {SITE_NAME}", desc,
                      f"categories/{cat['slug']}/", body)

def categories_index_page():
    cards = "".join(category_card(c) for c in CATEGORIES)
    body = f"""<div class="wrap">
<div class="page-head">
<p class="crumbs"><a href="/">Home</a> &rsaquo; Categories</p>
<h1>Browse by category</h1>
<p class="intro">Every ranking on the site, grouped by category. Each list shows the top 10 businesses, ranked by real ratings and real customer reviews.</p>
</div>
<div class="grid" style="margin-top:1.5rem">{cards}</div>
</div>"""
    return page_shell(f"Categories | {SITE_NAME}",
                      "Browse all top 10 business rankings in Albuquerque, NM by category.",
                      "categories/", body)

# ---------------------------------------------------------------- essential pages
CONTACT_SCRIPT = """<script>
function sendContact(e) {
  e.preventDefault();
  var f = document.getElementById('contact-form');
  var name = f.elements['name'].value.trim();
  var email = f.elements['email'].value.trim();
  var subject = f.elements['subject'].value.trim();
  var message = f.elements['message'].value.trim();
  var body = 'Name: ' + name + '\\nEmail: ' + email + '\\n\\n' + message;
  window.location.href = 'mailto:meetdjhammu@gmail.com?subject='
    + encodeURIComponent(subject) + '&body=' + encodeURIComponent(body);
  document.getElementById('form-success').style.display = 'block';
  return false;
}
</script>"""

def about_page():
    body = """<div class="wrap-narrow"><div class="page-head prose">
<p class="crumbs"><a href="/">Home</a> &rsaquo; About</p>
<h1>About The Best Albuquerque</h1>
<p class="lede">We started this site with a simple idea. Albuquerque has a lot of great local businesses, and finding the best one should not take hours of scrolling through mixed reviews and sponsored results.</p>
<h2>What we do</h2>
<p>We research local businesses across Albuquerque and rank the top 10 in each category, from dentists and plumbers to restaurants and car dealerships. Every ranking is built from real customer ratings and real reviews on Google, Yelp and other review sites. Every business on a list gets a short write up: what stands out, who it suits, and one honest drawback, plus the key facts you need to decide, like address, hours and services.</p>
<h2>Why we built it</h2>
<p>When you search for a dentist or a plumber, you mostly get ads, or lists that read like they were written by a machine. We wanted something better: a site that feels like a neighbor who already did the homework. Someone who read the reviews, checked the ratings, and can tell you plainly who is worth calling first.</p>
<h2>How we stay independent</h2>
<p>No business can pay to be ranked, and no business can pay to move up a list. The order comes from the data. If a list is short, we say so, and we say why. We would rather show you five solid, verified businesses than pad a list to ten with names we cannot stand behind.</p>
<p>The site carries advertising to cover its costs. Advertisers have no say in our rankings, and we do not accept sponsored positions on any list.</p>
<h2>Who this is for</h2>
<p>Anyone who lives in Albuquerque, or is visiting, and wants a straight answer to a simple question: who is actually the best at this? If this site saves you one bad appointment or one disappointing dinner, it did its job.</p>
<h2>Get in touch</h2>
<p>Found a great business we missed? Spotted something wrong on a page? <a href="/contact/">Send us a message</a>. We read everything.</p>
</div></div>"""
    return page_shell(f"About | {SITE_NAME}",
                      "What The Best Albuquerque is, why it exists, and how it ranks the top 10 businesses in Albuquerque, NM.",
                      "about/", body, extra_head=json_ld(about_schema()))

def contact_page():
    body = f"""<div class="wrap-narrow"><div class="page-head prose">
<p class="crumbs"><a href="/">Home</a> &rsaquo; Contact</p>
<h1>Contact Us</h1>
<p class="lede">Questions, corrections, or a business you think belongs on a list? We would love to hear from you.</p>
<p>You can email us directly at <a href="mailto:{CONTACT_EMAIL}">{CONTACT_EMAIL}</a>, or use the form below. The form opens your own email app with the message addressed to us, so nothing you write is stored on this site.</p>
<form class="contact-form" id="contact-form" onsubmit="return sendContact(event)">
<label>Your name
<input type="text" name="name" required autocomplete="name"></label>
<label>Your email
<input type="email" name="email" required autocomplete="email"></label>
<label>Subject
<input type="text" name="subject" required></label>
<label>Message
<textarea name="message" rows="6" required></textarea></label>
<button type="submit">Send email</button>
<p class="form-note">This opens your email app with the message addressed to {CONTACT_EMAIL}. If your email app does not open, just send an email to that address directly.</p>
<p class="form-success" id="form-success">Your email app should have opened with the message ready to send. Thanks for writing to us.</p>
</form>
</div></div>"""
    return page_shell(f"Contact | {SITE_NAME}",
                      "Contact The Best Albuquerque. Send a question, a correction, or suggest a business for a top 10 list.",
                      "contact/", body,
                      extra_head=CONTACT_SCRIPT + "\n" + json_ld(contact_schema()))

def privacy_page():
    body = """<div class="wrap-narrow"><div class="page-head prose">
<p class="crumbs"><a href="/">Home</a> &rsaquo; Privacy Policy</p>
<h1>Privacy Policy</h1>
<p class="lede">This page explains what information The Best Albuquerque collects, how advertising cookies work on this site, and the choices you have.</p>
<h2>What we collect ourselves</h2>
<p>We do not run user accounts, and we do not ask you to sign in. We do not collect your name, address, or browsing history ourselves. If you use the contact form, your own email app sends us a message, and the only information we receive is what you choose to write in it. We use that information only to reply to you.</p>
<h2>Advertising and cookies</h2>
<p>This site shows advertising through Google AdSense. Third party vendors, including Google, use cookies to serve ads based on your prior visits to this website or other websites. Google's use of advertising cookies enables it and its partners to serve ads to you based on your visit to this site and other sites on the Internet.</p>
<p>Third parties may be placing and reading cookies on your browser, or using web beacons or IP addresses to collect information, as a result of ad serving on this website. Cookies and similar identifiers help Google and its partners measure ads, limit how often you see the same ad, and, where you allow it, personalize the ads you see.</p>
<p>Other third party vendors and ad networks may also serve ads on this site through Google's advertising services, and their cookies may be used to serve ads here as well.</p>
<h2>Your choices</h2>
<p>You may opt out of personalized advertising by visiting <a href="https://www.google.com/settings/ads" rel="noopener">Google Ads Settings</a>. You can also opt out of some third party vendors' use of cookies for personalized advertising by visiting <a href="https://www.aboutads.info" rel="noopener">www.aboutads.info</a>. Most browsers also let you block or delete cookies in their settings, though some site features may work less well if you do.</p>
<p>To learn more about how Google uses information from sites that use its services, see <a href="https://policies.google.com/technologies/partner-sites" rel="noopener">How Google uses data when you use our partners' sites or apps</a>.</p>
<h2>Photos and business information</h2>
<p>Business names, addresses, phone numbers, hours, ratings, reviews and photos on this site come from public listings and the businesses themselves. Photos shown on this site are hosted by us alongside our pages, from copies of photos the businesses or review sites published publicly. If you are a business owner and want a photo or listing corrected or removed, email us and we will act on it promptly.</p>
<h2>Links to other sites</h2>
<p>Our pages link out to business websites, Google, Yelp and other review sites. Those sites have their own privacy policies, and we are not responsible for how they handle your information once you leave our site.</p>
<h2>Children</h2>
<p>This site is written for a general adult audience choosing local businesses. It is not directed at children under 13, and we do not knowingly collect personal information from children.</p>
<h2>Changes to this policy</h2>
<p>If this policy changes, we will update this page and the date below.</p>
<p>Last updated: December 2026. Questions? Email us at <a href="mailto:meetdjhammu@gmail.com">meetdjhammu@gmail.com</a>.</p>
</div></div>"""
    return page_shell(f"Privacy Policy | {SITE_NAME}",
                      "Privacy policy for The Best Albuquerque. How advertising cookies work on this site and the choices you have.",
                      "privacy-policy/", body)

def terms_page():
    body = """<div class="wrap-narrow"><div class="page-head prose">
<p class="crumbs"><a href="/">Home</a> &rsaquo; Terms of Service</p>
<h1>Terms of Service</h1>
<p class="lede">Plain words first: this site shares research to help you choose local businesses. It is not a promise that any business is right for you.</p>
<h2>Using this site</h2>
<p>You are welcome to read, share and link to our pages. Please do not copy large parts of the site and present them as your own work, and do not use the site in a way that breaks the law or harms other people.</p>
<h2>Accuracy</h2>
<p>We work hard to keep ratings, review counts, addresses, phone numbers, hours and photos accurate, and we refresh our lists regularly. But businesses change hours, move, close, and collect new reviews every day. We cannot guarantee that every detail is current at the moment you read it, so please confirm the details that matter with the business before you go.</p>
<h2>Reviews and ratings</h2>
<p>Ratings and review quotes on this site come from Google, Yelp and other public review sites, and we name the source wherever we can. Reviews are the opinions of the customers who wrote them, not ours.</p>
<h2>No paid placement</h2>
<p>No business can pay to appear on a list or to move up a ranking. If a business ever offers payment for placement, we turn it down.</p>
<h2>Advertising</h2>
<p>This site carries advertising served by Google AdSense and its partners. Ads are labeled by the ad network and are separate from our rankings. Advertisers do not influence which businesses we list or the order they appear in, and an ad appearing on a page is not an endorsement of the advertiser.</p>
<h2>Copyright</h2>
<p>Our rankings, write ups and site design are our own work. Business names and trademarks belong to their owners. Photos come from the businesses themselves or public listings, and short review quotes are credited to their source. If you believe something on this site infringes your copyright, email us with the page address and we will review and remove it promptly if the claim checks out.</p>
<h2>Links to other sites</h2>
<p>Pages on this site link to business websites and review platforms. We do not control those sites and are not responsible for their content, prices, or services.</p>
<h2>Changes</h2>
<p>We may update these terms from time to time. The date below shows the latest version.</p>
<p>Last updated: December 2026. Questions? Email us at <a href="mailto:meetdjhammu@gmail.com">meetdjhammu@gmail.com</a>.</p>
</div></div>"""
    return page_shell(f"Terms of Service | {SITE_NAME}",
                      "Terms of service for The Best Albuquerque.",
                      "terms-of-service/", body)

def how_we_rank_page():
    body = """<div class="wrap-narrow"><div class="page-head prose">
<p class="crumbs"><a href="/">Home</a> &rsaquo; How We Rank</p>
<h1>How We Rank</h1>
<p class="lede">Every top 10 list on this site is built the same way: one formula, real ratings, real reviews, and no paid placement. Here is the full method, in plain words.</p>
<h2>The formula</h2>
<p>Each business gets one score: score equals its star rating times log10 of its review count plus one. In symbols: score = rating x log10(review count + 1). The list is sorted highest score first.</p>
<p>Why this shape? The rating says how happy customers were. The log of the review count says how much evidence sits behind that rating, without letting a huge review count swamp everything else. A 4.9 from 3,434 reviews scores about 17.3, while a perfect 5.0 from a single review scores about 1.5, so the well reviewed business ranks first even though its stars are a touch lower.</p>
<p>Worked example: a business rated 4.8 with 99 reviews scores 4.8 times log10 of 100, which is 4.8 times 2, or 9.6. A business rated 5.0 with 9 reviews scores 5.0 times log10 of 10, which is 5.0 times 1, or 5.0. The 4.8 wins, because 99 happy customers outweigh 9.</p>
<p>Two edge cases. A business with no public star rating has no score to compute, so it sorts last, after every rated business. And a business with fewer than 20 reviews carries a Limited reviews flag on its card, so you can see at a glance when a high rating rests on very little evidence. When two businesses land on exactly the same score, they are ordered alphabetically, so the order is always reproducible.</p>
<h2>Step 1: We check the numbers</h2>
<p>We start with ratings and review counts from Google, Yelp and other public review sites. A business needs real customers behind it. A perfect score from three reviews does not beat a 4.8 from two thousand reviews, and we say so when a small review count is doing the heavy lifting.</p>
<h2>Step 2: We read what people actually wrote</h2>
<p>Star counts only tell part of the story, so we read the reviews. We look for the same praise and the same complaints coming up again and again. When we quote a customer, we name the source. When no direct quote was available, we say clearly that the note is a summary of what reviewers say, not a quote.</p>
<h2>Step 3: We rank, and no one can pay to move up</h2>
<p>The order comes from the formula above, nothing else. Businesses cannot pay for a better spot. There are no sponsored positions on any list, and no business gets a heads up before a list goes live. The site carries advertising, and ads never change a score or a position.</p>
<h2>When a list is short</h2>
<p>Sometimes a category only has a few businesses with enough verified review data to rank honestly. When that happens, we publish a shorter list and say so on the page, instead of padding it with businesses we cannot stand behind.</p>
<h2>Photos</h2>
<p>Every business gets one real photo, from the business itself, a public listing, or a real customer photo. If we cannot verify a photo belongs to that business, we leave the photo out rather than use a stock image or a photo of the wrong place.</p>
<h2>How often we update</h2>
<p>Lists are refreshed regularly, because ratings and review counts move. Each page shows when it was last updated. If you spot a closed business, a wrong address, or a rating that has moved a lot, <a href="/contact/">tell us</a> and we will check it.</p>
</div></div>"""
    return page_shell(f"How We Rank | {SITE_NAME}",
                      "How The Best Albuquerque ranks the top 10 businesses in each category: real ratings, real reviews, no paid placement.",
                      "how-we-rank/", body)

# ---------------------------------------------------------------- write
def write_page(rel_path, html_text):
    dest = OUT / rel_path
    dest.parent.mkdir(parents=True, exist_ok=True)
    dest.write_text(html_text, encoding="utf-8")

def write_llms_txt():
    """Write public/llms.txt (llmstxt.org format) on every build.

    PageSpeed's Agentic Browsing audit fetches /llms.txt and fails it when
    the file loads without an H1, without a link, or under 50 characters.
    The host used to answer that path with the homepage HTML (200), which
    failed the audit. A real file, regenerated from the live keyword and
    category data, fixes it and gives AI agents a proper map of the site.
    """
    lines = []
    lines.append(f"# {SITE_NAME}")
    lines.append("")
    lines.append(
        f"> {SITE_NAME} is an independent directory of the best businesses "
        f"in Albuquerque, New Mexico. It publishes hand researched top 10 "
        f"lists built from real ratings and real customer reviews, with one "
        f"real photo per business. No paid placements; advertising never influences rankings. "
        f"{len(keywords)} top 10 lists, {TOTAL_BUSINESSES} businesses reviewed. "
        f"Updated {UPDATED}."
    )
    lines.append("")
    lines.append(
        "Every list is ranked by one formula: rating times log10 of review "
        "count plus one. Businesses with under 20 reviews are flagged "
        "Limited reviews, never excluded. Rankings reflect public reviews, "
        "not professional endorsement."
    )
    lines.append("")
    covered = set()
    for cat in CATEGORIES:
        kws = [k for k in keywords if k["keyword"] in cat["keywords"]]
        if not kws:
            continue
        lines.append(f"## {cat['name']}")
        for k in kws:
            covered.add(k["keyword"])
            top = k["businesses"][0] if k["businesses"] else None
            note = "Top 10, ranked from real ratings and customer reviews."
            if top and top.get("rating") is not None:
                note = (f"Top 10. Highest ranked: {top['name']} "
                        f"({top['rating']}, {top.get('review_count', 0)} reviews).")
            lines.append(f"- [{k['title']}]({DOMAIN}/{k['slug']}/): {note}")
        lines.append("")
    rest = [k for k in keywords if k["keyword"] not in covered]
    if rest:
        lines.append("## More top 10 lists")
        for k in rest:
            lines.append(f"- [{k['title']}]({DOMAIN}/{k['slug']}/): Top 10, ranked from real ratings and customer reviews.")
        lines.append("")
    lines.append("## About this site")
    for title, path, note in [
        ("About", "about/", "What this site is and how it stays independent."),
        ("How We Rank", "how-we-rank/", "The ranking formula and the research behind every list."),
        ("Categories", "categories/", "Browse all top 10 lists by category."),
        ("Contact", "contact/", "Get in touch, suggest a business, or report a mistake."),
    ]:
        lines.append(f"- [{title}]({DOMAIN}/{path}): {note}")
    lines.append("")
    (OUT / "llms.txt").write_text("\n".join(lines), encoding="utf-8")


def write_agent_files():
    """Write the 404 page and the _redirects rules for agent discovery paths.

    The host answers unknown paths with the homepage HTML (200), so the
    Agentic Resource Discovery paths /.well-known/ard.json and
    /.well-known/ai-catalog.json used to return HTML and fail PageSpeed's
    ARD manifest audit. This site offers no MCP servers, agents or APIs,
    so there is no manifest to publish; the correct answer for those
    paths is a clean 404, which makes the audit not applicable. These
    _redirects rules force that, and the branded 404 page is served.
    """
    body = """<div class="wrap-narrow"><div class="page-head prose">
<p class="crumbs"><a href="/">Home</a> &rsaquo; Page not found</p>
<h1>That page does not exist</h1>
<p class="lede">The link you followed may be out of date, or the page may have moved. Try the homepage, or search the lists below.</p>
<p><a href="/">Back to the homepage &rsaquo;</a></p>
</div></div>"""
    write_page("404.html", page_shell(f"Page Not Found | {SITE_NAME}",
               "The page you were looking for does not exist on The Best Albuquerque.",
               "", body, extra_head='<meta name="robots" content="noindex">',
               adsense=False))
    # Keep the 301s for the 7 duplicate pages deleted 2026-12-03 plus
    # roofers -> roofing in this generated file: writing only the two
    # .well-known rules here wiped them on every rebuild (found in the
    # 2026-12-18 bank dry run).
    (OUT / "ads.txt").write_text(
        "google.com, pub-3754629422589053, DIRECT, f08c47fec0942fa0\n",
        encoding="utf-8")
    (OUT / "_redirects").write_text(
        "/.well-known/ard.json /404.html 404\n"
        "/.well-known/ai-catalog.json /404.html 404\n"
        "/best-food-albuquerque/ /best-places-to-eat-in-albuquerque/ 301\n"
        "/best-food-places-in-albuquerque/ /best-places-to-eat-in-albuquerque/ 301\n"
        "/best-lunch-in-albuquerque/ /best-places-to-eat-in-albuquerque/ 301\n"
        "/best-dinner-restaurants-in-albuquerque/ /best-places-to-eat-in-albuquerque/ 301\n"
        "/best-neurosurgeon-in-albuquerque/ /best-spine-surgeon-in-albuquerque/ 301\n"
        "/best-psychologist-in-albuquerque/ /best-clinical-psychologists-in-albuquerque/ 301\n"
        "/best-personal-injury-lawyers-albuquerque/ /best-motorcycle-accident-lawyer-albuquerque/ 301\n"
        "/best-roofers-in-albuquerque/ /best-roofing-albuquerque/ 301\n",
        encoding="utf-8")


def write_headers():
    """Write public/_headers: long browser cache for versioned assets.

    PageSpeed flags short cache lifetimes. style.css and search.js carry a
    content hash in their URLs (?v=...), so they are safe to cache for a
    year as immutable. HTML is left alone: its content changes on every
    push. R2 images get their Cache-Control from the upload script
    (r2-upload.py sets it on every object) instead.
    """
    (OUT / "_headers").write_text(
        "/assets/style.css\n"
        "  Cache-Control: public, max-age=31536000, immutable\n"
        "/assets/search.js\n"
        "  Cache-Control: public, max-age=31536000, immutable\n",
        encoding="utf-8")


def main():
    (OUT / "assets").mkdir(parents=True, exist_ok=True)
    (OUT / "assets" / "style.css").write_text(CSS, encoding="utf-8")
    (OUT / "assets" / "search.js").write_text(JS, encoding="utf-8")
    write_page("index.html", homepage())
    for k in keywords:
        write_page(f"{k['slug']}/index.html", keyword_page(k))
    for cat in CATEGORIES:
        write_page(f"categories/{cat['slug']}/index.html", category_hub_page(cat))
    write_page("categories/index.html", categories_index_page())
    write_page("about/index.html", about_page())
    write_page("contact/index.html", contact_page())
    write_page("privacy-policy/index.html", privacy_page())
    write_page("terms-of-service/index.html", terms_page())
    write_page("how-we-rank/index.html", how_we_rank_page())
    write_llms_txt()
    write_agent_files()
    write_headers()
    n_articles = sum(len(v) for v in article_by_slug.values())
    print(f"Wrote {len(keywords)} keyword pages, {len(CATEGORIES)} category hubs, "
          f"5 essential pages, homepage")
    print(f"Total businesses: {TOTAL_BUSINESSES}, articles attached: {n_articles}")
    for k in keywords:
        n_art = sum(1 for b in k["businesses"] if article_for(k["slug"], b.get("name")))
        print(f"  /{k['slug']}/ : {len(k['businesses'])} businesses, {n_art} with articles")
    # Regenerate sitemap.xml + robots.txt on every build (never break the
    # site build if the sitemap script is unavailable).
    try:
        sys.path.insert(0, str(Path(__file__).resolve().parent))
        import make_sitemap
        make_sitemap.main()
    except Exception as exc:
        print(f"Warning: sitemap generation skipped ({exc})")

if __name__ == "__main__":
    main()
