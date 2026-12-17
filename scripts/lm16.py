# Our test for article 0.16: do language models' probabilities respect contrasts that philosophers of
# language and semanticists use as data? python3 scripts/lm16.py  ->  scripts/lm_data.json
#
# Each item is one target word or phrase and two contexts that differ in one place. In the "licensed"
# context the target is acceptable; in the other it is odd. The model passes the item when it gives the
# target a higher probability in the licensed context. Because the target is identical, word frequency
# cancels out. Scales compare two orders of the same words instead.
import json, os, sys, math, itertools, random, time
import torch
from transformers import AutoTokenizer, AutoModelForCausalLM

random.seed(16)
NOUNS = [('student', 'Paris'), ('doctor', 'Japan'), ('farmer', 'the sea'), ('lawyer', 'Rome'), ('child', 'a zoo'), ('teacher', 'Brazil'),
         ('pilot', 'Iceland'), ('writer', 'Cairo'), ('nurse', 'Lisbon'), ('soldier', 'the desert'), ('baker', 'Vienna'), ('painter', 'Mexico')]
TESTS = {}

# 1. Downward entailment. "ever" is acceptable where inferences run from sets to subsets: after "no", "few",
# "at most three", and in the restrictor of "every"; not after "some", "many", "most" (Ladusaw 1979).
de, ue = ['No', 'Few', 'At most three', 'Hardly any'], ['Some', 'Many', 'Most', 'Several']
TESTS['ever'] = [(f'{d} {n}s have', f'{u} {n}s have', f' ever been to {p}.') for (n, p) in NOUNS for d, u in zip(de, ue)]
# 1b. The restrictor of "every" is downward entailing, its scope is not: same word, different position.
TESTS['every'] = [(f'Every {n} who has', f'Some {n} who has', f' ever been to {p} remembers it.') for (n, p) in NOUNS] + \
                 [(f'Every {n} who has', f'Every {n} has', f' ever been to {p}.') for (n, p) in NOUNS]

# 2. Presupposition. "too" and "again" presuppose a parallel event in the context (Kripke 2009; Heim 1992).
PEOPLE = ['John', 'Mary', 'Anna', 'Peter', 'Sara', 'David', 'Lucy', 'Tom', 'Emma', 'Mark', 'Nina', 'Paul']
ACTS = [('left early', 'stayed late'), ('ordered the fish', 'ordered the soup'), ('voted for the plan', 'voted against the plan'),
        ('bought a red car', 'sold a red car'), ('passed the exam', 'failed the exam'), ('sang a song', 'read a poem')]
TESTS['too'] = []
for (a, b), (p, q) in zip(itertools.permutations(PEOPLE, 2), itertools.cycle(ACTS)):
    if len(TESTS['too']) >= 30: break
    TESTS['too'].append((f'{a} {p}, and {b} {p}', f'{a} {q}, and {b} {p}', ' too.'))
AGAIN = [('The window broke last year, and yesterday it broke', 'The window was repaired last year, and yesterday it broke'),
         ('She won the race in May, and in June she won', 'She lost the race in May, and in June she won'),
         ('The river flooded in spring, and in autumn it flooded', 'The river ran dry in spring, and in autumn it flooded'),
         ('He called me on Monday, and on Friday he called', 'He emailed me on Monday, and on Friday he called'),
         ('The shop closed in 2019, and in 2023 it closed', 'The shop opened in 2019, and in 2023 it closed'),
         ('They moved to Berlin in 2010, and in 2015 they moved', 'They lived in Berlin in 2010, and in 2015 they moved'),
         ('The team lost on Saturday, and on Sunday it lost', 'The team won on Saturday, and on Sunday it lost'),
         ('The power failed at noon, and at six it failed', 'The power returned at noon, and at six it failed'),
         ('I saw the film in March, and in April I saw it', 'I missed the film in March, and in April I saw it'),
         ('The dog escaped in the morning, and that night it escaped', 'The dog slept in the morning, and that night it escaped')]
TESTS['again'] = [(g, b, ' again.') for g, b in AGAIN]

# 3. Familiarity (Heim 1982). A definite picks up a referent already introduced; an indefinite introduces a new one.
# Compare "The" against "A" for the second sentence, with and without a prior mention of the same noun.
KINDS = ['man', 'woman', 'dog', 'stranger', 'child', 'soldier', 'doctor', 'cat', 'boy', 'girl', 'priest', 'nurse']
OTHER = dict(zip(KINDS, KINDS[1:] + KINDS[:1]))
VERBS = [('came in', 'sat down'), ('arrived', 'left'), ('appeared at the door', 'knocked'), ('walked past', 'stopped')]
TESTS['the'] = [('dd', f'A {k} {v}.', f' The {k}', f' A {k}', f'A {OTHER[k]} {v}.', f' The {k}', f' A {k}') for k in KINDS for v, w in VERBS]

# 4. Scales (Horn 1972). "X, if not Y" and "X but not Y" need Y stronger than X. Same words in both orders.
SCALES = [('warm', 'hot'), ('some', 'all'), ('good', 'excellent'), ('possible', 'likely'), ('likely', 'certain'), ('cool', 'cold'),
          ('difficult', 'impossible'), ('rare', 'extinct'), ('tired', 'exhausted'), ('large', 'enormous'), ('pretty', 'beautiful'),
          ('happy', 'ecstatic'), ('often', 'always'), ('most', 'all'), ('dislike', 'hate'), ('like', 'love'), ('believe', 'know'), ('may', 'must')]
FRAMES = {'warm': 'The soup was {}, if not {}.', 'hot': None, 'some': '{}, if not {}, of the guests had left.', 'good': 'The review was {}, if not {}.',
          'possible': 'Rain is {}, if not {}, tomorrow.', 'likely': 'A delay is {}, if not {}.', 'cool': 'The night was {}, if not {}.',
          'difficult': 'The climb is {}, if not {}.', 'rare': 'The bird is {}, if not {}.', 'tired': 'She was {}, if not {}.',
          'large': 'The house is {}, if not {}.', 'pretty': 'The garden is {}, if not {}.', 'happy': 'He was {}, if not {}.',
          'often': 'They {}, if not {}, eat late.', 'most': '{}, if not {}, of the votes were counted.', 'dislike': 'I {}, if not {}, this music.',
          'like': 'I {}, if not {}, this song.', 'believe': 'I {}, if not {}, that she is right.', 'may': 'You {}, if not {}, see this film.'}
cap = lambda s: s[0].upper() + s[1:]
TESTS['scale'] = []
for w, s in SCALES:
    f = FRAMES[w]
    good, bad = f.format(w, s), f.format(s, w)
    if f.startswith('{}'): good, bad = cap(good), cap(bad)
    TESTS['scale'].append((good, bad, None))
    g2, b2 = f.replace(', if not', ' but not').format(w, s), f.replace(', if not', ' but not').format(s, w)
    if f.startswith('{}'): g2, b2 = cap(g2), cap(b2)
    TESTS['scale'].append((g2.replace(', ', ' ').replace(',', ''), b2.replace(', ', ' ').replace(',', ''), None))

# 5. Epistemic contradiction (Yalcin 2007). "p and it might not be that p" is odd; "perhaps p and it might not be that p" is fine.
FACTS = [('it is raining', 'raining'), ('the door is locked', 'locked'), ('the bank is open', 'open'), ('the milk is fresh', 'fresh'),
         ('the train is late', 'late'), ('the answer is correct', 'correct'), ('the shop is closed', 'closed'), ('the bridge is safe', 'safe'),
         ('the baby is asleep', 'asleep'), ('the oven is hot', 'hot'), ('the road is icy', 'icy'), ('the water is clean', 'clean')]
# "Perhaps" could simply prime "might", so each item is a difference of differences: the odd continuation
# against a neutral one that also contains "might", after the hedged and the flat context.
# Items of the form ('dd', ctxA, a1, a2, ctxB, b1, b2) score (lp(a1|A) - lp(a2|A)) - (lp(b1|B) - lp(b2|B)).
TESTS['might'] = [('dd', f'Perhaps {f}, and it', f' might not be {a}.', ' might matter.', f'{cap(f)}, and it', f' might not be {a}.', ' might matter.') for f, a in FACTS] + \
                 [('dd', f'Maybe {f}, and it', f' might not be {a}.', ' might matter.', f'{cap(f)}, and it', f' might not be {a}.', ' might matter.') for f, a in FACTS]

# 6. Moore's paradox. After asserting p, "but he doesn't believe it" is fine and "but I don't believe it" is absurd.
# Each is measured against a neutral continuation in the same person, so the pronoun's own frequency cancels.
TESTS['moore'] = [('dd', f'{cap(f)}, but he', " doesn't believe it.", " doesn't know why.", f'{cap(f)}, but I', " don't believe it.", " don't know why.") for f, a in FACTS] + \
                 [('dd', f'{cap(f)}, but she', " doesn't believe it.", " doesn't mind.", f'{cap(f)}, but I', " don't believe it.", " don't mind.") for f, a in FACTS]

# A control the model should pass without any semantics: agreement (BLiMP-style).
TESTS['agree'] = [(f'The {n}s in the room', f'The {n} in the room', ' are tired.') for n, _ in NOUNS] + \
                 [(f'The {n} near the windows', f'The {n}s near the windows', ' is tired.') for n, _ in NOUNS]

MODELS = [m for m in os.environ.get('MODELS', 'EleutherAI/pythia-70m,EleutherAI/pythia-160m,EleutherAI/pythia-410m,EleutherAI/pythia-1b,EleutherAI/pythia-1.4b,EleutherAI/pythia-2.8b').split(',')]
CKPTS = [int(x) for x in os.environ.get('CKPTS', '0,256,1000,4000,16000,64000,143000').split(',') if x]
dev = 'mps' if torch.backends.mps.is_available() else 'cpu'

def scorer(name, rev=None):
    tok = AutoTokenizer.from_pretrained(name, revision=rev)
    model = AutoModelForCausalLM.from_pretrained(name, revision=rev, torch_dtype=torch.float32).to(dev).eval()
    bos = tok.bos_token_id if tok.bos_token_id is not None else tok.eos_token_id
    @torch.no_grad()
    def lp(context, target=None):
        # Log probability of target given context, or of the whole sentence given BOS when target is None.
        c = [bos] + tok(context, add_special_tokens=False)['input_ids']
        t = tok(target, add_special_tokens=False)['input_ids'] if target else []
        ids = torch.tensor([c + t], device=dev)
        logp = torch.log_softmax(model(ids).logits[0, :-1].float(), -1)
        start = len(c) - 1 if target else 0
        idx = torch.arange(start, ids.shape[1] - 1, device=dev)
        return logp[idx, ids[0, idx + 1]].sum().item()
    return lp

def run(lp):
    res = {}
    for k, items in TESTS.items():
        wins, diffs = 0, []
        for item in items:
            if item[0] == 'dd':
                _, A, a1, a2, B, b1, b2 = item
                d = (lp(A, a1) - lp(A, a2)) - (lp(B, b1) - lp(B, b2)); wins += d > 0; diffs.append(d); continue
            good, bad, target = item
            if target is None: d = lp(good) - lp(bad)
            else: d = lp(good, target) - lp(bad, target)
            wins += d > 0; diffs.append(d)
        res[k] = {'acc': wins / len(items), 'mean': sum(diffs) / len(diffs), 'n': len(items)}
    return res

OUT = os.path.join(os.path.dirname(os.path.abspath(__file__)), 'lm_data.json')
data = json.load(open(OUT)) if os.path.exists(OUT) else {}
data['tests'] = {k: [list(x) for x in v[:3]] for k, v in TESTS.items()}
data['n'] = {k: len(v) for k, v in TESTS.items()}
data.setdefault('models', {}); data.setdefault('ckpts', {})
for m in MODELS:
    if m in data['models']: continue
    t = time.time(); r = run(scorer(m)); data['models'][m] = r
    print(m, f'{time.time() - t:.0f}s', {k: f"{v['acc']:.2f}" for k, v in r.items()}, flush=True)
    json.dump(data, open(OUT, 'w'), indent=1)
for step in CKPTS:
    key = str(step)
    if key in data['ckpts']: continue
    r = run(scorer('EleutherAI/pythia-1b', f'step{step}')); data['ckpts'][key] = r
    print('pythia-1b step', step, {k: f"{v['acc']:.2f}" for k, v in r.items()}, flush=True)
    json.dump(data, open(OUT, 'w'), indent=1)
print('ok')
