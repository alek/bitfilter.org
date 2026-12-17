# Merge several runs of scripts/demo39.py into scripts/demo39_out.json, keeping the best (least disturbed)
# GPU measurement per kernel and recording the spread. The machine is a shared desktop: other applications
# use the GPU, so single runs vary.  Usage: python3 scripts/demo39_merge.py run1.json run2.json run3.json
import json, sys, os
R = [json.load(open(p)) for p in sys.argv[1:]]
O = json.loads(json.dumps(R[0])); O['runs'] = len(R); spread = {}
def best(path, key, hi=True):
    vals = []
    for r in R:
        x = r
        for p in path: x = x[p]
        vals.append(x[key] if key else x)
    return (max if hi else min)(vals), min(vals), max(vals)
for k in O['coalesce']:
    O['coalesce'][k], lo, hi = best(['coalesce'], k); spread[f'coalesce {k}'] = (lo, hi)
for k in O['vector']:
    O['vector'][k], lo, hi = best(['vector'], k); spread[f'vector {k}'] = (lo, hi)
for k in O['reduce']:
    i = min(range(len(R)), key=lambda j: R[j]['reduce'][k]['ms']); O['reduce'][k] = R[i]['reduce'][k]
    spread[f'reduce {k} ms'] = (min(r['reduce'][k]['ms'] for r in R), max(r['reduce'][k]['ms'] for r in R))
for k in O['matmul']['rows']:
    i = max(range(len(R)), key=lambda j: R[j]['matmul']['rows'][k]['gflops']); O['matmul']['rows'][k] = R[i]['matmul']['rows'][k]
    spread[f'matmul {k}'] = (min(r['matmul']['rows'][k]['gflops'] for r in R), max(r['matmul']['rows'][k]['gflops'] for r in R))
for k in O['transpose']:
    i = max(range(len(R)), key=lambda j: R[j]['transpose'][k]['gbs']); O['transpose'][k] = R[i]['transpose'][k]
    spread[f'transpose {k}'] = (min(r['transpose'][k]['gbs'] for r in R), max(r['transpose'][k]['gbs'] for r in R))
uf = min(r['fusion']['unfused_ms'] for r in R); f = min(r['fusion']['fused_ms'] for r in R)
O['fusion'].update(unfused_ms=uf, fused_ms=f, speedup=uf / f)
spread['fusion speedup'] = (min(r['fusion']['speedup'] for r in R), max(r['fusion']['speedup'] for r in R))
O['launch']['per_launch_us'] = min(r['launch']['per_launch_us'] for r in R)
O['spread'] = spread
json.dump(O, open(os.path.join(os.path.dirname(os.path.abspath(__file__)), 'demo39_out.json'), 'w'), indent=1)
for k, v in spread.items(): print(f'{k:<45} {v[0]:9.2f} .. {v[1]:9.2f}')
