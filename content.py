# News data behind the 26 November 2026 front page (v3).
# Every story below happened, or was first reported, on Thursday
# 26 November 2026. Anything dated earlier lives only in
# DATE_CHECK_ITEMS, never in the story lists.
#
# What v3 changes against v2: the Macy's nor'easter becomes the lead
# (the market rebound leaves the top three); Kyiv and the EU summit
# stay as leads with upgraded badges; Bangkok, Geneva chess and the
# Kuwait strike join the grid; Dhaka, Kushner and Eisenkot leave it;
# the ALSO list drops market repeats, duplicates and unverified items
# and gains six newly verified stories; the Houthi count is fixed to
# two missiles over Riyadh, the NFL count to three games, and the
# nor'easter gusts to 60 mph; the numbers strip loses the Cairo 31
# (a 25 November toll) and the date check becomes a two-column audit.

# region -> paint colour used for its chips and kickers
REGION_PAINT = {
    "N. AMERICA": "#1f4e79",
    "LATIN AMERICA": "#2e7d32",
    "EUROPE": "#5b2d8e",
    "MIDDLE EAST": "#b25a00",
    "N. AFRICA": "#8d6e00",
    "SUB-SAHARAN AFRICA": "#00695c",
    "SOUTH ASIA": "#ad1457",
    "EAST & SE ASIA": "#c62828",
    "OCEANIA": "#006064",
    "GLOBAL": "#455a64",
}

# badge -> (text shown, background, text colour)
BADGE_STYLE = {
    "REPORTED": (
        "REPORTED", "#0d47a1", "#ffffff"
    ),
    "CLAIM": (
        "CLAIM", "#b71c1c", "#ffffff"
    ),
    "OFFICIAL": (
        "OFFICIAL", "#1b5e20", "#ffffff"
    ),
    "CONFIRMED": (
        "CONFIRMED", "#00695c", "#ffffff"
    ),
    "SCHEDULED": (
        "SCHEDULED", "#455a64", "#ffffff"
    ),
}

TOP_STORIES = [
    {
        "scene": "storm", "badge": "CONFIRMED", "source": "Reuters / AP / NWS",
        "n": 1, "place": "NEW YORK",
        "region": "N. AMERICA", "field": "WEATHER",
        "headline": (
            "Storm pushes Macy's parade to Saturday; "
            "first weather delay in a century"
        ),
        "body": (
            "A nor'easter lashed New York with heavy rain and gusts near 60 mph "
            "on Thanksgiving Day. The 100th Macy's parade, never before postponed "
            "for weather, now marches Saturday at 8:30 a.m. ET. NBC filled "
            "Thursday's slot with a rerun of last year's parade."
        ),
        "why": (
            "A century-old rite gives way to the weather."
        ),
    },
    {
        "scene": "strike", "badge": "CONFIRMED", "source": "Reuters",
        "n": 2, "place": "KYIV",
        "region": "EUROPE", "field": "WAR",
        "headline": (
            "Russian missiles hit Kyiv overnight; "
            "seven people hurt"
        ),
        "body": (
            "Strikes first reported on Thursday hit a shopping centre and two "
            "buildings and set a large fire on the Left Bank. Ukraine's air "
            "force said it shot down or jammed 87 of 113 drones, 76 of them "
            "jet-powered. Moscow said it struck drone sites in the city."
        ),
        "why": (
            "The heaviest attack on the capital "
            "in weeks."
        ),
    },
    {
        "scene": "summit", "badge": "OFFICIAL", "source": "Reuters / AP",
        "n": 3, "place": "BRUSSELS",
        "region": "EUROPE", "field": "DIPLOMACY",
        "headline": (
            "EU leaders split on €1.6tn budget "
            "and €45bn Ukraine loan"
        ),
        "body": (
            "At a two-day summit, leaders are trying to agree a €1.582 trillion "
            "budget for 2028–2034 and a €45 billion loan for Ukraine, to be "
            "repaid from Russian reparations. Day one ended with no deal: "
            "Slovakia, the Czech Republic, Hungary and Bulgaria resist joining "
            "the loan; talks continue into Friday."
        ),
        "why": (
            "The summit decides whether the EU can "
            "fund Kyiv for two years."
        ),
    },
]

GRID_STORIES = [
    {
        "scene": "blast9", "badge": "REPORTED", "source": "Reuters",
        "n": 4, "place": "GAZA CITY",
        "region": "MIDDLE EAST", "field": "WAR",
        "headline": (
            "Nine killed in Gaza strikes; "
            "senior Hamas figure dead"
        ),
        "body": (
            "Abu Nada and his wife died in Deir al-Balah "
            "on the third night of strikes."
        ),
    },
    {
        "scene": "rocket", "badge": "REPORTED", "source": "Reuters / KCNA",
        "n": 5, "place": "PYONGYANG",
        "region": "EAST & SE ASIA", "field": "SECURITY",
        "headline": (
            "Kim orders faster build-up of "
            "tactical nuclear arms"
        ),
        "body": (
            "Kim calls for more nuclear material and "
            "a wider spread of tactical weapons."
        ),
    },
    {
        "scene": "letter", "badge": "REPORTED", "source": "Sky News",
        "n": 6, "place": "LONDON",
        "region": "EUROPE", "field": "SECURITY",
        "headline": (
            "Britain writes to 100,000 reservists "
            "for first time since Cold War"
        ),
        "body": (
            "The letters ask reservists to update their "
            "details; this is not a mobilisation order."
        ),
    },
    {
        "scene": "tariff17", "badge": "REPORTED", "source": "ANI / Reuters",
        "n": 7, "place": "NEW DELHI",
        "region": "SOUTH ASIA", "field": "TRADE",
        "headline": (
            "India says US tariff is 17% with a deal, "
            "25% without"
        ),
        "body": (
            "New Delhi says the rate is 17% if a trade "
            "deal is struck and 25% if talks fail."
        ),
    },
    {
        "scene": "memorial", "badge": "REPORTED", "source": "ANI",
        "n": 8, "place": "MUMBAI",
        "region": "SOUTH ASIA", "field": "SECURITY",
        "headline": (
            "Mumbai marks 18 years since 26/11 attacks; "
            "166 remembered"
        ),
        "body": (
            "Ceremonies at the Gateway of India; US envoy "
            "Sergio Gor pays tribute."
        ),
    },
    {
        "scene": "debate", "badge": "SCHEDULED", "source": "Reuters",
        "n": 9, "place": "MADRID",
        "region": "EUROPE", "field": "POLITICS",
        "headline": (
            "Four leaders meet in TV debate tonight; "
            "right leads polls"
        ),
        "body": (
            "Sánchez, Feijóo, Abascal and Colau face off "
            "at 22:00 CET in Madrid."
        ),
    },
    {
        "scene": "scales", "badge": "REPORTED", "source": "Reuters / AP",
        "n": 10, "place": "NAYPYIDAW",
        "region": "EAST & SE ASIA", "field": "JUSTICE",
        "headline": (
            "Myanmar says it will not follow ICJ "
            "orders on Rohingya"
        ),
        "body": (
            "Min Aung Hlaing says Myanmar 'will not comply' "
            "with the court's orders."
        ),
    },
    {
        "scene": "refinery", "badge": "REPORTED", "source": "BBC / AP",
        "n": 11, "place": "BANGKOK",
        "region": "EAST & SE ASIA", "field": "ENERGY",
        "headline": (
            "Blast at Bangkok refinery hurts seven, "
            "four critical"
        ),
        "body": (
            "Fire out in under an hour; output halted at "
            "the 120,000-barrel-a-day plant."
        ),
    },
    {
        "scene": "chess", "badge": "REPORTED", "source": "Reuters",
        "n": 12, "place": "GENEVA",
        "region": "EUROPE", "field": "SPORT",
        "headline": (
            "Gukesh and Sindarov draw Game 3; title "
            "match level at 1.5–1.5"
        ),
        "body": (
            "Level after a 60-move draw in the Berlin "
            "Defence. Game 4 is on Saturday."
        ),
    },
    {
        "scene": "drone", "badge": "CLAIM", "source": "Reuters / BBC",
        "n": 13, "place": "KUWAIT CITY",
        "region": "MIDDLE EAST", "field": "WAR",
        "headline": (
            "Two Italians killed in Kuwait strike "
            "Italy blames on Iran"
        ),
        "body": (
            "Two Rheinmetall technicians died at an air-defence "
            "site; Tehran denies it."
        ),
    },
]

# one line per story in the ALSO column: number, place, region, field,
# badge, headline, one-line body
ALSO_STORIES = [
    (
        14, "ODESA",
        "EUROPE", "WAR", "REPORTED",
        "Two grain ships hit off Odesa overnight",
        "Two bulk carriers with more than 100,000 tonnes of grain came under attack, the prime minister says.",
    ),
    (
        15, "RIYADH",
        "MIDDLE EAST", "WAR", "REPORTED",
        "Coalition downs two missiles aimed at Riyadh",
        "Two ballistic missiles bound for the capital were destroyed early on Thursday; a cruise missile aimed west was stopped late on Wednesday.",
    ),
    (
        16, "CARTAGENA",
        "LATIN AMERICA", "JUSTICE", "REPORTED",
        "Petro confronts arrested hostage-takers",
        "Colombia's president meets the men held over the supermarket siege; 76 hostages were freed.",
    ),
    (
        17, "BAGHDAD",
        "MIDDLE EAST", "JUSTICE", "REPORTED",
        "Iraq jails eight French IS members for life",
        "Eight receive life terms and two get 15 years; verdicts for ten more are postponed.",
    ),
    (
        18, "SANTA CLARA",
        "N. AMERICA", "TECH", "REPORTED",
        "Nvidia halts server shipments in SE Asia",
        "Shipments to four South-East Asian states are halted, the FT reports.",
    ),
    (
        19, "NEW YORK",
        "N. AMERICA", "CULTURE", "REPORTED",
        "Thanksgiving: three NFL games, Wall St shut",
        "Bears–Lions, Eagles–Cowboys and Chiefs–Bills play while US markets close for the holiday.",
    ),
    (
        20, "LONDON",
        "EUROPE", "ECONOMY", "REPORTED",
        "FCA admits motor finance redress errors",
        "Britain's financial regulator admits mistakes in its compensation calculations.",
    ),
    (
        21, "LONDON",
        "EUROPE", "HEALTH", "REPORTED",
        "NHS 'stretched to the limit' as winter looms",
        "58% of health leaders fear demand will outstrip capacity, a survey says.",
    ),
    (
        22, "KUALA LUMPUR",
        "EAST & SE ASIA", "SECURITY", "REPORTED",
        "Malaysia tightens security at bases",
        "The move follows a drug case, the defence ministry says.",
    ),
    (
        23, "IMO",
        "SUB-SAHARAN AFRICA", "SECURITY", "REPORTED",
        "Nigeria repels IPOB/ESN attacks in Imo",
        "An officer was hurt by an improvised explosive device.",
    ),
    (
        24, "KYIV",
        "EUROPE", "WAR", "REPORTED",
        "Russia, Ukraine swap bodies of fallen troops",
        "The exchange took place on Thursday, officials say.",
    ),
    (
        25, "KYIV",
        "EUROPE", "DIPLOMACY", "REPORTED",
        "Kyiv seeks talks with Europe before Christmas",
        "Ukraine hopes negotiations with European participation can happen by Christmas.",
    ),
    (
        26, "ITURI",
        "SUB-SAHARAN AFRICA", "HEALTH", "REPORTED",
        "Congo Ebola outbreak tops 12,000 cases",
        "Nearly half of the 12,021 confirmed cases have died, government data show.",
    ),
    (
        27, "MUMBAI",
        "SOUTH ASIA", "JUSTICE", "REPORTED",
        "Court proclamation against Hafiz Saeed, Lakhvi",
        "A Mumbai court acts in the 26/11 case against the Lashkar leaders.",
    ),
    (
        28, "CAIRO",
        "N. AFRICA", "JUSTICE", "REPORTED",
        "Egypt detains driver over tanker fire that killed 31",
        "A car driver is held after the Ring Road blaze charred 27 vehicles.",
    ),
    (
        29, "BEIJING",
        "EAST & SE ASIA", "TRADE", "REPORTED",
        "China, Japan, Brazil hit back at US tariff plan",
        "Beijing calls it 'political manipulation'; Brazil says it 'will not yield'.",
    ),
    (
        30, "WASHINGTON",
        "N. AMERICA", "DEFENCE", "REPORTED",
        "US approves $621.9m F-16 upkeep for Ukraine",
        "The package is funded by European countries, Reuters reports.",
    ),
    (
        31, "GAZA CITY",
        "MIDDLE EAST", "WAR", "REPORTED",
        "Israel threatens to displace 1m in Gaza",
        "Defence minister warns of forced displacement if Hamas will not disarm.",
    ),
    (
        32, "HONG KONG",
        "EAST & SE ASIA", "MEMORIAL", "REPORTED",
        "Tai Po marks a year since fire that killed 168",
        "Mourners lay flowers in Kwong Fuk Park; no official memorial was held.",
    ),
    (
        33, "SEOUL",
        "EAST & SE ASIA", "JUSTICE", "OFFICIAL",
        "Top court upholds Yoon acquittal on perjury charge",
        "The Supreme Court rejects the special counsel's appeal over testimony in the Han Duck-soo trial.",
    ),
    (
        34, "LONDON",
        "EUROPE", "MIGRATION", "OFFICIAL",
        "UK net migration falls to 77,000, lowest since 1997",
        "ONS: down from 204,000 a year earlier; the lowest outside the pandemic since 1997.",
    ),
    (
        35, "SYDNEY",
        "OCEANIA", "LABOUR", "REPORTED",
        "Virgin Australia staff strike at four airports",
        "Ground staff walk out twice at Sydney, Melbourne, Brisbane and Adelaide in a pay dispute.",
    ),
    (
        36, "NEW YORK",
        "N. AMERICA", "TRANSPORT", "REPORTED",
        "Storm cancels 844 US flights on Thanksgiving",
        "FlightAware counts 844 cancellations and 596 delays as the nor'easter disrupts holiday travel.",
    ),
    (
        37, "GHUBEISH",
        "SUB-SAHARAN AFRICA", "WAR", "REPORTED",
        "Drone strike kills 11 in Sudan's Kordofan",
        "A truck carrying passengers is hit near Ghubeish; the RSF blames the army.",
    ),
]

DAY_NUMBERS = [
    (
        "7",
        "hurt in Kyiv missile strike",
    ),
    (
        "€45bn",
        "EU loan for Ukraine",
    ),
    (
        "+0.3%",
        "Kospi rebound, to 4,711",
    ),
    (
        "3.25%",
        "Bank of Korea rate, up from 3.00%",
    ),
    (
        "100,000",
        "UK reservists contacted",
    ),
    (
        "60 mph",
        "nor'easter gusts, New York",
    ),
    (
        "12,000",
        "Ebola cases in Congo",
    ),
    (
        "17%",
        "India tariff if deal",
    ),
]

DAY_TIMELINE = [
    (
        "00:33",
        "KCNA: Kim urges nukes",
    ),
    (
        "03:23",
        "Colombia: 76 freed",
    ),
    (
        "06:00",
        "Kyiv: 87 of 113 drones downed",
    ),
    (
        "07:45",
        "Bangkok: refinery blast",
    ),
    (
        "09:22",
        "UK: 100,000 letters",
    ),
    (
        "11:00",
        "Kuwait: two Italians killed",
    ),
    (
        "11:49",
        "Cairo: driver detained",
    ),
    (
        "14:00",
        "Mumbai honours 26/11",
    ),
    (
        "15:07",
        "Iraq: 8 French jailed for life",
    ),
    (
        "21:00",
        "Spain: four-way debate",
    ),
]

# the date check, as an audit list: one earlier story per line, each
# marked with the day it actually belongs to. Twelve items, two columns
# of six, so the reader can see at a glance what was left out and why.
DATE_CHECK_ITEMS = [
    "US tariff plan announced — Wed 25",
    "Shenzhou-24 docks at Tiangong — Wed 25",
    "Kospi −6.2% — Wed 25",
    "Macy's parade postponed, announced — Wed 25",
    "Cairo tanker crash kills 31 — Wed 25",
    "US Q3 GDP revised to 4.3% — Wed 25",
    "Bangladesh garment wage +36% — Wed 25",
    "FedEx jet overruns Miami runway — Wed 25",
    "SpaceX cleared for 1m satellites — Wed 25",
    "Ukraine says five jets hit at Savasleyka — Wed 25",
    "Iran: two tankers hit mines in Hormuz — Wed 25",
    "Houthi strikes on Jizan, Jeddah ports — Wed 25",
]

# map pins: story number -> (longitude, latitude, nudge_x, nudge_y).
# The renderer projects lon/lat onto the map; the nudges only separate
# pins that would otherwise sit on top of each other (London, Brussels,
# Geneva; Delhi, Mumbai; Gaza, Kuwait; Naypyidaw, Bangkok).
MAP_PLACES = {
    1: (-74.0, 40.7, 0, 0),       # New York
    2: (30.5, 50.4, 4, -4),       # Kyiv
    3: (4.35, 50.85, -2, -6),     # Brussels
    4: (34.47, 31.5, -14, 12),    # Gaza City
    5: (125.75, 39.03, 0, 0),     # Pyongyang
    6: (-0.12, 51.5, -18, -14),   # London
    7: (77.2, 28.6, 6, -6),       # New Delhi
    8: (72.88, 19.08, 0, 8),      # Mumbai
    9: (-3.7, 40.42, -12, 8),     # Madrid
    10: (96.17, 19.75, 0, 0),     # Naypyidaw
    11: (100.5, 13.75, 8, 8),     # Bangkok
    12: (6.14, 46.2, 14, 8),      # Geneva
    13: (47.98, 29.38, 10, 4),    # Kuwait City
}
