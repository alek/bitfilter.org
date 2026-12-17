# Assessment, glossary, reading list and colophon of article 3.06, run from gen42.py via exec().
h.part = None
essay('Assessment', 'ASSESSMENT', [
 "Containers, VMs and unikernels are no longer rival answers to one question. Containers are the packaging and the default boundary for trusted code. MicroVMs, with snapshots, are the boundary for untrusted code that must start fast. Full VMs and whole-machine tenancy carry GPUs, and confidential VMs protect tenants from the operator. Unikernels and isolates compete at the edges, where start-up and density matter most. The engineering of the last five years has narrowed the cost gaps between these so much that the choice now follows the trust relationship, not the performance budget.",
 "Kubernetes still matters, as the control plane and the place where the AI ecosystem builds. It does not, by itself, schedule large training well, and the add-ons that fix that (Kueue, JobSet, KAI, Volcano) and the hybrids with Slurm show both its extensibility and its limits. The simulation here makes the stakes concrete: without gang scheduling a busy GPU cluster deadlocks, and topology awareness is a large win or a small loss depending on how much spreading costs.",
 "For GPU workloads the hard problems sit below the container. Weights and warm-up dominate cold starts, GPU state resists snapshots, drivers keep unikernels away from accelerators, and rack-scale hardware has outgrown node-scale schedulers. That is where the next few years of systems work will go."])
shout('Closing', 'CONTAINED')
lines('Glossary', [
 ('OCI', 'Open Container Initiative: the image and runtime specifications that container tools share.'),
 ('CRI', 'Container Runtime Interface: how the kubelet talks to containerd or CRI-O.'),
 ('Runtime class', 'A Kubernetes setting that picks the low-level runtime (runc, gVisor, Kata) for a pod.'),
 ('MicroVM', 'A VM with a minimal device model and guest, built to start in milliseconds.'),
 ('Snapshot restore', 'Resuming a saved VM or process instead of booting and initializing it.'),
 ('Lazy pulling', 'Mounting a container image before it is downloaded and fetching files on first access.'),
 ('Gang scheduling', 'Starting all of a job\'s tasks together or none of them.'),
 ('Topology-aware scheduling', 'Placing a job\'s tasks close together in the network, such as within one rack.'),
 ('Unikernel', 'One application compiled with only the OS parts it needs, booted directly as a VM.'),
 ('Isolate', 'A language-runtime sandbox (V8, WebAssembly) inside a shared process.'),
 ('Confidential container', 'A pod in a hardware-encrypted VM whose contents the host cannot read.'),
 ('MIG', 'Multi-instance GPU: hardware partitioning of one GPU into isolated slices.')])
lines('Reading list', [
 ('Isolation', a('My VM is Lighter', LIGHTVM) + '. ' + a('Firecracker', FIRECRACKER) + '. ' + a('Blending containers and VMs', BLEND) + '. ' + a('gVisor platforms', GVISOR_PLAT) + '. ' + a('Landlock', K_LANDLOCK)),
 ('Start-up', a('Slacker', SLACKER) + '. ' + a('SOCK', SOCK) + '. ' + a('Serverless in the Wild', SERVERLESS_WILD) + '. ' + a('REAP', REAP) + '. ' + a('FaaSnap', FAASNAP) + '. ' + a('SOCI paper', SOCI_PAPER)),
 ('Scheduling', a('Borg', BORG) + '. ' + a('Borg, Omega, and Kubernetes', BOK) + '. ' + a('Twine', TWINE) + '. ' + a('MAST', MAST) + '. ' + a('Philly', PHILLY) + '. ' + a('Sia', SIA)),
 ('Kubernetes for AI', a('Kueue', KUEUE) + '. ' + a('JobSet', JOBSET) + '. ' + a('LeaderWorkerSet', LWS) + '. ' + a('KAI Scheduler', KAI) + '. ' + a('Inference extension', GAIE) + '. ' + a('Slinky', SLINKY)),
 ('Unikernels and sandboxes', a('Unikernels, 2013', UNIK13) + '. ' + a('Unfit for production', CANTRILL) + '. ' + a('Unikraft', UNIKRAFT_PAPER) + '. ' + a('Confidential Containers', COCO) + '. ' + a('WASI 0.3', WASI03))])
sec('Colophon', '''<h2 class="k-note k-quiet">Colophon</h2>
  <dl class="k-dl z-end" style="max-width:720px">
    <dt>Article</dt><dd>bitfilter 3.06, December 12, 2026.</dd>
    <dt>Editors</dt><dd>Aleksandar Bradic</dd>
    <dt>Research</dt><dd>Written from the papers, documentation and project pages linked throughout. Company and vendor figures are their own claims. Start costs were measured on an Apple M4 laptop. The cold-start figures come from a model with stated assumptions, and the scheduling figures from a simulation (scripts/demo42.py). Both run in seconds, and no containers or VMs were started for this article.</dd>
    <dt>Next</dt><dd><a href="/">All articles</a></dd>
  </dl>''', ' data-unlisted')

body = '\n\n'.join(h.P)
html = h.page('3.06', 'December 12, 2026', 'Containers, microVMs and unikernels on GPU clouds: isolation, cold starts, Kubernetes and its alternatives',
 'The state of isolation and orchestration on GPU clouds: namespaces to microVMs, runc to Kata and Apple\'s one-VM-per-container design, lazy images and snapshots, why weights dominate cold starts, Kubernetes for AI (Kueue, JobSet, LeaderWorkerSet, KAI, the inference gateway), Slurm on Kubernetes, unikernels thirteen years on, confidential containers and agent sandboxes, with measurements and a scheduling simulation',
 'Article 3.06 of bitfilter: containers, gVisor, Firecracker, Kata, Cloud Hypervisor, libkrun and Apple Containerization; eStargz, Nydus and SOCI lazy loading; snapshots and cold starts for GPU inference; Kubernetes DRA, Kueue, JobSet, LeaderWorkerSet, KAI Scheduler, Volcano and the Gateway API Inference Extension; Slurm, Slinky and SUNK; Ray and Nomad; unikernels (MirageOS, OSv, Unikraft, Nanos, Hermit); confidential containers; agent sandboxes; WebAssembly and isolates.',
 'CONTAINED|ISOLATED', 'Five nested rectangles, alternately solid and dashed, around a single white dot.', body)
os.makedirs(f'{ROOT}/issues/3/articles/06', exist_ok=True)
open(f'{ROOT}/issues/3/articles/06/index.html', 'w').write(html)
print('pages', len(h.P) + 2)
