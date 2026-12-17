# Experiments for article 1.09 (CPUs for AI), run on an Apple M4 (4 performance + 6 efficiency cores, 24 GB).
#   A. bandwidth and matrix-vector kernels at fp32/fp16/int8/int4 (cpu25bench.c, NEON + SDOT, 1..10 threads)
#   B. matrix times batch of vectors through Accelerate (which uses the M4's matrix unit): throughput vs batch size
#   C. a 9.7B model (Q4_K_M) through Ollama: prefill and decode speed on CPU threads vs the GPU
# Writes scripts/cpu_data.json. Takes about ten minutes.
import json, os, subprocess, sys, time, urllib.request
import numpy as np
HERE = os.path.dirname(os.path.abspath(__file__))
S = '/private/tmp/claude-501/-Users-alek-apps-bitfilter-zine/a2792fa4-57e1-4754-8710-9ae4565caaa5/scratchpad/cpu25'
t0 = time.time()
ONLY_C = len(sys.argv) > 1 and sys.argv[1] == 'C'
if ONLY_C: OLD = json.load(open(f'{HERE}/cpu_data.json'))
if not ONLY_C:
  subprocess.run(['clang', '-O3', '-ffast-math', '-mcpu=native', '-o', f'{S}/cpu25bench', f'{HERE}/cpu25bench.c', '-lpthread'], check=True, capture_output=True)
  A = json.loads(subprocess.run([f'{S}/cpu25bench'], check=True, capture_output=True, text=True).stdout)
  print('A done', round(time.time() - t0))

if ONLY_C:
    A, Bres = OLD['A'], OLD['B']
else:
    # B: W (8192 x 8192 fp32, 256 MB) times X (8192 x b).
    n = 8192; rng = np.random.default_rng(25)
    W = rng.standard_normal((n, n), dtype=np.float32)
    Bres = []
    for b in [1, 2, 4, 8, 16, 32, 64, 128, 256, 512, 1024, 2048]:
        X = rng.standard_normal((n, b), dtype=np.float32)
        W @ X
        best = 1e9
        for _ in range(5 if b < 512 else 3):
            t = time.perf_counter(); W @ X; best = min(best, time.perf_counter() - t)
        Bres.append({'batch': b, 'ms': best * 1e3, 'GFLOPs': 2 * n * n * b / best / 1e9, 'ms_per_vector': best * 1e3 / b})
        print(Bres[-1])
    print('B done', round(time.time() - t0))

# C: Ollama, 9.7B parameters at Q4_K_M. Same prompt, greedy, 96 new tokens, thinking off.
PROMPT = ' '.join(['The history of computing is a history of memory: every generation of machines has been limited less by how fast it can calculate than by how fast it can move data.'] * 12) + ' Summarise this in one paragraph.'
CALLS = [0]
def gen(opts):
    CALLS[0] += 1
    body = json.dumps({'model': 'qwen3.5:9b', 'prompt': f'Request {CALLS[0]} of {time.time()}. ' + PROMPT, 'stream': False, 'think': False, 'keep_alive': '5m',
                       'options': {'temperature': 0, 'seed': 25, 'num_predict': 96, **opts}}).encode()
    r = json.load(urllib.request.urlopen(urllib.request.Request('http://127.0.0.1:11434/api/generate', body, {'Content-Type': 'application/json'}), timeout=900))
    return {'prompt_tokens': r['prompt_eval_count'], 'prefill_tps': r['prompt_eval_count'] / r['prompt_eval_duration'] * 1e9,
            'gen_tokens': r['eval_count'], 'decode_tps': r['eval_count'] / r['eval_duration'] * 1e9}
Cres = []
for label, opts in [('gpu', {})] + [(f'cpu{t}', {'num_gpu': 0, 'num_thread': t}) for t in (1, 2, 4, 6, 10)]:
    gen({**opts, 'num_predict': 4})  # load the model with these settings
    runs = [gen(opts) for _ in range(2)]
    Cres.append({'setting': label, 'runs': runs, 'prefill_tps': sum(r['prefill_tps'] for r in runs) / 2, 'decode_tps': sum(r['decode_tps'] for r in runs) / 2}); print(label, [(round(r['prefill_tps'], 1), round(r['decode_tps'], 2), r['prompt_tokens'], r['gen_tokens']) for r in runs], flush=True)
print('C done', round(time.time() - t0))
json.dump({'machine': 'Apple M4, 4P+6E cores, 24 GB', 'A': A, 'B': Bres, 'C': Cres, 'seconds': time.time() - t0},
          open(f'{HERE}/cpu_data.json', 'w'), indent=1)
