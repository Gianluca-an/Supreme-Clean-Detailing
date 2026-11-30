"""Core pages: home, services hub, pricing, book, reviews, gallery, about, faq,
contact, service-areas hub, 404.

PRICING NOTE (owner action): every dollar figure below is a market-informed
"starting at" placeholder based on the competitive teardown (value-positioned
under Clean AZ $177-277 and Cool Auto $79-445, consistent with review feedback
"half of the quotes I received"). Anthony must confirm/adjust before launch.
All prices live in PRICING_TIERS and ADDONS only.
"""

from build import BIZ, CITIES_SERVED
from content_gallery import (
    BEFORE_AFTER, SHOWCASE, SHOWCASE_HOME, BA_HOME, ba_section, showcase_section,
)

TEL = BIZ["phone_e164"]
PHONE = BIZ["phone_display"]

# ------------------------------------------------------------ shared blocks --

TRUSTBAR = (
    "trustbar",
    {
        "items": [
            {"icon": "star", "text": "4.7 ★ on Google (48 reviews)"},
            {"icon": "truck", "text": "We come to you"},
            {"icon": "clock", "text": "On time, every time"},
            {"icon": "cash", "text": "Fair, upfront pricing"},
            {"icon": "shield", "text": "100% satisfaction guarantee"},
        ]
    },
)

# ---- pricing (LIVE) --------------------------------------------------------
# Owner-confirmed rates (Anthony's July 2025 list, raised 5%, rounded to clean
# $5s). Tiers are named module-level so the service pages can reuse the exact
# same numbers. (Prices show at full rate; the earlier Supreme bundle discount
# was removed per owner request; price rows are plain (size, price) tuples.)
TIER_EXTERIOR = {
    "name": "Exterior Wash &amp; Shine",
    "tagline": "A proper hand wash that lifts the desert dust off instead of grinding it in like a tunnel brush.",
    "prices": [
        ("Car / coupe", "$55"),
        ("Truck / SUV", "$65"),
        ("XL / lifted", "$75"),
    ],
    "time": "About 1 to 1.5 hours",
    "includes": [
        "Foam hand wash &amp; soft-towel dry",
        "Wheels, tires &amp; wheel wells cleaned",
        "Tire shine + trim dressing",
        "Bug &amp; light water-spot removal",
        "Streak-free exterior glass",
        "Spray sealant for gloss &amp; protection",
    ],
}

TIER_INTERIOR = {
    "name": "Interior Deep Clean",
    "tagline": "Every vent, seam and cupholder gets steamed, shampooed and conditioned.",
    "prices": [
        ("Car / coupe", "$140"),
        ("Truck", "$150"),
        ("SUV", "$160"),
        ("XL truck", "$175"),
        ("XL SUV", "$185"),
    ],
    "time": "About 2 to 3 hours",
    "includes": [
        "Full vacuum incl. trunk &amp; seat rails",
        "Steam clean of hard surfaces",
        "Carpet &amp; mat shampoo",
        "Seats deep-cleaned (cloth or leather)",
        "Door jambs, vents, console detailed",
        "Interior glass + fresh finish",
    ],
}

TIER_BASIC = {
    "name": "Basic Full Detail",
    "tagline": "A thorough wash plus an interior refresh, inside and out. Ideal for regular upkeep.",
    "prices": [
        ("Car / coupe", "$115"),
        ("Truck", "$125"),
        ("SUV", "$135"),
        ("XL vehicle", "$145"),
    ],
    "time": "About 2 to 3 hours",
    "includes": [
        "Exterior hand wash &amp; soft-towel dry",
        "Wheels, tires &amp; trim dressed",
        "Full interior vacuum throughout",
        "Wipe-down of every interior surface",
        "Interior &amp; exterior glass",
        "Great value on a monthly rotation",
    ],
}

TIER_SUPREME = {
    "name": "Supreme Full Detail",
    "tagline": "A full interior deep clean, an exterior wash and hand-applied wax, all in one visit. It is our most-booked service.",
    "popular": True,
    "prices": [
        ("Car / coupe", "$200"),
        ("Truck", "$210"),
        ("SUV", "$220"),
        ("XL truck", "$240"),
        ("XL SUV", "$255"),
    ],
    "time": "About 3 to 5 hours",
    "includes": [
        "Everything in the Interior Deep Clean",
        "Everything in the Exterior Wash &amp; Shine",
        "Hand-applied wax / sealant protection",
        "Door jambs &amp; trunk seals detailed",
        "Final walk-around before you pay",
    ],
}

PRICING_TIERS = {
    "title": "Packages, priced by vehicle size",
    "sub": "These are real prices, with no “call for a quote” games. Text a photo of your vehicle to lock in your exact number by size and condition. Never a deposit, never prepayment.",
    "tiers": [TIER_EXTERIOR, TIER_INTERIOR, TIER_BASIC, TIER_SUPREME],
    "note": "Prices are set by vehicle size and honest condition. Heavy pet hair, sand, spills or long-neglected interiors take extra time, and that time is quoted upfront from your photos, never sprung on you. Ask about the maintenance rotation, because monthly or every-other-month regulars save on every visit. A travel fee based on distance is added for the drive to you and quoted upfront with your price.",
}

ADDONS = (
    "addons",
    {
        "title": "Popular add-ons",
        "sub": "Bolt any of these onto a package, or book them on their own.",
        "items": [
            ("Wax / sealant upgrade", "+$20", "Longer-lasting protection and gloss against the Arizona sun. (Already included in the Supreme Full Detail.)"),
            ("Clay bar &amp; seal", "$65", "Deep paint decontamination that pulls out bonded fallout and overspray, then seals the finish smooth."),
            ("Engine bay detail", "$45 · $50 XL", "A careful degrease, gentle rinse and dress, so the engine bay looks clean and dealer-ready."),
            ("Headlight restoration", "$55 / headlight", "Cloudy, yellowed lenses wet-sanded, polished and UV-sealed clear again."),
            ("Pet hair removal", "quoted upfront", "Our two-step process pulls embedded hair out of carpet and seats."),
            ("Odor elimination", "quoted upfront", "Smoke, pets and spilled milk, all treated at the source, not perfumed over. “They were able to remove a smell I had in my car.”"),
        ],
    },
)

STEPS = (
    "steps",
    {
        "title": "Booked in 60 seconds, detailed at your driveway",
        "items": [
            (
                "Text or book online",
                f'Send a photo of your vehicle to <a href="sms:{TEL}">{PHONE}</a> or use the booking form. Anthony replies the same day with your exact price.',
            ),
            (
                "We come to you",
                "Home, work, anywhere in the Casa Grande, Maricopa and San Tan corridor. Supplies, water and power arrangements are on us, so all you do is point us at the vehicle.",
            ),
            (
                "Walk around, then drive happy",
                "You inspect every panel and seat with Anthony before he leaves. Not thrilled with a spot? He re-does it on the spot. Then you pay, never before.",
            ),
        ],
    },
)

REVIEWS_HOME = (
    "reviews",
    {
        "title": "Rated 4.7 on Google across 48 reviews",
        "sub": "Every review below is a real, public Google review of Supreme Clean Detailing.",
        "items": [
            (
                "Pricing was half of the quotes I received from several others! Arrived on time, did an excellent job detailing both my cars.",
                "Ron McClure",
                "Google review",
            ),
            (
                "They left my car smelling fresh new & deep detailed. Also they were able to remove a smell I had in my car.",
                "Kimberly García",
                "Google review",
            ),
            (
                "Anthony has done work for me for years now and I trust him implicitly and his prices are very fair.",
                "Suanne Dunn",
                "Google review · Local Guide",
            ),
            (
                "This young man works hard to make your vehicle look like dealership quality. Great customer service with very reasonable prices.",
                "Kim Rupert",
                "Google review",
            ),
            (
                "He left it spotless and was able to get tough water stains out of my seat. He truly goes above and beyond.",
                "Anahi Sanchez",
                "Google review",
            ),
            (
                "I'm not sure I could imagine a better overall mobile car detailing service. On-time, reasonably priced, and incredible work.",
                "Baby Stuey",
                "Google review · Local Guide",
            ),
        ],
        "all_link": "/reviews/",
    },
)

CTA = ("cta", {
    "title": "Your driveway. Our supplies. A car that looks brand new.",
    "sub": f"Same-day replies from {BIZ['owner']}, the owner, not a call center.",
})

AREAS = (
    "areas",
    {
        "title": "Mobile detailing across the I-10 corridor",
        "sub": "Based in Casa Grande, serving the towns between Phoenix and Tucson. Don't see your area? Text us, and if it's close, we'll make it work.",
        "cities": CITIES_SERVED,
    },
)

# ------------------------------------------------------------------- pages --

# Privacy policy, required now that Google Analytics is live (GA terms), and
# because the contact form + GHL booking collect personal info. Standard policy
# for a small local service business; owner can have counsel review if desired.
PRIVACY_HTML = f"""
<p><strong>Effective date:</strong> August 25, 2026</p>
<p>{BIZ['name']} (“we,” “us,” “our”) is an owner-operated mobile car-detailing business
based in {BIZ['city']}, {BIZ['region']}. This policy explains what information we collect when you
contact us, book a detail, or use supremecleandetailingpro.com, and how we use and protect it.</p>

<h3>Information we collect</h3>
<ul>
<li><strong>Information you give us.</strong> When you use our booking or contact form, or text,
email or call us, we collect your name, phone number, email address, city, vehicle details, and
anything you choose to tell us about the job.</li>
<li><strong>Booking information.</strong> Appointments booked through our online calendar are
processed on our behalf by our scheduling provider, GoHighLevel (LeadConnector).</li>
<li><strong>Information collected automatically.</strong> Like most websites, we use
<strong>Google Analytics</strong>, which sets cookies and collects standard usage data. That includes your approximate location, device and browser type, the
pages you view, and how you found us, and it helps us understand and improve the site. Our host also keeps standard server logs.</li>
</ul>

<h3>How we use your information</h3>
<ul>
<li>To reply to your inquiry and give you a quote;</li>
<li>To schedule, confirm and carry out your detailing appointment;</li>
<li>To follow up about your service and, if you'd like, future appointments;</li>
<li>To understand website traffic and improve our site and services.</li>
</ul>
<p><strong>We do not sell or rent your personal information to anyone.</strong></p>

<h3>Text messaging</h3>
<p>If you text us or give us your number, you agree that we may text you back about your quote and
appointment. Message and data rates may apply and message frequency varies. Reply
<strong>STOP</strong> at any time to opt out or <strong>HELP</strong> for help. We don't share your
number with third parties for their own marketing.</p>

<h3>Who we share information with</h3>
<p>We share information only with the service providers that help us run the business, and only as
needed to do so:</p>
<ul>
<li><strong>Google Analytics</strong> for website analytics;</li>
<li><strong>GoHighLevel / LeadConnector</strong> for online booking and customer management;</li>
<li><strong>FormSubmit</strong> to deliver our contact-form submissions to our email;</li>
<li><strong>Cloudflare</strong> for website hosting and security.</li>
</ul>
<p>We may also disclose information if required by law.</p>

<h3>Cookies &amp; your choices</h3>
<p>You can set your browser to refuse cookies or alert you when they're used. To opt out of Google
Analytics specifically, install Google's
<a href="https://tools.google.com/dlpage/gaoptout" target="_blank" rel="noopener">Analytics
Opt-out Browser Add-on</a>. Blocking cookies won't stop you from booking a detail, because you can always
just call or text us.</p>

<h3>Your rights</h3>
<p>You may ask to see, correct or delete the personal information we hold about you. Just email
<a href="mailto:{BIZ['email']}">{BIZ['email']}</a> and we'll take care of it. California residents:
we do not sell personal information and we honor your rights under the CCPA.</p>

<h3>Data retention &amp; security</h3>
<p>We keep your information only as long as needed to serve you and run the business, and we take
reasonable steps to protect it. No method of transmitting information over the internet is 100%
secure, but we treat your details with care.</p>

<h3>Children</h3>
<p>Our services and website are intended for adults; we don't knowingly collect information from
children under 13.</p>

<h3>Changes to this policy</h3>
<p>We may update this policy from time to time. The effective date above shows when it last changed.</p>

<h3>Contact us</h3>
<p>Questions about your privacy? Contact {BIZ['owner']} at
<a href="mailto:{BIZ['email']}">{BIZ['email']}</a> or
<a href="tel:{BIZ['phone_e164']}">{BIZ['phone_display']}</a>. We are {BIZ['name']}, based in {BIZ['city']},
{BIZ['region']} {BIZ['zip']}.</p>
"""

CORE_PAGES = [
    # ------------------------------------------------------------------ home
    {
        "slug": "",
        "nav_active": "/",
        "priority": "1.0",
        "title": "Supreme Clean Detailing: Mobile Car Detailing in Casa Grande, AZ | (520) 840-2452",
        "desc": "Top-rated mobile car detailing in Casa Grande, AZ ✔ 4.7★ on Google ✔ Owner-operated ✔ Fair upfront prices ✔ We come to you ☎ (520) 840-2452",
        "hero_eyebrow": "Owner-operated · Casa Grande, Arizona",
        "h1": "Expert <em>mobile car detailing</em> at your Casa Grande driveway.",
        "hero_sub": f"Mobile car detailing for Casa Grande and the I-10 corridor, done by {BIZ['owner']}, the owner himself. Everything is washed, steamed and finished by hand. No rush, no residue, and no prepayment.",
        "hero_stats": [
            ("4.7<i>★</i>", "Google rating"),
            ("48", "Google reviews"),
            ("100<i>%</i>", "Satisfaction guarantee"),
        ],
        "hero_card": {
            "label": "Supreme · Full Detail",
            "price": "from $200",
            "rows": [
                ("Interior deep clean, steam &amp; shampoo", "2 to 3 h"),
                ("Two-bucket hand wash &amp; wheels", "included"),
                ("Sealant, hand-finished", "included"),
                ("Walk-around before you pay", "always"),
            ],
            "btn_text": "View full pricing",
            "btn_href": "/pricing/",
        },
        "sections": [
            TRUSTBAR,
            showcase_section(
                "Recently detailed",
                "A few of the cars and trucks we've detailed around Casa Grande and nearby.",
                SHOWCASE_HOME,
            ),
            (
                "cards",
                {
                    "title": "What we detail",
                    "sub": "Cars, trucks, SUVs and work vehicles. If it drives through Pinal County dust, we make it new again.",
                    "items": [
                        {"icon": "sparkle", "title": "Full Detail", "text": "Interior and exterior in one visit.", "price": "from $115", "href": "/services/full-detail/"},
                        {"icon": "seat", "title": "Interior Deep Clean", "text": "Steam, shampoo, every vent and seam.", "price": "from $140", "href": "/services/interior-detailing/"},
                        {"icon": "drop", "title": "Exterior Wash & Shine", "text": "Hand wash, wheels and sealant, with zero swirl marks.", "price": "from $55", "href": "/services/exterior-detailing/"},
                        {"icon": "nose", "title": "Odor Removal", "text": "Smoke, pets and mystery smells, gone at the source.", "href": "/services/odor-removal/"},
                        {"icon": "paw", "title": "Pet Hair Removal", "text": "Embedded hair out of carpets and seats.", "href": "/services/pet-hair-removal/"},
                        {"icon": "beam", "title": "Headlight Restoration", "text": "Cloudy lenses crystal-clear and sealed.", "price": "$55 / headlight", "href": "/services/headlight-restoration/"},
                    ],
                },
            ),
            STEPS,
            ("pricing", PRICING_TIERS),
            ADDONS,
            ba_section(
                "Before and after",
                "Before-and-afters from real jobs. Same vehicle, same day, no stock photos.",
                BA_HOME,
                more_link="/gallery/",
            ),
            REVIEWS_HOME,
            (
                "prose",
                {
                    "title": "Why Casa Grande cars need more than a drive-through wash",
                    "html": """
<p>Between the I-10 traffic, monsoon dust and relentless sun, Pinal County is a tough place to keep a vehicle clean. Blowing dust works into every vent and seat rail. UV bakes dashboards
and clear coat. Automatic tunnel washes just drag that grit across your paint in a dirty brush.</p>
<p><strong>Supreme Clean Detailing does it the right way:</strong> a proper hand wash and interior deep clean at your
home or workplace, using our own supplies, with the owner doing the work, not a rotating crew. That's
why our <a href="/reviews/">Google reviews</a> talk about trucks that “came back brand new,” water stains pulled out of
seats, and smells other shops couldn't fix.</p>
<p>We're based in <a href="/car-detailing-casa-grande-az/">Casa Grande</a> and cover
<a href="/car-detailing-maricopa-az/">Maricopa</a>, <a href="/car-detailing-eloy-az/">Eloy</a>,
<a href="/car-detailing-coolidge-az/">Coolidge</a>, <a href="/car-detailing-florence-az/">Florence</a>,
<a href="/car-detailing-arizona-city-az/">Arizona City</a>,
<a href="/car-detailing-san-tan-valley-az/">San Tan Valley</a> and
<a href="/car-detailing-queen-creek-az/">Queen Creek</a>, the whole corridor between Phoenix and Tucson.</p>
""",
                },
            ),
            AREAS,
            (
                "faq",
                {
                    "title": "Quick answers",
                    "sub": 'More on the <a href="/faq/">full FAQ page</a>.',
                    "items": [
                        (
                            "How much does mobile detailing cost?",
                            '<p>Exterior hand washes start at $55, interior deep cleans at $140, and full details at $115, all priced by vehicle size. Text a photo of your vehicle and you\'ll have your exact number before you book. See <a href="/pricing/">packages &amp; pricing</a>.</p>',
                        ),
                        (
                            "Do I need to provide water or power?",
                            "<p>Usually no. Tell us where the vehicle will be and Anthony arranges what's needed. Driveways, apartment lots and workplaces are all fine in most cases.</p>",
                        ),
                        (
                            "How do I book?",
                            f'<p>Fastest: <a href="sms:{TEL}">text {PHONE}</a> with your vehicle and a photo. You can also <a href="/book/">book online</a> or call. No prepayment, and you pay when you\'re happy.</p>',
                        ),
                        (
                            "How far will you travel?",
                            '<p>Anywhere in the Casa Grande, Maricopa, Eloy, Coolidge and Florence area, up through San Tan Valley and Queen Creek. Nearby but not listed? <a href="/contact/">Ask</a>, and if it\'s close, we\'ll make it work.</p>',
                        ),
                        (
                            "Is there a guarantee?",
                            "<p>Yes, we offer a 100% satisfaction guarantee. You walk the vehicle with Anthony before he leaves, and anything you're not happy with gets re-done on the spot.</p>",
                        ),
                    ],
                },
            ),
            CTA,
        ],
    },
    # ---------------------------------------------------------- services hub
    {
        "slug": "services",
        "nav_active": "/services/",
        "priority": "0.9",
        "title": "Mobile Detailing Services in Casa Grande, AZ | Supreme Clean Detailing",
        "desc": "Full details, interior deep cleans, exterior hand wash, odor removal, pet hair, headlight restoration and fleet detailing, mobile across Casa Grande, Maricopa and San Tan Valley. ☎ (520) 840-2452",
        "h1": "Detailing services brought to your driveway",
        "hero_sub": "Pick a service or text a photo and let Anthony recommend the right one. Upfront pricing on everything.",
        "crumbs": [("Services", None)],
        "sections": [
            TRUSTBAR,
            (
                "cards",
                {
                    "title": "All services",
                    "items": [
                        {"icon": "sparkle", "title": "Full Detail", "text": "Complete interior and exterior clean in one visit.", "price": "from $115", "href": "/services/full-detail/"},
                        {"icon": "seat", "title": "Interior Deep Clean", "text": "Vacuum, steam, shampoo and condition every surface.", "price": "from $140", "href": "/services/interior-detailing/"},
                        {"icon": "drop", "title": "Exterior Wash & Shine", "text": "Two-bucket hand wash, wheels, glass, sealant.", "price": "from $55", "href": "/services/exterior-detailing/"},
                        {"icon": "nose", "title": "Odor Removal", "text": "We treat the source, whether it is smoke, pets, food or moisture.", "href": "/services/odor-removal/"},
                        {"icon": "paw", "title": "Pet Hair Removal", "text": "Embedded fur lifted from carpet and upholstery.", "href": "/services/pet-hair-removal/"},
                        {"icon": "beam", "title": "Headlight Restoration", "text": "Sand, polish and seal for clear lenses that last.", "price": "$55 / headlight", "href": "/services/headlight-restoration/"},
                        {"icon": "truck", "title": "Fleet & Business", "text": "Work trucks and small fleets on a schedule, at your yard.", "price": "custom program", "href": "/services/fleet-detailing/"},
                    ],
                },
            ),
            ("pricing", PRICING_TIERS),
            REVIEWS_HOME,
            CTA,
        ],
    },
    # ---------------------------------------------------------------- pricing
    {
        "slug": "pricing",
        "nav_active": "/pricing/",
        "priority": "0.9",
        "title": "Car Detailing Packages & Pricing in Casa Grande, AZ | Supreme Clean Detailing",
        "desc": "Detailing packages by vehicle size, quoted upfront before you book, with no prepayment and no surprises. Casa Grande, Maricopa and nearby. ☎ (520) 840-2452",
        "h1": "Upfront pricing. No surprises, no prepayment.",
        "hero_sub": "Text a photo of your vehicle and you'll have your exact number before you book. It is the same fair pricing customers call “half of the quotes I received.”",
        "crumbs": [("Pricing", None)],
        "sections": [
            TRUSTBAR,
            ("pricing", PRICING_TIERS),
            ADDONS,
            (
                "faq",
                {
                    "title": "Pricing questions",
                    "items": [
                        (
                            "How is my price set?",
                            "<p>By vehicle size and honest condition. A commuter sedan and a work truck full of dog hair are different jobs. Heavy pet hair, sand, spills or years of buildup add time. Anthony confirms your exact number from your photos <em>before</em> booking, and the price you're told is the price you pay.</p>",
                        ),
                        (
                            "Do you charge extra to drive to me?",
                            "<p>Yes. Because we come to you, a travel fee based on distance applies, and it is quoted upfront as part of your price before you book. You always know the full number first, with no surprises on the day.</p>",
                        ),
                        (
                            "How do I pay?",
                            "<p>After the walk-around, once you're happy. Cash, card, or the usual apps. Never a deposit, never prepayment.</p>",
                        ),
                        (
                            "Is there a discount for regulars?",
                            "<p>Yes. Maintenance customers on a monthly or every-other-month rotation save on every visit and get priority scheduling. Ask Anthony when you book.</p>",
                        ),
                        (
                            "Gift certificates?",
                            f"<p>Absolutely, a detail makes a great gift. <a href=\"sms:{TEL}\">Text {PHONE}</a> and Anthony will set one up for any service or amount.</p>",
                        ),
                    ],
                },
            ),
            CTA,
        ],
    },
    # ------------------------------------------------------------------- book
    {
        "slug": "book",
        "nav_active": "",
        "priority": "0.9",
        "title": "Book Mobile Detailing in Casa Grande, AZ | Supreme Clean Detailing",
        "desc": "Book your mobile detail in 60 seconds. Text (520) 840-2452 with a photo or send the form. Same-day reply from the owner. No prepayment.",
        "h1": "Book your detail",
        "hero_sub": "Three ways, all fast: text a photo, call, or send the form below. Anthony answers personally, same day.",
        "crumbs": [("Book", None)],
        "sections": [
            TRUSTBAR,
            ("form", {}),
            ("steps", STEPS[1]),
            (
                "reviews",
                {
                    "title": "Booked by your neighbors",
                    "items": [
                        ("Anthony was very professional with scheduling my appointment as well as timely follow-up.", "Ron McClure", "Google review"),
                        ("An amazing experience! We would highly recommend for timeliness, attention to detail, and amazing prices!", "Clifton Taylor", "Google review"),
                        ("On-time, reasonably priced, and performed incredible work. Thank you!", "Baby Stuey", "Google review · Local Guide"),
                    ],
                    "all_link": "/reviews/",
                },
            ),
        ],
    },
    # ---------------------------------------------------------------- reviews
    {
        "slug": "reviews",
        "nav_active": "/reviews/",
        "priority": "0.8",
        "title": "Reviews of Supreme Clean Detailing, Casa Grande AZ (4.7★, 48 Google Reviews)",
        "desc": "Read real Google reviews of Supreme Clean Detailing: 4.7 stars across 48 reviews. On-time, fair prices, dealership-quality results in Casa Grande & Maricopa, AZ.",
        "h1": "What our customers say",
        "hero_sub": "All quotes below are from public Google reviews of Supreme Clean Detailing. We'd love to earn yours next.",
        "crumbs": [("Reviews", None)],
        "sections": [
            TRUSTBAR,
            (
                "reviews",
                {
                    "title": "What customers say",
                    "items": [
                        ("Anthony was very professional with scheduling my appointment as well as timely follow-up. Arrived on time, did an excellent job detailing both my cars. Pricing was half of the quotes I received from several others! I highly recommend his services.", "Ron McClure", "Google review"),
                        ("Such an amazing project! Arrived on time, kept me updated on what they were constantly doing to my car. They left my car smelling fresh new & deep detailed. Also they were able to remove a smell I had in my car.", "Kimberly García", "Google review"),
                        ("My car came back looking beautiful after Anthony detailed it. Anthony has done work for me for years now and I trust him implicitly and his prices are very fair. Give him a try, I know you'll be impressed with his professionalism and attention to “detail”!", "Suanne Dunn", "Google review · Local Guide"),
                        ("This young man works hard to make your vehicle look like dealership quality. Anthony has great customer service with very reasonable prices for all he does. I recommend him to everyone wanting to get their vehicle looking brand new.", "Kim Rupert", "Google review"),
                        ("Anthony did an amazing job detailing my car! He left it spotless and was able to get tough water stains out of my seat. He truly goes above and beyond with his work. Highly recommend booking with him!", "Anahi Sanchez", "Google review"),
                        ("Amazing work! Above and beyond! My cars always get compliments after getting washed!", "David J.", "Google review"),
                        ("Great work! Very nice and polite young man. Very thorough and much respect on his work ethic, something you don't see much these days. Highly recommend.", "Mike Touby", "Google review"),
                        ("Good detail, love the job, love the guy, good customer service, must try again.", "Carlos Encinas", "Google review"),
                        ("I'm not sure I could imagine a better overall mobile car detailing service. He was on-time, reasonably priced, and performed incredible work. Thank you!", "Baby Stuey", "Google review · Local Guide"),
                        ("Recently had my two trucks detailed. Amazing job, literally came back brand new, smelled new and looked even newer. Would highly recommend. I am for sure going back.", "Jase Archer", "Google review"),
                        ("Great detail, great person. Really helped bring my car alive again. Definitely recommend.", "Conner Holl", "Google review"),
                        ("An amazing experience! We would highly recommend for timeliness, attention to detail, and amazing prices!", "Clifton Taylor", "Google review"),
                        ("Best detailer ever! My car can get pretty dirty at times and every time I get my detail from here, it looks brand new! Feels so clean.", "Bella Tristan", "Google review"),
                        ("Supreme Clean did a great job on the Vette! I recommend them!", "Mark Bedore", "Google review"),
                        ("Anthony did an amazing job with my truck. I don't think it's been this clean since I bought it. Highly recommend!", "Carolyn Miller", "Google review"),
                        ("He's amazing 🙌", "Ahgelina Lao", "Google review"),
                    ],
                },
            ),
            (
                "prose",
                {
                    "html": f"""
<p class="center"><a class="btn btn-primary btn-lg" href="{BIZ['gbp_url']}">See all reviews on Google →</a>
&nbsp; <a class="btn btn-ghost btn-lg" href="{BIZ['review_url']}">Had a detail? Leave a review</a></p>
<p class="center">Anthony reads and responds to every review, good or bad. That's what owner-operated means.</p>
""",
                },
            ),
            showcase_section(
                "The cars behind the reviews",
                "Recent work from around Casa Grande and the I-10 corridor.",
                SHOWCASE_HOME,
            ),
            CTA,
        ],
    },
    # ---------------------------------------------------------------- gallery
    {
        "slug": "gallery",
        "nav_active": "",
        "priority": "0.6",
        "title": "Before & After Gallery | Supreme Clean Detailing, Casa Grande, AZ",
        "desc": "Before-and-after photos from real Supreme Clean Detailing jobs across Casa Grande and Maricopa, AZ, including interiors, exteriors, trucks and Corvettes alike.",
        "h1": "See the work for yourself",
        "hero_sub": "Every photo below is our own work on real customer vehicles. No stock images.",
        "crumbs": [("Gallery", None)],
        "sections": [
            ba_section(
                "Before &amp; after",
                "Same vehicle, same visit. Interiors, exteriors and engine bays brought back to like-new.",
                BEFORE_AFTER,
            ),
            showcase_section(
                "Recent work",
                "A few of the cars and trucks we've detailed recently around Casa Grande.",
                SHOWCASE,
            ),
            REVIEWS_HOME,
            CTA,
        ],
    },
    # ------------------------------------------------------------------ about
    {
        "slug": "about",
        "nav_active": "/about/",
        "priority": "0.7",
        "title": "About Anthony at Supreme Clean Detailing | Casa Grande, AZ",
        "desc": "Supreme Clean Detailing is owner-operated by Anthony in Casa Grande, AZ. On-time, fair prices, and a work ethic customers write reviews about. ☎ (520) 840-2452",
        "h1": "The owner does the work. That's the whole secret.",
        "hero_sub": "Supreme Clean Detailing is Anthony, a Casa Grande detailer who does every job himself.",
        "crumbs": [("About", None)],
        "sections": [
            TRUSTBAR,
            (
                "prose",
                {
                    "html": f"""
<p>When you book Supreme Clean Detailing, you don't get a rotating crew or a franchise script.
You get <strong>{BIZ['owner']}</strong>, the owner himself, showing up on time at your driveway with everything needed
to make your vehicle look new again.</p>
<p>Customers keep writing the same three things in their <a href="/reviews/">reviews</a>:</p>
<ul>
<li><strong>He shows up when he says he will.</strong> “Arrived on time… timely follow-up.” (Ron M.)</li>
<li><strong>The price is fair, genuinely.</strong> “Pricing was half of the quotes I received from several others.” (Ron M.) “Very reasonable prices for all he does.” (Kim R.)</li>
<li><strong>The work goes beyond expectations.</strong> “Dealership quality.” (Kim R.) “Able to get tough water stains out of my seat.” (Anahi S.) “Removed a smell I had in my car.” (Kimberly G.)</li>
</ul>
<p>One review says it best: <em>“much respect on his work ethic, something you don't see much these days.”</em>
That work ethic is the business plan. No upsell games, no prepayment, and a simple promise:
<strong>if you're not happy with a panel or a seat, it gets re-done before Anthony leaves.</strong></p>
<h3>Where we work</h3>
<p>Based in Casa Grande, serving the whole I-10 corridor between Phoenix and Tucson, including
<a href="/car-detailing-maricopa-az/">Maricopa</a>, <a href="/car-detailing-eloy-az/">Eloy</a>,
<a href="/car-detailing-coolidge-az/">Coolidge</a>, <a href="/car-detailing-florence-az/">Florence</a>,
<a href="/car-detailing-arizona-city-az/">Arizona City</a>,
<a href="/car-detailing-san-tan-valley-az/">San Tan Valley</a> and
<a href="/car-detailing-queen-creek-az/">Queen Creek</a>.</p>
""",
                },
            ),
            (
                "reviews",
                {
                    "title": "Don't take our word for it",
                    "items": [
                        ("This young man works hard to make your vehicle look like dealership quality… helping a local, hard working young man build his business.", "Kim Rupert", "Google review"),
                        ("Anthony has done work for me for years now and I trust him implicitly.", "Suanne Dunn", "Google review · Local Guide"),
                        ("Great work! Very thorough and much respect on his work ethic.", "Mike Touby", "Google review"),
                    ],
                    "all_link": "/reviews/",
                },
            ),
            CTA,
        ],
    },
    # -------------------------------------------------------------------- faq
    {
        "slug": "faq",
        "nav_active": "/faq/",
        "priority": "0.7",
        "title": "Mobile Detailing FAQ for Casa Grande, AZ | Supreme Clean Detailing",
        "desc": "Everything about booking mobile detailing in Casa Grande & Maricopa AZ: pricing, what's included, water & power, pet hair, odor removal, payment and guarantees.",
        "h1": "Questions, answered straight",
        "hero_sub": f"Anything else? <a href='sms:{TEL}'>Text {PHONE}</a> and ask Anthony directly.",
        "crumbs": [("FAQ", None)],
        "sections": [
            (
                "faq",
                {
                    "title": "Booking & service",
                    "items": [
                        ("How fast can I get an appointment?", "<p>Often within a few days. Text a photo of your vehicle and Anthony will offer the next open slots. Mornings book fastest in summer.</p>"),
                        ("Where do you detail the car?", "<p>Wherever it sits: driveway, curb (where permitted), apartment lot or your workplace parking. Shade helps in summer but isn't required.</p>"),
                        ("Do I need to be there the whole time?", "<p>No. Most customers hand over keys and get on with their day. You'll want to be there for the final walk-around, which is when you approve the work, and only then pay.</p>"),
                        ("Do you need my water or power?", "<p>Usually not. Mention your location when booking and Anthony arranges what's needed.</p>"),
                        ("How long does a detail take?", "<p>Exterior wash &amp; shine takes 1 to 1.5 hours. Interior deep clean takes 2 to 3 hours. Full detail takes 3 to 5 hours depending on size and condition.</p>"),
                    ],
                },
            ),
            (
                "faq",
                {
                    "title": "Pricing & payment",
                    "items": [
                        ("How much will my vehicle cost?", '<p>Start from the <a href="/pricing/">pricing page</a>, then text photos for your exact number, confirmed before booking and honored on the day.</p>'),
                        ("Do you require a deposit?", "<p>No. You pay after the walk-around, when you're happy. Cash, card or app.</p>"),
                        ("Why are you cheaper than the big Phoenix companies?", "<p>Owner-operated and local: no office, no crew overhead, no franchise fees, and lower base prices than the big-city shops. A travel fee based on distance is quoted upfront, and the work uses the same professional products and process. Just see the reviews.</p>"),
                    ],
                },
            ),
            (
                "faq",
                {
                    "title": "The messy stuff",
                    "items": [
                        ("Can you really remove pet hair?", '<p>Yes, it\'s a <a href="/services/pet-hair-removal/">dedicated service</a>. Embedded hair takes a two-step process and real time, which is why drive-through washes never touch it.</p>'),
                        ("My car smells like smoke, milk or dog. Is that fixable?", '<p>Usually, yes. We treat the source: extraction, steam and odor treatment. One customer\'s review: “they were able to remove a smell I had in my car.” See <a href="/services/odor-removal/">odor removal</a>.</p>'),
                        ("Water stains on seats?", "<p>Hot-water extraction handles most water marks and set-in stains, exactly what Anahi's review describes (“tough water stains out of my seat”). Send a photo for a straight answer.</p>"),
                        ("Do you do engine bays?", "<p>Yes, as an add-on. The engine bay is degreased, rinsed carefully and dressed, and it is quoted with your detail.</p>"),
                        ("Foul weather?", "<p>Monsoon day? Anthony will reschedule you first thing. And yes, post-haboob details are our busiest days.</p>"),
                    ],
                },
            ),
            CTA,
        ],
    },
    # ---------------------------------------------------------------- contact
    {
        "slug": "contact",
        "nav_active": "",
        "priority": "0.8",
        "title": "Contact Supreme Clean Detailing in Casa Grande, AZ | (520) 840-2452",
        "desc": "Call or text (520) 840-2452 for mobile car detailing in Casa Grande, Maricopa, Eloy, Coolidge & San Tan Valley AZ. Email supremecleandetailing01@gmail.com. Open Monday to Saturday, 8 to 6.",
        "h1": "Talk to Anthony",
        "hero_sub": "Text is fastest. Calls welcome. The form works too. Same-day replies, Monday to Saturday.",
        "crumbs": [("Contact", None)],
        "sections": [
            (
                "cards",
                {
                    "title": "Reach us",
                    "items": [
                        {"icon": "chat", "title": "Text (fastest)", "text": f"Send your vehicle + a photo to {PHONE} for an exact quote.", "href": f"sms:{TEL}"},
                        {"icon": "phone", "title": "Call", "text": f"{PHONE}. Open Monday to Saturday, 8 AM to 6 PM.", "href": f"tel:{TEL}"},
                        {"icon": "pin", "title": "Service area", "text": "Based in Casa Grande 85122 · mobile across the Phoenix to Tucson corridor.", "href": "/service-areas/"},
                    ],
                },
            ),
            (
                "socials",
                {
                    "title": "Follow the work",
                    "sub": "Fresh before-and-afters on Instagram and TikTok every week. And a Google review means the world to a local owner-operator.",
                },
            ),
            ("form", {"calendar": False}),  # /book/ carries the GHL calendar
            CTA,
        ],
    },
    # ---------------------------------------------------------- areas hub
    {
        "slug": "service-areas",
        "nav_active": "/service-areas/",
        "priority": "0.8",
        "title": "Service Areas for Mobile Detailing from Casa Grande to Queen Creek | Supreme Clean Detailing",
        "desc": "Mobile car detailing across Pinal County: Casa Grande, Maricopa, Eloy, Coolidge, Florence, Arizona City, San Tan Valley & Queen Creek AZ. We come to you. ☎ (520) 840-2452",
        "h1": "We cover the corridor between Phoenix and Tucson",
        "hero_sub": "Based right in Casa Grande, so the towns the big-city detailers won't drive to are our home turf. A travel fee based on distance is quoted upfront, with no surprises.",
        "crumbs": [("Service areas", None)],
        "sections": [
            TRUSTBAR,
            AREAS,
            (
                "prose",
                {
                    "title": "The local advantage",
                    "html": """
<p>Phoenix mobile detailers quote Pinal County jobs at full metro prices, when they take them at all. Tucson
shops are an hour the other way. Supreme Clean Detailing is based <em>here</em>, in Casa Grande, so
Maricopa, Eloy, Coolidge, Florence, Arizona City, San Tan Valley and Queen Creek are all on our regular route, with lower base prices than the metros and a travel fee based on distance quoted upfront, no “minimum job size,” and no waiting a week for a route day.</p>
<p>Every city page below covers local pricing, what's included, and answers for that area. If you're just
outside the map, like Stanfield, Toltec, Picacho or Sacaton, text us anyway. If it's close, we'll make it work.</p>
""",
                },
            ),
            REVIEWS_HOME,
            CTA,
        ],
    },
    # ---------------------------------------------------------------- privacy
    {
        "slug": "privacy",
        "nav_active": "",
        "priority": "0.3",
        "title": "Privacy Policy | Supreme Clean Detailing, Casa Grande, AZ",
        "desc": "How Supreme Clean Detailing collects, uses and protects your information when you contact us, book a detail, or browse this website.",
        "h1": "Privacy Policy",
        "hero_sub": "How we handle your information when you contact us, book a detail, or visit this site.",
        "crumbs": [("Privacy Policy", None)],
        "sections": [
            ("prose", {"html": PRIVACY_HTML}),
        ],
    },
    # -------------------------------------------------------------------- 404
    {
        "slug": "404",
        "nav_active": "",
        "noindex": True,
        "title": "Page not found | Supreme Clean Detailing",
        "desc": "That page took a wrong turn. Head back to Supreme Clean Detailing, mobile car detailing in Casa Grande, AZ.",
        "h1": "That page drove off…",
        "hero_sub": "No problem. Everything useful is one tap away.",
        "sections": [
            (
                "cards",
                {
                    "title": "Popular destinations",
                    "items": [
                        {"icon": "cash", "title": "Pricing", "text": "Upfront prices by vehicle size.", "href": "/pricing/"},
                        {"icon": "sparkle", "title": "Services", "text": "Full details, interiors, odor, pet hair.", "href": "/services/"},
                        {"icon": "chat", "title": "Book now", "text": "Text a photo, get a same-day quote.", "href": "/book/"},
                    ],
                },
            ),
        ],
    },
]
