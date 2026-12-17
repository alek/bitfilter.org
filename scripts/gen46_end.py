# Part 12 (open problems), assessment, glossary, reading list and colophon of article 3.10, run from gen46.py.
opener(12, 'Open problems', 'OPEN', 'What the field does not know.')
table('Settled and open', ['Question', 'State of evidence', 'Main sources'], [
 ['How do programmers comprehend code?', 'Well described: opportunistic switching between top-down and bottom-up models', a('Letovsky', LETOVSKY) + ', ' + a('von Mayrhauser and Vans', VONMAY)],
 ['How much time does it take?', 'Settled: most of a developer\'s time', a('Xia et al.', XIA) + ', ' + a('Minelli et al.', MINELLI)],
 ['Do metrics measure understandability?', 'Settled: poorly; mostly size', a('Scalabrino et al.', SCAL21) + ', ' + a('Peitek et al.', PEITEK) + ', part 2'],
 ['Which brain system supports code?', 'Mostly settled: multiple-demand, not language', a('Ivanova et al.', IVANOVA) + ', ' + a('Liu et al.', LIU20)],
 ['Do visualizations help?', 'Task-dependent; most never evaluated', a('Merino et al.', MERINO) + ', ' + a('Hundhausen et al.', HUNDHAUSEN)],
 ['Do model explanations help?', 'Helpful and preferred; accuracy and overreliance problems', a('Nam et al.', GILT) + ', ' + a('Kabir et al.', KABIR)],
 ['Do people read AI code carefully?', 'Evidence says less than they intend', a('Tang et al.', TANG) + ', ' + a('Khojah et al.', KHOJAH) + ', ' + a('Perry et al.', PERRY)],
 ['Do assistants make experts faster?', 'Contested: one large RCT found a slowdown', a('METR', METR)],
 ['Do models understand execution?', 'Partly: good on short code, weak on state and equivalence', a('CRUXEval', CRUX) + ', ' + a('REval', REVAL) + ', ' + a('EquiBench', EQUIBENCH)],
 ['Can trace training fix that?', 'Promising; trace length is a bottleneck', a('CWM', CWM) + ', ' + a('Debugging CWMs', DEBUGCWM)],
 ['Can generated diagrams be trusted?', 'Open: alignment checks are new', a('VisDocSketcher', VISDOC) + ', ' + a('CodeMap', CODEMAP)],
 ['Are AI tools accessible?', 'Not yet: new barriers documented', a('Flores-Saviaga et al.', BLVCHI) + ', ' + a('Chen et al.', VIBEBLV)]])
essay('Five open problems', 'PROBLEMS', [
 "Measuring comprehension of AI-written code. Most studies measure time, satisfaction or correctness on short tasks. What is needed is a measure of whether a developer understands a change well enough to own it: to predict its behavior, extend it and notice when it is wrong. The old experimental pitfalls apply in full, and model versions change faster than studies can be run.",
 "Checkable explanations and views. Generated summaries, diagrams and maps are fluent and unverified. Linking every claim in an explanation to code locations, executions or tests, as the Whyline did with slices, would make them checkable. VisDocSketcher's alignment score and CodeMap's grounding in program analysis are first steps.",
 "Comprehension at repository scale, for both readers. Benchmarks for models now ask repository-level questions, and the tools for people are old: search, call hierarchies, a few graphs. The same structures, graphs, slices, traces and maps, serve both, and a shared representation that a model and a person can explore together is the most promising design space. Finally, making traces and live values affordable at scale, for models whose context is finite and people whose attention is, remains unsolved, and so does accessibility for people who do not see the screen."])
essay('Assessment', 'ASSESSMENT', [
 "Fifty years of research on program comprehension produced a consistent picture. Understanding code is reconstructing intent, by mixing hypotheses from the domain with patterns recognized in the code. It depends heavily on names, conventions and the reader's knowledge, and little on the syntactic counts that metrics measure. Visualizations help when they answer a question the reader is asking and ask the reader to engage; tools that answer behavioral questions, such as slices, replay debuggers and the Whyline, are among the most effective.",
 "Language models changed the situation in two directions at once. They made explanations, summaries and custom views cheap, which the field had always wanted, and they made people readers of large amounts of code they did not write, which the field had not studied. The evidence so far is that model explanations are useful, preferred and sometimes wrong, and that people read AI code less carefully than they believe.",
 "Machine comprehension is now an object of study in its own right, measured by execution prediction, equivalence and repository questions, and trained with execution traces. Its best results come from the same strategies that make human developers effective: exploring rather than guessing, following structure and checking against execution. The two fields have converged on the same artifacts, and the next advances are likely to come from tools that give a person and a model the same view of the program and check what either of them says about it."])
shout('Closing', 'READ|THE TRACE')
lines('Glossary', [
 ('Beacon', 'A recognizable code fragment that signals a function, such as a swap signaling a sort.'),
 ('Plan', 'A stereotyped code pattern for a common goal, such as a running total.'),
 ('Program model, situation model', 'Pennington\'s representations of the code\'s structure and of its meaning in the domain.'),
 ('Cognitive load', 'Demand on working memory; high when many things must be tracked at once.'),
 ('Cyclomatic complexity', 'The number of linearly independent paths through a function.'),
 ('Cognitive complexity', 'A metric that weights nesting and breaks in linear flow more than cyclomatic complexity does.'),
 ('Atom of confusion', 'A minimal code pattern that reliably causes misreading.'),
 ('Treemap', 'Nested rectangles whose areas encode sizes in a hierarchy.'),
 ('Dependency structure matrix', 'A square matrix of modules marking which depends on which.'),
 ('Program slice', 'The statements that can affect a value at a point.'),
 ('Omniscient debugger', 'A debugger that records an execution so it can be navigated backward.'),
 ('Live programming', 'Showing a program\'s values and results continuously while it is edited.'),
 ('Execution reasoning', 'Predicting a program\'s outputs, inputs or intermediate states without running it.')])
lines('Reading list', [
 ('Theory', a('Brooks', BROOKS) + '. ' + a('Soloway and Ehrlich', SOLOWAY) + '. ' + a('Pennington', PENNINGTON) + '. ' + a('von Mayrhauser and Vans', VONMAY) + '. ' + a('Storey et al.', STOREY) + '. ' + a('The Programmer\'s Brain', HERMANS)),
 ('Measurement', a('40 years of experiments', WYRICH40) + '. ' + a('Buse and Weimer', BUSE) + '. ' + a('Scalabrino et al.', SCAL21) + '. ' + a('Cognitive Complexity validation', COGCOMP) + '. ' + a('Siegmund et al.', SIEGMUND14) + '. ' + a('Ivanova et al.', IVANOVA)),
 ('Visualization', a('SeeSoft', SEESOFT) + '. ' + a('Treemaps', TREEMAP) + '. ' + a('CodeCity', CODECITY) + '. ' + a('Edge bundles', HEB) + '. ' + a('DSMs', DSM) + '. ' + a('Evaluation review', MERINO)),
 ('Behavior', a('Slicing', WEISER) + '. ' + a('Dynamic analysis survey', CORNELISSEN) + '. ' + a('Whyline', WHYLINE) + '. ' + a('rr', RR) + '. ' + a('Python Tutor', PYTUTOR) + '. ' + a('Projection Boxes', PROJBOX)),
 ('Models explaining code', a('Summarization evaluation', SHIEVAL) + '. ' + a('LLM summarization', SUNSUM) + '. ' + a('IDE explanations', GILT) + '. ' + a('Stack Overflow vs ChatGPT', KABIR)),
 ('Reading AI code', a('Expectation vs experience', VAITH) + '. ' + a('Eye tracking AI code', TANG) + '. ' + a('LLM-labeled review', KHOJAH) + '. ' + a('METR RCT', METR) + '. ' + a('Live validation', LEAP)),
 ('Machine comprehension', a('CRUXEval', CRUX) + '. ' + a('EquiBench', EQUIBENCH) + '. ' + a('SemCoder', SEMCODER) + '. ' + a('CWM', CWM) + '. ' + a('SWE-QA', SWEQA) + '. ' + a('CodeMap', CODEMAP)),
 ('Accessibility', a('Blind developers', MEALIN) + '. ' + a('CodeTalk', CODETALK) + '. ' + a('Grid-Coding', GRIDCODE) + '. ' + a('Copilot and visual impairment', BLVCHI))])
sec('Colophon', f'''<h2 class="k-note k-quiet">Colophon</h2>
  <dl class="k-dl z-end" style="max-width:720px">
    <dt>Article</dt><dd>bitfilter 3.10, December 14, 2026.</dd>
    <dt>Editors</dt><dd>Aleksandar Bradic</dd>
    <dt>Research</dt><dd>Written from the papers, books and tools linked throughout; reported numbers are the authors' own. The demonstrations (scripts/demo46.py) measured {D['n_functions']:,} functions in {D['n_modules']} modules of the Python 3.9 standard library with Python's ast and tokenize modules (cognitive complexity approximates SonarSource's rules), built a dependency matrix of asyncio's relative imports, and traced four small programs with sys.settrace, counting tokens with tiktoken's o200k encoding. Figures were drawn by scripts/art46.py. No language model was run for this article.</dd>
    <dt>Next</dt><dd><a href="/">All articles</a></dd>
  </dl>''', ' data-unlisted')

body = '\n\n'.join(h.P)
html = h.page('3.10', 'December 14, 2026', 'Code comprehension and software visualization: mental models, metrics, eye tracking, traces, live programming and language models',
 'How programmers understand code and how tools help them, from the classical theories of plans, beacons and mental models through readability models, complexity metrics, eye tracking and brain imaging, SeeSoft, treemaps, software cities, edge bundles and dependency matrices, slicing, traces, omniscient debugging and live programming, to model-generated explanations, reading AI-written code, execution-reasoning benchmarks, repository maps and accessibility, with measurements of the Python standard library',
 'Article 3.10 of bitfilter: code comprehension and software visualization. Brooks, Soloway and Ehrlich, Pennington, Letovsky, von Mayrhauser and Vans, Storey, Buse and Weimer, Scalabrino, cognitive complexity, atoms of confusion, eye tracking, fMRI, SeeSoft, treemaps, CodeCity, hierarchical edge bundles, dependency structure matrices, program slicing, rr, Pernosco, the Whyline, Python Tutor, Projection Boxes, notebooks, VR software cities, LLM code summarization, Copilot studies, the METR trial, CRUXEval, EquiBench, CWM, RepoGraph, SWE-QA, CodeMap and accessibility for blind programmers.',
 'READING|CODE', 'Four columns of thin horizontal bars, one per line of code, brighter where the code is more deeply indented.', body)
os.makedirs(f'{ROOT}/issues/3/articles/10', exist_ok=True)
open(f'{ROOT}/issues/3/articles/10/index.html', 'w').write(html)
print('pages', len(h.P) + 2)
