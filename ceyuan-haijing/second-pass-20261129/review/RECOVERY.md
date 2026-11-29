# Execution interruption and recovery

The execution environment became unavailable during the attempted first-reading commit of ceyuan-012.15. On recovery at 2026-11-29T02:15:28Z, the ledger and progress log both ended at ceyuan-012.14 (308 units). No correction row, event, computational certificate, or changed English for ceyuan-012.15 had been written. Every Chinese field in all821 units still matched the supplied edition exactly. Review resumes with ceyuan-012.15.

The scheduled checkpoint intervals 2, 3, 4 elapsed while execution was unavailable. No checkpoints were fabricated or backdated. The next checkpoint remains on the original45-minute cadence; its archive number follows the last actually created archive. The scheduler now distinguishes elapsed schedule intervals from the number of archives actually created, avoiding a burst of retrospective archives after an outage.
