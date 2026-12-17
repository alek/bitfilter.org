# Assessment, glossary, reading list and colophon of article 2.09, run from gen33.py via exec().
h.part = None
essay('Assessment', 'ASSESSMENT', [
 "Phrack 73 reads like a magazine in the middle of a change it can see clearly. Agents reproduce kernel bugs from patches for a few dollars, a 3-billion-parameter model ranks its way to a known use-after-free, an AI harness finds a WinFsp bug its operators were not looking for, and a tracker puts the median time from disclosure to exploit at zero days. The editors' bet is that this raises the value of the human part: knowing which question to ask, and noticing when the agent has cheated.",
 "The papers that will last longest may be the ones about trust. Owning the Truth turns 'formally verified' into a claim with conditions, and assigns CVE numbers to the conditions. The training-pipeline virus and the ONNX backdoor make the same move for models: a checker, a helper model and a model file are all software, and Ken Thompson's warning about trusting what you did not build applies to each. The history stories show how old that lesson is: a one-character backdoor in 2003, a one-line type change in a security patch in 1998.",
 "And the issue is a catalog of defenses with gaps: a kernel seal no distribution enables, a heap allocator that removed its checks for speed, CFI with an excluded call site, a mitigation table for every exploit. For defenders the practical reading is the one each author offers in their own conclusion: turn on what exists, check what your tools actually cover, watch from outside the system you are protecting, and treat every patch as a hypothesis about where the bug was."])
shout('Closing', 'PHRACK|SEVENTY-THREE')
lines('Glossary', [
 ('Use-after-free', 'A bug in which a program keeps using memory after releasing it, so the memory may hold something else.'),
 ('Slab, sheaf', 'Linux kernel allocator structures; a sheaf is a per-CPU array of freed objects, added in 6.18.'),
 ('vDSO', 'A small library of kernel-provided code mapped into every Linux process.'),
 ('CFI', 'Control-flow integrity: checks that indirect calls go only to expected targets.'),
 ('FORTIFY_SOURCE', 'Compiler and libc feature that replaces unsafe calls with size-checked versions.'),
 ('Proof kernel', 'The small core of a proof assistant that checks every proof; soundness bugs here accept false theorems.'),
 ('Taint analysis', 'Tracking how untrusted input flows to sensitive operations.'),
 ('Differential testing', 'Running two implementations on the same inputs and treating any disagreement as a bug report.'),
 ('Special token', 'A token that marks structure in a chat model\'s input, such as the start of a system message.'),
 ('Time to exploit', 'Days from public disclosure of a vulnerability to its first weaponized exploit.')])
lines('Reading list', [
 ('The issue', a('Phrack 73 introduction', INTRO) + '. ' + a('Linenoise', LINENOISE) + '. ' + a('Phrack World History', PWH)),
 ('Trust', a('Owning the Truth', TRUTH) + '. ' + a('Reflections on Trusting AI', TRUSTAI) + '. ' + a('Backdoor attacks against ML IRL', MLBD)),
 ('Agents', a('Kernel exploits in the LLM era', LLMK) + '. ' + a('Word Machines for Weird Machines', WORDM) + '. ' + a('Heelan on o3 and ksmbd', HEELAN)),
 ('Defense', a('fortify-headers', FORTIFY) + '. ' + a('Every Patch Is a Guess', PATCHGUESS) + '. ' + a('MOLE', MOLE) + '. ' + a('The Art of Staying Hidden', HIDDEN)),
 ('History', a('SSH1, 2000', SSH1) + '. ' + a('Linux, 2003', BACKDOOR03) + '. ' + a('Blue boxing', BLUEBOX) + '. ' + a('Fizzer', FIZZER))])
sec('Colophon', '''<h2 class="k-note k-quiet">Colophon</h2>
  <dl class="k-dl z-end" style="max-width:720px">
    <dt>Article</dt><dd>bitfilter 2.09, November 17, 2026.</dd>
    <dt>Editors</dt><dd>Aleksandar Bradic</dd>
    <dt>Research</dt><dd>Written from Phrack issue 73, released November 17, 2026, and the sources its papers cite. Quotations and figures were checked against the issue's text; numbers are the authors' own. Papers that are mainly exploit chains were read only at the level of their introductions, mitigation discussions and conclusions, and no technique from the issue was reproduced or tested. The demonstrations are toys written for this article (scripts/demo33.py) and run on a laptop in seconds.</dd>
    <dt>Next</dt><dd><a href="/">All articles</a></dd>
  </dl>''', ' data-unlisted')

body = '\n\n'.join(h.P)
html = h.page('2.09', 'November 17, 2026', 'Phrack 73: unsound proof kernels, exploit-writing agents, self-propagating model backdoors and forty years of the scene', 'Key insights from the seventy-third issue of Phrack: undecidability and proof-assistant CVEs, LLM agents reproducing and finding kernel bugs, poisoned training pipelines and model files, mitigations and their gaps, exposed infrastructure, disclosure in 2026, and the history of SSH1, the 2003 Linux backdoor, blue boxing and Fizzer, with small demonstrations',
 'Article 2.09 of bitfilter: a survey of Phrack issue 73 (November 17, 2026). Owning the Truth and seven proof-assistant soundness CVEs, K-Repro and LLM kernel exploit development, small-model use-after-free hunting, the training-pipeline AI virus, ONNX model backdoors, special-token injection, FORTIFY_SOURCE, glibc and slab allocator changes, ABB building controllers, underwater gliders, EAS alert tones, time to exploit, and Phrack World History, with toy demonstrations.',
 'PHRACK|73', 'A smooth tone wave on the left turning into square binary pulses on the right.', body)
os.makedirs(f'{ROOT}/issues/2/articles/09', exist_ok=True)
open(f'{ROOT}/issues/2/articles/09/index.html', 'w').write(html)
print('pages', len(h.P) + 2)
