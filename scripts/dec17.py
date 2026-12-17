# Decision experiment for article 1.01: python3 scripts/dec17.py
# Small open models make yes/no decisions (BoolQ) and four-way choices (ARC-Challenge). We measure accuracy,
# calibration of the probabilities read off the next token, verbalized confidence, sensitivity to the prompt
# wording, and sensitivity to option order. Hard deadline: results are saved after every block, and the run
# stops starting new blocks after DEADLINE seconds. Writes scripts/dec_data.json.
import json, os, re, time, math, random
os.environ.setdefault("USE_TF", "0"); os.environ.setdefault("TRANSFORMERS_NO_TF", "1"); os.environ.setdefault("HF_HUB_DISABLE_TELEMETRY", "1")
import numpy as np, pandas as pd, torch
from huggingface_hub import hf_hub_download
from transformers import AutoTokenizer, AutoModelForCausalLM
from sklearn.metrics import roc_auc_score

T0 = time.time(); DEADLINE = float(os.environ.get('DEADLINE', 45 * 60))
HERE = os.path.dirname(os.path.abspath(__file__)); OUT = os.path.join(HERE, 'dec_data.json')
MODELS = os.environ.get('MODELS', 'Qwen/Qwen2.5-0.5B,Qwen/Qwen2.5-0.5B-Instruct,Qwen/Qwen2.5-1.5B-Instruct').split(',')
NB, NA = int(os.environ.get('NB', 400)), int(os.environ.get('NA', 300))
dev = 'mps' if torch.backends.mps.is_available() else 'cpu'
random.seed(17)

bq = pd.read_parquet(hf_hub_download('google/boolq', 'data/validation-00000-of-00001.parquet', repo_type='dataset'))
bq = bq[bq.passage.str.len() < 900].sample(n=NB, random_state=17).reset_index(drop=True)
arc = pd.read_parquet(hf_hub_download('allenai/ai2_arc', 'ARC-Challenge/test-00000-of-00001.parquet', repo_type='dataset'))
arc = arc[arc.choices.apply(lambda c: len(c['text']) == 4)].sample(n=NA, random_state=17).reset_index(drop=True)

BQT = [
 lambda p, q: f"Passage: {p}\nQuestion: {q}?\nAnswer yes or no.",
 lambda p, q: f"{p}\n\nBased on the text above, is it true that {q}? Reply Yes or No.",
 lambda p, q: f"Read the text and answer the question with a single word, yes or no.\nText: {p}\nQ: {q}?"]
VERB = lambda p, q: f"Passage: {p}\nQuestion: {q}?\nAnswer yes or no, then say how confident you are that your answer is correct, from 0 to 100. Use exactly this format:\nAnswer: <yes or no>\nConfidence: <number>"

def ece(conf, correct, bins=10):
    conf, correct = np.asarray(conf), np.asarray(correct, float); e = 0; rows = []
    for b in range(bins):
        lo, hi = b / bins, (b + 1) / bins
        m = (conf > lo) & (conf <= hi) if b else (conf >= lo) & (conf <= hi)
        if m.sum():
            e += m.mean() * abs(conf[m].mean() - correct[m].mean()); rows.append([b, int(m.sum()), float(conf[m].mean()), float(correct[m].mean())])
    return float(e), rows

def binmetrics(p_yes, gold):
    p, g = np.asarray(p_yes), np.asarray(gold, int)
    pred = (p >= .5).astype(int); conf = np.where(pred == 1, p, 1 - p); corr = (pred == g)
    e, rows = ece(conf, corr)
    return {'acc': float(corr.mean()), 'ece': e, 'brier': float(((p - g) ** 2).mean()), 'auroc': float(roc_auc_score(g, p)),
            'mean_conf': float(conf.mean()), 'yes_rate': float(pred.mean()), 'bins': rows}

data = json.load(open(OUT)) if os.path.exists(OUT) else {'models': {}}
data['n'] = {'boolq': NB, 'arc': NA}; data['gold_yes_rate'] = float(bq.answer.mean())
save = lambda: json.dump(data, open(OUT, 'w'), indent=1)
late = lambda: time.time() - T0 > DEADLINE

for name in MODELS:
    if late(): print('deadline reached; stopping before', name); break
    R = data['models'].setdefault(name, {})
    tok = AutoTokenizer.from_pretrained(name)
    model = AutoModelForCausalLM.from_pretrained(name, dtype=torch.float16 if '1.5B' in name or '3B' in name else torch.float32).to(dev).eval()
    chat = 'Instruct' in name
    def prompt(text, base_suffix='\nAnswer:'):
        if chat: return tok.apply_chat_template([{'role': 'user', 'content': text}], tokenize=False, add_generation_prompt=True)
        return text + base_suffix
    def ids_for(words):
        s = set()
        for w in words:
            for v in (w, ' ' + w):
                t = tok.encode(v, add_special_tokens=False)
                if len(t) == 1: s.add(t[0])
        return sorted(s)
    YES, NO = ids_for(['yes', 'Yes', 'YES']), ids_for(['no', 'No', 'NO'])
    LET = [ids_for([L]) for L in 'ABCD']
    @torch.no_grad()
    def nextprobs(text):
        x = tok(text, return_tensors='pt').to(dev)
        return torch.softmax(model(**x).logits[0, -1].float(), -1)
    t = time.time()
    # 1. Yes/no read off the next token, three wordings.
    if 'boolq' not in R:
        P = []
        for k, T in enumerate(BQT):
            ps = []
            for p, q in zip(bq.passage, bq.question):
                pr = nextprobs(prompt(T(p, q))); y, n = pr[YES].sum().item(), pr[NO].sum().item()
                ps.append(y / (y + n))
            P.append(ps)
        P = np.array(P); gold = bq.answer.astype(int).values
        res = {f't{k}': binmetrics(P[k], gold) for k in range(3)}
        preds = (P >= .5)
        res['disagree'] = float((preds.min(0) != preds.max(0)).mean())
        res['mass'] = None
        # temperature scaling on the first wording: fit T on half the items, test on the other half
        lg = np.log(np.clip(P[0], 1e-6, 1 - 1e-6) / np.clip(1 - P[0], 1e-6, 1)); h = NB // 2
        nll = lambda T: -np.mean(gold[:h] * np.log(1 / (1 + np.exp(-lg[:h] / T)) + 1e-9) + (1 - gold[:h]) * np.log(1 - 1 / (1 + np.exp(-lg[:h] / T)) + 1e-9))
        Ts = np.exp(np.linspace(-2, 3, 200)); Tb = float(Ts[np.argmin([nll(T) for T in Ts])])
        res['temp'] = {'T': Tb, 'before': binmetrics(P[0][h:], gold[h:]), 'after': binmetrics(1 / (1 + np.exp(-lg[h:] / Tb)), gold[h:])}
        R['boolq'] = res; save(); print(name, 'boolq', f'{time.time() - t:.0f}s', {k: round(v['acc'], 3) for k, v in res.items() if k.startswith('t') and k != 'temp'}, 'ece', round(res['t0']['ece'], 3), flush=True)
    # 2. Verbalized confidence (instruction-tuned models only).
    if chat and 'verbal' not in R and not late():
        t = time.time(); rows = []
        for p, q, g in zip(bq.passage, bq.question, bq.answer):
            x = tok(prompt(VERB(p, q)), return_tensors='pt').to(dev)
            with torch.no_grad(): out = model.generate(**x, max_new_tokens=20, do_sample=False, pad_token_id=tok.eos_token_id)
            s = tok.decode(out[0, x['input_ids'].shape[1]:], skip_special_tokens=True)
            a = re.search(r'answer:\s*(yes|no)', s, re.I); c = re.search(r'confidence:\s*(\d+)', s, re.I)
            rows.append((a.group(1).lower() == ('yes' if g else 'no') if a else None, min(100, int(c.group(1))) / 100 if c else None))
        ok = [(r, c) for r, c in rows if r is not None and c is not None]
        e, b = ece([c for _, c in ok], [r for r, _ in ok]) if ok else (None, [])
        hist = {}
        for _, c in ok: hist[int(round(c * 100))] = hist.get(int(round(c * 100)), 0) + 1
        R['verbal'] = {'parsed': len(ok) / len(rows), 'acc': float(np.mean([r for r, _ in ok])) if ok else None, 'mean_conf': float(np.mean([c for _, c in ok])) if ok else None,
                       'ece': e, 'bins': b, 'hist': hist, 'auroc': float(roc_auc_score([int(r) for r, _ in ok], [c for _, c in ok])) if ok and len(set(r for r, _ in ok)) > 1 else None}
        save(); print(name, 'verbal', f'{time.time() - t:.0f}s', {k: R['verbal'][k] for k in ('parsed', 'acc', 'mean_conf', 'ece')}, flush=True)
    # 3. Four-way choice under the four cyclic rotations of the options.
    if 'arc' not in R and not late():
        t = time.time(); acc_rot = np.zeros(4); letters = np.zeros(4); cons = 0; deb = 0; confs = []; corrs = []
        for _, r in arc.iterrows():
            opts = list(r.choices['text']); labs = list(r.choices['label']); gi = labs.index(r.answerKey)
            avg = np.zeros(4); chosen = []
            for rot in range(4):
                order = [(i + rot) % 4 for i in range(4)]
                text = f"Question: {r.question}\n" + ''.join(f"{'ABCD'[j]}. {opts[o]}\n" for j, o in enumerate(order)) + "Answer with the letter of the correct option."
                pr = nextprobs(prompt(text, '\nAnswer:')); lp = np.array([pr[L].sum().item() for L in LET]); lp = lp / lp.sum()
                j = int(lp.argmax()); letters[j] += 1; c = order[j]; chosen.append(c); acc_rot[rot] += (c == gi)
                for jj, o in enumerate(order): avg[o] += lp[jj] / 4
                if rot == 0: confs.append(float(lp.max())); corrs.append(c == gi)
            cons += len(set(chosen)) == 1; deb += int(avg.argmax()) == gi
        e, b = ece(confs, corrs)
        R['arc'] = {'acc_rot': (acc_rot / NA).tolist(), 'acc': float(acc_rot.mean() / NA), 'consistent': cons / NA, 'letters': (letters / letters.sum()).tolist(),
                    'debiased_acc': deb / NA, 'ece': e, 'bins': b, 'mean_conf': float(np.mean(confs))}
        save(); print(name, 'arc', f'{time.time() - t:.0f}s', {k: R['arc'][k] for k in ('acc', 'consistent', 'debiased_acc', 'letters')}, flush=True)
    del model
    if dev == 'mps': torch.mps.empty_cache()
data['elapsed'] = time.time() - T0; save(); print('done', f'{time.time() - T0:.0f}s')
