# Company database for article 5.08 (the startup long tail, December 17, 2026).
# Every company has a field, a place, a stage or program, an independent source and a one-line description.
# Y(...) rows are resolved against the public YC directory dump (yc-oss, cached in scripts/demo68_cache/yc_all.json);
# C(...) rows cite an accelerator, government or press page. scripts/demo68_verify.py checks every website.
import json, os, re
HERE = os.path.dirname(os.path.abspath(__file__))

# Sources: key -> (short label used in tables, url, date of the page)
S = {
 'afr9': ('Google Africa accelerator, class 9', 'https://blog.google/intl/en-africa/company-news/outreach-and-initiatives/meet-the-15-startups-joining-the-2025-google-for-startups-accelerator-africa-cohort/', '2025'),
 'afr10': ('Google Africa accelerator, class 10', 'https://blog.google/intl/en-africa/company-news/meet-the-15-startups-joining-the-google-for-startups-accelerator-africa-class-10/', '2026'),
 'za26': ('Google South Africa accelerator', 'https://blog.google/intl/en-africa/company-news/outreach-and-initiatives/introducing-our-2026-cohort-for-the-google-for-startups-accelerator-south-africa/', '2026'),
 'latcy': ('Google LatAm AI for Cybersecurity', 'https://blog.google/outreach-initiatives/entrepreneurs/google-for-startups-ai-for-cybersecurity-cohort/', '2025'),
 'latai': ('Google LatAm AI First', 'https://blog.google/intl/es-419/noticias-de-la-empresa/iniciativas/google-for-startups-accelerator-anuncia-su-primera-cohorte-ai-first-en-america-latina/', '2024'),
 'br': ('Google Brazil AI First', 'https://cloud.google.com/blog/topics/startups/meet-the-brazilian-cohort-of-google-for-startups-accelerator', '2025'),
 'brnat': ('Google AI for nature (LatAm)', 'https://blog.google/intl/pt-br/novidades/15-startups-que-usam-ia-para-preservar-e-restaurar-a-natureza/', '2025'),
 'mena': ('Google AI First MENA and Türkiye', 'https://cloud.google.com/blog/topics/startups/google-for-startups-accelerator-ai-first-mena-and-turkey', '2025'),
 'energy': ('Google AI for Energy', 'https://blog.google/company-news/outreach-and-initiatives/entrepreneurs/google-for-startups-ai-energy-accelerator/', '2025'),
 'in25': ('Google India AI First', 'https://blog.google/intl/en-in/company-news/announcing-the-next-cohort-of-google-for-startups-accelerator-ai-first-in-india/', '2025'),
 'in26': ('Google India accelerator', 'https://blog.google/intl/en-in/announcing-the-2026-cohort-of-google-for-startups-accelerator-india/', '2026'),
 'ukr': ('Google Ukraine Support Fund', 'https://blog.google/outreach-initiatives/entrepreneurs/google-for-startups-ukraine-support-fund-final-cohort/', '2025'),
 'eur': ('Google AI First Europe and Israel', 'https://cloud.google.com/blog/topics/startups/graduating-ai-first-accelerator-in-europe-and-israel', '2025'),
 'kor': ('Google Korea accelerator', 'https://startup.google.com/programs/accelerator/korea/', 'program page'),
 'sea': ('Google Southeast Asia accelerator', 'https://startup.google.com/programs/accelerator/southeast-asia/', 'program page'),
 'gov': ('Google AI for GovTech (EMEA)', 'https://startup.google.com/programs/growth-academy/ai-for-govtech/emea/', '2025'),
 'diana': ('NATO DIANA phase 2', 'https://www.diana.nato.int/connect/nato-diana-announces-15-innovators-to-move-forward-to-next-phase-of-acceleration.html', '2025'),
 'dianamt': ('NATO DIANA Mission Track', 'https://www.diana.nato.int/connect/nato-diana-announces-full-cohort-of-15-innovators-to-move-forward-to-mission-track.html', '2026'),
 'act': ('Activate fellows, cohort 2025', 'https://activate.org/news/introducing-cohort-2025', '2025'),
 'xp': ('XPRIZE Carbon Removal finalist', 'https://xprize.org/prizes/carbonremoval/articles/20-teams-bring-cutting-edge-solutions-to-xprize-carbon-removal-finals', '2024'),
 'xpw': ('XPRIZE Carbon Removal award', 'https://go.xprize.org/news/xprize-makes-history-awards-100m-prize-for-groundbreaking-carbon-removal-solutions', '2025'),
 'jst': ('J-Startup, 5th selection', 'https://www.meti.go.jp/policy/newbusiness/J-Startup/5th_CompanyProfile.pdf', '2025'),
 'soon': ('Digital Serbia Soonicorn program', 'https://www.therecursive.com/soonicorn-program-digital-serbia-initiative-first-cohort/', '2026'),
}

R = []
def C(name, url, field, country, city, src, what, stage=None):
    R.append(dict(name=name, url=url, field=field, country=country, city=city, src=src, what=what, stage=stage, yc=None))
def Y(name, field, what, batch=None):
    R.append(dict(name=name, url=None, field=field, country=None, city=None, src='yc', what=what, stage=None, yc=name, ycbatch=batch))

# ---------------- software for unglamorous work ----------------
Y('Opusense AI', 'construction', 'Writes field inspection reports for construction and engineering crews')
Y('Draftaid', 'construction', 'Turns 3D models into 2D CAD drawings automatically')
Y('CoCrafter', 'construction', 'Marketplace matching general contractors with subcontractors')
Y('SchemeFlow', 'construction', 'Drafts engineering and environmental reports for planning applications')
Y('Brickanta', 'construction', 'Software agents for construction and property developers')
Y('Humance', 'construction', 'Schedules and tracks complex construction projects')
C('Paggo', 'https://www.paggo.com.br', 'construction', 'Brazil', 'São Paulo', 'br', 'Automates payables, receivables and treasury for construction companies')
C('Navatech', 'https://www.navatech.ai/', 'construction', 'MENA', '', 'mena', 'Health-and-safety platform for construction and other high-risk frontline work')
C('H3Zoom.AI', 'https://www.h3zoom.ai/', 'construction', 'Singapore', 'Singapore', 'sea', 'AI building inspection and facade analytics for asset owners')

Y('Terminal', 'freight', 'Unified API for commercial-truck telematics data')
Y('Kamion', 'freight', 'Digital freight marketplace for Turkish trucking')
Y('Freterium', 'freight', 'Transport management software for shippers and carriers')
Y('Topship', 'freight', 'Cross-border shipping and logistics for African merchants')
Y('transload', 'freight', 'Measures freight volume from existing security cameras')
Y('Flott HQ', 'freight', 'Operating software for vehicle fleet managers')
C('Logisly', 'https://logisly.com/', 'freight', 'Indonesia', '', 'sea', 'Digital third-party logistics for B2B shippers')
C('Portcast', 'https://www.portcast.io/', 'freight', 'Singapore', 'Singapore', 'sea', 'Container visibility and freight-invoice auditing for shippers and forwarders')
C('Apexloads', 'https://apexloads.com/', 'freight', 'Kenya', 'Nairobi', 'afr9', 'Load-matching software for African freight brokers and transporters')

Y('Vetnio', 'clinics', 'Automates records and admin for veterinary clinics')
Y('Toothy AI', 'clinics', 'Insurance verification and billing for dental practices')
Y('Scritch', 'clinics', 'Practice software for veterinary care')
Y('MedMe Health', 'clinics', 'Clinical-services software for community pharmacies')
C('Petnow', 'https://www.petnow.io/', 'clinics', 'South Korea', 'Seoul', 'kor', 'Identifies dogs and cats by nose-print and face biometrics')
C('Medility', 'https://www.medility.ai/', 'clinics', 'South Korea', 'Seoul', 'kor', 'Vision-based pill counting for pharmacies')
C('Pitter Petter', 'https://en.pitterpetter.com/', 'clinics', 'South Korea', 'Seoul', 'kor', 'Pet health monitoring and management')

Y('Curacel', 'insurance', 'Claims and distribution infrastructure for African insurers')
Y('Eden Care', 'insurance', 'Claims infrastructure for African health insurance')
Y('Amenli', 'insurance', 'Digital insurance distribution in Egypt')
Y('Momento', 'insurance', 'Auto insurance for underserved drivers in Mexico')
Y('Hive Health', 'insurance', 'Health insurance for small businesses in the Philippines')
C('Papaya', 'https://www.papaya.asia/', 'insurance', 'Vietnam', '', 'sea', 'Digital claims infrastructure for health insurers')
C('PAND.AI', 'http://pand.ai/', 'insurance', 'Singapore', 'Singapore', 'sea', 'Insurance-broker agent that compares policies for consumers')
C('Livwell Asia', 'https://livwell.asia/', 'insurance', 'Vietnam', '', 'sea', 'Health and protection cover for individuals and small businesses')

C('Adalat AI', 'https://www.adalat.ai/', 'legal', 'India', '', 'in26', 'Transcription and clerical automation for Indian courts')
C('Anvaya Legal AI', 'https://anvaya.co.za/', 'legal', 'South Africa', '', 'za26', 'Research, drafting and review assistant for South African lawyers')
C('Malakah', 'https://malakah.ai/', 'legal', 'MENA', '', 'mena', 'Automated legal services in Arabic')
Y('Lexter.ai', 'legal', 'Language models for Brazilian legal work')
C('Inspira', 'https://inspira-ai.com', 'legal', 'Brazil', '', 'br', 'Legal research and drafting platform built by Brazilian lawyers')
C('Legal Nodes', 'https://legalnodes.com/', 'legal', 'Ukraine', '', 'ukr', 'Cross-border legal compliance for startups')
Y('Moritz', 'legal', 'AI-native law firm with same-day turnaround')
Y('Patent Watch', 'legal', 'Finds possible patent infringements')

Y('Cifrato', 'accounting', 'Automation for Colombian accounting firms')
Y('Bear', 'accounting', 'AI-native accounting firm')
Y('Bluebook', 'accounting', 'Automated bookkeeping for Nordic accountants')
Y('Combinely', 'accounting', 'Assistant software for accountants')
Y('Melso', 'accounting', 'Automated accounting, tax and payroll for small firms')
C('Mysa', 'https://mysa.io/', 'accounting', 'India', '', 'in25', 'Bills, approvals, reimbursements and bank payments in one system')
C('Invector', 'https://invector.co/', 'accounting', 'South Korea', 'Seoul', 'kor', 'Automates financial disclosure through XBRL filing')
C('Farseer', 'https://www.farseer.com/', 'accounting', 'Croatia', 'Zagreb', 'soon', 'Financial planning and analysis for enterprise finance teams', 'Series A, €6.07M (Feb 2026)')

C('Lahint', 'https://lahint.sa/en', 'govtech', 'Saudi Arabia', '', 'gov', 'One interface over Saudi government portals for businesses')
C('BABLE Smart Cities', 'https://www.bable-smartcities.eu/', 'govtech', 'Germany', '', 'gov', 'Helps city officials find and procure smart-city projects')
C('Earlybird', 'https://getearlybird.ai/', 'govtech', 'United Kingdom', '', 'gov', 'Voice tools that do paperwork for citizen-support staff')
C('PhotoAiD', 'https://photoaid.com/', 'govtech', 'Poland', '', 'gov', 'Compliant passport and visa photos from a phone')
C('LIVRESQ', 'https://livresq.com/', 'govtech', 'Romania', '', 'gov', 'Digital curricula and teacher tools for public education')
C('SEEDiA', 'https://seedia.city/', 'govtech', 'Poland', '', 'gov', 'Solar-powered smart bus stops and street furniture')
C('Mpost', 'https://mpost.global/', 'govtech', 'Rwanda', '', 'gov', 'Mobile-number mailing addresses for people without a street address')
C('CargoSeer', 'https://www.cargoseer.com/', 'govtech', 'Israel', '', 'gov', 'Risk analysis that helps customs agencies inspect cargo')
C('Coamana', 'https://coamana.com/', 'govtech', 'Kenya', '', 'afr10', 'Digitizes informal food markets for governments and market associations')

# ---------------- builders' tools ----------------
Y('Laminar', 'devtools', 'Tracing and debugging for software agents', 'Summer 2024')
Y('Roark', 'devtools', 'Testing and monitoring for voice agents')
Y('DrDroid', 'devtools', 'Production debugging assistant for on-call engineers')
Y('BotCity', 'devtools', 'Governance for automation scripts written by AI')
C('Knit', 'http://www.getknit.dev/', 'devtools', 'India', '', 'in25', 'Integration layer connecting agents to SaaS APIs')
C('H2Loop AI', 'https://www.h2loop.ai/', 'devtools', 'India', '', 'in26', 'Coding models specialized for systems and embedded software')
C('PotpieAI', 'https://potpie.ai/', 'devtools', 'India', '', 'in26', 'Knowledge graph of code and logs for debugging agents')
C('CraftifAI', 'https://craftifai.com/', 'devtools', 'India', '', 'in26', 'Automates embedded software for edge, IoT and FPGA')

Y('HelixDB', 'data', 'Open-source graph and vector database')
Y('Midplane', 'data', 'Governed access for agents to company databases')
Y('NewsCatcher', 'data', 'Turns news into structured event data')
Y('GetDot', 'data', 'Analyst agent over company data')
Y('Enso', 'data', 'Self-service data preparation')
C('Dview', 'https://dview.io/', 'data', 'India', '', 'in25', 'Data platform unifying diverse sources for analysis')
C('Betterdata', 'https://www.betterdata.ai/', 'data', 'Singapore', 'Singapore', 'sea', 'Privacy-preserving synthetic data for enterprises')

C('Blue Lock AI', 'http://www.bluelockai.com/', 'security', 'Chile', '', 'latcy', 'Threat detection and automated response')
C('Delta Protect', 'https://www.deltaprotect.com/', 'security', 'Mexico', '', 'latcy', 'Security and compliance for Latin American companies')
C('Krixo', 'https://krixo.io/', 'security', 'Colombia', '', 'latcy', 'Finds exposed credentials and attack surface')
C('Unxpose', 'https://unxpose.com/', 'security', 'Brazil', '', 'latcy', 'Automated security hygiene for startups')
C('GuardionAI', 'http://guardion.ai/', 'security', 'Brazil', '', 'latcy', 'Firewalls and guardrails for agent systems')
C('COGNNA', 'https://www.cognna.com/', 'security', 'MENA', '', 'mena', 'Agent-based security operations center')
C('Peris.ai', 'https://peris.ai', 'security', 'Indonesia', '', 'sea', 'Modular AI security operations for understaffed teams')
C('AIM Intelligence', 'https://aim-intelligence.com/', 'security', 'South Korea', 'Seoul', 'kor', 'Security layer for AI agents')
C('StackBob', 'https://www.stackbob.ai/', 'security', 'Ukraine', '', 'ukr', 'Identity, access and license management')

C('ENERZAi', 'https://enerzai.com/', 'aiinfra', 'South Korea', 'Seoul', 'kor', 'Inference optimization for running models on devices')
C('Pipeshift', 'https://pipeshift.com/', 'aiinfra', 'India', '', 'in26', 'Inference platform for production agents')
C('Segmind', 'http://segmind.com/', 'aiinfra', 'India', '', 'in25', 'Media-generation APIs for developers')
C('LangDB', 'https://langdb.ai/', 'aiinfra', 'Singapore', 'Singapore', 'sea', 'Gateway that secures and monitors AI traffic')
Y('RunLocal AI', 'aiinfra', 'Optimizes inference on embedded hardware such as Jetson')

C('Vambo AI', 'https://vambo.ai/', 'languages', 'South Africa', '', 'afr10', 'Translation, speech and generation for African languages')
C('Vaani AI', 'https://vaaniresearch.com/', 'languages', 'India', '', 'in25', 'Voice AI infrastructure with its own foundation model')
C('Wittify AI', 'https://wittify.ai/', 'languages', 'Saudi Arabia', '', 'gov', 'Arabic-first assistants for businesses and agencies')
C('OpenBabylon', 'https://www.openbabylon.com/', 'languages', 'Ukraine', '', 'ukr', 'Adapts open models to specific languages and cultures')
C('Sovoro', 'https://www.sovoro.kr/', 'languages', 'South Korea', 'Seoul', 'kor', 'Speech-to-text for hard-of-hearing people')
C('FingerDance', 'https://fingerdance.ai/', 'languages', 'Singapore', 'Singapore', 'sea', 'Sign-language translation infrastructure')
C('DeafTawk', 'https://www.deaftawk.com/', 'languages', 'Singapore', 'Singapore', 'sea', 'On-demand sign-language interpretation')

Y('Wasp', 'opensource', 'Open-source full-stack web framework')
Y('Webiny', 'opensource', 'Open-source serverless content platform')
Y('PandasAI', 'opensource', 'Open-source conversational data analysis')
Y('Trigger.dev', 'opensource', 'Open-source background jobs and agent workflows')
Y('nao Labs', 'opensource', 'Open-source analytics agent')
Y('Plexe', 'opensource', 'Open-source agents that build predictive models')
Y('herdr', 'opensource', 'Open agent runtime')

# ---------------- money, commerce and work in emerging markets ----------------
C('Bani', 'https://bani.africa/', 'emfin', 'Nigeria', '', 'afr10', 'Cross-border payment settlement for African businesses')
C('Regxta', 'https://www.regxta.com/', 'emfin', 'Nigeria', '', 'afr10', 'Alternative-data credit and agent distribution for micro-businesses')
C('Boleka Africa', 'https://www.boleka.africa/', 'emfin', 'South Africa', '', 'za26', 'Community-based credit and savings for the underbanked')
C('Scale', 'https://getscale.africa/', 'emfin', 'South Africa', '', 'za26', 'Card issuing for startups')
C('Fundiin', 'https://fundiin.vn/', 'emfin', 'Vietnam', '', 'sea', 'Buy-now-pay-later for Vietnamese shoppers')
C('Advance', 'https://advance.ph/', 'emfin', 'Philippines', '', 'sea', 'Salary advances for Filipino employees')
C('Fineksi', 'https://www.fineksi.com/id', 'emfin', 'Indonesia', '', 'sea', 'Document-based credit analysis and fraud detection for lenders')
C('Abwab.ai', 'http://abwab.ai', 'emfin', 'MENA', '', 'mena', 'Credit assessment for small-business lending')
Y('Littio', 'emfin', 'Dollar accounts for Latin Americans')
Y('Wallbit', 'emfin', 'Bank account for remote workers paid from abroad')
Y('Moneco', 'emfin', 'Neobank for Francophone Africa')
Y('VaultPay', 'emfin', 'Digital banking for smartphone users in the DR Congo')
Y('Kashin', 'emfin', 'Credit for informal workers in Peru')
Y('Abhi', 'emfin', 'Earned-wage access in Pakistan')
Y('GIMO', 'emfin', 'Earned-wage access for Vietnamese workers')
C('VunaPay', 'https://www.vunapay.com/', 'emfin', 'Kenya', '', 'afr10', 'Payments and finance for farmer cooperatives')

C('Duck', 'https://www.getduck.co/', 'retail', 'Kenya', '', 'afr10', 'Shop-floor data that shows consumer brands their stockouts')
C('Maad', 'https://maad.io/', 'retail', 'Senegal', '', 'afr10', 'Distribution and market expansion for consumer brands in Africa')
Y('Chari', 'retail', 'B2B ordering and credit for corner shops in Morocco')
C('majoo', 'https://majoo.id/', 'retail', 'Indonesia', '', 'sea', 'Point-of-sale and operating software for micro, small and medium businesses')
C('Halosis', 'https://www.halosis.co.id/', 'retail', 'Indonesia', '', 'sea', 'Conversational commerce for Indonesian small businesses')
Y('Markaz Technologies', 'retail', 'Reselling marketplace for social-media sellers in Pakistan')
Y('Miggos', 'retail', 'Wholesale marketplace for small clothing shops in Latin America')
C('Hilos', 'https://hilos.io/', 'retail', 'Mexico', '', 'latai', 'WhatsApp automation for consumer businesses')
C('Darwin AI', 'https://www.getdarwin.ai/home-esp', 'retail', 'Argentina', '', 'latai', 'Self-learning assistant for small businesses')

C('Dash', 'https://www.dashelectric.co/', 'work', 'Indonesia', '', 'sea', 'Recruits, schedules and pays frontline workers')
C('Rumarocket', 'https://rumarocket.com/', 'work', 'Philippines', '', 'sea', 'Behavioral-science hiring tool')
C('TopCV', 'https://topcv.com.vn/', 'work', 'Vietnam', '', 'sea', 'Recruitment platform')
C('Propela Health', 'https://www.propela.health/', 'work', 'South Africa', '', 'za26', 'Connects African health professionals with global employers')
C('Kasicoach', 'https://www.kasicoach.co.za/', 'work', 'South Africa', '', 'za26', 'Mentoring over WhatsApp for township and rural youth')
C('Wild.Codes', 'https://wild.codes/', 'work', 'Ukraine', '', 'ukr', 'Pre-vetted software engineers for hire')
Y('Weekday', 'work', 'Outbound sourcing for recruiters')

C('Safiri', 'https://safiri.app/en', 'mobility', 'Tanzania', '', 'afr10', 'Booking and operations software for buses and freight')
C('Loop', 'https://www.looptaxi.co.za/', 'mobility', 'South Africa', '', 'afr10', 'Digital payments and booking for minibus-taxi transport')
C('Bro', 'https://www.brocabs.co.za/', 'mobility', 'South Africa', '', 'za26', 'Affordable ride-hailing')
C('BusMap', 'https://busmap.vn/en/', 'mobility', 'Vietnam', '', 'sea', 'Journey planning across public transport')
C('Blitz', 'https://rideblitz.com/', 'mobility', 'Singapore', 'Singapore', 'sea', 'Electric-vehicle delivery logistics')
Y('ShipBlu', 'mobility', 'E-commerce delivery in Egypt')
Y('Shipmates', 'mobility', 'Shipping for online merchants in the Philippines')
C('Rider', 'https://withrider.com/', 'mobility', 'Pakistan', '', 'sea', 'Last-mile delivery for online sellers')
C('SiWeGO', 'https://www.siwego.com/en', 'mobility', 'Italy', '', 'gov', 'Package delivery by commuters on public transit')

Y('Palomma', 'proptech', 'Rent collection and financing in Colombia')
C('Hybr', 'http://www.hybr.co.uk', 'proptech', 'United Kingdom', '', 'eur', 'Lettings software for agents')
C('AirCity', 'https://www.aircity.network/', 'proptech', 'Vietnam', '', 'sea', 'Tenant and maintenance management for landlords')
C('MHub', 'https://apps.mhub.my/', 'proptech', 'Malaysia', '', 'sea', 'Property transaction platform for developers and agents')
C('Spacebring', 'https://www.spacebring.com/', 'proptech', 'Ukraine', '', 'ukr', 'Coworking and flexible-office management')
Y('Brickwise', 'proptech', 'Property-management assistant for landlords and agents')
C('xBites', 'https://www.xbites.io/', 'proptech', 'MENA', '', 'mena', 'WhatsApp sales assistant for real-estate developers')

# ---------------- energy and climate ----------------
C('Derapi', 'https://derapi.com/', 'grid', 'United States', '', 'energy', 'One API for distributed energy resources')
C('Pravāh', 'https://pravah.ai/', 'grid', 'United States', '', 'energy', 'Grid-operations optimization for utilities')
C('Mercury Computing', 'https://mercurycomputing.io/', 'grid', 'United States', '', 'energy', 'Flexible interconnection for data centers')
C('Gridcog', 'https://www.gridcog.com/', 'grid', 'United Kingdom', '', 'energy', 'Modeling for flexibility assets')
C('Podero', 'https://podero.com/', 'grid', 'Austria', '', 'energy', 'Steers household devices to cheap power and trades their flexibility')
C('Tilt Energy', 'https://tilt-energy.com/', 'grid', 'France', '', 'energy', 'Software-only demand-side flexibility')
C('Tibo Energy', 'https://tibo.energy/', 'grid', 'Netherlands', '', 'energy', 'Planning and operating congested local grids')
C('Plexigrid', 'https://plexigrid.com/', 'grid', 'Spain', '', 'gov', 'Distribution-grid management for operators')
Y('Squid', 'grid', 'Grid-planning agents')
Y('Nira Energy', 'grid', 'Finds sites for renewables on the grid')

C('Pila Energy', 'https://www.pilaenergy.com/', 'storage', 'United States', '', 'energy', 'Modular battery mesh for resilient grid assets')
C('reLi energy', 'https://relienergy.de/', 'storage', 'Germany', '', 'energy', 'Analytics and dispatch optimization for battery operators')
C('FlowCellutions', 'https://www.flowcellutions.com/', 'storage', 'United States', 'Houston', 'act', 'Predictive battery diagnostics for critical backup power')
C('4th State Energies', 'https://4thstateenergies.com/', 'storage', 'United States', 'Berkeley', 'act', 'Plasma-made silicon to replace graphite in lithium-ion anodes')
C('Fermi Energy', 'https://fermienergy.com/', 'storage', 'United States', 'New York', 'act', 'Fast-charging cathodes from earth-abundant materials')
C('Alternō', 'https://www.alterno.net/', 'storage', 'Singapore', 'Singapore', 'sea', 'Sand batteries storing surplus renewables as industrial heat')
Y('Ionworks', 'storage', 'Battery simulation software')
Y('Coulomb AI', 'storage', 'Battery analytics for electric-vehicle fleets')

Y('Electric Air', 'buildings', 'Heat-pump installation contractor')
Y('Axross Pte Ltd', 'buildings', 'AI control for commercial HVAC')
C('Benkon', 'https://benkon.io/en', 'buildings', 'Vietnam', '', 'sea', 'IoT control of air-conditioning energy use')
C('Ento', 'http://www.ento.ai/', 'buildings', 'Denmark', '', 'energy', 'Energy-data analytics and savings for building portfolios')
C('KAKTI', 'http://www.kakti.ai/', 'buildings', 'Denmark', '', 'energy', 'Optimization for district-heating companies')
C('Tewke', 'https://tewke.com/', 'buildings', 'United Kingdom', '', 'energy', 'Home energy platform built into switches')
C('Rock Rabbit', 'https://rockrabbit.ai/', 'buildings', 'United States', '', 'energy', 'Finds incentives for green building upgrades')
C('Net Zero Build', 'https://netzerobuild.ai/', 'buildings', 'Saudi Arabia', '', 'gov', 'Streamlines green-building certification')
C('SCUBIC', 'https://www.scubic.pt/', 'buildings', 'Portugal', '', 'gov', 'Energy analytics for municipal buildings')

C('Helical Fusion', 'https://www.helicalfusion.com/', 'firm', 'Japan', '', 'jst', 'Helical-type fusion reactors')
Y('Apollo Atomics, Inc.', 'firm', 'Compact fission reactors')
Y('Zephyr Fusion', 'firm', 'Fusion power for space applications')
Y('Maritime Fusion', 'firm', 'Fusion reactors for ships')
C('Deep Anchor Solutions', 'https://www.deepanchorsolutions.com/', 'firm', 'United States', 'Houston', 'act', 'Compact anchors for floating wind and solar')

C('Octavia Carbon', 'http://www.octaviacarbon.com/', 'cdr', 'Kenya', 'Nairobi', 'xp', 'Direct air capture with geological storage in Kenya')
C('Airhive', 'https://airhive.earth/', 'cdr', 'United Kingdom', '', 'xp', 'Direct air capture with a metal-oxide sorbent')
C('Skyrenu', 'http://www.skyrenu.com/', 'cdr', 'Canada', '', 'xp', 'Modular capture of low-concentration CO2, for industry and direct air capture')
C('Arca', 'http://arcaclimate.com/', 'cdr', 'Canada', '', 'xp', 'Critical-metal recovery and carbon removal from mine waste')
C('Lithos Carbon', 'http://www.lithoscarbon.com/', 'cdr', 'United States', '', 'xp', 'Enhanced rock weathering on farmland')
C('Mati Carbon', 'http://www.mati.earth/', 'cdr', 'United States', '', 'xpw', 'Basalt weathering on smallholder rice farms in India', '$50M XPRIZE grand prize (Apr 2025)')
C('Silicate', 'https://www.silicatecarbon.com/', 'cdr', 'Ireland', '', 'xp', 'Soil pH management with surplus concrete, which also weathers to remove CO2')
C('UNDO', 'http://www.un-do.com/', 'cdr', 'United Kingdom', '', 'xpw', 'Enhanced rock weathering credits', '$5M XPRIZE award (Apr 2025)')
C('Yuanchu', 'http://www.yuanchutech.com/', 'cdr', 'China', '', 'xp', 'Direct air mineralization into solid carbonate')
C('Applied Carbon', 'https://www.appliedcarbon.com/', 'cdr', 'United States', '', 'xp', 'Mobile machines that turn crop residue into biochar (finalist as Climate Robotics)')
C('MASH Makes', 'https://www.mashmakes.com/', 'cdr', 'Denmark', '', 'xp', 'Pyrolysis of farm waste into energy and biochar, deployed in India')
C('NetZero', 'http://www.netzero.green/', 'cdr', 'France', '', 'xpw', 'Biochar from tropical crop residues, operating in Brazil', '$15M XPRIZE award (Apr 2025)')
C('Takachar', 'https://takachar.com/', 'cdr', 'India', '', 'xp', 'Small reactors that turn waste biomass into biochar and other products where it is produced')
C('Vaulted Deep', 'https://vaulteddeep.com/', 'cdr', 'United States', '', 'xpw', 'Injects organic waste slurries into deep wells', '$8M XPRIZE award (Apr 2025)')
C('Ebb Carbon', 'http://ebbcarbon.com/', 'cdr', 'United States', '', 'xp', 'Turns desalination brine into freshwater, ocean carbon removal and industrial products')
C('Planetary', 'https://www.planetarytech.com/', 'cdr', 'Canada', '', 'xpw', 'Ocean alkalinity enhancement at outfalls', '$1M XPRIZE XFactor award (Apr 2025)')
Y('Seabound', 'cdr', 'Carbon-capture units for ship exhausts')
C('Renoster', 'https://www.renoster.co/', 'cdr', 'United States', '', 'brnat', 'Ratings and due diligence for carbon credits')

C('Fitsol', 'https://fitsol.green/', 'climsw', 'India', '', 'in26', 'Carbon tracking and ESG compliance for enterprises')
C('Unravel Carbon', 'https://www.unravelcarbon.com/', 'climsw', 'Singapore', 'Singapore', 'sea', 'Carbon accounting software')
C('Ecotrace', 'https://ecotrace.info/', 'climsw', 'Brazil', '', 'brnat', 'Traceability for agribusiness supply chains')
C('Crosscheck', 'https://crossxcheck.com/', 'climsw', 'Ukraine', '', 'ukr', 'Automated audits against sustainability standards')
C('SustainGRC', 'https://www.sustaingrc.com/', 'climsw', 'United Kingdom', '', 'gov', 'Environmental risk and compliance reporting')
C('Jejakin', 'https://www.jejakin.com/en', 'climsw', 'Indonesia', '', 'sea', 'Climate-action tracking and nature projects')
Y('Carbonfact', 'climsw', 'Product carbon footprints for fashion brands')
Y('Orbio Earth', 'climsw', 'Methane-leak detection from satellite data')

C('Salient', 'https://www.salientpredictions.com/', 'weather', 'United States', '', 'energy', 'Long-range weather forecasts')
C('Brightband', 'https://www.brightband.com/', 'weather', 'United States', '', 'brnat', 'Open AI weather forecasting')
C('SenseNet', 'https://www.sensenet.ca/', 'weather', 'Canada', '', 'brnat', 'Wildfire detection from sensors, cameras and satellites')
C('Umgrauemeio', 'https://www.umgrauemeio.com/', 'weather', 'Brazil', '', 'brnat', 'Wildfire intelligence from remote sensing')
C('ForestGuard', 'https://www.nowildfire.com/', 'weather', 'Türkiye', '', 'gov', 'Sensor network for early wildfire detection')
C('FortyGuard', 'https://www.fortyguard.com/', 'weather', 'United Arab Emirates', '', 'gov', 'Street-level urban heat data')
C('eDNA Explorer', 'https://www.ednaexplorer.org/', 'weather', 'United States', '', 'brnat', 'Biodiversity monitoring from environmental DNA')
C('Resilience AI', 'https://www.resilience360.ai/', 'weather', 'India', '', 'in25', 'Disaster-risk intelligence for governments and companies')
C('Aurassure', 'https://aurassure.com/', 'weather', 'India', '', 'in26', 'Hyperlocal climate sensors and data')
Y('Precip', 'weather', 'High-resolution precipitation forecasts')
C('Ceres Seeding', 'https://www.ceresseeding.com/', 'weather', 'Brazil', '', 'brnat', 'Autonomous drones for ecological restoration')
C('Toroto', 'https://toroto.com/en', 'weather', 'Mexico', '', 'brnat', 'Nature-based climate projects with communities')
C('Savimbo', 'https://www.savimbo.com/', 'weather', 'United States', '', 'brnat', 'Climate-market access for Indigenous and local communities')

# ---------------- physical industry ----------------
Y('Tenet Industries', 'mfg', 'Printed-circuit-board assembly and contract electronics manufacturing')
Y('Pairio', 'mfg', 'Mobile assistant that helps factory technicians repair machines')
Y('Stillwind', 'mfg', 'Builds component libraries for PCB design')
Y('Forge Automation', 'mfg', 'Software-run supplier of CNC-machined parts')
C('Factorem', 'https://www.factorem.co/', 'mfg', 'Singapore', 'Singapore', 'sea', 'Precision parts manufacturing for hardware companies')
C('Jidoka', 'https://www.jidoka-tech.ai/', 'mfg', 'India', '', 'in26', 'Computer-vision inspection for manufacturing lines')
C('HESH', 'https://www.hesh.app/uk/', 'mfg', 'Ukraine', '', 'ukr', 'Manufacturing execution system')
C('Rexolution', 'https://rexolution.ai/', 'mfg', 'South Korea', 'Seoul', 'kor', 'Vision inspection of PCB assembly')
C('Polyborg AI', 'https://www.polyborg.ai/', 'mfg', 'Singapore', 'Singapore', 'sea', 'Manages factory automation and robot deployments')

Y('InLoop Robotics', 'robotics', 'Robot arms for order picking and packing')
Y('Grip', 'robotics', 'Robots that handle and sort waste')
Y('Flywheel AI', 'robotics', 'Retrofits excavators for autonomy')
C('Synthium', 'https://www.synthium.xyz/', 'robotics', 'Singapore', 'Singapore', 'sea', 'Turns human simulation sessions into robot training data')
C('ugo', 'https://ugo.plus/', 'robotics', 'Japan', '', 'jst', 'Teleoperated and autonomous robots for building security and inspection')
C('HarvestX', 'https://harvestx.jp/', 'robotics', 'Japan', '', 'jst', 'Pollination and harvesting robots for indoor strawberry farms')
C('Alias Robotics', 'https://www.aliasrobotics.com/', 'robotics', 'Spain', '', 'dianamt', 'Cybersecurity for robots')
Y('Fern', 'robotics', 'Reinforcement-learning environments for robotics companies', 'Winter 2026')

C('Greenshoot Materials', 'https://greenshootmaterials.com/', 'materials', 'United States', '', 'act', 'Compostable barrier coatings for food packaging')
C('Unspent', 'https://unspentco.com/', 'materials', 'United States', 'New York', 'act', 'Plastic feedstock from spent coffee grounds')
C('RETRN', 'https://www.retrnbio.com/', 'materials', 'United States', 'New York', 'act', 'Packaging coatings from plant byproducts')
C('Membravo', 'https://www.membravo.com/', 'materials', 'United States', 'Berkeley', 'act', 'Robust polymer membranes for separations')
C('Biosimo Chemicals', 'https://www.biosimo-chemicals.com/', 'materials', 'United States', 'Houston', 'act', 'Processes for bio-based platform chemicals')
C('Fourier', 'https://www.fouriercmc.com/', 'materials', 'United States', 'Boston', 'act', 'Advanced ceramics for high-power electronics')
Y('Rise Reforming', 'materials', 'Chemicals from waste gases')
Y('ReactWise', 'materials', 'Optimization software for chemical process development')
C('Material Evolution', 'http://www.materialevolution.com', 'materials', 'United Kingdom', '', 'eur', 'Low-carbon cement from industrial waste without kilns')
C('The Good Plastic Company', 'https://thegoodplasticcompany.com/', 'materials', 'Ukraine', '', 'ukr', 'Building panels from plastic waste')
C('EF Polymer', 'https://efpolymer.jp/', 'materials', 'Japan', '', 'jst', 'Organic water-absorbing polymer for farm soils')
C('Accelerated Materials', 'https://www.acceleratedmaterials.co/', 'materials', 'Singapore', 'Singapore', 'sea', 'Autonomous production of nanomaterials')
C('Xatoms', 'https://www.xatoms.com/', 'materials', 'Canada', '', 'brnat', 'Computationally discovered materials for water purification')

C('AlkaLi Labs', 'https://www.alkalilabs.com/', 'minerals', 'United States', 'Berkeley', 'act', 'Biosorbents that extract critical minerals from industrial waste')
Y('1849 bio', 'minerals', 'Microbes that recover metal from ore')
Y('Mineflow', 'minerals', 'Predicts the shape of mineral deposits')
C('Bruna', 'https://bruna.ai/', 'minerals', 'Chile', '', 'latai', 'Forecasts ore quality to improve mine plans')
Y('Impossible Metals', 'minerals', 'Underwater robots that collect seabed nodules selectively')
Y('Terranox AI', 'minerals', 'Uranium exploration with machine learning')
Y('MaverickX', 'minerals', 'Process chemistry for resource extraction')
C('SUN METALON', 'https://sunmetalon.com/jp', 'minerals', 'Japan', '', 'jst', 'On-site recycling of metal scrap without CO2 emissions')

C('Wave Lumina', 'https://wavelumina.com/', 'water', 'United States', '', 'act', 'On-site PFAS detection')
C('OsmoPure Technologies', 'https://www.osmopuretechnologies.com/', 'water', 'United States', '', 'act', 'Energy-efficient pressure-driven water purification')
C('AIMM', 'https://www.aimmlabs.com/', 'water', 'United States', '', 'act', 'Porous carbons that remove contaminants from wastewater')
C('KIRA', 'https://www.kira.eco/', 'water', 'United States', 'Houston', 'act', 'Low-waste desalination')
C('Bloom Alert', 'https://bloomalert.com/', 'water', 'Chile', '', 'brnat', 'Satellite early warnings for desalination and mining water intakes')
Y('Pylon', 'water', 'Infrastructure software for water and electricity utilities', 'Summer 2021')
Y('AquaShield', 'water', 'Water-leak detection for buildings')

C('Gallox Semiconductors', 'https://www.galloxsemi.com/', 'semis', 'United States', 'Boston', 'act', 'Gallium-oxide power semiconductors')
C('Carbide Radio', 'https://www.carbideradio.com/', 'semis', 'United States', 'Berkeley', 'act', 'Silicon-carbide RF chips for cellular base stations')
C('Lightfinder', 'https://www.lightfindertech.com/', 'semis', 'United States', 'Boston', 'act', 'Chip-scale spectrometers')
C('Netpreme', 'https://netpreme.com/', 'semis', 'United States', 'Boston', 'act', 'Optical memory-compute fabric for AI clusters')
C('VectorWave', 'https://www.vector-wave.com/', 'semis', 'United States', 'Boston', 'act', 'Analog AI hardware for wireless spectral efficiency')
C('ChipAdd', 'https://chipadd.co/', 'semis', 'United States', 'New York', 'act', 'Efficient cooling for AI chips')
C('Ookuma Diamond Device', 'https://ookuma-dd.com/', 'semis', 'Japan', '', 'jst', 'Diamond semiconductor devices, first for nuclear decommissioning')
C('Spectronix', 'https://www.spectronix.co.jp/', 'semis', 'Japan', '', 'jst', 'Ultraviolet picosecond lasers for semiconductor processing')
Y('Enlightra', 'semis', 'Multicolor lasers for optical interconnects')
Y('Visibl Semiconductors', 'semis', 'Custom silicon for power electronics')
C('Astral Materials', 'https://www.astralmaterials.com/', 'semis', 'United States', 'Berkeley', 'act', 'Semiconductor crystals grown in orbit')

C('Alea Quantum Technologies', 'https://alea-quantum.com/', 'quantum', 'Denmark', '', 'diana', 'Quantum random-number generators for encryption')
C('Brightlight Photonics', 'https://www.brightlightphotonics.com/', 'quantum', 'United States', 'Houston', 'act', 'Compact lasers for quantum and biomedical systems')
Y('Conductor Quantum', 'quantum', 'Software that tunes and operates quantum devices')
Y('Sygaldry Technologies', 'quantum', 'Quantum hardware for AI servers')
Y('Kara', 'quantum', 'Diamond semiconductor wafers')

# ---------------- food, land and sea ----------------
C('Smartel Agri Tech', 'https://smartelagritech.com/', 'agri', 'Rwanda', '', 'afr9', 'Solar sensors and SMS alerts for crop pests')
C('TOLBI', 'https://tolbi.com/', 'agri', 'Senegal', '', 'afr9', 'Satellite crop monitoring and yield forecasts')
C('Shamba Records', 'https://shambarecords.com/', 'agri', 'Kenya', '', 'afr9', 'Credit, market access and records for smallholder farmers')
C('Emaisha Pay', 'https://www.emaishapay.com/', 'agri', 'Uganda', '', 'afr10', 'Payments and trade finance for agro-traders')
C('Dayatani', 'https://dayatani.id/', 'agri', 'Indonesia', '', 'sea', 'Farming assistant for smallholders')
C('Enfarm', 'https://enfarm.com/en/home/', 'agri', 'Vietnam', '', 'sea', 'Crop advisory and soil sensors')
C('CROWDE', 'https://crowde.co/', 'agri', 'Indonesia', '', 'sea', 'Financing for farmers')
C('Pasarmikro', 'https://www.pasarmikro.id/', 'agri', 'Indonesia', '', 'sea', 'Commodity trading platform for farmers')
Y('Instacrops', 'agri', 'Sensors and advice for Chilean growers')

C('PAGE Technologies', 'https://pagetechnologies.io/', 'agbio', 'United States', 'Berkeley', 'act', 'Real-time fertilizer monitoring')
C('Vertility Health', 'https://www.vertilityhealth.com/', 'agbio', 'United States', 'Berkeley', 'act', 'Breeding traits into crops without gene editing')
Y('Molagri', 'agbio', 'Pesticides designed to avoid resistance')
Y('Nitroduck', 'agbio', 'Gene editing for crop flavor and pest resistance')
C('MacroBreed', 'https://macrobreed.com/', 'agbio', 'United States', 'New York', 'act', 'Improved kelp strains for seaweed farming')
Y('OctaPulse', 'agbio', 'Computer vision and robotics for fish farms')
C('Aruna', 'https://aruna.id/', 'agbio', 'Indonesia', '', 'sea', 'Connects fishers with buyers')

Y('Kaso', 'food', 'Group purchasing for restaurants in the Gulf')
Y('haddock', 'food', 'Operations software for restaurants')
Y('PoloTab', 'food', 'Restaurant point-of-sale in Mexico')
Y('Sekilo', 'food', 'Halal protein supply chain for food service')
C('Farmio', 'https://farmio.io/en/', 'food', 'Singapore', 'Singapore', 'sea', 'Food supply-chain software')
C('Tradeflow', 'https://www.tradeflow.finance/', 'food', 'South Africa', '', 'za26', 'Automates supplier invoices and orders for restaurants')
Y('OlaClick', 'food', 'WhatsApp ordering and point-of-sale for restaurants')
C('Foodmap Asia', 'https://foodmap.asia/', 'food', 'Vietnam', '', 'sea', 'Marketplace for Vietnamese farmers and producers')

C('MagicPort', 'https://magicport.ai/', 'maritime', 'Singapore', 'Singapore', 'sea', 'Matches ship charterers and owners with port agents and vendors')
C('Hefring Marine', 'https://www.hefringmarine.com/', 'maritime', 'Iceland', '', 'dianamt', 'Onboard decision intelligence for maritime fleets')
C('Zelim', 'https://www.zelim.com/', 'maritime', 'United Kingdom', '', 'diana', 'Person-overboard detection and rescue')
C('OnDeck', 'https://www.ondeck.fish/', 'maritime', 'Canada', '', 'brnat', 'Automated review of ocean and fishing video')
C('Innoqua', 'https://corp.innoqua.jp/', 'maritime', 'Japan', '', 'jst', 'Ecosystem research and closed-environment reproductions of habitats such as coral reefs, for companies')

# ---------------- air, space, dual use ----------------
Y('HyLight', 'air', 'Uncrewed airships for infrastructure inspection')
C('Kelluu', 'https://kelluu.com/', 'air', 'Finland', '', 'diana', 'Hydrogen-powered airships for persistent sensing')
Y('Stralis Aircraft', 'air', 'Hydrogen-electric aircraft')
Y('Beyond Aero', 'air', 'Hydrogen-electric business aircraft')
C('Aeronext', 'https://aeronext.co.jp/', 'air', 'Japan', '', 'jst', 'Licensed drone airframe technology and drone delivery')
C('Belli', 'https://www.belli.ai/', 'air', 'Singapore', 'Singapore', 'sea', 'Cargo operating software for airlines')
Y('Colony', 'air', 'Long-range drone network for data collection')
Y('Zymbly', 'air', 'Decision support for airline operations')

C('ArkEdge Space', 'https://arkedgespace.com/', 'space', 'Japan', '', 'jst', 'Microsatellite constellations')
C('ElevationSpace', 'https://elevation-space.com/', 'space', 'Japan', '', 'jst', 'Reentry capsules that return materials and experiments from orbit')
C('Pale Blue', 'https://pale-blue.co.jp/jpn/', 'space', 'Japan', '', 'jst', 'Water-based small-satellite propulsion')
C('Orbital Lasers', 'https://www.orbitallasers.com/', 'space', 'Japan', '', 'jst', 'Satellite laser technology')
C('Letara', 'https://www.letara.space/ja', 'space', 'Japan', '', 'jst', 'Propulsion for small spacecraft')
Y('Spaceium Inc', 'space', 'In-space refueling')
Y('Wyvern', 'space', 'Hyperspectral Earth imaging')
Y('Alba Orbital', 'space', 'Picosatellites for frequent Earth imaging')
Y('HEO Robotics', 'space', 'Imaging of satellites and space objects')
C('DeltaOrbit', 'https://deltaorbit.com/', 'space', 'Germany', '', 'diana', 'Methalox propulsion and orbital transfer vehicles for satellite delivery')
C('Reaction Dynamics', 'https://reactiondynamics.space/', 'space', 'Canada', '', 'diana', 'Rocket engines for small launch vehicles')
C('Spaceflux', 'https://spaceflux.io/', 'space', 'United Kingdom', '', 'dianamt', 'Space-domain awareness from ground telescopes')
C('Spacedrip', 'https://www.spacedrip.com/', 'water', 'Estonia', '', 'dianamt', 'Automated wastewater treatment and water reuse for mid-sized industries')

C('IS-Wireless', 'https://www.is-wireless.com/', 'dual', 'Poland', '', 'diana', 'Open, software-defined 5G and 6G networks')
C('Wayren', 'https://wayren.ee/', 'dual', 'Estonia', '', 'diana', 'Communications that keep working with limited bandwidth and disruptions')
C('MANITTY', 'https://www.manitty.com/', 'devices', 'France', '', 'diana', 'Telemetry and biologgers for real-time physiological monitoring')
C('Kinnami', 'https://www.kinnami.com/', 'dual', 'United States', '', 'diana', 'Resilient data storage and sharing at the edge')
C('Fieldmade', 'https://fieldmade.com/', 'dual', 'Norway', '', 'dianamt', 'Deployable 3D-printing units for spare parts')
C('OledComm', 'https://www.oledcomm.net/', 'dual', 'France', '', 'dianamt', 'Light-based (LiFi) wireless communication')
C('Infrahex', 'https://www.infrahex.com/', 'dual', 'Czechia', '', 'dianamt', 'Textiles that reduce thermal-camera signatures')
C('JET Connectivity', 'https://jet-eng.co.uk/', 'dual', 'United Kingdom', '', 'dianamt', 'Pop-up floating 5G networks for maritime operations')

# ---------------- life sciences and health ----------------
C('Lagomics', 'https://www.lagomics.com/', 'biotools', 'United States', 'Boston', 'act', 'Maps protein interactions for programmable smell')
C('Intero Biosystems', 'https://www.interobiosystems.com/', 'biotools', 'United States', '', 'act', 'Organoids to replace animal safety testing')
C('Semion', 'https://semionbio.com/', 'agbio', 'United States', 'Houston', 'act', 'Plant-based compounds that restore crops\' natural pest defenses')
Y('Zeon Systems', 'biotools', 'Robotics for laboratory automation')
Y('Diffuse Bio', 'biotools', 'Generative protein design')
Y('Pando Bioscience', 'biotools', 'Designed enzymes for pharmaceutical chemistry')
Y('Invert', 'biotools', 'Analytics software for biomanufacturing')
C('Drylab', 'https://drylab.ai/', 'biotools', 'Singapore', 'Singapore', 'sea', 'AI workspace for biology researchers')
C('Logomix', 'https://logomix.bio/', 'biotools', 'Japan', '', 'jst', 'Megabase-scale genome engineering in human stem cells')

C('Hypermelt', 'https://hypermelt.com/dna/', 'dx', 'United States', '', 'act', 'Microfluidic detection of rare DNA in non-invasive samples')
Y('Yemaachi Biotechnology', 'dx', 'Cancer genomics and diagnostics built on African data')
C('Aignosis', 'https://aignosis.in/', 'dx', 'India', '', 'in25', 'Webcam-based autism screening')
C('AiSteth', 'https://aisteth.com/', 'dx', 'India', '', 'in25', 'Smart stethoscope for cardio-respiratory disease')
C('Oncodata', 'https://www.oncodata.com.br/', 'dx', 'Brazil', '', 'br', 'Digital pathology for cancer diagnosis')
Y('Signatur Biosciences', 'dx', 'Simple tests for complex diseases')
Y('Canos', 'dx', 'Blood test for cancer in dogs')
C('Splink', 'https://www.splinkns.com/', 'dx', 'Japan', '', 'jst', 'Brain-MRI analysis for dementia risk')
C('Genestory', 'https://genestory.ai/home', 'dx', 'Vietnam', '', 'sea', 'Home DNA test kits')

C('Allbionics', 'https://www.allbionics.ai/en', 'devices', 'Ukraine', '', 'ukr', 'Affordable bionic arms')
C('Versi Bionics', 'https://www.versibionics.com/', 'devices', 'Ukraine', '', 'ukr', 'Bionic hand prosthesis')
C('Noxon', 'https://noxon.io/', 'devices', 'Germany', '', 'eur', 'Wearable muscle-computer interface for diagnostics and therapy')
C('Global Vascular', 'https://www.g-vasc.com/', 'devices', 'Japan', '', 'jst', 'Vascular medical devices')
C('DyCare', 'https://www.dycare.com/', 'devices', 'Spain', '', 'gov', 'At-home physical rehabilitation')
C('52 North Health', 'https://52north.health/', 'devices', 'United Kingdom', '', 'diana', 'Diagnostic and digital tools for emergency care')
C('Deep Breathe', 'https://deepbreathe.ai/', 'devices', 'Canada', '', 'dianamt', 'AI interpretation of lung ultrasound')
C('Mesodyne', 'https://www.mesodyne.com/', 'dual', 'United States', '', 'dianamt', 'Quiet, portable generators that turn fuel into electricity through light')

C('Rivio', 'http://rivio.com.br', 'care', 'Brazil', '', 'br', 'Automated hospital billing and denial management')
C('Tivita', 'http://www.tivita.com', 'care', 'Brazil', '', 'br', 'Back-office automation for healthcare providers')
C('Sahl AI', 'https://sahl.ai/', 'care', 'Saudi Arabia', '', 'gov', 'Clinical notes from doctor-patient conversations')
C('Nexmedis', 'https://nexmedis.com', 'care', 'Indonesia', '', 'sea', 'Hospital operations software')
C('Speedoc', 'https://sg.speedoc.com/', 'care', 'Singapore', 'Singapore', 'sea', 'Medical care at home')
Y('Care GP', 'care', 'Operations agents for primary-care practices')
Y('Mantys', 'care', 'Automation for health and insurance operations in the Gulf')
C('Knopka', 'https://knopka.health/', 'care', 'Ukraine', '', 'ukr', 'Emergency-care response coordination in hospitals')

C('Meditect', 'https://www.meditect.com/', 'emhealth', "Côte d'Ivoire", '', 'afr10', 'Cloud software and data for African pharmacies')
C('Chefaa', 'https://chefaa.com/', 'emhealth', 'Egypt', '', 'gov', 'Prescription ordering and refills for chronic patients')
C('DoctorTool', 'https://doctortool.id', 'emhealth', 'Indonesia', '', 'sea', 'Clinic software for underserved areas')
C('Sehat Kahani', 'https://sehatkahani.com/', 'emhealth', 'Pakistan', '', 'sea', 'Telemedicine through a network of women doctors')
C('Docosan', 'https://www.docosan.com/', 'emhealth', 'Vietnam', '', 'sea', 'Clinic booking marketplace')
C('Farmacare', 'https://www.farmacare.id/', 'emhealth', 'Indonesia', '', 'sea', 'Pharmaceutical supply-chain software')
C('E3A Healthcare', 'https://e3a.com/', 'emhealth', 'Singapore', 'Singapore', 'sea', 'Biosensors for maternal and newborn monitoring')
C('Infinity Health Africa', 'https://www.infinityhealth.africa/', 'emhealth', 'Nigeria', '', 'gov', 'Regulatory navigation for new health products')
C('YeneHealth', 'https://yenehealth.com/', 'emhealth', 'Ethiopia', '', 'afr9', 'Medicine delivery and digital health services')

Y('Terapify', 'mental', 'Online therapy for Spanish speakers')
C('Riliv', 'https://riliv.co/', 'mental', 'Indonesia', '', 'sea', 'Online counseling and meditation')
C('Mindtera', 'https://www.mindtera.com/', 'mental', 'Indonesia', '', 'sea', 'Employee assistance and mental-health data')
C('MINDliNG', 'https://mindle.kr/', 'mental', 'South Korea', 'Seoul', 'kor', 'Software-based mental-care programs')
C('Blue Signum', 'https://www.bluesignum.com/', 'mental', 'South Korea', 'Seoul', 'kor', 'Personalized mental-health care from daily data')
C('Aspichi', 'http://aspichi.com/', 'mental', 'Ukraine', '', 'ukr', 'Virtual-reality therapy with assessment')
C('Punto Health', 'https://puntohealth.com', 'mental', 'United Kingdom', '', 'eur', 'Continuous support for people with dementia and their carers')
C('Munice', 'https://munice.com/en', 'mental', 'South Korea', 'Seoul', 'kor', 'Personalized programs for insomnia')
Y('Oto', 'mental', 'Digital program for tinnitus')

Y('Lucis', 'longevity', 'Blood testing and preventive health program in France')
Y('Mederva', 'longevity', 'Preventive medicine for aging adults')
Y('Fort', 'longevity', 'Wearable that tracks strength training')
C('Elfie', 'https://www.elfie.co/', 'longevity', 'Singapore', 'Singapore', 'sea', 'Rewards patients for monitoring chronic disease')
Y('Lygg', 'longevity', 'Anti-aging skincare ingredients')

# ---------------- culture and consumer ----------------
C('Buddy Learning', 'https://www.buddylearning.co.za/', 'edu', 'South Africa', '', 'za26', 'Multilingual tutoring over WhatsApp on low data')
C('Thuto', 'https://thuto.io/', 'edu', 'South Africa', '', 'za26', 'AI learning tools for schools')
C('Ambani Africa', 'https://www.ambaniafrica.com/', 'edu', 'South Africa', '', 'za26', 'African-language learning app for children')
C('FoxPrep', 'https://www.foxprep.ai/', 'edu', 'MENA', '', 'mena', 'Game-like preparation for local high-stakes exams')
C('Prepia', 'https://prepia.com/', 'edu', 'Serbia', 'Belgrade', 'soon', 'Preparation for professional and certification exams', 'Seed, €1.5M (Jun 2025)')
Y('Edexia', 'edu', 'Essay-grading assistant for teachers')
Y('Alice.tech', 'edu', 'Exam preparation for university students')
Y('SuperKalam', 'edu', 'Mentoring for Indian civil-service exams')
C('Pahamify', 'https://pahamify.com/', 'edu', 'Indonesia', '', 'sea', 'Online learning and test prep for K-12')
C('Wela', 'https://wela.online/', 'edu', 'Philippines', '', 'sea', 'School management system')
C('TagHive', 'https://www.tag-hive.com/', 'edu', 'South Korea', 'Seoul', 'kor', 'Learning tools for schools without internet or electricity')
C('Class of Wonders', 'https://classofwonders.com/', 'edu', 'Portugal', '', 'gov', 'Educational games for reading and math')
Y('Turing College', 'edu', 'Online technical school for working adults')

C('BrandLovers', 'https://brandlovers.ai/', 'creator', 'Brazil', '', 'br', 'Creator-marketing campaigns across a large influencer network')
C('Blind Creator', 'https://www.blindcreator.com/', 'creator', 'Colombia', '', 'latai', 'End-to-end influencer campaigns')
C('AffiliateBuddy.ai', 'https://affiliatebuddy.ai/', 'creator', 'Singapore', 'Singapore', 'sea', 'Growth tools for affiliate creators')
C('Storika', 'https://www.storika.ai/', 'creator', 'South Korea', '', 'kor', 'Creator-marketing platform')
Y('Lizza', 'creator', 'Manages creator-brand partnerships')
Y('Argil', 'creator', 'Video generation for creators')
C('Phot.AI', 'https://phot.ai/', 'creator', 'India', '', 'in25', 'Automated creative for e-commerce sellers')
C('BannerBoo', 'https://bannerboo.com/ua/', 'creator', 'Ukraine', '', 'ukr', 'Builder for animated and video ads')

Y('nunu.ai', 'games', 'Agents that play and test games')
Y('MagnaPlay', 'games', 'Game localization')
Y('Redbean', 'games', 'Tools to make games and stories with AI')
C('Gamercury', 'https://www.gamercury.com/en/index.html', 'games', 'Singapore', 'Singapore', 'sea', '3D world engine with intelligent characters')
C('Scabo', 'https://scabotoy.com/', 'games', 'Vietnam', '', 'sea', 'Mixed-reality playground equipment for children')
C('Sponix Tech', 'https://sponixtech.com/', 'games', 'MENA', '', 'mena', 'Sports technology for leagues and broadcasters')
C('INKR', 'https://inkr.com/', 'games', 'Vietnam', '', 'sea', 'Comics localization and distribution')
C('Reforged Labs', 'https://reforgedlabs.com/', 'games', 'Vietnam', '', 'sea', 'Generated video ads for games')

C('Soundverse AI', 'http://www.soundverse.ai/', 'music', 'India', '', 'in26', 'Music creation from idea to release')
C('Sound Republica', 'https://www.soundrepublica.com/', 'music', 'South Korea', 'Seoul', 'kor', 'Global music distribution and promotion')
C('Clebrain', 'https://www.clebrain.com/', 'music', 'South Korea', 'Daegu', 'kor', 'Piano learning by audio recognition')
C('Smulie', 'https://smulie.io/', 'music', 'Vietnam', '', 'sea', 'Instrument learning')
C('Fonos', 'https://fonos.vn/', 'music', 'Vietnam', '', 'sea', 'Audiobooks and podcasts')
C('Noice', 'https://www.noice.id/', 'music', 'Indonesia', '', 'sea', 'Local audio and podcast platform')
C('Hudson AI', 'https://hudson-ai.com/', 'music', 'South Korea', 'Daegu', 'kor', 'Speech and dubbing technology for content')
Y('MusicArena', 'music', 'Crowdsourced benchmark for generated music')

C('Muna Africa', 'https://muna.africa/', 'fashion', 'South Africa', '', 'za26', 'Infrastructure for retailers to run resale programs')
Y('Fleek', 'fashion', 'Wholesale marketplace for secondhand clothing')
C('The Originals', 'https://theoriginals.com.ua/', 'fashion', 'Ukraine', '', 'ukr', 'Authenticated secondhand fashion')
C('Traotay', 'https://traotay.vn/', 'fashion', 'Vietnam', '', 'sea', 'Resale of pre-owned fashion')
C('Whering', 'http://www.whering.co.uk', 'fashion', 'United Kingdom', '', 'eur', 'Digital wardrobe and styling app')
C('Acloset', 'https://www.acloset.app/', 'fashion', 'South Korea', 'Seoul', 'kor', 'Digital closet and outfit planning')
C('Styls.ai', 'https://styls.ai/', 'fashion', 'Singapore', 'Singapore', 'sea', 'Design and sales software for fashion companies')
Y('ALT TEX', 'fashion', 'Textiles from food waste')
C('VECA', 'https://veca.app/', 'fashion', 'Vietnam', '', 'sea', 'Marketplace for scrap materials')
C('Duitin', 'https://duitin.id/', 'fashion', 'Indonesia', '', 'sea', 'Household waste collection and recycling')

Y('rex.fit', 'hardware', 'Device that automates nutrition tracking')
Y('ANORIA', 'hardware', 'Wearable that infers emotional state')
Y('sotto', 'hardware', 'Ring you whisper to, which types for you')
C('MyWonder', 'http://www.mywonder.in/', 'hardware', 'India', '', 'in25', 'Physical learning companion for children')
C('Proxgy', 'https://www.proxgy.com/', 'hardware', 'India', '', 'in26', 'IoT hardware and software for operations', 'Series A (per Google)')
Y('Before Health', 'hardware', 'Health wearable')

FIELDS = [
 # key, title, part
 ('construction', 'Construction and the built environment', 'work'),
 ('freight', 'Freight, trucking and fleets', 'work'),
 ('clinics', 'Dental, veterinary and pharmacy practices', 'work'),
 ('insurance', 'Insurance and claims', 'work'),
 ('legal', 'Legal work and courts', 'work'),
 ('accounting', 'Accounting and finance operations', 'work'),
 ('govtech', 'Government and civic technology', 'work'),
 ('devtools', 'Developer tools for agent-written software', 'tools'),
 ('data', 'Data infrastructure', 'tools'),
 ('security', 'Security', 'tools'),
 ('aiinfra', 'Inference and model infrastructure', 'tools'),
 ('languages', 'Local languages, speech and sign', 'tools'),
 ('opensource', 'Open-source companies', 'tools'),
 ('emfin', 'Payments and credit for the underbanked', 'markets'),
 ('retail', 'Informal retail and small merchants', 'markets'),
 ('work', 'Work and hiring', 'markets'),
 ('mobility', 'Mobility and delivery', 'markets'),
 ('proptech', 'Housing and property', 'markets'),
 ('grid', 'Grid software and flexibility', 'energy'),
 ('storage', 'Batteries and storage', 'energy'),
 ('buildings', 'Buildings, heating and cooling', 'energy'),
 ('firm', 'Fusion, fission and offshore power', 'energy'),
 ('cdr', 'Carbon removal', 'energy'),
 ('climsw', 'Carbon accounting and traceability', 'energy'),
 ('weather', 'Weather, wildfire and nature data', 'energy'),
 ('mfg', 'Manufacturing', 'industry'),
 ('robotics', 'Robotics', 'industry'),
 ('materials', 'Materials and chemistry', 'industry'),
 ('minerals', 'Critical minerals and mining', 'industry'),
 ('water', 'Water', 'industry'),
 ('semis', 'Semiconductors and photonics', 'industry'),
 ('quantum', 'Quantum components', 'industry'),
 ('agri', 'Smallholder agriculture', 'land'),
 ('agbio', 'Agricultural inputs, aquaculture and fisheries', 'land'),
 ('food', 'Food service and supply', 'land'),
 ('maritime', 'Maritime and ocean', 'land'),
 ('air', 'Aviation and drones', 'sky'),
 ('space', 'Space', 'sky'),
 ('dual', 'Dual-use and resilience', 'sky'),
 ('biotools', 'Biology tools', 'health'),
 ('dx', 'Diagnostics', 'health'),
 ('devices', 'Medical and assistive devices', 'health'),
 ('care', 'Care delivery and health operations', 'health'),
 ('emhealth', 'Health access in emerging markets', 'health'),
 ('mental', 'Mental and neurological health', 'health'),
 ('longevity', 'Longevity and prevention', 'health'),
 ('edu', 'Learning', 'culture'),
 ('creator', 'Creator and marketing tools', 'culture'),
 ('games', 'Games, comics and play', 'culture'),
 ('music', 'Music and audio', 'culture'),
 ('fashion', 'Fashion, resale and waste', 'culture'),
 ('hardware', 'Consumer hardware', 'culture'),
]

REGION = {
 'United States': 'North America', 'Canada': 'North America',
 'Brazil': 'Latin America', 'Mexico': 'Latin America', 'Chile': 'Latin America', 'Colombia': 'Latin America', 'Argentina': 'Latin America', 'Peru': 'Latin America',
 'Nigeria': 'Africa', 'Kenya': 'Africa', 'South Africa': 'Africa', 'Ghana': 'Africa', 'Rwanda': 'Africa', 'Senegal': 'Africa', 'Uganda': 'Africa', 'Tanzania': 'Africa', 'Ethiopia': 'Africa', "Côte d'Ivoire": 'Africa', 'Morocco': 'Africa', 'Egypt': 'Africa', 'Democratic Republic of the Congo': 'Africa', 'DR Congo': 'Africa',
 'Saudi Arabia': 'Middle East', 'United Arab Emirates': 'Middle East', 'Israel': 'Middle East', 'Türkiye': 'Middle East', 'Turkey': 'Middle East', 'MENA': 'Middle East',
 'India': 'South Asia', 'Pakistan': 'South Asia',
 'Singapore': 'Southeast Asia', 'Indonesia': 'Southeast Asia', 'Vietnam': 'Southeast Asia', 'Philippines': 'Southeast Asia', 'Malaysia': 'Southeast Asia', 'Thailand': 'Southeast Asia',
 'Japan': 'East Asia', 'South Korea': 'East Asia', 'China': 'East Asia', 'Taiwan': 'East Asia', 'Hong Kong': 'East Asia',
 'Remote': 'Remote', 'Australia': 'Oceania', 'New Zealand': 'Oceania',
 'United Kingdom': 'Western Europe', 'Ireland': 'Western Europe', 'France': 'Western Europe', 'Germany': 'Western Europe', 'Netherlands': 'Western Europe', 'Belgium': 'Western Europe', 'Switzerland': 'Western Europe', 'Austria': 'Western Europe', 'Spain': 'Western Europe', 'Portugal': 'Western Europe', 'Italy': 'Western Europe', 'Malta': 'Western Europe',
 'Denmark': 'Nordics and Baltics', 'Sweden': 'Nordics and Baltics', 'Norway': 'Nordics and Baltics', 'Finland': 'Nordics and Baltics', 'Iceland': 'Nordics and Baltics', 'Estonia': 'Nordics and Baltics', 'Lithuania': 'Nordics and Baltics', 'Latvia': 'Nordics and Baltics',
 'Poland': 'Central and Eastern Europe', 'Czechia': 'Central and Eastern Europe', 'Romania': 'Central and Eastern Europe', 'Bulgaria': 'Central and Eastern Europe', 'Croatia': 'Central and Eastern Europe', 'Serbia': 'Central and Eastern Europe', 'Slovenia': 'Central and Eastern Europe', 'Ukraine': 'Central and Eastern Europe', 'Slovakia': 'Central and Eastern Europe',
}

# Website corrections after verification (redirects, moved pages) and companies dropped because their site
# could not be confirmed on December 17, 2026 (no 200 response, a bot wall, or a redirect to an unrelated site).
FIX = {'Darwin AI': 'https://getdarwin.ai/', 'BusMap': 'https://busmap.vn/', 'Pylon': 'https://pylonump.com/', 'Kara': 'https://www.karalabs.ai/',
       'GuardionAI': 'https://guardion.ai/', 'Infinity Health Africa': 'https://infinityhealth.africa/', 'SenseNet': 'https://sensenet.ai/',
       'Freterium': 'https://freterium.ai/', 'Inspira': 'https://www.inspire-se.co/', 'Pravāh': 'https://www.pravah.com/'}
DROP = {'Salient': 'no response', 'MASH Makes': 'no response', 'Smartel Agri Tech': 'no response', 'Rider': 'no response',
        'AirCity': 'no response', 'Bluebook': 'site not found (404)', 'BABLE Smart Cities': 'bot wall (403)', 'BrandLovers': 'bot wall (403)',
        'The Originals': 'bot wall (403)', 'AffiliateBuddy.ai': 'server error (503)', 'CROWDE': 'redirects to an unrelated site',
        'Mindtera': 'redirects to an unrelated site', 'OpenBabylon': 'redirects to a differently named company',
        'TOLBI': 'parked domain', 'Miggos': 'parked domain', 'MagnaPlay': 'parked domain'}

# Selected by NATO DIANA but dropped because their sites did not say what they currently do.
UNCONFIRMED = ['TACTIQL', 'BruhnBruhn Innovation', 'Cohesys']

def batch_short(b):
    m = re.match(r'(Winter|Summer|Spring|Fall) (\d{4})', b or '')
    return f"{m.group(1)[0]}{m.group(2)[2:]}" if m else b

def resolve():
    yc = json.load(open(f'{HERE}/demo68_cache/yc_all.json'))
    byname = {}
    for c in yc: byname.setdefault(c['name'], []).append(c)
    out = []
    for r in R:
        r = dict(r)
        if r['yc']:
            cs = byname.get(r['yc'])
            if not cs: raise SystemExit(f'YC name not found: {r["yc"]}')
            if r.get('ycbatch'): cs = [c for c in cs if c['batch'] == r['ycbatch']]
            c = cs[0]
            loc = (c.get('all_locations') or '').split(';')[0].strip()
            parts = [p.strip() for p in loc.split(',')]
            country = parts[-1] if parts and parts[-1] else ''
            country = {'USA': 'United States', 'Congo, The Democratic Republic of the': 'DR Congo'}.get(country, country)
            if country.startswith('Democratic'): country = 'DR Congo'
            r.update(name=c['name'].replace(', Inc.', '').replace(' Pte Ltd', ''), url=(c.get('website') or '').split('?')[0],
                     country=country or 'Remote', city=parts[0] if len(parts) > 1 and len(parts[0]) > 3 else '',
                     stage=f"YC {batch_short(c['batch'])}, {c['stage'].lower()}", src_url=c['url'], src_label='YC directory',
                     team=c.get('team_size'), batch=c['batch'], status=c['status'])
        else:
            lab, u, yr = S[r['src']]
            r.update(src_url=u, src_label=lab, stage=r['stage'] or (f'{lab} ({yr})' if yr[0].isdigit() else lab), team=None, batch=None, status=None)
        if r['name'] in DROP or (r['yc'] or '') in DROP: continue
        r['url'] = FIX.get(r['name'], r['url'])
        r['region'] = REGION.get(r['country'], 'Other')
        out.append(r)
    return out

if __name__ == '__main__':
    rows = resolve()
    print(len(rows), 'companies;', len({r['field'] for r in rows}), 'fields')
    import collections
    print(collections.Counter(r['region'] for r in rows).most_common())
    miss = [r['name'] for r in rows if r['region'] == 'Other']
    print('no region:', miss)
    names = collections.Counter(r['name'] for r in rows); print('dupes:', [n for n, k in names.items() if k > 1])
