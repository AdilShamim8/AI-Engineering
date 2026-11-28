# Selecting Companies & Interviews

> Added November 28, 2026. This guide covers the selection side of the job search: which companies to target, which interviews to accept or decline, and how to sequence them — the decisions that happen *before* any interview prep matters. It pairs with [Get Hired](03-get-hired.md) (preparation) and [After the Interview](04-after-the-interview.md) (offer decisions). Job-market claims elsewhere in this section are dated anecdotes; treat the frameworks here as the durable part.

---

## Why Selection Is a First-Class Skill

Most candidates spend 100% of their effort on interview performance and near-zero on which interviews to take. That allocation is backwards at the margins: a mediocre candidate targeting the right 15 companies outperforms an excellent candidate spraying 200 applications. Selection compounds — every hour spent on a low-probability, low-fit interview is an hour not spent on a high-probability one, and take-homes routinely consume 4–10 hours *per company* before you ever meet an engineer.

Selection also determines leverage. Interviewing while employed, with competing offers in hand, from a shortlist of companies you actually want, is a completely different negotiation posture than interviewing out of urgency. The frameworks below exist to protect your two scarce resources: preparation hours and calendar weeks.

---

## Build a Target List: The Three-Tier Structure

Structure your search in tiers, and manage them differently:

| Tier | Definition | Typical size | How to treat them |
|------|-----------|--------------|-------------------|
| **Reach** | Dream companies where your profile is below their typical bar | 3–5 | Interview last, after you're warmed up; expect rejection as the base case |
| **Target** | Strong mutual fit — your skills match, their product interests you | 8–12 | The core of your effort; where offers actually come from |
| **Safety** | Good-enough fit, higher probability of offer | 3–5 | Interview *first* to build reps and confidence; don't apply so early that offers expire |

How to fill each tier, in order of signal quality:

1. **Product conviction.** Would you use the product? Can you explain, in two sentences, why their AI feature matters? If you can't form an opinion, you'll struggle in "why this company?" rounds — and you'll resent the job within a year.
2. **Technical direction.** Does the team build with the stack you want to grow in (agents, RAG, evaluation, inference)? Check their engineering blog and job description for real systems, not buzzwords.
3. **AI-native vs. AI-adjacent.** Companies whose core product is AI (foundation labs, AI-first startups) go deeper in interviews and expect more current knowledge; companies *adding* AI features to an existing product often offer more scope to shape the practice but less AI-native mentorship. Both are valid — know which you're choosing.
4. **Stage and risk.** Seed/Series A: broad scope, undefined role, equity lottery. Series B–D: established product, still fast. Public/big tech: standardized levels, structured learning, less chaos. Match to your risk tolerance and life situation, honestly.
5. **Growth evidence.** Hiring, shipping, and learning in public (changelogs, blogs, open source) beat any "disrupting X with AI" pitch deck.

## Evaluate a Company Before Investing Interview Hours

For each target, spend 30–60 minutes on a pre-interview audit — a fraction of the cost of one take-home:

- **The role reality check.** Read the job description against [Reality vs. postings](../role/05-reality-vs-postings.md). A "Senior AI Engineer (RAG)" posting that lists 20 technologies across the full stack is usually a generalist role with AI branding. Decide if that's the job you want.
- **The team signal.** LinkedIn: does the team have AI engineers with public work? A company hiring its *first* AI engineer is a founding-engineer role — high autonomy, zero mentorship, undefined evaluation. Great for some careers, wrong for others.
- **The interview process itself.** A process that demands a 10-hour unpaid take-home before any human conversation, or refuses to share the process shape at all, tells you how they'll treat your time as an employee. See [exploitative take-homes](questions/06-home-assignments.md) for the red flags.
- **The market read.** Check [compensation comparison](07-global-compensation-and-job-market.md) for how to gather evidence on bands — and [trends](05-trends.md) for the market context, keeping in mind both are dated snapshots.
- **The mission test.** Write your honest answer to "why do you want to work here?" If you can't write one you'd say out loud without cringing, either research more or drop the company. Generic enthusiasm is detectable and fatal in final rounds.

## Which Interviews to Accept, Decline, and Sequence

**Accept** when the company is in any tier and you'd genuinely consider an offer, or when the interview reps are worth it (a safety-tier company interviewing for the same format as your targets is free practice).

**Decline or defer** when: you wouldn't accept an offer at any number (it's polite to say so early — "I'm not actively interviewing, but I'd love to stay in touch"); the process demands more unpaid time than the role justifies *and* the company isn't in your target tier; or you're not prepared yet and the company is a reach — a wasted reach attempt usually means a 6–12 month cooling period before you can re-interview there.

**Sequencing rules that matter:**

1. **Interview your safeties first.** You want your target-tier interviews to happen when you're sharp, and your reach interviews last, when you're at your best.
2. **Overlap competing processes deliberately.** Offers are negotiating leverage only if they're live simultaneously. If your dream company moves slowly (AI-native companies with 7-step processes can take 5–7 weeks), start early enough that other offers can arrive while it's still live. Never let an exploding offer from a safety-tier company force a decision on a target-tier process you haven't finished — if that happens, ask for an extension (common and usually granted), not a rushed decision.
3. **Cap concurrent processes at 3–4.** Every active process costs prep hours (company-specific) and calendar hours (interviews, take-homes). Beyond 4, quality degrades everywhere.
4. **Don't interview to "see what's out there."** Processes are costly, rejection burns re-application windows, and offer-decline cycles burn goodwill in a small industry. Shop with intent.

## Company-Type Match: Which Interviews Favor Your Profile

Different company types evaluate different strengths. Aim where yours win:

| Your profile strength | Favors | Why |
|---|---|---|
| Production engineering (backend, on-call, cost) | AI-adjacent mid-size and big tech | They need people who make AI features *survive* production, not research novelty |
| Fast prototyping, breadth | Seed/Series A startups | One-person AI team = you build everything; interviews prize velocity over depth |
| Evaluation rigor, measurement | AI-native companies and platform teams | They've learned demos lie; eval thinking is their scarcest skill (see [the evaluation course](../105_AI-Evaluation/course/README.md)) |
| Research literacy, math | Foundation labs, research engineer roles | Their loops test theory depth; see [the theory bank](questions/01-theory.md) for the level expected |
| Domain expertise (health, law, finance) | Vertical AI companies | Domain context is their moat; you'd be the domain-expert-engineer, not the deepest AI engineer |
| Security background | Agent infrastructure, enterprise AI | Post-injection-awareness, security-minded AI engineers are scarce |

The interview format is a tell, too: a company whose loop is mostly live RAG/agent building tests exactly what it values; one that leans on DSA-heavy whiteboards is importing generic SWE process — fine, but know that your AI differentiation matters less there.

## The Decision Log: Keep Score, Correct Weekly

Maintain a simple log per company: tier, process stage, hours invested, next step, deadline, and your honest interest level (1–5) — re-scored after each stage. Two review questions, weekly:

1. **Are offers tracking to overlap?** If your fastest process is at offer stage and your favorite hasn't scheduled round two, act: nudge recruiters honestly ("I have a competing process that may produce an offer by X — can we accelerate?").
2. **Where are hours actually going vs. the tier?** Take-homes quietly consume target-tier hours at safety-tier companies. Cap any single company at its tier's budget (reach: prep hard, it's few companies; safety: minimal, they're reps).

The log also protects against the two classic endgames: getting so invested in a long process that you accept a mediocre offer (sunk cost), and holding so many options open that your favorite expires first.

---

<!-- nav-footer -->
---

**Navigate:** [← 05. Trends](05-trends.md) · [Section hub](README.md) · [07. Compensation comparison →](07-global-compensation-and-job-market.md) · [Site index](https://adilshamim8.github.io/AI-Engineering/)
