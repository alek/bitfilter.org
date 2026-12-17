# References for article 3.02 (KV-cache security), run from gen38.py via exec().
# Timing and scheduling side channels
AUDIT = '2502.07776'; AUDIT_ICML = 'https://proceedings.mlr.press/v267/gu25b.html'
EARLYBIRD = '2409.20002'
PROMPTPEEK = 'https://www.ndss-symposium.org/ndss-paper/i-know-what-you-asked-prompt-leakage-via-kv-cache-sharing-in-multi-tenant-llm-serving/'
INPUTSNATCH = '2411.18191'; SAVINGS = '2611.20291'; KVGOV = '2608.09225'
# Network-observable channels
KEYLOG = 'https://www.usenix.org/conference/usenixsecurity24/presentation/weiss'
CLOUDFLARE = 'https://blog.cloudflare.com/ai-side-channel-attack-mitigated'
WHISPER = '2511.03675'
WHISPER_BLOG = 'https://www.microsoft.com/en-us/security/blog/2025/11/07/whisper-leak-a-novel-side-channel-cyberattack-on-remote-language-models/'
SPEC = '2411.01076'
# Reading the cache, memory residue
SHADOW = '2508.09442'; DEPTH = 'https://www.usenix.org/conference/usenixsecurity25/presentation/dong-tian'
LEFTOVER = '2401.16603'; LEFTOVER_BLOG = 'https://blog.trailofbits.com/2024/01/16/leftoverlocals-listening-to-llm-responses-through-leaked-gpu-local-memory/'
LEFTOVER_CERT = 'https://kb.cert.org/vuls/id/446598'
# Integrity
CACHEME = 'https://www.ndss-symposium.org/ndss-paper/cache-me-catch-you-cache-related-security-threats-in-llm-serving-frameworks/'
BITFLIP = '2604.17249'; HIJACK = '2607.19957'; R2ECAP = '2610.22873'
# Defenses and policies
VLLM_SALT = 'https://docs.vllm.ai/en/latest/design/prefix_caching.html'
OPENAI_CACHE = 'https://developers.openai.com/api/docs/guides/prompt-caching'
CLAUDE_CACHE = 'https://platform.claude.com/docs/en/build-with-claude/prompt-caching'
SAFEKV = '2508.08438'; CACHEPRUNE = '2605.23640'
TINFOIL = 'https://tinfoil.sh/blog/2026-07-14-secure-prompt-caching'
SOK = '2611.34623'
# Large caches as memory
CAG = '2412.15605'; KBLAM = '2410.10450'; MEMORY3 = '2407.01178'
DROIDSPEAK = 'https://www.usenix.org/conference/nsdi26/presentation/liu-yuhan'
# Earlier bitfilter articles
BF_KV = '/issues/2/articles/10/'; BF_PHRACK = '/issues/2/articles/09/'; BF_MEANING = '/issues/1/articles/04/'
BF_INFRA = '/issues/1/articles/12/'
