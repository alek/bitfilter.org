# Candidate finder for article 5.08: lists lesser-known active YC companies per field (research helper).
import json, re, sys
D = json.load(open('scripts/demo68_cache/yc_all.json'))
def yr(b):
    m = re.search(r'(20\d\d)', b or ''); return int(m.group(1)) if m else 0
F = {
 'devtools': r'\b(testing|test automation|debugg|ci/cd|developer tool|code review|observab)',
 'database': r'\b(database|data warehouse|query engine|postgres|vector db|stream processing|etl)\b',
 'construction': r'\b(construction|contractor|subcontractor|builders?|bim)\b',
 'trucking': r'\b(trucking|freight|carrier|fleet|dispatch|brokerage)\b',
 'dental': r'\b(dental|dentist|veterinar|vet clinic|optometr|physical therap)',
 'claims': r'\b(insurance claims?|claims processing|adjuster|insurer|underwrit)',
 'legal': r'\b(legal aid|immigration|eviction|law firms?|paralegal|litigation)\b',
 'accounting': r'\b(accounting|bookkeep|tax prep|cpa|audit firm|accountant)',
 'govtech': r'\b(government|municipal|city governments|public sector|permitting|procurement for govern|civic)',
 'manufacturing': r'\b(manufactur|factory|cnc|machining|machine shop|injection mold)',
 'robotics': r'\b(robot arm|actuator|gripper|robotic|humanoid|teleoperat)',
 'materials': r'\b(materials? science|polymer|alloy|catalyst|chemical|chemistry)\b',
 'mining': r'\b(mining|minerals?|lithium|copper|ore)\b',
 'carbon': r'\b(carbon removal|carbon capture|biochar|mrv|carbon credits?)\b',
 'grid': r'\b(grid|utility|utilities|power plant|transmission|interconnection|demand response)\b',
 'battery': r'\b(batter(y|ies)|energy storage|cathode|anode|electrolyte)\b',
 'buildings': r'\b(heat pump|hvac|building energy|retrofit|insulation)\b',
 'geothermal': r'\b(geothermal|fusion|nuclear|reactor|hydrogen)\b',
 'agtech': r'\b(farm|farmers|agricultur|crop|livestock|dairy|greenhouse)',
 'food': r'\b(food|protein|fermentation|restaurant|grocery|beverage)\b',
 'water': r'\b(water|wastewater|desalinat|pfas)\b',
 'maritime': r'\b(maritime|ship|shipping|vessel|ocean|port|marine)\b',
 'aviation': r'\b(aircraft|aviation|drone|uav|airline|evtol|airport)\b',
 'space': r'\b(satellite|spacecraft|orbit|launch vehicle|space)\b',
 'defense': r'\b(defense|defence|military|dual-use|national security)\b',
 'semis': r'\b(semiconductor|chip design|asic|fpga|photonic|lidar|optical)\b',
 'quantum': r'\b(quantum)\b',
 'biotools': r'\b(lab automation|synthetic biology|protein design|biomanufactur|wet lab|cell line|crispr)',
 'diagnostics': r'\b(diagnost|biomarker|screening test|blood test|assay)',
 'caredelivery': r'\b(home care|senior|elder|nursing|clinic|primary care|medical billing|prior auth)',
 'mental': r'\b(mental health|therapy|therapist|psychiatr|addiction|anxiety)\b',
 'longevity': r'\b(longevity|aging|ageing|lifespan)\b',
 'edtech': r'\b(tutor|students?|teachers?|school|learn(ing)? (app|platform)|curriculum)\b',
 'emfintech': r'\b(remittance|cross-border|unbanked|microfinance|mobile money|neobank|credit for)\b',
 'proptech': r'\b(real estate|landlord|tenant|property management|mortgage|rental)\b',
 'creator': r'\b(creators?|influencer|podcast|video editing|newsletter)\b',
 'games': r'\b(game|gaming|gamers|esports)\b',
 'music': r'\b(music|musician|audio|song|artist royalt)',
 'fashion': r'\b(fashion|apparel|clothing|textile|resale|secondhand)\b',
 'hardware': r'\b(wearable|consumer hardware|smart ring|headphone|e-bike|device for)\b',
 'opensource': r'\b(open[- ]source)\b',
 'weather': r'\b(weather|wildfire|flood|climate risk|hurricane)\b',
 'languages': r'\b(african languages|indian languages|low-resource|multilingual|translation|dialect)\b',
}
field = sys.argv[1]; n = int(sys.argv[2]) if len(sys.argv) > 2 else 14
rx = re.compile(F[field], re.I)
out = []
for c in D:
    if c['status'] != 'Active' or c.get('top_company') or yr(c['batch']) < 2021: continue
    if (c.get('team_size') or 0) > 120: continue
    txt = (c.get('one_liner') or '') + ' ' + (c.get('long_description') or '')[:400]
    if not rx.search(txt): continue
    us = 'United States of America' in (c.get('regions') or [])
    out.append((us, -yr(c['batch']), c))
out.sort(key=lambda t: (t[0], t[1]))
for us, _, c in out[:n]:
    print(f"{c['name']} | {c.get('all_locations','')[:30]} | {c['batch']} | {c.get('team_size')} | {c.get('website')} | {(c.get('one_liner') or '')[:80]}")
print('total', len(out))
