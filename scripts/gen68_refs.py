# References, data and table helpers for article 5.08, run from gen68.py via exec().
import demo68_companies as DB
ROWS = DB.resolve()
V = json.load(open(f'{ROOT}/scripts/demo68_verify.json'))
M = D['map']; SER = D['series']
def pc(x): return f'{100 * x:.0f}%'
def sy(y, k): return SER[str(y)][k]

TITLE = 'The startup long tail in 2026: a global map of fifty-two fields, from construction software and smallholder credit to diamond semiconductors and carbon removal'
SUBTITLE = 'Early and mid-stage companies that are not in the news, found through accelerator cohorts, government programs, prizes and the public YC directory, with what each field is attacking, why now and how it can fail'
DESC = 'Article 5.08 of bitfilter: a map of 436 lesser-known startups in 52 fields and 63 countries, each with a verified website and an independent source, plus an analysis of the public YC directory from 2010 to 2026 and the research on accelerators, small firms, survival and the geography of entrepreneurship.'

# Other bitfilter articles
BF_STARTUP = '/issues/4/articles/11/'; BF_NYC = '/issues/4/articles/05/'; BF_MARKET = '/issues/4/articles/08/'
BF_INFRA = '/issues/1/articles/12/'; BF_ACCEL = '/issues/5/articles/06/'; BF_SRE = '/issues/5/articles/05/'

# Research (DOIs checked against Crossref, December 17, 2026)
KERR_EXP = '10.1257/jep.28.3.25'; GOMPERS_VC = '10.1016/j.jfineco.2019.06.011'; HALL_W = '10.1257/aer.100.3.1163'
EWENS = '10.1016/j.jfineco.2018.03.001'; MVJ = '10.1257/00028280260344452'; HJM = '10.1162/REST_a_00288'
HAMILTON = '10.1086/262131'; KLS_ANGEL = '10.1093/rfs/hhr098'; COHEN_DESIGN = '10.1016/j.respol.2019.04.003'
HALLEN = '10.1287/orsc.2019.1304'; GUL = '10.1093/rfs/hhx103'; YU = '10.1287/mnsc.2018.3256'
CHEN_GEO = '10.1016/j.jue.2009.09.013'; LERNER_NANDA = '10.1257/jep.34.3.237'; HOWELL = '10.1257/aer.20150808'
GUZMAN = '10.1257/pol.20170498'; AZOULAY = '10.1257/aeri.20180582'; HURST = '10.1353/eca.2011.0017'

# Data sources
YC_OSS = 'https://github.com/yc-oss/api'; YC_JSON = 'https://yc-oss.github.io/api/companies/all.json'; YC_DIR = 'https://www.ycombinator.com/companies'
SG_SERBIA = 'https://startupgenome.com/report/the-global-startup-ecosystem-report-2026/serbia-s-startup-ecosystem-is-ready-to-scale-together'
REC_SERBIA = 'https://www.therecursive.com/biggest-funding-rounds-serbia-h1-2026/'
PREPIA_327 = 'https://www.therecursive.com/serbian-edtech-prepia-raises-eur3-27m-to-expand-its-ai-tutor-for-us-professional-exams/'
SRC = {k: v[1] for k, v in DB.S.items()}
FT = dict((k, t) for k, t, _ in DB.FIELDS)

def where(r):
    c = r['country']; city = r['city']
    if c == 'MENA': c = 'MENA or Türkiye'
    return f'{city}, {c}' if city else c
def company_rows(keys):
    out = []
    for k in keys:
        out.append([f'<strong>{FT[k]}</strong>', '', '', ''])
        for r in sorted((r for r in ROWS if r['field'] == k), key=lambda r: r['name'].lower()):
            out.append([a(r['name'], r['url']), where(r), a(r['stage'], r['src_url']), r['what'] + '.'])
    return out
def companies(title, keys, note=''):
    table(title, ['Company', 'Where', 'Stage or program, with source', 'What it does'], company_rows(keys), note)
def n(k): return sum(1 for r in ROWS if r['field'] == k)
def count_part(p): return sum(1 for r in ROWS if dict((k, q) for k, _, q in DB.FIELDS)[r['field']] == p)
