#!/usr/bin/env python3
# -*- coding: utf-8 -*-
# SPDX-FileCopyrightText: 2025-2026 Chacha Chacha, Chacha Technologies <https://chacha.ke>
# SPDX-License-Identifier: MIT
# Designed and developed by Chacha Technologies - https://chacha.ke

"""
Site content: services, packages, case studies, blog posts, reviews and the
portfolio. Edit text here; the templates read from these structures.

Images are referenced by key (see tools/optimize_images.py): "p36" is
img/web/p36-960.webp and friends. Run the tool after adding photos.
"""

# --------------------------------------------------------------------------
# Booking
# --------------------------------------------------------------------------

# WhatsApp number in international format, digits only.
WHATSAPP_NUMBER = "254708627567"
WHATSAPP_GREETING = "Hi JMF Media, I'd like to ask about "

# Shown on the quote form and after it is sent.
REPLY_PROMISE = "We reply within 24 hours."

# Google Business Profile links. Leave empty to hide the buttons.
GOOGLE_REVIEWS_URL = ""        # "See all reviews" link (your Maps listing)
GOOGLE_WRITE_REVIEW_URL = ""   # "Write a review" link from Business Profile
GOOGLE_RATING = None           # e.g. 4.9 (shown only with a URL above)
GOOGLE_REVIEW_COUNT = None     # e.g. 37

# Reviews copied from Google, newest first:
#   {"name": "...", "rating": 5, "date": "2026-11", "text": "..."}
GOOGLE_REVIEWS = []

# Client testimonials already published on the site.
TESTIMONIALS = [
    {
        "name": "Ann Murimi",
        "excerpt": "Working with Jonte of Joy Made Familiar (JMF) Media as our photographer and social media manager has been an absolute game-changer.",
        "role": "Director, Garden Brook School",
        "photo": "img/clients/ann.webp",
        "text": "Working with Jonte of Joy Made Familiar (JMF) Media as our photographer and social media "
                "manager has been an absolute game-changer. Their excellence and creativity behind the lens "
                "has captured our brand perfectly. Their strategic social media skills continue to drive "
                "engagement with new customers on a daily basis and have helped us connect with our audience "
                "in a meaningful way. JMF is professional, detail-oriented, and full of fresh ideas and we "
                "highly recommend them.",
    },
    {
        "name": "Isaac Ntarangwe",
        "excerpt": "JMF brings a level of professionalism, creativity, and attention to detail that consistently exceeds our expectations.",
        "role": "CEO, Global Two Five Four",
        "photo": "img/clients/isaac.webp",
        "text": "I am thrilled to recommend JMF Media for their exceptional service in covering our corporate "
                "events. From start to finish, JMF brings a level of professionalism, creativity, and attention "
                "to detail that consistently exceeds our expectations. Their team\u2019s ability to capture the "
                "essence of our events in both photos and videos is remarkable\u2014they not only document the "
                "moments but also tell our story in a way that truly resonates with our audience. JMF\u2019s "
                "dedication to delivering top-quality content, on time, and with a keen understanding of our "
                "brand, has been invaluable to us. Every event they cover is enhanced by their expertise "
                "and passion for excellence.",
    },
    {
        "name": "Dr. Jotham Gichuhi",
        "excerpt": "They were able to catch events that I was completely unaware were occurring at the time.",
        "role": "CEO, AJ Global",
        "photo": "img/clients/jotham.webp",
        "text": "I had a great time working with JMF Media on my events, and I'm really happy with what they "
                "did! Their staff was prompt, courteous, and really dedicated to capturing the spirit of the "
                "event from the start. Everyone was put at ease by the photographers' warmth and friendliness, "
                "which is no minor accomplishment! "
                "My PhD graduation ceremony and my YouTube video shootings for my company, \u201cTone-40 Talks "
                "with Dr. Jotham,\u201d have been specifically covered. In addition to taking gorgeous, excellent "
                "pictures and videos, they were able to catch events that I was completely unaware were "
                "occurring at the time. Their imaginative idea and meticulous attention to detail "
                "surpassed my expectations.",
    },
]

# --------------------------------------------------------------------------
# Services (each gets its own page at /services/<slug>)
# --------------------------------------------------------------------------

SERVICES = [
    {
        "slug": "event-photography-nairobi",
        "key": "photography",
        "category": "photo",
        "name": "Event Photography",
        "short": "Photography",
        "title": "Event Photography in Nairobi | Corporate, Wedding & School Events | JMF Media",
        "description": "Professional event photographers in Nairobi for corporate events, conferences, "
                       "weddings, graduations and school functions. Fast edited galleries. Request a quote.",
        "h1": "Event photography in Nairobi",
        "tagline": "Every moment, beautifully kept.",
        "hero": "q4",
        "intro": [
            "Corporate events, weddings, graduations and launches across Kenya, captured by photographers who blend in and deliver fast.",
        ],
        "features": [
            ("Corporate & conferences", "Keynotes, panels, award ceremonies, press briefings and networking."),
            ("Weddings & celebrations", "Ruracio, ceremony, reception and portraits, told as one story."),
            ("Schools & graduations", "Prize days, sports, graduations and prospectus photography."),
            ("Product & brand shoots", "Studio and on-location photos for catalogues, e-commerce and ads."),
        ],
        "packages": [
            {"name": "Essential", "for": "Short events and press briefings",
             "includes": ["One photographer", "Up to half a day of coverage", "Edited high-resolution gallery", "Online delivery link"]},
            {"name": "Signature", "for": "Full-day corporate events and weddings", "featured": True,
             "includes": ["Two photographers", "Full-day coverage", "Same-day social media selection", "Edited gallery and highlights album"]},
            {"name": "Premium", "for": "Multi-day conferences and large functions",
             "includes": ["Photo team sized to your event", "Multi-day coverage", "On-site editing and live sharing", "Printed albums or photo books on request"]},
        ],
        "gallery": ["p37", "p58", "q4", "p85", "p31", "p40", "p77", "p74", "p66", "p53", "q8", "p68", "p39", "p65", "p21", "p92", "q6", "p46", "q9"],
        "faqs": [
            ("How soon do we get our photos?", "You get a same-day social media selection on request, and the full edited gallery shortly after. We confirm the delivery date in your quote."),
            ("Do you cover events outside Nairobi?", "Yes. We regularly travel across Kenya and East Africa; travel and accommodation are quoted separately."),
            ("Can we have photos and video from the same team?", "Yes, and it usually saves you money. Ask for a combined photo and video quote."),
        ],
    },
    {
        "slug": "corporate-video-production-nairobi",
        "key": "videography",
        "category": "video",
        "name": "Corporate Video Production",
        "short": "Videography",
        "title": "Corporate Video Production in Nairobi | Brand Films, Documentaries & Ads | JMF Media",
        "description": "Corporate video production company in Nairobi: brand films, event highlights, "
                       "documentaries, interviews and social media adverts, from script to final edit.",
        "h1": "Corporate video production in Nairobi",
        "tagline": "Films people actually watch.",
        "hero": "p22",
        "intro": [
            "Brand films, documentaries, interviews and event highlights, from script to final cut, with social media versions included.",
        ],
        "features": [
            ("Brand & company films", "Tell who you are and why it matters, in two minutes or less."),
            ("Event highlight videos", "Fast-turnaround recaps for conferences, launches and galas."),
            ("Documentaries & impact stories", "Field filming for NGOs, foundations and development partners."),
            ("Interviews, podcasts & series", "Multi-camera setups for talk shows and YouTube channels."),
        ],
        "packages": [
            {"name": "Highlight", "for": "Event recaps and social clips",
             "includes": ["One videographer", "Event coverage", "60\u201390 second highlight film", "Vertical cut for social media"]},
            {"name": "Story", "for": "Brand films and interviews", "featured": True,
             "includes": ["Pre-production and script", "Two-camera crew with lighting and sound", "Up to 3 minute film plus social cut-downs", "Licensed music and colour grading"]},
            {"name": "Production", "for": "Documentaries, ads and series",
             "includes": ["Full crew and producer", "Multi-day or multi-location filming", "Drone and motion graphics", "Subtitles and multiple versions"]},
        ],
        "gallery": ["p22", "p13", "p29", "p49", "p2", "p55", "p57", "p41"],
        "faqs": [
            ("How long does a corporate video take?", "A simple event highlight can be ready within days; a scripted brand film usually takes a few weeks from first meeting to final cut. Your quote includes a timeline."),
            ("Do you write the script?", "Yes. We can write it from a short brief, or polish one you already have."),
            ("Who owns the footage?", "You receive full rights to use the final video. Raw footage can be handed over on request."),
        ],
    },
    {
        "slug": "personal-event-videography-nairobi",
        "key": "personal",
        "category": "video",
        "name": "Personal Event Videography",
        "short": "Personal events",
        "title": "Wedding & Graduation Videography in Nairobi | Personal Event Films | JMF Media",
        "description": "Personal event videographers in Nairobi for weddings, ruracio, graduations, birthdays "
                       "and family celebrations. Highlight films and full ceremony videos. Request a quote.",
        "h1": "Wedding & graduation videography in Nairobi",
        "tagline": "Your day, on film.",
        "hero": "p93",
        "intro": [
            "Weddings, graduations and family celebrations, filmed with care so you can relive the day.",
        ],
        "features": [
            ("Weddings & ruracio", "Preparations, ceremony, speeches and dancing, told as one story."),
            ("Graduations", "The gown, the walk and the family celebration after."),
            ("Birthdays & anniversaries", "Milestones filmed without getting in the way."),
            ("Family celebrations", "Baby showers, homecomings and thanksgiving ceremonies."),
        ],
        "packages": [
            {"name": "Highlight", "for": "Graduations, birthdays and small events",
             "includes": ["One videographer", "Up to half a day of coverage", "Short edited highlight film", "Vertical cut for social media"]},
            {"name": "Full Day", "for": "Weddings and ruracio", "featured": True,
             "includes": ["Two videographers", "Full-day coverage", "Highlight film set to music", "Full ceremony and speeches edit"]},
            {"name": "Full Story", "for": "Large weddings and multi-day events",
             "includes": ["Video team sized to your event", "Photography and drone coverage", "Highlight film and full-length film", "Livestream for family abroad on request"]},
        ],
        "gallery": ["p93", "p77", "p76", "p85", "p31", "p74", "p69", "p65", "p89", "q4", "p18", "p32"],
        "faqs": [
            ("Can we have photos and video from the same team?", "Yes, and it usually saves you money. Ask for a combined photo and video quote."),
            ("Can family abroad watch live?", "Yes. We can livestream the day on YouTube, Facebook or Zoom. Ask us to add it to your quote."),
            ("Do you travel outside Nairobi?", "Yes. We regularly travel across Kenya and East Africa; travel and accommodation are quoted separately."),
        ],
    },
    {
        "slug": "drone-videography-nairobi",
        "key": "drone",
        "category": "drone",
        "name": "Drone Photography & Videography",
        "short": "Drone",
        "title": "Drone Videography & Aerial Photography in Nairobi | Licensed Pilots | JMF Media",
        "description": "Licensed drone pilots in Nairobi for aerial photography and videography: real estate, "
                       "construction progress, events, tourism and corporate films across Kenya.",
        "h1": "Drone videography & aerial photography in Nairobi",
        "tagline": "Licensed pilots. Cinematic aerials.",
        "hero": "p70",
        "intro": [
            "Licensed drone pilots, including our COO John Muthiani, filming property, construction, events and landscapes safely and legally.",
        ],
        "features": [
            ("Search & rescue", "Aerial searches when someone is lost, such as on a hike."),
            ("Real estate & property", "Show location, access and amenities from above."),
            ("Construction & infrastructure", "Regular progress flights for roads, plants and estates."),
            ("Events & crowds", "Reveal the scale of rallies, festivals, graduations and sports days."),
            ("Tourism & hospitality", "Hotels, lodges and landscapes filmed for marketing."),
        ],
        "packages": [
            {"name": "Search & Rescue", "for": "When someone is lost, such as on a hike", "badge": "New",
             "includes": ["Licensed drone pilot", "Aerial search of trails, forests, valleys and riverbanks",
                          "Live view from the air for the team on the ground",
                          "Location and photos of anything we spot",
                          "Works alongside family, rangers and rescue teams"]},
            {"name": "Aerial Stills", "for": "Property and site photos",
             "includes": ["Licensed pilot", "Single-location flight", "Edited aerial photos", "Flight planning and safety checks"]},
            {"name": "Aerial Film", "for": "Marketing and event aerials", "featured": True,
             "includes": ["Licensed pilot and camera operator", "Aerial video and photos", "Edited aerial film with music", "4K masters for your editors"]},
            {"name": "Progress Programme", "for": "Construction and infrastructure",
             "includes": ["Scheduled repeat flights", "Matching angles each visit", "Progress comparison videos", "Archive of all footage"]},
        ],
        "gallery": ["p70", "p87", "p91", "p76", "p69", "p61", "p82", "p78", "p79", "p67", "p60", "p62", "p90", "p86", "p75"],
        "faqs": [
            ("Someone is lost right now. What should I do?", "Call the emergency services first on 999 or 112, and alert the park or forest rangers. Then call or WhatsApp us instead of using the form. Tell us where they were last seen, when, and what they were wearing."),
            ("Are your drone pilots licensed?", "Yes. Our pilots are licensed and we fly in line with Kenya Civil Aviation Authority (KCAA) rules. Some locations need extra permission, which we arrange with you."),
            ("Can you fly anywhere?", "Not everywhere. Airports, some government sites and national parks are restricted or need special permits. Tell us the location and we'll check before quoting."),
            ("What if the weather is bad?", "Safety comes first. If wind or rain makes flying unsafe, we reschedule the aerial part at no extra cost."),
        ],
    },
    {
        "slug": "event-livestreaming-nairobi",
        "key": "livestream",
        "category": "livestream",
        "name": "Event Livestreaming",
        "short": "Livestream",
        "title": "Event Livestreaming in Nairobi | Multi-Camera Live Streaming Services | JMF Media",
        "description": "Professional multi-camera livestreaming in Nairobi for conferences, AGMs, launches, "
                       "church services, funerals and weddings, on YouTube, Facebook, Zoom and more.",
        "h1": "Event livestreaming in Nairobi",
        "tagline": "Your event, live, anywhere.",
        "hero": "p37",
        "intro": [
            "Multi-camera livestreams for conferences, launches, church services and weddings, on YouTube, Facebook, Zoom or Teams.",
        ],
        "features": [
            ("Conferences & AGMs", "Hybrid events with remote speakers and Q&A."),
            ("Launches & press events", "Go live to your audience and the media at the same time."),
            ("Church & worship services", "Reliable weekly or special-occasion streaming."),
            ("Weddings & memorials", "Let family abroad be part of the day."),
        ],
        "packages": [
            {"name": "Multi-Camera", "for": "Conferences and launches", "featured": True,
             "includes": ["Up to three cameras with live switching", "Branded graphics and lower thirds", "Stream to several platforms", "Backup internet connection"]},
            {"name": "Hybrid Production", "for": "Large and hybrid events",
             "includes": ["Full broadcast crew", "Remote speakers on screen", "Venue screens and recording", "Same-day highlight clips"]},
        ],
        "gallery": ["p37", "p12", "p21", "p22", "p69", "p56", "p81", "p35"],
        "faqs": [
            ("What internet do you need at the venue?", "A stable wired connection is best. We also bring a bonded mobile backup and test the venue before the day."),
            ("Which platforms can you stream to?", "YouTube, Facebook, Instagram, LinkedIn, Zoom, Microsoft Teams and most custom RTMP destinations, several at once if you need."),
            ("Do we get a recording?", "Yes. You receive the full recording and, on request, short highlight clips."),
        ],
    },
    {
        "slug": "product-photography-nairobi",
        "key": "product",
        "category": "product",
        "name": "Product Photography",
        "short": "Product",
        "title": "Product Photography in Nairobi | E-commerce, Catalogue & Brand Shoots | JMF Media",
        "description": "Product photography in Nairobi for online shops, catalogues and adverts: "
                       "clean studio-lit shots, lifestyle photos and detail close-ups.",
        "h1": "Product photography in Nairobi",
        "tagline": "Products that sell themselves.",
        "hero": "p44",
        "intro": [
            "Clean, true-to-colour photos of your products for online shops, catalogues and adverts.",
        ],
        "features": [
            ("E-commerce & catalogue", "Clean backgrounds and consistent angles for every item."),
            ("Lifestyle", "Your products in use, with people and real settings."),
            ("Detail close-ups", "Materials, stitching and finishes, up close."),
            ("Large products", "Vehicles, fleets and bicycles, shot on location."),
        ],
        "packages": [
            {"name": "Starter", "for": "Small shops and listings",
             "includes": ["Up to 10 products", "Clean background", "Edited for web and marketplaces"]},
            {"name": "Catalogue", "for": "Collections and launches", "featured": True,
             "includes": ["Up to 30 products", "Several angles plus detail shots", "Lifestyle shots", "Files for web, print and social media"]},
            {"name": "Campaign", "for": "Adverts and brand campaigns",
             "includes": ["Concept and art direction", "Studio or location set", "Styling and models on request", "Hero images for ads and billboards"]},
        ],
        "gallery": ["p44", "q2", "p11", "p45", "p54", "p33", "q9", "p46", "p23", "q6", "p27", "p34", "p17", "q3", "p92"],
        "faqs": [
            ("Do you shoot in a studio or on location?", "Both. We bring lighting to your shop or warehouse, or shoot at a location that suits your brand."),
            ("What do we receive?", "Edited, high-resolution photos sized for your website, marketplaces, social media and print."),
        ],
    },
]

# Listed with the other services, but without a page of its own (not much
# design work to show yet). Its links go to the quote form with Design picked.
SERVICES.append({
    "slug": "graphic-design-nairobi",
    "key": "design",
    "category": "design",
    "page": False,
    "name": "Graphic Design & Branding",
    "short": "Design",
    "tagline": "Brands that look the part.",
    "hero": "design1",
    "features": [
        ("Brand identity", ""),
        ("Event branding", ""),
        ("Print design", ""),
        ("Social media design", ""),
    ],
})
PAGE_SERVICES = [s for s in SERVICES if s.get("page", True)]
SERVICES_BY_SLUG = {s["slug"]: s for s in PAGE_SERVICES}
SERVICE_CHOICES = [(s["key"], s["short"]) for s in SERVICES] + [("other", "Something else")]

# --------------------------------------------------------------------------
# Case studies (/work/<slug>), shown as "Selected work" on the homepage.
# "summary" says only what the photos and films show. Optional extras:
# "film" (a FILMS id), "hero_pos" (which part of the top photo to keep in view), "testimonial" (an index into TESTIMONIALS).
# --------------------------------------------------------------------------

CASE_STUDIES = [
    {
        "slug": "avenue-healthcare",
        "film": "aHmLWSBxG4Y",
        "client": "Avenue Healthcare",
        "title": "Avenue Healthcare | Hospital Event Photography & Drone Film | JMF Media",
        "description": "JMF Media's work with Avenue Healthcare in Nairobi: photos from the First Step "
                       "walk for diabetes and an aerial film at Parklands.",
        "headline": "Every step, for diabetes",
        "services": ["Event photography", "Drone film"],
        "service_slugs": ["event-photography-nairobi", "drone-videography-nairobi"],
        "hero": "avenue-walk",
        "hero_pos": "50% 12%",
        "summary": "Photos from the First Step walk for diabetes, and a film from above at Parklands.",
        "gallery": [],
    },
    {
        "slug": "national-police-service",
        "client": "National Police Service",
        "title": "National Police Service | Official Event Photography in Kenya | JMF Media",
        "description": "JMF Media's event photography for the National Police Service in Kenya: "
                       "the salute, the podium and the moments in between.",
        "headline": "The salute, and the smiles",
        "services": ["Event photography"],
        "service_slugs": ["event-photography-nairobi"],
        "hero": "nps-salute",
        "summary": "An official ceremony, from the salute at the podium to the moments in between.",
        "gallery": ["nps-salute", "nps-officers", "sha-official"],
    },
    {
        "slug": "jootrh",
        "client": "Jaramogi Oginga Odinga Teaching & Referral Hospital",
        "short": "JOOTRH",
        "title": "JOOTRH | Hospital Training Photography | JMF Media",
        "description": "JMF Media photographed staff training at Jaramogi Oginga Odinga Teaching & "
                       "Referral Hospital (JOOTRH): the speakers and the room.",
        "headline": "Inside a teaching hospital's training room",
        "services": ["Event photography"],
        "service_slugs": ["event-photography-nairobi"],
        "hero": "jootrh-training",
        "summary": "Training sessions at JOOTRH: the speakers, the room and the questions.",
        "gallery": ["jootrh-training", "jootrh-speaker"],
    },
]

# Earlier case studies; their old addresses now lead to the Work page.
RETIRED_CASE_STUDIES = {"garden-brook-school", "global-two-five-four", "aj-global"}

# Homepage "Hospitals & healthcare" photos; the first one is shown large.
HEALTH_PHOTOS = ["cath-lab", "avenue-walk", "clinical-training", "glucose-test", "jootrh-speaker"]

CASE_STUDIES_BY_SLUG = {c["slug"]: c for c in CASE_STUDIES}

# --------------------------------------------------------------------------
# Blog (/blog/<slug>); each body lives in templates/blog/posts/<body>.html
# --------------------------------------------------------------------------

BLOG_POSTS = [
    {
        "slug": "drone-filming-in-kenya-what-to-know",
        "body": "drone-kenya",
        "title": "Drone Filming in Kenya: What to Know Before You Book",
        "description": "Licences, permits, restricted areas and weather: a plain-English guide to hiring a drone "
                       "videographer in Kenya.",
        "date": "2026-12-15",
        "hero": "p87",
        "service": "drone-videography-nairobi",
        "read_minutes": 5,
    },
    {
        "slug": "how-to-choose-an-event-photographer-in-nairobi",
        "body": "event-photographer",
        "title": "How to Choose an Event Photographer in Nairobi: 8 Questions to Ask",
        "description": "What to ask before you book a photographer for a corporate event, conference or wedding "
                       "in Nairobi, and the answers to look for.",
        "date": "2026-12-08",
        "hero": "p58",
        "service": "event-photography-nairobi",
        "read_minutes": 6,
    },
    {
        "slug": "livestreaming-your-event-in-kenya-checklist",
        "body": "livestream-checklist",
        "title": "Livestreaming Your Event in Kenya: A Planning Checklist",
        "description": "Internet, audio, platforms and rehearsals: everything to sort out before you go live "
                       "with a conference, launch, church service or wedding.",
        "date": "2026-12-01",
        "hero": "p37",
        "service": "event-livestreaming-nairobi",
        "read_minutes": 5,
    },
]

BLOG_BY_SLUG = {p["slug"]: p for p in BLOG_POSTS}

# --------------------------------------------------------------------------
# Portfolio: (image key, category, description). Categories: photo, video,
# drone, livestream, health, product, design; separate two with a space
# ("photo health") to list a photo under both. Descriptions double as image alt text.
# --------------------------------------------------------------------------

PORTFOLIO_FILTERS = [
    ("all", "All work"),
    ("photo", "Photo"),
    ("video", "Video"),
    ("drone", "Drone"),
    ("livestream", "Livestream"),
    ("health", "Hospitals"),
    ("product", "Product"),
    ("design", "Design"),
]

PORTFOLIO = [
    ("p70", "drone", "Aerial view of the Nairobi skyline on a clear morning"),
    ("q4", "photo", "Graduand being hooded at a university graduation ceremony"),
    ("p22", "video", "Presenter on set during a studio TV interview recording"),
    ("p87", "drone", "Wind turbines along a green ridge at sunset, filmed from a drone"),
    ("p37", "livestream", "Packed conference hall with delegates, covered live"),
    ("p77", "photo", "Bride and groom in matching royal blue outfits walking in a garden"),
    ("p76", "drone", "Top-down aerial of a bride and groom walking on kitenge mats through their wedding guests"),
    ("p58", "photo", "First Lady H.E. Mrs. Rachel Ruto, EGH, and Rev. Ock Soo Park arriving on the red carpet at a Good News Kenya event"),
    # Added from the January 2027 photo batch
    ("cath-lab", "photo health", "Medical team in theatre gowns watching a heart scan on a monitor"),
    ("turkish-golf-table", "photo", "Turkish Airlines cap, flags and pennants at the World Golf Cup"),
    ("northlands-aerial", "drone", "Aerial view of the Northlands entrance and apartments"),
    ("avenue-walk", "photo health", "Two participants in Avenue Healthcare shirts on the First Step walk for diabetes"),
    ("wedding-veil", "photo", "Smiling bride holding out her veil"),
    ("nps-salute", "photo", "Officers saluting at a National Police Service podium"),
    ("marquees-aerial", "drone", "Aerial of white marquees on a green hillside"),
    ("hla-store", "product", "Polo shirts on display inside an HLA store"),
    ("clinical-training", "photo health", "Healthcare worker practising with a stethoscope on a training mannequin"),
    ("nairobi-lake", "photo", "Nairobi towers and palm trees reflected in a still lake"),
    ("turkish-golf-team", "photo", "Team members in branded shirts at the Turkish Airlines World Golf Cup"),
    ("wedding-rocks", "photo", "Bride and groom holding hands beside a rock feature"),
    ("jootrh-training", "photo health", "Speaker leading a training session at Jaramogi Oginga Odinga Teaching & Referral Hospital"),
    ("exhibition-guests", "photo", "Guests laughing together at an evening event"),
    ("apartments-aerial", "drone", "Top-down aerial of an apartment estate"),
    ("glucose-test", "photo health", "Gloved hands holding a blood glucose meter"),
    ("wedding-lawn", "photo", "Bride in a long veil walking across the lawn to her guests"),
    ("nps-officers", "photo", "Uniformed officers sharing a laugh at an official event"),
    ("turkish-golf-course", "photo", "Golfer beside the lake at the Turkish Airlines World Golf Cup"),
    ("cath-lab-team", "photo health", "Gloved hands guiding a catheter during a procedure"),
    ("mwalimu-kisaju", "photo", "Entrance gate of Mwalimu Kisaju Park apartments"),
    ("portrait-glasses", "photo", "Studio-style portrait of a smiling woman in red glasses"),
    ("nairobi-skyline", "photo", "Nairobi skyline on a clear blue morning"),
    ("jootrh-speaker", "photo health", "Speaker addressing staff at Jaramogi Oginga Odinga Teaching & Referral Hospital"),
    ("exhibition-speaker", "photo", "Speaker at a glass lectern during a photo exhibition"),
    ("wedding-reception", "photo", "Bride and groom standing hand in hand at their reception"),
    ("conference-energiser", "photo", "Delegates dancing during a conference break"),
    ("sha-official", "photo", "Official in a Social Health Authority cap and vest at an event"),
    ("mercure-table", "product", "Water bottle and glasses on a conference table"),
    ("turkish-golf-portrait", "photo", "Guest looking out over the golf course at the Turkish Airlines World Golf Cup"),
    ("wedding-morning", "photo", "Bride and a friend smiling on the wedding morning"),
    ("group-poolside", "photo", "Large group photo of delegates beside a hotel pool"),
    ("event-headset", "photo", "Man in a headset during a live event"),
    ("nairobi-park", "photo", "Nairobi towers above a park and lily pond"),
    ("wedding-family", "photo", "Bride and groom with a family member on their wedding day"),
    ("office-visit", "photo", "Three men smiling together in an office"),
    ("mental-health-report", "photo health", "Ministry of Health report, Kenya Mental Health Investment Case"),
    ("portrait-garden", "photo", "Woman in a navy satin dress posing in a garden"),
    ("hanging-planters", "product", "Trailing plants in hanging turquoise planters"),
    ("nairobi-flag", "photo", "Kenyan flag flying against the hazy Nairobi skyline"),
    ("p13", "video", "JMF crew setting up lighting for an outdoor portrait session"),
    ("q6", "product", "Branded shirt collection styled for a fashion product shoot"),
    ("p91", "drone", "Aerial view of a lake shore and farmland in the Rift Valley"),
    ("p40", "photo", "First Lady H.E. Mrs. Rachel Ruto, EGH, and Rev. Ock Soo Park cutting the ribbon at a Good News Kenya opening ceremony"),
    ("p12", "livestream", "Graduation ceremony hall set up for live broadcast"),
    ("p89", "photo", "Bride adjusting her tiara on her wedding day"),
    ("p69", "drone", "Aerial of an outdoor graduation ceremony with thousands of graduates"),
    ("p49", "video", "Officials touring an exhibition stand during a launch"),
    ("p46", "product", "Leather handbag photographed for a product shoot"),
    ("p53", "photo", "Pupils in red uniforms during a school function"),
    ("p82", "drone", "Aerial view of a school campus surrounded by trees"),
    ("p21", "livestream", "Rev. Ock Soo Park, founder of Good News Mission, at the head table of a Good News Kenya New Year event"),
    ("p31", "photo", "Bride sharing a laugh with family on her wedding morning"),
    ("p62", "drone", "Nairobi city lights at night from the air"),
    ("p29", "video", "Rev. Ock Soo Park, founder of Good News Mission, speaking at a Good News Kenya event"),
    ("q9", "product", "Leather shoes styled on a woven basket for a catalogue"),
    ("p78", "drone", "Aerial of the Nairobi Expressway winding through the city"),
    ("p56", "livestream", "President H.E. Dr. William Ruto addressing a live-streamed government function"),
    ("p65", "photo", "Couple posing beside a colourful sculpture at their wedding"),
    ("p2", "video", "Farmer watering crops, filmed for an agricultural impact story"),
    ("p90", "drone", "Aerial view of a growing town and surrounding hills"),
    ("p26", "photo", "Corporate portrait of a businesswoman in a blue blazer"),
    ("p23", "product", "Leather messenger bag photographed for an e-commerce listing"),
    ("p86", "drone", "Aerial of a ceremony in a wooded compound lined with marquees"),
    ("p57", "video", "Rev. Ock Soo Park, founder of Good News Mission, on stage at a Good News Kenya event"),
    ("q8", "photo", "Confetti falling on stage at an award celebration"),
    ("p88", "product", "Nicco Movers buses photographed for a fleet campaign"),
    ("p75", "drone", "Aerial view of Nairobi's central business district"),
    # Product photography
    ("p44", "product", "Leather satchel photographed on a clean background"),
    ("q2", "product", "Brown leather brogues styled on a wooden table"),
    ("p11", "product", "Leather belt buckle in close-up"),
    ("p45", "product", "Tan leather tote bag photographed for a catalogue"),
    ("p54", "product", "Black sandals photographed in close-up"),
    ("p33", "product", "Model carrying a tan leather duffel bag"),
    ("p27", "product", "Bicycles lined up outside a Nairobi bike shop"),
    ("p34", "product", "Close-up of a pink bicycle's brakes and tyre"),
    ("p17", "product", "Blue bicycle photographed on location"),
    ("q3", "product", "Children's bicycles with training wheels outside a shop"),
    # Added from the December 2026 photo batch
    ("p19", "photo", "Mahanaim International School students doing a chemistry experiment in the lab"),
    ("p4", "photo", "Mahanaim International School students and teachers doing a science experiment"),
    ("p85", "photo", "Bride and groom embracing beside a garden fountain"),
    ("p74", "photo", "Bride and groom at their wedding, the bride in a jewelled white veil"),
    ("p66", "photo", "First Lady H.E. Mrs. Rachel Ruto, EGH, arriving on the red carpet at the Softcare factory ground-breaking"),
    ("p81", "photo", "First Lady H.E. Mrs. Rachel Ruto, EGH, addressing the Softcare factory ground-breaking ceremony"),
    ("p59", "photo", "Marquees set up on a golf course fairway for a corporate golf day"),
    ("p68", "photo", "Golfer teeing off at a corporate golf day"),
    ("p39", "photo", "Young golfer and her caddie walking towards the clubhouse"),
    ("p48", "photo", "Smiling guest photographed at a golf day"),
    ("p92", "product", "Nicco Movers fleet of red Isuzu buses lined up"),
    ("p73", "product", "Nicco Movers buses parked in a row under a blue sky"),
    ("p61", "drone", "Aerial of guests forming a circle at a traditional ceremony"),
    ("p67", "drone", "Aerial of guests in blue and red lined up between marquees"),
    ("p60", "drone", "Aerial of a highway junction cutting through open savanna"),
    ("p79", "drone", "Aerial of the towers of Nairobi's central business district"),
]

# Short visible labels for Work page photos of named people or clients.
# Phones show only these; on a computer every photo shows a caption on hover.
PHOTO_LABELS = {
    "p81": "First Lady Rachel Ruto, EGH",
    "p66": "First Lady Rachel Ruto, EGH",
    "p6": "First Lady Rachel Ruto, EGH · Good News Kenya",
    "p20": "First Lady Rachel Ruto, EGH · Good News Kenya",
    "p40": "First Lady Rachel Ruto & Rev. Ock Soo Park",
    "p58": "First Lady Rachel Ruto & Rev. Ock Soo Park",
    "p56": "President William Ruto",
    "p29": "Rev. Ock Soo Park · Good News Mission",
    "p35": "Rev. Ock Soo Park · Good News Mission",
    "p21": "Rev. Ock Soo Park · Good News Kenya",
    "p57": "Rev. Ock Soo Park · Good News Kenya",
    "p4": "Mahanaim International School",
    "p19": "Mahanaim International School",
    "p92": "Nicco Movers",
    "p73": "Nicco Movers",
    "p88": "Nicco Movers",
    "avenue-walk": "Avenue Healthcare",
    "nps-salute": "National Police Service",
    "nps-officers": "National Police Service",
    "jootrh-training": "JOOTRH",
    "jootrh-speaker": "JOOTRH",
    "hla-store": "HLA",
    "turkish-golf-table": "Turkish Airlines World Golf Cup",
    "turkish-golf-team": "Turkish Airlines World Golf Cup",
    "turkish-golf-course": "Turkish Airlines World Golf Cup",
    "turkish-golf-portrait": "Turkish Airlines World Golf Cup",
}

# --------------------------------------------------------------------------
# Homepage
# --------------------------------------------------------------------------

# Background showreel: a landscape MP4 in app/static/videos (720p, no audio,
# under ~5 MB). Phones and data-saver users see the poster image instead.
# Until a video is set, the hero crossfades between the "slides" photos.
# (The two clips now in static/videos are portrait social clips, not a reel.)
SHOWREEL = {
    "video": None,          # e.g. "videos/jmf-showreel-2026.mp4"
    "full_video": None,     # optional longer cut with sound for "Watch the showreel"
    "poster": "p79",
    "poster_alt": "Aerial of the towers of Nairobi's central business district",
    # Each slide has its own headline; the last words are highlighted in orange.
    "slides": [
        {"key": "p79", "title": "Nairobi, like you've", "accent": "never seen it."},
        {"key": "p93", "title": "Joy, made", "accent": "familiar."},
        {"key": "p59", "title": "Events, done", "accent": "beautifully."},
        {"key": "q7", "title": "Kenya, in", "accent": "full colour."},
        {"key": "p13", "title": "Behind every", "accent": "great shot.", "pos": "50% 62%"},
    ],
}

CLIENT_LOGOS = [
    ("wfp-logo-extended-blue-en.webp", "World Food Programme"),
    ("greenpeace_africa.jpeg", "Greenpeace Africa"),
    ("kenha.webp", "Kenya National Highways Authority"),
    ("turkish_airlines-dark.webp", "Turkish Airlines"),
    ("shelter_afrique-dark.webp", "Shelter Afrique"),
    ("gardenbrook.svg", "Garden Brook School"),
    ("a_j_global_consult_logo.jpg", "AJ Global Consult"),
    ("avenue_healthcare.jpg", "Avenue Healthcare"),
    ("mahanaim_school.webp", "Mahanaim International School"),
    ("good_news_kenya.webp", "Good News Kenya"),
]

# --------------------------------------------------------------------------
# Image descriptions (alt text) by key. Portfolio entries are added below.
# --------------------------------------------------------------------------

IMAGE_ALT = {
    "design1": "Colour swatches, pens and logo sketches on a designer's desk",
    "p93": "Bride and groom dancing with their guests on the lawn at their wedding",
    "q7": "Zebras grazing beside a lake under acacia trees",
    "p25": "Printed thank-you boxes and table styling at a birthday celebration",
    "p10": "Ground-breaking ceremony backdrop beside an excavator",
    "p83": "Branded teardrop banners lining an outdoor exhibition",
    "p6": "Good News Kenya guest presenting a gift to First Lady H.E. Mrs. Rachel Ruto, EGH",
    "p20": "Good News Kenya leaders meeting First Lady H.E. Mrs. Rachel Ruto, EGH",
    "crew-camera": "JMF Media camera operator filming an outdoor event",
    "crew-tent": "JMF Media crew member with wireless video gear at an event",
    "crew-field": "JMF Media crew member on location in a branded vest",
    "p36": "The JMF Media crew together outdoors",
    "p19": "Mahanaim International School students doing a chemistry experiment in the lab",
    "p52": "Pupils in red uniforms assembled in a school courtyard",
    "p5": "Student choosing a book in a school library",
    "p4": "Mahanaim International School students and teachers doing a science experiment",
    "p18": "Graduand in a red doctoral gown posing outdoors",
    "p32": "PhD graduate holding a certificate after the ceremony",
    "p35": "Rev. Ock Soo Park, founder of Good News Mission, smiling during his address",
    "p51": "Official signing a document at a corporate ceremony",
    "p41": "Farmer tending crops in a green field",
    "p55": "Engineers in safety gear at a construction site",
    "p81": "First Lady H.E. Mrs. Rachel Ruto, EGH, addressing the Softcare factory ground-breaking ceremony",
    "p37": "Packed conference hall with delegates",
    "p70": "Aerial view of the Nairobi skyline",
    "q4": "Graduand being hooded at a graduation ceremony",
}
IMAGE_ALT.update({key: alt for key, _, alt in PORTFOLIO if key not in IMAGE_ALT})


# ---------------------------------------------------------------------------
# Films from the JMF Media YouTube channel (youtube.com/@jmfmedia).
# Each plays in the site's full-screen viewer; YouTube only loads on play.
# (id, title, duration, portfolio category, groups)
# ---------------------------------------------------------------------------
YOUTUBE_CHANNEL = "https://www.youtube.com/@jmfmedia"
FILMS = [
    ("fYXNgvsI098", "Africa Tech Challenge awards", "2:55:24", "livestream", ["corporate", "livestream"]),
    ("rBZ1NrKMVJM", "Africa Tech Challenge Season VII", "2:42", "video", ["corporate"]),
    ("QBBGIjNzCu0", "Mary weds Boniface", "4:23", "video", ["home", "wedding"]),
    ("Rur2mRinWlY", "CEO Conclave & Investor Dinner 2024", "4:22", "video", ["home", "corporate"]),
    ("WPLlyrI7IgE", "Nyayo Stadium's new look", "4:15", "drone", ["home", "drone"]),
    ("fGqwtdzr5KI", "Mahanaim International High School", "3:43", "video", ["home", "school"]),
    ("omiajUeGtfc", "JW Marriott Nairobi launch", "1:57", "video", ["home", "corporate"]),
    ("NJ_XPxBUXlE", "Nairobi at night", "1:33", "drone", ["home", "drone"]),
    ("-03XURx6fls", "Ann weds Moses", "2:34", "video", ["home", "wedding"]),
    ("Ogr03WKVKwM", "Lean Energy Solutions solar plant", "2:30", "video", ["home", "corporate"]),
    ("CprE4_eYLoU", "Crescent Island, Naivasha", "2:37", "drone", ["drone"]),
    ("ruZrZFOSk2w", "Kasarani Stadium's new look", "5:51", "drone", ["drone"]),
    ("aHmLWSBxG4Y", "Avenue Healthcare, Parklands", "1:00", "drone health", ["drone"]),
    ("kNpqmwBL9zU", "Diani Beach", "1:35", "drone", ["drone"]),
    ("F5H-8B9H3mY", "Maasai documentary aerials", "1:01", "drone", ["drone"]),
    ("FZcnk5YD0-M", "Menengai", "0:44", "drone", ["drone"]),
    ("U_FmBFgPPCw", "Kevin & Lydia", "2:19", "video", ["wedding"]),
    ("khtG_mvQZFM", "Lucy weds Githaiga", "2:17", "video", ["wedding"]),
    ("joYU27FXJCs", "Sue & Nick", "4:05", "video", ["wedding"]),
    ("3Xl4G9gK_pI", "Maryam weds Kevin", "5:41", "video", ["wedding"]),
    ("261GmNNbldQ", "VSH 2025 advert", "0:50", "video", ["corporate"]),
    ("qeeaLghxszI", "IYF Weekend Academy", "6:34", "video", ["corporate"]),
    ("NCE7xLryKoU", "IYF Weekend Academy graduation", "6:57", "video", ["school", "graduation"]),
    ("ISXu5ZAPR5s", "National Mind Education Program launch", "5:59", "video", ["corporate"]),
    ("ex9VTMxOvko", "Urbanisation – HelpAge International", "4:07", "video", ["documentary"]),
    ("OIfx7kc7QPE", "Energy Stories: Martin", "2:01", "video", ["documentary"]),
    ("tLp3JPe5jB4", "Aressok project", "5:46", "video", ["documentary"]),
    ("z6pUwnQDWhk", "Lukenya–Matuu B67 road works", "13:45", "video", ["documentary"]),
    ("Lemz_HF4Re4", "Merishaw Soccer Academy tournament", "4:20", "video", ["school"]),
    ("jWh1SLPyUs0", "Garden Brook School 2021", "22:59", "video", ["school"]),
    ("iKrPoiP4aOM", "Mahanaim University construction", "0:31", "video", ["school"]),
    ("PiUnPO8dGTE", "Joseph Nduati Kamachu memorial", "10:32:55", "livestream", ["livestream"]),
    ("KAAvFomC4Qc", "Jane Wanjiku Kamau memorial", "9:05:01", "livestream", ["livestream"]),
]


def films(*groups):
    """Films tagged with any of the given groups, in list order."""
    return [f for f in FILMS if set(groups) & set(f[4])]


# Which films each service page shows.
SERVICE_FILMS = {
    "videography": ("corporate", "school", "documentary"),
    "personal": ("wedding", "graduation"),
    "drone": ("drone",),
    "livestream": ("livestream",),
}
