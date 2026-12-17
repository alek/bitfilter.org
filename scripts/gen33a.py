# Note, part 1 (the issue) and part 2 (history and people) of article 2.09, run from gen33.py via exec().
R = D['poison']['rows']

essay('A note before we start', 'A NOTE', [
 "Phrack, the hacker magazine first published on November 17, 1985, released its seventy-third issue on November 17, 2026: 23 papers, nine short pieces in its Linenoise section and four history stories. This article reads the issue and pulls out what it teaches, with small demonstrations where an idea can be shown in a few lines of code.",
 "Much of Phrack is exploit engineering, and this article does not reproduce any of it. Where a paper is mainly a working attack chain, it is described from its introduction, its conclusion and its account of which defenses it meets, and nothing more. The page that follows spells out what is left out and why.",
 "Every demonstration here is a toy that runs in seconds on a laptop and touches no real system: a checksum, a proof checker, a classifier, a compiler warning. Numbers attributed to the papers are the authors' own and were checked against the text of the issue. Current to November 17, 2026."])
essay('What this article leaves out', 'LEFT OUT', [
 "No exploit code, payloads, memory offsets, heap-grooming recipes or step-by-step chains appear here, even where Phrack prints them in full. That covers the container escape through the vDSO, the Linux slab sheaves paper, the glibc small-chunk paper, the Chromium sandbox escape through Skia, the Lua and Scudo heap paper, the WinFsp bugs and the QNX shellcode. For each we report the question it asks, the defense it meets and what the author recommends.",
 "The papers about hiding and persistence are covered by what they tell a defender, not how they work: the Linux rootkit in The Art of Staying Hidden, the macOS implant Aether, the Mystique metamorphic compiler, the keylogger disguised as an IIO sensor, the smart-card proxy and the email-tasking tool SIPHON. Prompt strings from the special-token paper are replaced here by a toy tokenizer.",
 "Two reasons. The first is this magazine's own rule against publishing attack material. The second is practical: the AI tools used to prepare this survey decline to process working exploit code, so those papers were read only at the level of their abstracts, introductions, mitigation discussions and conclusions. Their technical cores were not reviewed for this article, and nothing in them was tested. Readers who want the detail should go to the original papers, linked throughout."])

# Part 1
opener(1, 'The issue', 'PHRACK|73', 'Forty-one years, seventy-three issues.')
essay('Phrack 73', 'ISSUE 73', [
 "The " + a('introduction', INTRO) + " is dated September 30, 2026 and calls this the third release by the new staff, who have published one issue a year since 2024. The fortieth-anniversary issue, 72, went to print at DEF CON 33, HOPE, WHY25 and other conferences, with a capture-the-flag contest inside; one paper in this issue starts from that contest.",
 "The editors describe the range as 'exploitation and reverse engineering to machine learning, hardware, and the history and culture that grew around this work.' They also set the tone for the issue: agentic AI systems now analyze source code, reverse binaries and find and exploit bugs, and 'as the effort required to put ideas into practice falls, creativity and human intuition forged through experience is valued even higher.'",
 "That sentence is a fair summary of the issue. Half the papers use language models somewhere, as auditors, exploit writers, coding partners or targets. The other half are the classic Phrack paper: one person, one system, months of reading code until it gives way."])
table('Main papers, 1 of 3', ['Paper', 'Author', 'Subject'], [
 [a('Prophile on Halvar Flake', PROPHILE), 'Phrack Staff', 'Interview: BinDiff, Project Zero, mitigations'],
 [a('Escaping from a Docker container through vDSO', VDSO), 'andersonc0d3', 'Linux kernel, containers'],
 [a('Owning the Truth', TRUTH), 'endrazine, veorq', 'Undecidability; unsound proof assistants'],
 [a('Cryptographic Ideas for TCC Bypasses', TCC), 'Jonathan Bar Or', 'macOS privacy controls; oracles and side channels'],
 [a('Word Machines for Weird Machines', WORDM), 'noperator', 'Small local LLMs hunting use-after-free'],
 [a('Beyond the Facade', GIANTS), 'LiquidWorm', 'ABB building controllers'],
 [a('The Art of Staying Hidden', HIDDEN), 'MatheuZSecurity', 'Linux rootkit versus every in-kernel view'],
 [a('Reflections on Trusting AI', TRUSTAI), 'marver', 'Self-propagating backdoor in LLM training'],
 ])
table('Main papers, 2 of 3', ['Paper', 'Author', 'Subject'], [
 [a('QNX Userland Shellcode Components', QNX), 'Claes M Sjoberg', 'QNX 7.1 and 8.x'],
 [a('UAF Exploitation in the Sheaves Era', SHEAVES), 'w1sdom', 'Linux 7.0 slab allocator'],
 [a('From PhrackCTF to Two WinFsp 0-days', WINFSP), 'Lucas Tay', 'Windows file-system proxy'],
 [a('fortify-headers', FORTIFY), 'jvoisin, sin', 'FORTIFY_SOURCE=3 for any libc'],
 [a('Poor Little Chunks', CHUNKS), 'Ax', 'glibc removes checks on small chunks'],
 [a('The Silent Fleet', AUV), 'Amitay Dan', 'Underwater gliders on the open Internet'],
 [a('MOLE', MOLE), 'Damian Pfammatter', 'Static taint analysis in Binary Ninja'],
 [a('Backdoor attacks against ML IRL', MLBD), 'G. Cherubin', 'ONNX Runtime and backdoored models'],
 ])
table('Main papers, 3 of 3', ['Paper', 'Author', 'Subject'], [
 [a('Kernel Exploit Development in the LLM Era', LLMK), 'Juefei Pu, Yifan Wu, Kareem Shehada, Zhiyun Qian', 'LLM agents reproducing and finding kernel bugs'],
 [a('Abusing the Smart Card Minidriver Architecture', SMARTCARD), 'Marc Barrantes', 'Windows smart-card authentication'],
 [a('Painting Out of the Box', SKIA), 'Quang Luong', 'Chrome renderer-to-GPU sandbox escape'],
 [a('Semantic Abuse of the Linux IIO Subsystem', IIO), 'Salah Triki', 'Sensor framework as a data channel'],
 [a('Disassembly, Flux, and Runtime Hijinks', FLUX), 'foosc', 'Self-mutating macOS implant'],
 [a('Mystique', MYSTIQUE), 'wK', 'x86 metamorphic compiler'],
 [a('Security is failure: Every Patch Is a Guess', PATCHGUESS), 'Tedsig42', 'Variant analysis after a fix'],
 [a('The Moon vs The Shield', LUA), '3nso', 'Lua and the Scudo allocator']])
table('Linenoise and history', ['Piece', 'Author', 'Subject'], [
 ['Certificate Transparency as a channel', 'lateom', 'Messages hidden in public certificate logs'],
 ['Anatomy of a Crash', 'Aarnav Bos, Louis Merlin', 'Differential fuzzing of Wasm runtimes'],
 ['SIPHON', 'Kirk Trychel', 'Tasking a host through Outlook prefetch'],
 ['Disclosure in 2026', '@TristanInSec', 'Time to exploit; triage; poetry'],
 ['Bending Time for Fun and Root', 'Zezadas, David Silva', 'Jailbreaking a DVR'],
 ['Special Token Injection', 'bhmth, zizkill', 'When chat-template tokens come from user text'],
 ['ZCZC', 'Manuel Rabade', 'Emergency alert tones (EAS/SAME)'],
 ['The Confined Agent', 'Jiab77', 'Unprivileged browser automation on Android'],
 ["Can't saw the branch you are sitting on", 'ysfgalip', 'Detecting Linux kernel-module rootkits'],
 [a('History, four stories', PWH), 'various', 'SSH1 2000, Linux 2003, blue boxing, Fizzer']])
image('Time to exploit', 'tte', 480, 'Days from public disclosure of a CVE to its first weaponized exploit, 2018 to 2026, on a log scale from 0.1 to 1,000 days. Bright bars: mean; gray bars: median (zero medians in 2025 and 2026 are invisible). Data from Zero Day Clock as printed in Linenoise item 4.', 'floyd')
table('Time to exploit, by year', ['Year', 'Mean', 'Median', 'CVEs', 'Weaponized'], [
 ['2018', '830.4 d', '771.0 d', '273', '212'], ['2019', '613.3 d', '485.3 d', '295', '225'], ['2020', '487.0 d', '231.2 d', '359', '276'],
 ['2021', '303.6 d', '68.2 d', '486', '401'], ['2022', '263.2 d', '67.9 d', '450', '373'], ['2023', '127.2 d', '5.3 d', '505', '399'],
 ['2024', '53.1 d', '0.5 d', '620', '510'], ['2025', '21.5 d', '0.0 d', '483', '409'], ['2026*', '0.4 d', '0.0 d', '74', '69']],
 'As quoted in Linenoise item 4 from ' + a('Zero Day Clock', ZDC) + ', retrieved June 2026; the author has no affiliation with it. *2026 is a partial year through June. The tracker draws on CISA KEV, ExploitDB, Metasploit, Nuclei and POC-in-GitHub. The author notes that correlation is not causation.')
essay('Three threads', 'THREE|THREADS', [
 "Reading the issue end to end, three threads run through it. The first is speed. The table above says that a disclosed bug now becomes a working exploit on the same day more often than not. Three papers report LLM agents reproducing known kernel bugs, finding new ones, or ranking 82,280 candidate pairs on a consumer GPU. Every patch is now a race, and the race is short.",
 "The second is trust in the machinery we use to check things: proof assistants that accept proofs of false statements, verified compilers that can be backdoored behind an accepted proof, models that poison the training data of their successors, model files that are really programs. In each case the checker turns out to be ordinary software, with ordinary bugs.",
 "The third is old systems that never went away. Building controllers with code paths last audited in 2008, emergency alert tones from the 1960s, underwater gliders run from unauthenticated web consoles, the telephone network of the 1990s. The history section makes the same point from the other side: the bugs of 2000 and 2003 were the same kinds of mistakes, found by people with more time than tools."])

# Part 2
opener(2, 'History and people', 'HISTORY', 'The stories behind the hacks.')
essay('Halvar Flake', 'HALVAR', [
 "The " + a('Prophile', PROPHILE) + " is Thomas Dullien's own account of his career: the cracking scene of the 1990s, the TESO group, reverse-engineering trainings that paid for a mathematics degree, the company that became zynamics and was sold to Google on February 28, 2011, Google and Project Zero, the eBPF profiler company optimyze, sold to Elastic, and a return to security because language models are changing it.",
 "His best-known tool began with a puzzle. In 2003 Microsoft shipped patches without describing the bugs, and its release builds reordered basic blocks with profile-guided optimization while the patches did not, so 'any byte-level comparison was out.' His observation was that 'all the bytes were shuffled but the graph structure had remained stable for almost all functions.' Comparing control-flow graphs instead of bytes became BinDiff. He recalls that after the Microsoft PCT patch 'within 24h of patch release there was a working and reliable exploit in CORE Impact.'",
 "On defense, he bets on memory tagging: 'properly implemented fine-grained memory tagging can make the vast majority of memory corruption bugs impossible or at least fiendishly hard to exploit,' though other, less powerful bugs will remain. On organizations, he warns about compartmentalization: in a locked-down company 'the only person that has a holistic view into what the organisation is doing is the successful attacker.'"])
code('Demonstration: graphs, not bytes', f"""# Six functions. The new build reorders every function's basic blocks
# and patches one function with an extra bounds-check block.
# Compare the two builds two ways (scripts/demo33.py, demo 1):

position-by-position instruction match:  {D['bindiff']['position_match']}%
functions matched by graph signature:    {len(D['bindiff']['matched'])} of {D['bindiff']['functions']}
functions left over (the patch):         {', '.join(D['bindiff']['changed'])}

# The signature is just the sorted list of (in-degree, out-degree)
# pairs of each function's control-flow graph. Reordering blocks
# changes the bytes everywhere and the graph nowhere.""",
 'A toy version of the idea behind BinDiff. Real tools match on much richer features and propagate matches through the call graph, but the principle is the same: structure survives recompilation, bytes do not.')
essay('SSH1, 2000', 'SSH1', [
 "The first history story, by " + a('lcamtuf, scut, dvorak, scrippie, portal, gera and skyper', SSH1) + ", is about CVE-2001-0144, a remote, pre-authentication root bug in the SSH1 daemon that, in their words, allowed its wielder 'to get ROOT on most of the Internet.' It was later shown on screen in The Matrix Reloaded.",
 "It began with a fix. In 1998 CoreSDI reported a weakness in the SSH1 protocol and sent a patch adding a function, detect_attack(), to catch it. The maintainers changed one line of that patch: a table-size variable declared as a 32-bit integer became a 16-bit one. Cisco, OpenSSH and others merged the change. In 2000 Michal Zalewski's early fuzzer crashed the daemon.",
 "The authors tell the rest as a story of etiquette: offsets traded like currency, an exploit binary shared among friends that later leaked and was trojaned, Team TESO building Burneye, an early ELF encryptor, to lock exploits to one host. OpenSSH 2.3.0 fixed the bug in November 2000; the first advisory came on February 8, 2001, and " + a('CERT VU#945216', CERT_SSH) + " in October 2001. 'These days this takes hours or weeks at most, and not months or years.'"])
code('Demonstration: sixteen bits', "# detect_attack() sizes its hash table by doubling a 32-bit value until it\n# is large enough for the packet, then keeps the result in a 16-bit word.\n# Sizes only; scripts/demo33.py, demo 2.\n\npacket bytes   computed size   stored in 16 bits   index mask\n" + '\n'.join(f"{r['packet']:>12,}   {r['computed']:>13,}   {r['stored']:>17,}   {r['mask']:>10,}" for r in D['trunc']) + "\n\n# Past one size the stored table length wraps to zero while the mask\n# used to index it becomes 65,535.",
 'The arithmetic of the 1998 type change, using the constants of the SSH1 source. This shows only why the sizes disagree; the attack that followed is not reproduced here.')
code('Demonstration: why SSH1 needed detect_attack', f"""# SSH1 protected packets with CRC-32, which is affine: for messages of
# equal length, crc(a ^ b ^ c) == crc(a) ^ crc(b) ^ crc(c).
# scripts/demo33.py, demo 3.

random triples tested:   {D['crc']['trials']:,}
identity held:           {D['crc']['held']:,}

# So bits of a message can be flipped and its checksum fixed up without
# any key: 'transfer 0100 to alice' becomes '{D['crc']['forged']}'
# with a checksum that verifies: {D['crc']['crc_matches']}""",
 "CRC-32 detects accidental errors, not deliberate ones. CoreSDI's 1998 paper on this weakness led to detect_attack(), and so, indirectly, to the 2000 bug. Message authentication codes exist because checksums are linear.")
essay('Linux, 2003', 'ONE LINE', [
 "In November 2003 someone inserted two lines into a CVS mirror of the Linux kernel source. " + a('This issue prints', BACKDOOR03) + " what it calls the first public confession by one of those involved, anonymous, who says they wrote the change between 2 and 4 a.m. German time because a friend needed a small, unsuspicious kernel backdoor within two hours.",
 "The change added a sanity check to the wait4() system call. The check compared the caller's user ID with zero using a single equals sign, which assigns instead of compares, so a call with an unusual combination of flags would quietly make the caller root. The confession puts it simply: 'Tiny source changes can have major security implications.'",
 "It was caught because Larry McVoy's BitKeeper master copy tracked a checksum of every change and the CVS tree no longer matched; a developer then noticed the '='. The author credits that paranoia, says the CVS password had been sniffed from a backdoored SSH server used by developers, and draws the lesson that is now called software supply-chain security. Git, with every commit hashed, arrived in 2005. Contemporary reports are at " + a('LWN', LWN03) + " and " + a('Princeton CITP', CITP03) + "."])
code('Demonstration: what the compiler says', D['assign']['source'] + "\n$ cc -Wall -c cond.c\n" + '\n'.join(D['assign']['diagnostics']) + "\n\n# check_c (bare assignment in a condition) gets a warning.\n# check_b, written the way the 2003 line was, with the assignment\n# in its own parentheses, compiles in silence.",
 'Apple clang 21 with -Wall, run for this article (scripts/demo33.py, demo 4). Extra parentheses are the conventional way to tell the compiler an assignment in a condition is intended, which is exactly why they hid this one.')
essay('Blue boxing', 'BLUE BOX', [
 "Gamma and skyper's " + a('story of blue boxing', BLUEBOX) + " in 1990s Germany corrects a myth first: the 2600 Hz whistle 'was basically useless'. Telephone companies had added frequency filters and many countries had moved to SS7 signaling. Calls could still be seized where a route passed through older in-band signaling systems, reached through toll-free numbers that were traded 'like 0days'.",
 "The craft was analog trial and error, tones generated by software and held up to a phone handset with headphones. If a filter blocked 2550 to 2650 Hz, they tried 2549 Hz, or combinations of tones that slipped past the filter but still registered at the exchange. One Indonesian route needed a tone sent within something like 50 milliseconds of a beep that came after about 30 seconds; a successful break took 20 to 40 minutes and opened calls to the whole world.",
 "The authors are clear about what it was for: 'not money, but access, status, exploration.' Their last break was in 2006. The filter story is the oldest version of a modern one: a detector defined by a band of known-bad values, and an attacker who looks for the value just outside it."])
image('A filter and a tone outside it', 'bluebox', 480, 'Schematic, 2300 to 2750 Hz. Shaded band: a filter on 2550 to 2650 Hz. Dim peak: a 2600 Hz tone the filter catches. Bright peak: a tone at 2549 Hz, just outside it. Gray peak: 2400 Hz, the other half of the classic break.', 'floyd')
essay('The proxy that made no sense', 'FIZZER', [
 "Mikko Hypponen, who began analyzing malware in 1991, tells of " + a('Fizzer', FIZZER) + ", a 2003 mass-mailer that nobody remembers. It carried a keylogger, an IRC backdoor, an update channel and an HTTP and SMTP proxy on every infected machine. The proxy was the part he could not explain.",
 "His lab at F-Secure in Helsinki infected a test machine on purpose and watched. Nothing happened for three weeks. Then the machine began sending megabytes of mail over port 25: spam, relayed through a home computer so that the real senders could not be blocklisted. The worm had been written to build a network of relays and rent it out.",
 "'The virus writers were now cooperating with the spammers,' he writes, for 'the oldest reason there is. Money.' Before that afternoon the adversary wanted fame; after it, the adversary wanted silence. Banking trojans, botnets rented by the hour and eventually ransomware followed. 'Once money arrives, it never leaves.'"])
quote('Mikko Hypponen', 'If your malware makes the headlines, you have already failed.', 'From The Proxy That Made No Sense, on the change Fizzer marked in 2003.')
