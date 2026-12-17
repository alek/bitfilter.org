# Article 1.12: the hard problems of running large-scale AI training and inference infrastructure, research since 2024.
import json, sys, os, importlib
sys.path.insert(0, os.path.dirname(__file__))
import helpers11 as h
importlib.reload(h)
from helpers11 import essay, image, table, lines, quote, shout, opener, sec, head
ROOT = '/Users/alek/apps/bitfilter-zine'
ID = json.load(open(f'{ROOT}/scripts/inf_data.json'))

def a(text, ref):
    if ref.startswith('http'): url = ref
    elif ref.startswith('10.'): url = f'https://doi.org/{ref}'
    else: url = f'https://arxiv.org/abs/{ref}'
    return f'<a href="{url}">{text}</a>'
n0 = lambda x: f'{x:,}'
pc = lambda x: f'{100 * x:.0f}%'
LLAMA3 = '2407.21783'
RSC = '2410.21680'
BYTEROBUST = '2509.16293'
MEGASCALE = '2402.15627'
ACME = '2403.07648'
GEMINI1 = '2312.11805'
GEMINI25 = '2507.06261'
META_SDC = 'https://engineering.fb.com/2025/07/22/data-infrastructure/how-meta-keeps-its-ai-hardware-reliable/'
PT_ASYNC = 'https://pytorch.org/blog/reducing-checkpointing-times/'
PT_FT = 'https://pytorch.org/blog/fault-tolerant-llama-training-with-2000-synthetic-failures-every-15-seconds-and-no-checkpoints-on-crusoe-l40s/'
META_ROCE = '10.1145/3651890.3672233'
HPN = '10.1145/3651890.3672265'
UEC = 'https://www.linuxfoundation.org/press/uec-launches-spec-1.0'
POWER = '2508.14318'
GB300_POWER = 'https://developer.nvidia.com/blog/how-new-gb300-nvl72-features-provide-steady-power-for-ai/'
LBNL = 'https://www.energy.gov/articles/doe-releases-new-report-evaluating-increase-electricity-demand-data-centers'
EPRI = 'https://esca.epri.com/products/3002034696/'
IEA = 'https://www.iea.org/news/ai-is-set-to-drive-surging-electricity-demand-from-data-centres-while-offering-the-potential-to-transform-how-the-energy-sector-works'
SUPERFACTORY = 'https://news.microsoft.com/source/features/ai/from-wisconsin-to-atlanta-microsoft-connects-datacenters-to-build-its-first-ai-superfactory/'
MAST = 'https://www.usenix.org/conference/osdi24/presentation/choudhury'
DEEPSEEK_DAY6 = 'https://github.com/deepseek-ai/open-infra-index/blob/main/202502OpenSourceWeek/day_6_one_more_thing_deepseekV3R1_inference_system_overview.md'

essay('A note before we start', 'A NOTE', [
 "A frontier model is now trained on tens of thousands of accelerators for months, and served to hundreds of millions of people on fleets larger still. At that scale the hard problems are no longer only in the model. They are in the machine room: hardware that fails several times an hour, chips that return wrong answers without error, networks built for web traffic carrying a few enormous synchronized flows, power draws that swing by tens of megawatts within seconds, and memory that runs out long before compute does.",
 "Since 2024 the companies and labs that run these systems have published unusually candid accounts of them: Meta on the 466 interruptions of Llama 3's training, ByteDance on three months and 778,135 jobs, Google on silent corruption in Gemini, Microsoft, OpenAI and NVIDIA on what synchronous training does to the grid, DeepSeek on the cost and revenue of a day of serving. Academic systems research has followed with a stream of papers on checkpointing, stragglers, disaggregated serving and the KV cache.",
 "This article surveys that literature as of November 2026, in two halves: training, then inference. We also ran two simulations, of training goodput under realistic failure rates and of an LLM serving engine under four scheduling policies."],
 "arXiv identifiers were checked against arXiv and DOIs against Crossref; engineering blogs and reports were fetched directly. Figures from companies are reported as claims. Figures are current to November 11, 2026.")

# Part 1
opener(1, 'The situation', 'THE|SITUA|TION', 'Two workloads, one machine room.')
lines('Since 2024', [
 ('Feb 2024', 'ByteDance\'s MegaScale reports 55.2% MFU on 12,288 GPUs and over 100 restarts in one run.'),
 ('Jul 2024', 'The Llama 3 paper counts 466 interruptions in 54 days of pre-training on up to 16,384 GPUs.'),
 ('Aug 2024', 'Meta and Alibaba publish their AI training networks at SIGCOMM.'),
 ('Dec 2024', 'DeepSeek-V3 is trained in FP8 for 2.788 million H800 GPU-hours. LBNL projects US data centers at 6.7–12% of electricity by 2028.'),
 ('Feb 2025', 'DeepSeek publishes a day of production serving: 608 billion input tokens, $87,072 in cost.'),
 ('Jun 2025', 'Ultra Ethernet 1.0 is published. Gemini 2.5 reports hardware failures "multiple times per hour".'),
 ('Aug 2025', 'Microsoft, OpenAI and NVIDIA describe training power swings of tens to hundreds of megawatts. Google measures 0.24 Wh per Gemini prompt.'),
 ('Oct 2025', 'ByteDance\'s ByteRobust reports 97% effective training time on 9,600 GPUs at SOSP.'),
 ('Jun 2026', 'A trace of coding agents finds prefix tokens, not generation, are most of the serving cost.')])
table('The board', ['Problem', 'State in November 2026'], [
 ['Hardware failures', 'Several per hour at frontier scale; recovery in seconds to minutes'],
 ['Silent data corruption', 'About one faulty device per thousand (Meta claim); detection costly'],
 ['Stragglers', 'One slow GPU can slow thousands; diagnosis still manual'],
 ['Networks', 'Ethernet at scale works, with custom congestion control'],
 ['Power', 'Swings of tens of MW at grid-resonant frequencies'],
 ['Serving memory', 'The KV cache, not compute, sets capacity'],
 ['Disaggregation', 'Prefill and decode split onto different GPUs; not always a win'],
 ['Energy per prompt', '0.24 Wh for a median Gemini prompt; methods disagree'],
 ['Price', 'Falling 9× to 900× a year at fixed capability']],
 'Sources in Parts 2 to 14.')
essay('Two workloads', 'WORKLOADS', [
 "Training and inference make opposite demands. Training is one enormous synchronous job: every step, every GPU must finish its share before any can continue, so the job runs at the speed of its slowest part and stops whenever any part fails. Its problems are reliability, communication and power, and they grow with the number of chips.",
 "Inference is millions of small independent jobs with deadlines. A user waits for the first token and then for each one after; the system must batch requests to use the hardware well, but batching makes each request wait. Its problems are memory, scheduling and cost, and they grow with context length and with the number of tokens a model writes before answering.",
 "Both have been reshaped since 2024. Training clusters grew from about ten thousand to over a hundred thousand accelerators. Inference changed in kind: reasoning models write long hidden chains of thought, agents re-read the same hundred thousand tokens of context dozens of times, and mixture-of-experts models spread a single forward pass across hundreds of GPUs."])

# Part 2
opener(2, 'Failure at scale', 'FAILURE|AT SCALE', 'More chips, more interruptions.')
essay('Four hundred and sixty-six', 'INTERRUPTIONS', [
 "The most cited number in the field comes from the " + a('Llama 3 paper', LLAMA3) + ": “During a 54-day snapshot period of pre-training, we experienced a total of 466 job interruptions.” Of these, 47 were planned and 419 unexpected; about 78% of the unexpected ones were attributed to confirmed hardware issues, and GPUs were the largest single category. The job ran on up to 16,384 H100s, so it stopped, on average, more than eight times a day.",
 "It kept going because the stops were cheap. Meta reports more than 90% effective training time, with significant manual intervention needed only three times. Most interruptions were handled automatically: detect the failure, drain the faulty host, restart from the latest checkpoint on healthy machines.",
 "The paper also records subtler effects. Throughput varied 1–2% with the time of day, as temperatures changed, and the whole job's power draw swung by tens of megawatts as thousands of GPUs moved in lockstep between computing and communicating. Even a single straggler, it notes, can slow down thousands of other GPUs."])
table('Why Llama 3 stopped', ['Cause', 'Unexpected interruptions'], [
 ['Faulty GPU', '148'], ['GPU HBM3 memory', '72'], ['Software bug', '54'], ['Network switch or cable', '35'], ['Host maintenance', '32'],
 ['GPU SRAM memory', '19'], ['GPU system processor', '17'], ['NIC', '7'], ['NCCL watchdog timeouts', '7'], ['Silent data corruption', '6'],
 ['GPU thermal interface and sensor', '6'], ['Other (SSD, power supply, chassis, CPU, memory)', '16']],
 'Table 5 of the Llama 3 paper, 54 days, up to 16,384 H100 GPUs; 419 unexpected interruptions in total. The paper\'s printed percentages use a different base from the counts.')
image('Mean time to failure', 'mttf', 480, 'Mean time to failure of a training job against its size, from Meta\'s research clusters (logarithmic axes; horizontal 8 to 131,072 GPUs, vertical 0.1 to 2,000 hours). Filled dots are measured (47.7 days at 8 GPUs, 7.9 hours at 1,024); open dots are Meta\'s projections (1.8 hours at 16,384, 0.23 hours at 131,072).', 'threshold')
essay('A failure every fourteen minutes', 'PROJECTION', [
 "Meta's " + a('reliability study', RSC) + " of its research clusters, eleven months, four million jobs and over 150 million A100 GPU-hours, turns anecdotes into a law. Failures arrive roughly independently on each node, so a job's mean time to failure falls in proportion to its size: 47.7 days for an 8-GPU job, 7.9 hours for 1,024 GPUs. Extrapolated, a 16,384-GPU job fails every 1.8 hours and a 131,072-GPU job every 0.23 hours, about fourteen minutes.",
 "The study measures what this costs as the effective training time ratio, ETTR: the share of wall-clock time spent making progress. Its largest runs reached about 0.9. Holding 0.9 at about 12,000 GPUs, it calculates, requires writing a checkpoint in about ten seconds, or cutting failures to about one per thousand node-days.",
 "Two further findings matter for operators. Hardware failures touched fewer than 1% of jobs but consumed about 19% of GPU runtime, because they hit the biggest jobs. And a small number of “lemon” nodes caused a disproportionate share: removing 40 of them cut the failure rate of large jobs from 14% to 4%."])
essay('Three months at ByteDance', 'BYTEROBUST', [
 "ByteDance's " + a('ByteRobust', BYTEROBUST) + " paper, presented at SOSP in October 2025, is the largest public census. In three months its clusters ran 778,135 LLM training jobs and saw 38,236 explicit failures and 5,948 implicit ones, the kind that do not crash but quietly slow or corrupt a job. CUDA errors were the largest group, 36.1% of failures; job hangs 9.9%; a decline in MFU, model FLOPs utilization, 0.8%; NaN values 0.3%.",
 "Explicit failures are detected in about a minute and localized in two to fifteen. The hard cases are the others: one communication hang took over 1.5 hours of manual diagnosis, one silent corruption over eight hours of stress testing. A hot update of a running job takes 46–65 seconds against 454–768 seconds to requeue it, and the paper reports 97% ETTR over three months on a 9,600-GPU job.",
 "Its predecessor, " + a('MegaScale', MEGASCALE) + " (NSDI 2024), had already described a production run that restarted over 100 times and reached 55.2% MFU on 12,288 GPUs. The lesson of both is that reliability at this scale is a software product in its own right: monitoring, diagnosis, eviction and restart, each automated and each measured."])

# Part 3
opener(3, 'Silent corruption and stragglers', 'SILENT|ERRORS', 'Failures that do not announce themselves.')
essay('Wrong answers, no errors', 'CORRUPTION', [
 "A crash is the easy failure. The harder one is a chip that computes a wrong result and reports nothing: silent data corruption, SDC. In the original " + a('Gemini report', GEMINI1) + " Google wrote that at its scale “we can expect SDC events to impact training every week or two.” Meta's engineers " + a('claim', META_SDC) + " SDCs now occur at roughly one fault per thousand devices, against about one per million historically.",
 "The damage is hard to see. An Amazon " + a('study', '2502.12340') + " that trained on real unhealthy production nodes found SDCs can lead models “to converge to different optima with different weights and even cause spikes in the training loss.” Meta notes that a NaN from one accelerator can halt a whole cluster, while subtler gradient corruption can take weeks or months to surface.",
 "Detection is expensive. " + a('Gemini 2.5', GEMINI25) + " replays any training step with suspicious metrics; about 0.25% of steps were replayed, and only 6% of those replays turned out to be genuine hardware corruption. ByteDance's eviction-based handling of SDC achieves only about 70% recall. Every method trades wasted compute against corruption left in the model."])
quote('Gemini, 2023', 'We can expect SDC events to impact training every week or two.', 'Gemini team, “Gemini: A Family of Highly Capable Multimodal Models”')
essay('Slow is the new broken', 'STRAGGLERS', [
 "A synchronous job runs at the speed of its slowest participant, so a GPU that is merely slow can cost as much as one that fails. Alibaba's " + a('FALCON', '2410.12588') + " study of a production cluster with more than 10,000 GPUs found such fail-slows lasting “from tens of seconds to nearly ten hours”. MegaScale found about 0.5% of machines substantially slower than the rest.",
 "The causes are not only hardware. ByteDance's " + a('what-if analysis', '2505.05713') + " of a five-month trace concludes that “stragglers are not trivially always caused by hardware failures”: uneven work across pipeline stages, garbage collection, data loading and network contention all play a part.",
 "Diagnosis remains largely manual. Meta's " + a('ISCA 2025 paper', '10.1145/3695053.3731410') + " on scaling Llama 3 describes “top-down trace analysis” to find the slowest rank among thousands, and ByteRobust lists the immaturity of GPU diagnostic tools as an open problem. Over-eviction, removing healthy machines to be safe, costs it six to seven extra machines per 9,600-GPU job."])
essay('Old faults, new chips', 'DIAGNOSTICS', [
 "Each hardware generation brings new failure modes before it brings tools to find them. A " + a('study of the Delta system', '2503.11901') + " at NCSA, 2.5 years and 11.7 million GPU-hours on 1,056 A100 and H100 GPUs, found H100 memory had a 3.2 times shorter mean time between memory errors than A100, while its other critical hardware was more resilient. The authors project that about 5% overprovisioning is needed to absorb GPU failures.",
 "Fleet operators now scan continuously. Meta describes tools that cover its entire fleet every 45–60 days, and faster ones that do so in days. ByteDance's " + a('Minder', '2411.01791') + " watches machine metrics to flag faulty machines in 3.6 seconds on average, with precision 0.904, noting that a training task can meet two faults per day.",
 "Shanghai AI Lab's " + a('characterization', ACME) + " of its clusters shows how unevenly failures fall: infrastructure failures caused only about 11% of failed jobs but over 82% of the GPU time lost to failures, because they struck long, large pre-training runs."])

# Part 4
opener(4, 'Checkpoints and elasticity', 'SAVE|AND RESUME', 'How fast can a job forget and recover?')
essay('Saving the state', 'CHECKPOINTS', [
 "Every failure costs the work done since the last checkpoint plus the time to restart. Checkpointing more often loses less work but spends more time saving, a trade-off classically settled by the Young–Daly rule: checkpoint every √(2CM), where C is the cost of a checkpoint and M the mean time between failures. As M falls with scale, C must fall too.",
 "It has. PyTorch's " + a('asynchronous checkpointing', PT_ASYNC) + " cut the downtime for a 7B model from an average of 148.8 seconds to 6.3 seconds by copying state to host memory and writing it in the background. ByteDance's " + a('ByteCheckpoint', '2407.20143') + " reports runtime checkpoint stalls cut by an average factor of 54.20, and ByteRobust a checkpoint blocking time of 0.04 seconds.",
 "Checkpoints also live in memory now. Building on the 2023 " + a('GEMINI system', '10.1145/3600006.3613145') + " for in-memory checkpoints, Google's Gemini training keeps redundant copies of the model state in memory, so recovery reads from a neighbor rather than from storage. Llama 3's storage system, 240 PB on 7,500 servers sustaining 2 TB/s and peaking at 7 TB/s, had to absorb checkpoint state of up to 4 GB per GPU."])
essay('Training through failure', 'ELASTICITY', [
 "The next step is not to stop at all. Gemini 2.5 reports interruptions from hardware failures “multiple times per hour”, each now costing “tens of seconds of lost training time” instead of “the 10 or more minute delay” of a restart: the job reshapes around the failed slice and “continues training at around 97% throughput while the failed slice is recovering”.",
 "In open source, PyTorch's torchft demonstrated the idea " + a('in June 2025', PT_FT) + ": 300 L40S GPUs in 30 replica groups, peer-to-peer recovery and no checkpoints. With a synthetic failure every 60 seconds the run kept 82.3% step efficiency; with one every 15 seconds, efficiency fell to 30.2%, but the model still converged.",
 "Elasticity changes what a failure means. Instead of a stop, it becomes a temporary loss of a fraction of capacity. The cost moves into the algorithm, which must tolerate a changing number of workers and the batch-size changes that come with it."])
table('Recovery, before and after', ['Case', 'Before', 'After'], [
 ['Checkpoint downtime, 7B model (PyTorch)', '148.8 s', '6.3 s'],
 ['Resume after failure (ByteRobust)', '454–768 s requeue', '46–65 s hot update'],
 ['Hardware failure (Gemini 2.5)', '10+ min restart', 'tens of seconds'],
 ['Job initialization, 2,048 GPUs (MegaScale)', '1,047 s', 'under 30 s at 10,000+'],
 ['Goodput, largest Gemini 1 job', '85%', '97%']],
 'Sources: PyTorch blog (November 2024), ByteRobust (SOSP 2025), Gemini 2.5 report, MegaScale (NSDI 2024), Gemini report.')

# Part 5
opener(5, 'Networks', 'THE|NETWORK', 'A few giant flows, perfectly synchronized.')
essay('Ethernet grows up', 'ROCE', [
 "Training traffic is unlike web traffic: a few enormous flows, all starting at once, all needing to finish before the step can proceed. The classic load-balancing technique, hashing each flow onto one of many equal paths, fails when there are few flows to hash. Meta's " + a('SIGCOMM 2024 paper', META_ROCE) + " on RDMA over Ethernet at its scale describes the consequences and the fixes.",
 "Its backend network is a two-stage Clos within each “AI Zone”, joined across a building above it. Low-entropy flows defeated standard ECMP; pinning paths cost up to more than 30%, and an enhanced ECMP with more queue pairs improved AllReduce by up to 40%. Most strikingly, “We proceeded without DCQCN for our 400G deployments”, relying on link-level flow control and admission control in the communication library instead of the standard congestion control.",
 "Alibaba's " + a('HPN', HPN) + " made different choices: two tiers, dual-plane, rail-optimized, with 15,000 GPUs in one pod. It reports 0.057% of NIC-to-switch links failing each month, and that a 3,000-GPU job costs about $20,000 an hour."])
essay('Standards and light', 'OPTICS', [
 "Ethernet's challengers have converged on it. The " + a('Ultra Ethernet Consortium', UEC) + " published its 1.0 specification in June 2025: “a comprehensive, Ethernet-based communication stack” covering transport, congestion control and link layers for AI and HPC. Production evidence for it at scale has yet to be published.",
 "Google has long taken a different route, with " + a('optical circuit switches', '2304.01433') + " that rewire TPU pods in seconds and cost under 5% of system cost and under 3% of power. In March 2025 NVIDIA announced co-packaged optics switches, claiming 3.5 times better power efficiency than pluggable transceivers; like all vendor figures these are claims.",
 "DeepSeek's " + a('hardware reflections', '2505.09343') + " on training V3 on 2,048 H800s call for “scale-up and scale-out convergence”: the distinction between the fast network inside a server or rack and the slower one between racks is becoming the main constraint on how models are partitioned."])
essay('The collective layer', 'COLLECTIVES', [
 "Between the network and the model sits the collective-communication library, NCCL on NVIDIA hardware, and it has become a research subject in itself. An ETH Zürich and NVIDIA " + a('analysis', '2507.04786') + " of NCCL's protocols and algorithms was published in 2025 because, at this scale, their behavior determines step time.",
 "Meta describes " + a('NCCLX', '2510.20171') + ", its collective library for clusters exceeding 100,000 GPUs, used for Llama 4. Microsoft's " + a('MSCCL++', '2504.09014') + " reports collectives 1.7 times faster on geometric mean, and is in production on Azure. Tooling has changed too: Llama 3's training recorded collective metadata and stack traces so that a hang among thousands of ranks could be traced to its source.",
 "The deeper problem is that communication now competes with computation for the same chips. DeepSeek dedicated 20 of each H800's 132 streaming multiprocessors to communication kernels during training, and asked hardware makers for a co-processor to take that work off the GPU."])

exec(open(f'{ROOT}/scripts/gen24b.py').read())
exec(open(f'{ROOT}/scripts/gen24c.py').read())
exec(open(f'{ROOT}/scripts/gen24_test.py').read())
exec(open(f'{ROOT}/scripts/gen24_end.py').read())
