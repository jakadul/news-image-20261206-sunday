"""Every story on the page, with where it happened and who reported it.

Rule for inclusion: the event happened, or was first reported, on Sunday 6 December 2026 (any time zone), and at
least two outlets dated 6 Dec carry it. Status words:
  CONFIRMED  both sides / several outlets agree on the core fact
  OFFICIAL   stated by a government, army, court or agency
  REPORTED   reported by named outlets, not yet confirmed by the authorities
  CLAIM      one side's claim, unverified
"""

# Lead stories: the day's deadliest and most consequential events, with a drawn scene each.
LEADS = [
    dict(n=1, scene="gaza", tag="HAMAS CHIEF KILLED", place="Gaza", beat="War",
         head="Israel kills Hamas's military chief",
         body="Nafez Sabih hit in a Gaza City flat, Hamas confirms; 6 dead, a child among them.",
         why="5th Qassam chief killed.",
         src="Al Jazeera · NPR", status="CONFIRMED", lon=34.45, lat=31.5),
    dict(n=2, scene="knesset", tag="NEW GOVERNMENT", place="Israel", beat="Politics",
         head="Eisenkot moves to oust Netanyahu",
         body="He tells President Herzog he has formed a government; a Knesset vote is due this week.",
         why="Would end Netanyahu's era.",
         src="Haaretz · CNN · Axios", status="CONFIRMED", lon=35.2, lat=31.8),
    dict(n=3, scene="ebola", tag="AID DRIVERS KILLED", place="DR Congo", beat="Health",
         head="War is wrecking Congo's Ebola fight",
         body="WHO's Tedros: 2 drivers hauling Ebola supplies killed overnight.",
         why="The outbreak may spiral.",
         src="Reuters · BBC", status="OFFICIAL", lon=29.5, lat=1.0),
]

# Illustrated panels, two rows of five.
PANELS = [
    dict(n=4, scene="riyadh", tag="DRONE HITS TOWER", place="Saudi Arabia", beat="Yemen war",
         head="Houthi drone hits Riyadh tower",
         body="Faisaliah Tower struck 15:15 UTC; no one hurt.",
         src="AP · Reuters", status="CONFIRMED", lon=46.68, lat=24.69),
    dict(n=5, scene="gambia", tag="BARROW 39.3%", place="The Gambia", beat="Election",
         head="Barrow declared winner",
         body="Provisional: 3rd term; Darboe 34.5%.",
         src="AP · Bloomberg", status="OFFICIAL", lon=-16.6, lat=13.45),
    dict(n=6, scene="ukraine", tag="5 KILLED · 40 HURT", place="Ukraine", beat="War",
         head="Russian strikes hit Zaporizhzhia",
         body="5 dead in a day, officials say.",
         src="Euronews", status="OFFICIAL", lon=35.14, lat=47.84),
    dict(n=7, scene="nigeria", tag="TOLL NOW 72-80", place="Nigeria", beat="Attacks",
         head="Plateau raids toll climbs",
         body="Villages burned; many missing.",
         src="AP · DW", status="REPORTED", lon=8.9, lat=9.4),
    dict(n=8, scene="somalia", tag="1 DEAD · 28 HURT", place="Somalia", beat="Conflict",
         head="Gun battles grip Baidoa",
         body="Hospital hit in the crossfire.",
         src="AP · AJ", status="CONFIRMED", lon=43.65, lat=3.12),
    dict(n=9, scene="tornado", tag="25 INJURED", place="United States", beat="Weather",
         head="Tornado rips Arkansas town",
         body="Siloam Springs: emergency declared.",
         src="AP · CNN", status="CONFIRMED", lon=-94.54, lat=36.19),
    dict(n=10, scene="lebanon", tag="AOUN URGES CALM", place="Lebanon", beat="Unrest",
         head="Protests hurt 111 troops",
         body="Hezbollah backers clash with police.",
         src="Anadolu · AJ", status="OFFICIAL", lon=35.5, lat=33.89),
    dict(n=11, scene="schumer", tag="LEAVES IN 2029", place="United States", beat="Politics",
         head="Schumer won't seek re-election",
         body="Democratic leader, 76, to retire.",
         src="NYT · AP", status="CONFIRMED", lon=-77.0, lat=38.9),
    dict(n=12, scene="ecuador", tag="5 CHILDREN DEAD", place="Ecuador", beat="Disaster",
         head="El Nino rains bring deadly slide",
         body="Landslide buries a family home.",
         src="AP · AJ", status="CONFIRMED", lon=-79.6, lat=0.6),
    dict(n=13, scene="f1", tag="VERSTAPPEN WINS", place="Abu Dhabi", beat="F1",
         head="Verstappen steals the finale",
         body="Late pass on Piastri; Antonelli 3rd.",
         src="Reuters · F1", status="CONFIRMED", lon=54.6, lat=24.47),
]

# One-line briefs: (n, place, text, sources, lon, lat, region)
BRIEFS = [
    (14, "Sudan", "Army says drone hit RSF plane", "AA", 24.88, 12.05, "Africa"),
    (15, "Vatican", "Pope: spare civilians", "Reuters", 12.45, 41.9, "Europe"),
    (16, "Australia", "Shark kills surfer, 22", "BBC", 150.13, -36.22, "Oceania"),
    (17, "Gaza", "Storm floods tent camps", "ToI", 34.4, 31.4, "Asia"),
    (18, "N. Cyprus", "Opposition leads snap vote", "AA", 33.36, 35.19, "Europe"),
    (19, "Slovenia", "Votes on tax reform", "AP", 14.5, 46.05, "Europe"),
    (20, "Brazil", "Court may cut Bolsonaro term", "AP", -47.9, -15.8, "S. America"),
    (21, "Italy", "Le Pen meets Meloni", "Reuters", 12.5, 41.9, "Europe"),
    (22, "Indonesia", "Market collapse kills 2", "AP", 112.63, -7.9, "Asia"),
    (23, "Portugal", "Azores flash floods hurt 13", "AJ", -25.67, 37.75, "Europe"),
    (24, "Philippines", "China water-cannons ship", "AP", 120.6, 18.2, "Asia"),
    (25, "Pakistan", "Barrick halts mine", "NPR", 62.3, 29.0, "Asia"),
    (26, "MH370", "Sea search resumes", "Reuters", 95.0, -33.0, "Oceania"),
    (27, "Ukraine", "IMF deal for $1.6bn", "Bloomberg", 30.5, 50.45, "Europe"),
    (28, "Russia", "Drones hit Tver factory", "Reuters", 35.9, 56.86, "Europe"),
    (29, "Iran", "Women get motorbike licences", "AJ", 51.39, 35.69, "Asia"),
    (30, "Euro 2028", "Qualifying draw held", "UEFA", -5.93, 54.6, "Europe"),
    (31, "England", "Spurs 1-1 Arsenal in derby", "BBC", -0.07, 51.6, "Europe"),
    (32, "Chess", "Sindarov leads 6-4", "FIDE", 6.18, 46.22, "Europe"),
    (33, "China", "Cheptegei wins Shanghai", "WA", 121.47, 31.23, "Asia"),
    (34, "S. Africa", "Hack: Transnet force majeure", "TRT", 31.03, -29.86, "Africa"),
    (35, "Mexico", "Troops kill 8 in Sinaloa clash", "EFE", -107.4, 24.8, "N. America"),
    (36, "Banking", "StanChart digital outage", "CNA", 103.85, 1.29, "Asia"),
    (37, "Spain", "Deriba, Ngetich win Valencia", "WA", -0.38, 39.47, "Europe"),
]

# Shown in the "date check" strip: big stories some round-ups run, left out here as not 6 Dec news.
DATE_CHECK = [
    "Iran tanker fires", "Reko Diq attack", "China tunnel fire", "Fort Hood execution", "Kaniv dam strike (all Sat)",
    "F-16 loss (Fri)",
]

NUMBERS = [
    ("6", "killed in Gaza City strike"),
    ("80", "Plateau dead, local count"),
    ("39.3%", "Barrow's vote share"),
    ("28", "wounded in Baidoa"),
    ("25", "hurt by Arkansas tornado"),
]

TIMELINE = [
    ("05:00", "N. Cyprus polls open"),
    ("13:00", "F1 finale starts"),
    ("14:00", "Chess Game 10"),
    ("15:15", "Riyadh tower hit"),
    ("17:00", "Euro 2028 draw"),
    ("19:13", "Eisenkot: govt formed"),
]

CONTINENT = {"Gaza": "Asia", "Saudi Arabia": "Asia", "DR Congo": "Africa", "Israel": "Asia", "The Gambia": "Africa",
             "Ukraine": "Europe", "Nigeria": "Africa", "Somalia": "Africa", "United States": "N. America",
             "Australia": "Oceania", "Ecuador": "S. America", "Abu Dhabi": "Asia", "Lebanon": "Asia"}
FIELDS = {"War", "Yemen war", "Health", "Politics", "Election", "Attacks", "Conflict", "Weather", "Accident",
          "Disaster", "F1", "Justice", "Diplomacy", "Economy", "Sport", "Rights", "Aviation"}
BRIEF_FIELD = {14: "War", 15: "Religion", 16: "Politics", 17: "Disaster", 18: "Election", 19: "Election",
               20: "Justice", 21: "Politics", 22: "Disaster", 23: "Disaster", 24: "Security", 25: "Business",
               26: "Aviation", 27: "Economy", 28: "War", 29: "Rights", 30: "Sport", 31: "Sport", 32: "Sport",
               33: "Sport", 34: "Cyber", 35: "Crime", 36: "Business", 37: "Sport"}


def coverage():
    """Story count, continents and fields, computed from the lists above."""
    conts = {CONTINENT[s["place"]] for s in LEADS + PANELS} | {b[6] for b in BRIEFS}
    fields = {s["beat"].replace("Yemen war", "War") for s in LEADS + PANELS}
    fields |= set(BRIEF_FIELD.values())
    fields = {"Sport" if f == "F1" else "Disaster" if f in ("Weather", "Accident") else
              "War" if f in ("Attacks", "Conflict") else f for f in fields}
    return len(LEADS) + len(PANELS) + len(BRIEFS), len(conts), len(fields)
