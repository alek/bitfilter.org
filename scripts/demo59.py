# Demonstrations for article 4.11 (the startup landscape in 2026): an econometric look at venture capital flows.
# Data (all public, transcribed or downloaded December 15, 2026; see scripts/demo59_data/):
#   kpmg_venture_pulse_q3_2026.csv  quarterly deal value, 2020Q1-2026Q3, from the data labels of KPMG Venture Pulse Q3'26
#                                   (data provided by PitchBook, October 14, 2026): global, regions, 16 countries, corporate-VC
#                                   participation, unicorn rounds, exit value. $B; series published in $M were divided by 1,000.
#   kpmg_first_time_annual.json     first-time financings, annual 2020-2026 YTD (same report).
#   FEDFUNDS.csv, NASDAQCOM.csv, DGS10.csv  FRED public CSVs (fredgraph.csv, no key).
#   PITCHBOOK_US_ANNUAL below       US deal value and count 2016-2026 YTD, PitchBook-NVCA Venture Monitor Q3 2026, p. 9.
# SEC Form D bulk data were the first choice but sec.gov returned 403 to a request without contact details, so they are not used.
# Run: python3 scripts/demo59.py  (a few seconds). Output: scripts/demo59_out.json
import json, os, math
import numpy as np, pandas as pd
import statsmodels.api as sm

HERE = os.path.dirname(os.path.abspath(__file__)); DD = f'{HERE}/demo59_data'
d = pd.read_csv(f'{DD}/kpmg_venture_pulse_q3_2026.csv', index_col=0)
Q = list(d.index); T = len(Q)
out = {'quarters': Q}

# FRED: quarterly averages of the Fed funds rate and 10-year yield, quarter-end Nasdaq Composite.
def fred(name):
    s = pd.read_csv(f'{DD}/{name}.csv', na_values='.'); s.columns = ['date', 'v']
    s['date'] = pd.to_datetime(s['date']); s = s.dropna().set_index('date')['v']
    return s
ff = fred('FEDFUNDS').resample('QE').mean(); dg = fred('DGS10').resample('QE').mean(); nq = fred('NASDAQCOM').resample('QE').last()
def qlab(ix): return [f'{t.year}Q{(t.month - 1) // 3 + 1}' for t in ix]
ff.index = qlab(ff.index); dg.index = qlab(dg.index); nq.index = qlab(nq.index)
M = pd.DataFrame({'ff': ff, 'dgs10': dg, 'nasdaq': nq}).loc[[q for q in Q]]

y = np.log(d['global'].values); t = np.arange(T)

# 1. Trend and structural breaks in log global deal value.
def ols(Y, X):
    return sm.OLS(Y, sm.add_constant(X)).fit()
def chow(k):  # break in level and slope at index k
    X0 = np.column_stack([t]); r0 = ols(y, X0)
    post = (t >= k).astype(float)
    r1 = ols(y, np.column_stack([t, post, post * (t - k)]))
    q = 2; F = ((r0.ssr - r1.ssr) / q) / (r1.ssr / (T - 4))
    return F, r1
breaks = {}
for lab in ('2022Q2', '2023Q1', '2024Q4'):
    F, r1 = chow(Q.index(lab))
    breaks[lab] = {'F': round(F, 2), 'level_shift': round(r1.params[2], 3), 'slope_change_per_q': round(r1.params[3], 4)}
# sup-F search with 15% trimming (Andrews 1993); 5% critical value for 2 restrictions is about 11.8.
lo, hi = int(0.15 * T), int(0.85 * T)
sup = max(((chow(k)[0], Q[k]) for k in range(lo, hi + 1)))
out['breaks'] = {'chow': breaks, 'supF': round(sup[0], 2), 'supF_date': sup[1], 'andrews_cv5': 11.79, 'trim': [Q[lo], Q[hi]]}

# Piecewise growth rates (annualized) by regime.
def gr(a, b, s='global'):
    ia, ib = Q.index(a), Q.index(b); v = np.log(d[s].values[ia:ib + 1]); tt = np.arange(len(v))
    return round((math.exp(4 * np.polyfit(tt, v, 1)[0]) - 1) * 100, 1)
out['regime_growth'] = {s: {'2020Q1-2021Q4': gr('2020Q1', '2021Q4', s), '2022Q1-2023Q4': gr('2022Q1', '2023Q4', s),
                            '2024Q1-2026Q3': gr('2024Q1', '2026Q3', s)} for s in ('global', 'us', 'europe', 'asia', 'china')}

# 2. Rates and the Nasdaq: quarterly log change of global deal value on the change in the Fed funds rate and the Nasdaq log return,
# with Newey-West (HAC, 2 lags) standard errors. Two samples: all quarters, and excluding 2025Q4-2026Q3 (the frontier-lab rounds).
dl = np.diff(y); dff = np.diff(M['ff'].values); rn = np.diff(np.log(M['nasdaq'].values)); ddg = np.diff(M['dgs10'].values)
def hac(Y, X, names):
    r = sm.OLS(Y, sm.add_constant(X)).fit(cov_type='HAC', cov_kwds={'maxlags': 2})
    return {'n': int(r.nobs), 'r2': round(r.rsquared, 3), **{n: {'b': round(r.params[i + 1], 3), 'se': round(r.bse[i + 1], 3), 'p': round(r.pvalues[i + 1], 3)} for i, n in enumerate(names)}}
X = np.column_stack([dff, rn])
cut = Q.index('2025Q3')  # last quarter kept in the restricted sample is 2025Q3
out['macro'] = {'all': hac(dl, X, ['d_fedfunds', 'nasdaq_return']), 'to_2025Q3': hac(dl[:cut], X[:cut], ['d_fedfunds', 'nasdaq_return'])}
# Levels: log global value on the Fed funds rate and log Nasdaq, 2020Q1-2025Q3 (a descriptive, non-causal association).
Xl = np.column_stack([M['ff'].values, np.log(M['nasdaq'].values)])
r = sm.OLS(y[:cut + 1], sm.add_constant(Xl[:cut + 1])).fit(cov_type='HAC', cov_kwds={'maxlags': 2})
out['macro']['levels_to_2025Q3'] = {'n': int(r.nobs), 'r2': round(r.rsquared, 3), 'fedfunds': {'b': round(r.params[1], 3), 'se': round(r.bse[1], 3)}, 'log_nasdaq': {'b': round(r.params[2], 3), 'se': round(r.bse[2], 3)}}
# Correlation of the Nasdaq return with the growth in deal value, by sample.
out['macro']['corr_all'] = round(float(np.corrcoef(dl, rn)[0, 1]), 3); out['macro']['corr_to_2025Q3'] = round(float(np.corrcoef(dl[:cut], rn[:cut])[0, 1]), 3)

# 3. A two-way fixed-effects decomposition of 16 country series: log value = country effect + quarter effect + residual.
C = ['us', 'canada', 'mexico', 'brazil', 'uk', 'ireland', 'germany', 'austria', 'spain', 'france', 'nordics', 'israel', 'india', 'china', 'japan', 'australia']
L = np.log(d[C].clip(lower=0.01))
within = L - L.mean(0)  # remove country means
time_fx = within.mean(1)  # common quarter effects
resid = within.sub(time_fx, axis=0)
share_common = 1 - (resid ** 2).values.sum() / (within ** 2).values.sum()
out['panel'] = {'countries': C, 'share_of_within_variance_common_factor': round(float(share_common), 3),
                'quarter_effects': [round(float(v), 3) for v in time_fx],
                'us_residual': [round(float(v), 3) for v in resid['us']], 'china_residual': [round(float(v), 3) for v in resid['china']],
                'uk_residual': [round(float(v), 3) for v in resid['uk']], 'india_residual': [round(float(v), 3) for v in resid['india']]}
# Country residual means by regime (positive = the country did better than the common factor).
def rmean(c, a, b): return round(float(resid[c].loc[a:b].mean()), 3)
out['panel']['residual_means'] = {c: {'2020-21': rmean(c, '2020Q1', '2021Q4'), '2022-23': rmean(c, '2022Q1', '2023Q4'), '2024-26': rmean(c, '2024Q1', '2026Q3')} for c in C}
# Pairwise correlation of quarterly log growth: US with others.
G = np.log(d[C].clip(lower=0.01)).diff().dropna()
out['panel']['growth_corr_with_us'] = {c: round(float(G['us'].corr(G[c])), 2) for c in C if c != 'us'}

# 4. Concentration across countries: US share of global and a Herfindahl index over the 16 countries plus "rest of world".
row = d[C].copy(); row['rest'] = (d['global'] - d[C].sum(1)).clip(lower=0)
sh = row.div(row.sum(1), axis=0)
out['concentration'] = {'us_share_of_global': [round(float(v), 3) for v in d['us'] / d['global']],
                        'china_share_of_global': [round(float(v), 3) for v in d['china'] / d['global']],
                        'europe_share_of_global': [round(float(v), 3) for v in d['europe'] / d['global']],
                        'hhi': [round(float(v), 3) for v in (sh ** 2).sum(1)]}

# 5. Mega-rounds and corporate money: unicorn rounds and corporate-VC-participating rounds as shares of deal value.
out['shares'] = {'unicorn_rounds_share_global': [round(float(v), 3) for v in d['global_unicorn_rounds'] / d['global']],
                 'cvc_share_global': [round(float(v), 3) for v in d['global_cvc'] / d['global']],
                 'cvc_share_us': [round(float(v), 3) for v in d['us_cvc'] / d['us']]}
# Deal value outside unicorn rounds (a rough "ex-mega-round" series).
exm = d['global'] - d['global_unicorn_rounds']
out['ex_unicorn_global'] = [round(float(v), 1) for v in exm]
out['ex_unicorn_growth'] = {'2024Q1-2026Q3': gr2 if (gr2 := round((math.exp(4 * np.polyfit(np.arange(11), np.log(exm.loc['2024Q1':'2026Q3'].values), 1)[0]) - 1) * 100, 1)) else None}
# US 2026 deal value excluding venture-growth rounds (PitchBook-NVCA Q3 2026: venture growth $196.9B, $84.3B, $29.7B in Q1-Q3).
VG = {'2026Q1': 196.9, '2026Q2': 84.3, '2026Q3': 29.7}
out['us_ex_venture_growth_2026'] = {q: round(float(d.loc[q, 'us']) - v, 1) for q, v in VG.items()}
out['us_2024_25_mean'] = round(float(d.loc['2024Q1':'2025Q4', 'us'].mean()), 1)

# 6. Liquidity: exits against investment. Cumulative global exit value minus cumulative deal value, and the US ratio by year.
cum_gap = (d['global_exit_value'].cumsum() - d['global'].cumsum())
out['liquidity'] = {'global_exit_value': [round(float(v), 1) for v in d['global_exit_value']],
                    'us_exit_value': [round(float(v), 1) for v in d['us_exit_value']],
                    'global_cum_exit_minus_invest': [round(float(v), 1) for v in cum_gap]}
yrs = {}
for yv in range(2020, 2027):
    qs = [q for q in Q if q.startswith(str(yv))]
    yrs[yv] = {'invest': round(float(d.loc[qs, 'global'].sum()), 1), 'exit': round(float(d.loc[qs, 'global_exit_value'].sum()), 1),
               'us_invest': round(float(d.loc[qs, 'us'].sum()), 1), 'us_exit': round(float(d.loc[qs, 'us_exit_value'].sum()), 1)}
out['by_year'] = yrs

# 7. The US annual series (PitchBook): average deal size and the divergence of dollars and deals.
PITCHBOOK_US_ANNUAL = {2016: (83.8, 11360), 2017: (93.9, 12143), 2018: (150.6, 12959), 2019: (156.2, 14027), 2020: (177.2, 14246),
                       2021: (357.9, 19706), 2022: (236.7, 18320), 2023: (166.0, 15514), 2024: (215.3, 15471), 2025: (319.7, 15866), 2026: (515.8, 14199)}
ann = {k: {'value': v, 'count': c, 'avg_m': round(v * 1000 / c, 1)} for k, (v, c) in PITCHBOOK_US_ANNUAL.items()}
v16, c16 = PITCHBOOK_US_ANNUAL[2016]; v25, c25 = PITCHBOOK_US_ANNUAL[2025]
out['us_annual'] = {'rows': ann, 'value_cagr_2016_25': round(((v25 / v16) ** (1 / 9) - 1) * 100, 1), 'count_cagr_2016_25': round(((c25 / c16) ** (1 / 9) - 1) * 100, 1)}
# 2026 annualized count (three quarters) to compare with 2025.
out['us_annual']['count_2026_annualized'] = round(14199 * 4 / 3)
# Log-log elasticity of value to count across years (how much of the growth is dollars per deal).
lv = np.log([v for v, c in PITCHBOOK_US_ANNUAL.values()])[:-1]; lc = np.log([c for v, c in PITCHBOOK_US_ANNUAL.values()])[:-1]
r = sm.OLS(lv, sm.add_constant(lc)).fit()
out['us_annual']['elasticity_value_on_count_2016_25'] = {'b': round(r.params[1], 2), 'se': round(r.bse[1], 2), 'r2': round(r.rsquared, 2)}

# 8. The power law at the top: rank-size regression on the 15 most valuable VC-backed companies listed in the PitchBook-NVCA
# Venture Monitor Q3 2026 (most recent estimated valuations, $B). log(value) = a - (1/alpha) log(rank).
TOP15 = [('Anthropic', 1187.7), ('OpenAI', 1018.0), ('Databricks', 198.2), ('Waymo', 141.0), ('Figure', 91.8), ('Safe Superintelligence', 71.9),
         ('Anduril Industries', 70.4), ('Ripple', 54.5), ('Ramp', 50.6), ('Cognition', 49.3), ('Prometheus', 49.3), ('Reflection AI', 41.9),
         ('VAST Data', 40.0), ('Scale AI', 39.0), ('Crusoe', 32.0)]
# Gabaix and Ibragimov (2011): regress on log(rank - 1/2) to reduce the small-sample bias of rank-size regressions.
vals = np.array([v for _, v in TOP15]); rk = np.arange(1, 16) - 0.5
r = sm.OLS(np.log(vals), sm.add_constant(np.log(rk))).fit()
r3 = sm.OLS(np.log(vals[2:]), sm.add_constant(np.log(np.arange(1, 14) - 0.5))).fit()
out['rank_size'] = {'slope_all15': round(r.params[1], 2), 'se': round(r.bse[1], 2), 'r2': round(r.rsquared, 2),
                    'slope_ranks3_15': round(r3.params[1], 2), 'se3': round(r3.bse[1], 2), 'top2_share_of_15': round(float(vals[:2].sum() / vals.sum()), 3),
                    'top15_total': round(float(vals.sum()), 1)}

# 9. Entry outside venture: Census Business Formation Statistics via FRED (business applications, seasonally adjusted, monthly):
# all applications and high-propensity applications (those likely to become employers).
ba = fred('BABATOTALSAUS'); hba = fred('BAHBATOTALSAUS')
def yr(s, y): x = s[str(y)]; return round(float(x.mean()), 0)
out['business_formation'] = {'all_monthly_mean': {y: yr(ba, y) for y in range(2017, 2027)}, 'high_propensity_monthly_mean': {y: yr(hba, y) for y in range(2017, 2027)},
                             'hp_share': {y: round(float(hba[str(y)].mean() / ba[str(y)].mean()), 3) for y in range(2017, 2027)},
                             'last': str(ba.index[-1].date())}
out['first_time_annual'] =json.load(open(f'{DD}/kpmg_first_time_annual.json'))
out['macro_levels'] = {'fedfunds': [round(float(v), 2) for v in M['ff']], 'nasdaq': [round(float(v), 0) for v in M['nasdaq']]}
json.dump(out, open(f'{HERE}/demo59_out.json', 'w'), indent=1)
print(json.dumps({k: out[k] for k in ('breaks', 'regime_growth', 'macro', 'us_ex_venture_growth_2026', 'us_2024_25_mean', 'rank_size', 'ex_unicorn_growth')}, indent=1))
print('common factor share', out['panel']['share_of_within_variance_common_factor'])
print('residual means', json.dumps(out['panel']['residual_means']))
print('corr with US', out['panel']['growth_corr_with_us'])
print('US share', out['concentration']['us_share_of_global'])
print('HHI', out['concentration']['hhi'])
print('unicorn share', out['shares']['unicorn_rounds_share_global'])
print('cvc share', out['shares']['cvc_share_global'])
print('ex unicorn', out['ex_unicorn_global'])
print('by year', json.dumps(out['by_year']))
print('cum gap', out['liquidity']['global_cum_exit_minus_invest'][-1])
print('us annual', json.dumps(out['us_annual']))
