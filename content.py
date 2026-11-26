# Content for news-image-20261126 v2 (refresh of the v1 draft).
# Date: Thursday 26 November 2026. Times UTC where given.
# Every story happened or was first reported on 26 Nov 2026; 25 Nov stories
# are listed in DATE_CHECK, not in the story list.
# Changes vs v1: Kyiv framed as first reported Thursday; EU lead updated with
# the day-one deadlock; #10 rewritten (debate confirmed for 22:00 CET);
# #17 now the delivered verdicts; #29/#30 replaced with primary-source items;
# five late-day stories added (#42-#46); timeline uses verified event times.

REGION_COLORS = {
    "N. AMERICA": "#1f4e79", "LATIN AMERICA": "#2e7d32", "EUROPE": "#5b2d8e",
    "MIDDLE EAST": "#b25a00", "N. AFRICA": "#8d6e00", "SUB-SAHARAN AFRICA": "#00695c",
    "SOUTH ASIA": "#ad1457", "EAST & SE ASIA": "#c62828", "OCEANIA": "#006064",
    "GLOBAL": "#455a64",
}

# badge -> (label, bg, fg)
BADGES = {
    "OFFICIAL": ("OFFICIAL", "#1b5e20", "#ffffff"),
    "REPORTED": ("REPORTED", "#0d47a1", "#ffffff"),
    "CLAIM": ("CLAIM", "#b71c1c", "#ffffff"),
}

LEADS = [
    {
        "n": 1, "place": "KYIV", "region": "EUROPE", "field": "WAR",
        "badge": "REPORTED",
        "headline": "Russia hits Kyiv with ballistic missiles; seven hurt",
        "body": "Overnight strikes, first reported on Thursday, hit a shopping centre and two buildings and set a big fire on the Left Bank. Ukraine's air force counted 113 drones, 76 of them jet-powered, and said it downed or suppressed 87. Russia's defence ministry said it hit drone sites in the city.",
        "why": "The heaviest attack on the capital in weeks.",
        "source": "Reuters",
        "scene": "strike",
    },
    {
        "n": 2, "place": "BRUSSELS", "region": "EUROPE", "field": "DIPLOMACY",
        "badge": "REPORTED",
        "headline": "EU leaders deadlocked over €1.6tn budget, €45bn Ukraine loan",
        "body": "At a two-day summit, leaders seek a deal on the €1.582 trillion 2028–2034 budget and a €45 billion loan for Ukraine, repaid from Russian reparations. No deal on day one: Slovakia, the Czech Republic, Hungary and Bulgaria object to joining the loan; talks run into Friday, a deal sought by 17–18 December.",
        "why": "The summit decides if the EU can fund Kyiv for two years.",
        "source": "Reuters / AP",
        "scene": "summit",
    },
    {
        "n": 3, "place": "SEOUL", "region": "EAST & SE ASIA", "field": "MARKETS",
        "badge": "REPORTED",
        "headline": "Asian stocks rebound as Korea hikes rates to 3.25%",
        "body": "The Bank of Korea raised its rate from 3.00% to 3.25% and lifted growth forecasts to 3.9% for 2026 and 4.1% for 2027. The Kospi rose 0.3% to 4,711.21 after Wednesday's 6.2% fall; the Nikkei gained 0.9% to 57,499.16, the Taiex 2.5% and the Hang Seng 1.2%.",
        "why": "Asia steadies after its worst day of the year.",
        "source": "AP / Yonhap",
        "scene": "rebound",
    },
]

GRID = [
    {
        "n": 4, "place": "GAZA CITY", "region": "MIDDLE EAST", "field": "WAR", "badge": "REPORTED",
        "headline": "Israeli strikes kill nine in Gaza, Hamas minister dead",
        "body": "Abu Nada and his wife die in Deir al-Balah; third night of strikes.",
        "source": "Reuters", "scene": "blast9",
    },
    {
        "n": 5, "place": "PYONGYANG", "region": "EAST & SE ASIA", "field": "SECURITY", "badge": "REPORTED",
        "headline": "Kim calls tactical nukes 'important and urgent'",
        "body": "Kim orders more nuclear material and the spread of tactical arms.",
        "source": "Reuters / KCNA", "scene": "rocket",
    },
    {
        "n": 6, "place": "LONDON", "region": "EUROPE", "field": "SECURITY", "badge": "REPORTED",
        "headline": "UK writes to 100,000 reservists, first since Cold War",
        "body": "Letters ask reservists to update details; not a mobilisation order.",
        "source": "Sky News", "scene": "letter",
    },
    {
        "n": 7, "place": "NEW DELHI", "region": "SOUTH ASIA", "field": "TRADE", "badge": "REPORTED",
        "headline": "India rejects US tariff charge; 17% if deal, 25% if not",
        "body": "New Delhi says the rate is 17% with a deal and 25% without one.",
        "source": "ANI / Reuters", "scene": "tariff17",
    },
    {
        "n": 8, "place": "JERUSALEM", "region": "MIDDLE EAST", "field": "POLITICS", "badge": "REPORTED",
        "headline": "Eisenkot resumes talks with the left after a row",
        "body": "His bloc holds 48 seats; Lieberman sees a government by next week.",
        "source": "Reuters", "scene": "pact",
    },
    {
        "n": 9, "place": "MUMBAI", "region": "SOUTH ASIA", "field": "SECURITY", "badge": "REPORTED",
        "headline": "Mumbai honours 166 dead on 18th anniversary of 26/11",
        "body": "Ceremonies at the Gateway of India; US envoy Sergio Gor pays tribute.",
        "source": "ANI", "scene": "memorial",
    },
    {
        "n": 10, "place": "MADRID", "region": "EUROPE", "field": "POLITICS", "badge": "REPORTED",
        "headline": "Four leaders debate tonight; polls put the right ahead",
        "body": "Sánchez, Feijóo, Abascal and Colau face off at 22:00 CET in Madrid; the last big test before Sunday's vote.",
        "source": "Reuters", "scene": "debate",
    },
    {
        "n": 11, "place": "WASHINGTON", "region": "N. AMERICA", "field": "DIPLOMACY", "badge": "REPORTED",
        "headline": "Kushner warns of a 'downward spiral' in the Ukraine war",
        "body": "US envoy blames stalled talks on an alleged attack on Putin's home.",
        "source": "Reuters", "scene": "speech",
    },
    {
        "n": 12, "place": "NAYPYIDAW", "region": "EAST & SE ASIA", "field": "JUSTICE", "badge": "REPORTED",
        "headline": "Myanmar rejects ICJ orders on the Rohingya genocide",
        "body": "Min Aung Hlaing says Myanmar 'will not comply' with ICJ orders.",
        "source": "Reuters / AP", "scene": "scales",
    },
    {
        "n": 13, "place": "DHAKA", "region": "SOUTH ASIA", "field": "ECONOMY", "badge": "REPORTED",
        "headline": "Attacks damage 104 Grameen Bank offices; 29 shut",
        "body": "Attacks since 10 Nov hit 104 offices; four people killed.",
        "source": "Bangladesh Bank", "scene": "bank",
    },
]

ALSO = [
    (14, "ODESA", "EUROPE", "WAR", "REPORTED", "Russia hits two grain ships off Odesa", "Two bulk carriers with more than 100,000 tonnes of grain were attacked overnight, the PM says."),
    (15, "RIYADH", "MIDDLE EAST", "WAR", "REPORTED", "Coalition stops three Houthi missiles", "One was aimed at Riyadh, the Saudi-led coalition says."),
    (16, "CARTAGENA", "LATIN AMERICA", "JUSTICE", "REPORTED", "Petro confronts arrested hostage-takers", "Colombia's president meets the men held over the supermarket siege; 76 hostages freed."),
    (17, "BAGHDAD", "MIDDLE EAST", "JUSTICE", "REPORTED", "Iraq jails 8 French IS members for life", "Eight get life terms, two get 15 years; verdicts for 10 more are postponed."),
    (18, "SANTA CLARA", "N. AMERICA", "TECH", "REPORTED", "Nvidia halts server shipments in SE Asia", "Shipments to four South-East Asian states are halted, the FT reports."),
    (19, "NEW YORK", "N. AMERICA", "CULTURE", "REPORTED", "Thanksgiving: five NFL games, Wall St shut", "Five games are scheduled while US markets close for the holiday."),
    (20, "LONDON", "EUROPE", "ECONOMY", "REPORTED", "FCA admits motor finance redress errors", "Britain's financial regulator admits mistakes in its compensation calculations."),
    (21, "LONDON", "EUROPE", "HEALTH", "REPORTED", "NHS 'stretched to the limit' as winter looms", "58% of health leaders fear demand will outstrip capacity, a survey says."),
    (22, "KUALA LUMPUR", "EAST & SE ASIA", "SECURITY", "REPORTED", "Malaysia tightens security at bases", "The move follows a drug case, the defence ministry says."),
    (23, "IMO", "SUB-SAHARAN AFRICA", "SECURITY", "REPORTED", "Nigeria repels IPOB/ESN attacks in Imo", "An officer was hurt by an improvised explosive device."),
    (24, "ROHTAK", "SOUTH ASIA", "JUSTICE", "REPORTED", "Four killed in gang attack at Rohtak eatery", "Gunmen opened fire at the Milan Dhaba in Haryana."),
    (25, "KYIV", "EUROPE", "WAR", "REPORTED", "Russia, Ukraine swap bodies of fallen troops", "The exchange took place on Thursday, officials say."),
    (26, "KYIV", "EUROPE", "DIPLOMACY", "REPORTED", "Kyiv seeks talks with Europe before Christmas", "Ukraine hopes negotiations with European participation can happen by Christmas."),
    (27, "WARSAW", "EUROPE", "SECURITY", "REPORTED", "Student, 15, held over planned school attack", "Polish police detained the teenager, prosecutors say."),
    (28, "OSLO", "EUROPE", "CULTURE", "REPORTED", "Royal's son starts job while under house arrest", "The son of Norway's crown princess began a job, his lawyer says."),
    (29, "KUWAIT", "MIDDLE EAST", "WAR", "REPORTED", "Iranian drone strike kills two Italians in Kuwait", "Two Rheinmetall technicians die at an air-defence site; Iran denies responsibility."),
    (30, "ITURI", "SUB-SAHARAN AFRICA", "HEALTH", "REPORTED", "Congo Ebola outbreak tops 12,000 cases", "Nearly half of the 12,021 confirmed cases have died, government data show."),
    (31, "SEOUL", "EAST & SE ASIA", "ECONOMY", "REPORTED", "Bank of Korea lifts growth forecast to 3.9%", "Growth of 3.9% is forecast for 2026 and 4.1% for 2027."),
    (32, "TOKYO", "EAST & SE ASIA", "MARKETS", "REPORTED", "Nikkei up 0.9% to 57,499; SoftBank +7.3%", "Kioxia gained 12.6% as Japanese stocks rebounded."),
    (33, "TAIPEI", "EAST & SE ASIA", "MARKETS", "REPORTED", "Taiex jumps 2.5% as chip stocks rebound", "Taiwan's benchmark rose after Wednesday's sell-off."),
    (34, "HONG KONG", "EAST & SE ASIA", "MARKETS", "REPORTED", "Hang Seng up 1.2% to 22,227", "Hong Kong stocks rose with the regional rebound."),
    (35, "WASHINGTON", "N. AMERICA", "POLITICS", "REPORTED", "Rep. Grace Meng criticises the tariff plan", "The Democratic congresswoman attacked the US tariff plan."),
    (36, "WASHINGTON", "N. AMERICA", "TRADE", "REPORTED", "Minister: India secured 17% tariff rate", "A junior minister says the 17% rate has been secured, ANI reports."),
    (37, "BRUSSELS", "EUROPE", "DIPLOMACY", "REPORTED", "Merz: 'Europe needs solid finances'", "Germany's chancellor speaks as leaders debate the budget."),
    (38, "JERUSALEM", "MIDDLE EAST", "POLITICS", "REPORTED", "Lieberman: government by next week", "Avigdor Lieberman says a Jewish-majority government can be formed."),
    (39, "MUMBAI", "SOUTH ASIA", "JUSTICE", "REPORTED", "Court proclamation against Hafiz Saeed, Lakhvi", "A Mumbai court acts in the 26/11 case against the Lashkar leaders."),
    (40, "MUMBAI", "SOUTH ASIA", "DIPLOMACY", "REPORTED", "US envoy honours 166 dead, six Americans", "US Ambassador Sergio Gor pays tribute to the 2008 attack victims."),
    (41, "GAZA CITY", "MIDDLE EAST", "WAR", "REPORTED", "Hamas confirms Abu Nada death", "He is the third senior Hamas official killed since Tuesday."),
    (42, "CAIRO", "N. AFRICA", "JUSTICE", "REPORTED", "Egypt detains driver over tanker fire that killed 31", "A car driver is held after the Ring Road blaze charred 27 vehicles."),
    (43, "NEW YORK", "N. AMERICA", "WEATHER", "REPORTED", "Nor'easter slams Northeast on Thanksgiving", "NY and NJ declare emergencies; gusts to 70 mph; NBC airs the 2025 parade rerun."),
    (44, "BEIJING", "EAST & SE ASIA", "TRADE", "REPORTED", "China, Japan, Brazil hit back at US tariff plan", "Beijing calls it 'political manipulation'; Brazil says it 'will not yield'."),
    (45, "WASHINGTON", "N. AMERICA", "DEFENCE", "REPORTED", "US approves $621.9m F-16 upkeep for Ukraine", "The package is funded by European countries, Reuters reports."),
    (46, "GAZA CITY", "MIDDLE EAST", "WAR", "REPORTED", "Israel threatens to displace 1m in Gaza", "Defence minister warns of forced displacement if Hamas will not disarm."),
]

NUMBERS = [
    ("7", "hurt in Kyiv missile strike"),
    ("€45bn", "EU loan for Ukraine"),
    ("+0.3%", "Kospi rebound, to 4,711"),
    ("3.25%", "Bank of Korea rate, up from 3.00%"),
    ("100,000", "UK reservists contacted"),
    ("31", "killed in Cairo tanker fire"),
    ("12,000", "Ebola cases in Congo"),
    ("17%", "India tariff if deal, 25% if not"),
]

TIMELINE = [
    ("00:33", "KCNA: Kim urges nukes"),
    ("03:23", "Colombia: 76 freed"),
    ("06:00", "Kyiv: 87 of 113 drones downed"),
    ("09:22", "UK: 100,000 letters"),
    ("11:49", "Cairo: driver detained"),
    ("13:30", "NBC airs 2025 parade rerun"),
    ("14:00", "Mumbai honours 26/11"),
    ("15:07", "Iraq: 8 French jailed for life"),
    ("15:24", "Kuwait: two Italians killed"),
    ("21:00", "Spain: four-way debate"),
]

DATE_CHECK = (
    "DATE CHECK — LEFT OUT AS EARLIER NEWS: "
    "US tariff plan announced (Wed 25) · Shenzhou-24 docks at Tiangong (Wed 25) · "
    "Kospi −6.2% (Wed 25) · Macy's parade postponed to Sat (Wed 25) · "
    "Cairo tanker crash kills 31 (Wed 25) · Australia–Solomon Islands treaty (Wed 25) · "
    "Trump–Xi–Putin trilateral (19 Nov) · Iran: two tankers hit mines in Hormuz (Wed 25) · "
    "Houthi strikes on Jizan, Jeddah ports (Wed 25)."
)

# map pins: story number -> (x fraction of map width, y fraction of map height)
# Positions are spread a little from true geography so neighbouring pins do
# not overlap on the small map.
PINS = {
    1: (0.54, 0.22), 2: (0.49, 0.17), 3: (0.85, 0.31), 4: (0.575, 0.30),
    5: (0.89, 0.21), 6: (0.44, 0.11), 7: (0.715, 0.41), 8: (0.625, 0.36),
    9: (0.70, 0.51), 10: (0.45, 0.25), 11: (0.22, 0.30), 12: (0.825, 0.52),
    13: (0.775, 0.465),
    17: (0.60, 0.31), 42: (0.55, 0.335), 43: (0.21, 0.27),
}
