# Article 1.10: research challenges in robotics, 2025 to November 2026.
import json, sys, os, importlib
sys.path.insert(0, os.path.dirname(__file__))
import helpers11 as h
importlib.reload(h)
from helpers11 import essay, image, table, lines, quote, shout, opener, sec, head
ROOT = '/Users/alek/apps/bitfilter-zine'
RD = json.load(open(f'{ROOT}/scripts/rb_data.json'))

def a(text, ref):
    if ref.startswith('http'): url = ref
    elif ref.startswith('10.'): url = f'https://doi.org/{ref}'
    else: url = f'https://arxiv.org/abs/{ref}'
    return f'<a href="{url}">{text}</a>'
n0 = lambda x: f'{x:,}'
pc = lambda x: f'{100 * x:.0f}%'
PI_STAR = 'https://www.pi.website/blog/pistar06'
PI_MEM = 'https://www.pi.website/research/memory'
PI_RLT = 'https://www.pi.website/research/rlt'
PI_H2R = 'https://www.pi.website/research/human_to_robot'
GR2 = 'https://deepmind.google/blog/gemini-robotics-2-brings-whole-body-intelligence-to-robots/'
GENIE3 = 'https://deepmind.google/discover/blog/genie-3-a-new-frontier-for-world-models/'
N15 = 'https://research.nvidia.com/labs/gear/gr00t-n1_5/'
N16 = 'https://research.nvidia.com/labs/gear/gr00t-n1_6/'
HELIX = 'https://www.figure.ai/news/helix'
HELIX02 = 'https://www.figure.ai/news/helix-02'
HELIX25 = 'https://www.figure.ai/news/helix-2-5-zero-shot-30-home-generalization'
BMW = 'https://www.figure.ai/news/production-at-bmw'
F03RAMP = 'https://www.figure.ai/news/ramping-figure-03-production'
FIG_C = 'https://www.figure.ai/news/series-c'
GEN0 = 'https://generalistai.com/blog/nov-04-2025-GEN-0'
X1WM = 'https://www.1x.tech/discover/redwood-ai-world-model'
NEO = 'https://www.1x.tech/discover/neo-home-robot'
LBM = 'https://toyotaresearchinstitute.github.io/lbm1'
TRI_ATLAS = 'https://www.tri.global/news/ai-powered-robot-boston-dynamics-and-toyota-research-institute-takes-key-step-towards-general'
BROOKS = 'https://rodneybrooks.com/why-todays-humanoids-wont-learn-dexterity/'
BROOKS26 = 'https://rodneybrooks.com/predictions-scorecard-2026-january-01/'
SPORKS = 'https://sergeylevine.substack.com/p/sporks-of-agi'
GOLDBERG = '10.1126/scirobotics.aea7390'
MARATHON = 'https://english.beijing.gov.cn/latest/news/202604/t20260419_4593508.html'
NEWTON = 'https://www.linuxfoundation.org/press/linux-foundation-announces-contribution-of-newton-by-disney-research-google-deepmind-and-nvidia-to-accelerate-open-robot-learning'
DAGGER = '1011.0686'

essay('A note before we start', 'A NOTE', [
 "Robotics had an unusual two years. Models trained on internet text and images learned to drive robot arms, and by 2026 one of them folded laundry on a robot that had never seen laundry. Humanoids ran a half marathon faster than any human, flipped, fought and got up after falling. Billions of dollars went into companies building them, and one of those companies started making a humanoid every hour.",
 "At the same time the measured useful work of robots outside research labs remained small, most real-world demonstrations were evaluated by the people who built the robot, the best open benchmarks were shown to be memorized, and a respected roboticist predicted that robot hands will remain “pathetic” compared to human ones beyond 2036. This article is about the gap between those two pictures, and the research problems that sit in it.",
 "We cover learning from demonstrations and its theory, robot foundation models, data, evaluation, speed and memory, reinforcement learning in the real world, world models, bodies and control, simulation, hands, deployment, safety, and the debate about what will work. We also ran two small experiments, on why errors compound when a robot imitates and on what kind of policy can learn from demonstrations that disagree."],
 "arXiv identifiers were checked against arXiv and DOIs against Crossref; company pages were fetched directly. Company results are reported as claims unless independently evaluated. Figures are current to November 10, 2026.")

# Part 1
opener(1, 'The situation', 'THE|SITUA|TION', 'Athletics improved faster than work.')
lines('Since January 2025', [
 ('Mar 2025', 'Gemini Robotics and NVIDIA GR00T N1: vision-language-action models from the largest AI labs.'),
 ('Apr 2025', 'π0.5 cleans kitchens and bedrooms in homes it has never seen. A humanoid runs a half marathon in 2 h 40 min.'),
 ('Jul 2025', 'Toyota Research Institute publishes a statistically careful study of large behavior models.'),
 ('Sep 2025', 'Figure raises over $1 billion at a $39 billion valuation. Rodney Brooks: humanoids won\'t learn dexterity.'),
 ('Oct 2025', '1X opens orders for a $20,000 home humanoid, with remote human “experts” for tasks it cannot do.'),
 ('Nov 2025', 'Physical Intelligence\'s π*0.6 learns from its own experience; Generalist claims 270,000 hours of data.'),
 ('Apr 2026', 'π0.7 folds laundry zero-shot on a new robot. A humanoid wins a half marathon in 50:26, autonomously.'),
 ('Jul 2026', 'Gemini Robotics 2 controls a whole humanoid body. Its multi-finger scores are 32–44% on several tasks.'),
 ('Aug 2026', 'Unitree lists on Shanghai\'s STAR Market after shipping over 5,500 humanoids in 2025.')])
table('The board', ['Challenge', 'State, November 2026'], [
 ['Generalization', 'Real but uneven; benchmark scores often memorized'],
 ['Evaluation', 'In-house, small samples; confidence intervals 20–30 points wide'],
 ['Data', 'Teleoperation ~$100–300 an hour; surrogates contested'],
 ['Scaling laws', 'Fit to losses, not to task success; one company claim'],
 ['Long horizons', 'Minutes; best household benchmark score 26%'],
 ['Real-world RL', 'Works with human corrections, single tasks'],
 ['Locomotion', 'Athletic, robust, sim-to-real routine'],
 ['Dexterity and touch', 'The bottleneck; tactile data scarce'],
 ['Safety', 'Filters attackable; humanoid standard still a draft'],
 ['Deployment', 'Hundreds of robots; teleoperation common']],
 'Sources in Parts 2 to 14.')
essay('Athletics and work', 'ATHLETICISM', [
 "The clearest pattern of 2025–26 is a gap between what robots can do with their bodies and what they can do with their hands. At the first World Humanoid Robot Games in August 2025, the 1,500 meters was won in 6:34; a year later, in 2:21. In April 2026 a humanoid won Beijing's " + a('half marathon', MARATHON) + " autonomously in 50:26, faster than the human world record, a year after the inaugural winner took 2 h 40 min.",
 "Work moved more slowly. Figure's F.02 robots at BMW's Spartanburg plant " + a('loaded more than 90,000 parts', BMW) + " over 1,250 hours across 11 months, placing sheet metal within a 5 mm tolerance; the forearm, which drives the hand, was their top hardware failure. Agility's Digit moved more than 100,000 totes for GXO. Those are real deployments, and they are measured in parts and totes, not tasks.",
 "The reason is structural. Locomotion is a problem of a body against the ground, which simulators model well enough, so reinforcement learning in simulation transfers. Manipulation is a problem of hands against the world: many objects, many contacts, forces that cameras cannot see. It needs data that does not exist at scale, and models that can use it. Most of this article is about that second problem."])

# Part 2
opener(2, 'Imitation', 'IMITA|TION', 'Compounding errors, multimodality and the VLA.')
essay('Compounding errors', 'COMPOUNDING', [
 "Most robot learning in 2025–26 is imitation: record a person doing a task, usually by teleoperation, and train a network to map observations to the actions the person took. Behavior cloning is supervised learning, but its errors compound. A small mistake takes the robot to a state the demonstrations never visited, where the policy is worse, so it makes a bigger mistake. Ross and Bagnell showed in 2010 that the expected error grows with the square of the horizon, and with Gordon gave " + a('DAgger', DAGGER) + ", which fixes it by having the expert label states the learner itself visits.",
 "Recent theory sharpened both sides. Foster, Block and Misra showed that " + a('behavior cloning with log-loss', '2407.15007') + " can be horizon-independent in discrete settings. In continuous control, Simchowitz, Pfrommer and Jadbabaie proved in 2025 that " + a('any smooth, deterministic imitator', '2503.09722') + " “necessarily suffers error on execution that is exponentially larger” in the horizon, even when the dynamics are stable.",
 "Their escape routes are exactly what practice adopted: policies that are non-smooth, non-Markovian or stochastic. A follow-up by Zhang, Pfrommer, Pan, Matni and Simchowitz showed that " + a('action chunking and exploratory data collection', '2507.09061') + " circumvent exponential compounding, crediting “control-theoretic stability” as the mechanism. Part 15 reproduces the basic effect in a small simulation."])
essay('Generative policies', 'GENERATIVE', [
 "Demonstrations disagree. One person goes left around an obstacle, another right; averaging them goes straight into it. Cheng Chi and colleagues' " + a('Diffusion Policy', '2303.04137') + " (2023) represented the policy as a denoising diffusion process that samples one mode rather than the mean, and reported a 46.9% average improvement. Tony Zhao and colleagues' " + a('ACT', '2304.13705') + " predicted chunks of future actions, reaching 80–90% success on fine bimanual tasks from 10 minutes of demonstrations.",
 "The standard explanation, that generative policies win because they capture multimodal demonstrations, was challenged in December 2025. “" + a('Much Ado About Noising', '2512.01809') + "” (ICLR 2026) found that generative control policies “do not owe their success to their ability to capture multi-modality”; iterative computation and injected stochasticity matter more, and a minimal two-step regression policy matched flow policies across many benchmarks.",
 "Both can be true. Most benchmark tasks have little real multimodality, so other properties dominate there; where demonstrations genuinely split, regression fails. Our experiment (Part 15) constructs such a case and finds regression never succeeds, while flow matching succeeds 97.5% of the time."])
essay('From language to action', 'VLAMODELS', [
 "Vision-language-action models attach robot control to a model pretrained on internet images and text. RT-2 (" + a('2023', '2307.15818') + ") wrote actions as text tokens and co-trained on web data and robot data; it could follow commands involving objects and concepts absent from its robot data. " + a('OpenVLA', '2406.09246') + " made the recipe open: a 7-billion-parameter model trained on 970,000 demonstrations from the " + a('Open X-Embodiment', '2310.08864') + " dataset pooled from 22 robots.",
 "Discretizing actions into tokens has limits. Karl Pertsch and colleagues found that per-dimension, per-timestep binning performs " + a('poorly on high-frequency dexterous data', '2501.09747') + " and introduced FAST, a compression tokenizer based on the discrete cosine transform. Physical Intelligence's " + a('π0', '2410.24164') + " (2024) took the other route: a flow-matching “action expert” attached to a vision-language model, producing continuous chunks of actions.",
 "By 2026 most leading models were hybrids: a large pretrained vision-language backbone for understanding, and a smaller continuous generator for motion, trained together or in stages. What the backbone actually contributes to physical skill, as opposed to understanding instructions, is one of the questions this article returns to."])

# Parts 3-14
exec(open(f'{ROOT}/scripts/gen22b.py').read())
exec(open(f'{ROOT}/scripts/gen22c.py').read())
# Part 15: our test
exec(open(f'{ROOT}/scripts/gen22_test.py').read())

# Part 16
opener(16, 'Open problems', 'OPEN|PROBLEMS', 'Twelve questions, a glossary and a reading list.')
lines('Twelve open problems', [
 ('1. Honest generalization', 'Benchmarks with held-out perturbations whose scores survive them.'),
 ('2. Evaluation at scale', 'Blind, statistically powered comparisons across labs, or simulators proven to rank like reality.'),
 ('3. Scaling to success', 'Laws predicting task success, not losses, as functions of data diversity.'),
 ('4. Surrogate data', 'When video, simulation and handheld devices substitute for robot data, and when the gap grows with scale.'),
 ('5. Knowledge and control', 'One model with web semantics and high-rate dexterity, without one damaging the other.'),
 ('6. Long horizons', 'Memory and planning over hours, with recovery from errors.'),
 ('7. Real-world RL', 'Improvement of generalist policies from experience without human resets or corrections.'),
 ('8. Physical world models', 'Video models consistent through contact for minutes.'),
 ('9. Contact simulation', 'Contact and actuator models that transfer without learned patches.'),
 ('10. Touch', 'Tactile sensing and data at foundation-model scale.'),
 ('11. Safety', 'Guarantees for learned whole-body controllers, geometric and semantic, under attack.'),
 ('12. Autonomy accounting', 'Audited measures of interventions, failures and teleoperation in deployment.')])
essay('The state of the field', 'ASSESSMENT', [
 "Robot learning in 2026 has a working recipe and an unknown ceiling. Pretrain a large model on many robots and on web data, fine-tune on the task, add reinforcement learning from experience with human corrections, and a robot can make espresso for a day or fold laundry in a new home. Each step of the recipe was demonstrated by a company on its own tasks, measured by itself, with small samples. The field does not yet know how general the result is, how fast it improves with data, or what it costs per unit of reliability.",
 "The bodies are ahead of the brains, and the hands are behind both. Locomotion became an engineering discipline: retarget human motion, train a tracker in a GPU simulator, transfer. Manipulation remained research, limited by touch, by contact, and by data whose collection costs as much per hour as the labor it replaces. The most consequential open question is whether the cheap surrogates, human video, simulation and generated video, can stand in for real robot data at scale, and the field's best researchers disagree.",
 "Two kinds of progress would change that. One is evaluation: shared, blind, large-sample benchmarks of real robots, which would turn company claims into science. The other is a data source that scales like the internet did for language. Neither existed in November 2026, and both are being built. The next two years will decide whether the robot foundation model is a new kind of machine or a very good demonstration."])
shout('Closing', 'ROBOTICS', loud=True)
lines('Glossary', [
 ('Behavior cloning', 'Supervised learning of actions from demonstrations.'), ('DAgger', 'Imitation in which the expert labels states the learner visits.'),
 ('VLA', 'Vision-language-action model: a pretrained vision-language model that outputs actions.'), ('Action chunk', 'A sequence of future actions predicted at once.'),
 ('Flow matching', 'A generative method that learns to transport noise to data; used for actions.'), ('Teleoperation', 'A person controlling a robot remotely, to collect data or to do work.'),
 ('Sim-to-real', 'Training in simulation and deploying on hardware.'), ('Domain randomization', 'Varying simulator parameters so policies tolerate the real ones.'),
 ('World model', 'A learned model predicting future observations from actions.'), ('Motion tracking', 'Controllers that make a humanoid follow reference human motion.'),
 ('Safety filter', 'A layer that minimally modifies actions to stay in a safe set.'), ('Confidence interval', 'The range of success rates consistent with a finite number of trials.')])
lines('Reading list: learning', [
 ('Theory', a('DAgger', DAGGER) + '. ' + a('Pitfalls of continuous imitation', '2503.09722') + '. ' + a('Chunking helps', '2507.09061') + '. ' + a('Much ado about noising', '2512.01809')),
 ('Models', a('π0', '2410.24164') + '. ' + a('π0.5', '2504.16054') + '. ' + a('π*0.6', '2511.14759') + '. ' + a('π0.7', '2604.15483') + '. ' + a('Gemini Robotics', '2503.20020') + '. ' + a('GR00T N1', '2503.14734')),
 ('Evaluation', a('TRI LBM', '2507.05331') + '. ' + a('LIBERO-PRO', '2510.03827') + '. ' + a('RoboArena', '2506.18123') + '. ' + a('Veo evaluator', '2512.10675'))])
lines('Reading list: bodies and debate', [
 ('Control', a('ASAP', '2502.01143') + '. ' + a('BeyondMimic', '2508.08241') + '. ' + a('SONIC', '2511.07820') + '. ' + a('SuperMimic', '2610.28480')),
 ('Simulation', a('Isaac Lab', '2511.04831') + '. ' + a('MuJoCo Playground', '2502.08844') + '. ' + a('NeuralActuator', '2607.11734')),
 ('Debate', a('Sporks of AGI', SPORKS) + '. ' + a('Brooks on dexterity', BROOKS) + '. ' + a('The data gap', GOLDBERG))])
h.part = None
sec('Colophon', '''<h2 class="k-note k-quiet">Colophon</h2>
  <dl class="k-dl z-end" style="max-width:720px">
    <dt>Article</dt><dd>bitfilter 1.10, November 10, 2026.</dd>
    <dt>Editors</dt><dd>Aleksandar Bradic</dd>
    <dt>Research</dt><dd>Written for this article from the papers, company pages and primary documents linked throughout. arXiv identifiers were checked against arXiv and DOIs against Crossref; company pages were fetched directly. Company results are reported as claims unless independently evaluated.</dd>
    <dt>Data</dt><dd>Imitation-learning experiments run locally in Python and PyTorch (rb22.py, in the article's source).</dd>
    <dt>Next</dt><dd><a href="/">All articles</a></dd>
  </dl>''', ' data-unlisted')

body = '\n\n'.join(h.P)
html = h.page('1.10', 'November 10, 2026', 'Research challenges in robotics', 'Research challenges in robotics since 2025: imitation and its theory, robot foundation models, data, evaluation, speed and memory, real-world reinforcement learning, world models, humanoid control, sim-to-real, dexterity, deployment, safety and the debate, with our own experiments',
 'Article 1.10 of bitfilter: the research challenges in robotics from 2025 to November 2026, from vision-language-action models and data to humanoid control, dexterity, evaluation and safety.',
 'ROBOTICS', 'A five-link robot arm reaching toward a target, with fainter earlier poses behind it.', body)
os.makedirs(f'{ROOT}/issues/1/articles/10', exist_ok=True)
open(f'{ROOT}/issues/1/articles/10/index.html', 'w').write(html)
print('pages', len(h.P) + 2)
