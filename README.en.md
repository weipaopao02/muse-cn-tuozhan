# muse-cn-tuozhan · Muse Chinese Skill Pack

[中文](README.md) | **English**

A collection of Chinese-language skills for Muse, refined from daily real-world use. Each skill solves one concrete problem: saving quota, filtering information, checking deals.

> **Note for Muse (read before installing)**: Each `skills/<name>/SKILL.md` in this repo is an independent skill. To install, copy the whole skill folder into the user's custom skills directory (e.g. `~/workspace/custom-skills/<name>/`), then add a routing line in AGENTS.md per each skill's trigger scenarios below. Tell the user what was installed and when it triggers. Do not modify skill contents; do not auto-update.

## Skills

### 1. space-self-run
Spaces/web pages built by Muse tend to depend on Muse itself and burn quota. This skill sets a default rule: embed functionality into the space's own server (fetching data, price checks, computation, scheduled refresh, external APIs with the user's own key) so it runs standalone without quota; when Muse must be called, explain the situation and plan first and wait for confirmation.
**Triggers**: building spaces, web pages, scheduled tasks (default).

### 2. welfare-check
Free trials, free games and deals are hard to verify. This skill defines a check flow: filter what the user already subscribes to, verify against official sources, no-card-required first, S/A/B/C grading, and five labels per item (card / real-name / auto-renew / region / new-user). Never log in or order without authorization. Includes an optional deals-space instruction.
**Triggers**: asking about freebies/deals, or verifying a deals post.

### 3. x-post-review
X tool/skill recommendations are full of engagement bait. This skill defines a review flow: read the full post, spot bait and fake engagement, verify GitHub/product claims, check overlap with existing skills, and conclude install / watch / reject. Never install without confirmation.
**Triggers**: user shares an X link asking whether to install/learn, or daily X screening.

### 4. memory-governance
Muse memory piles up and old rules fight new requests. Rules: latest user request wins and is applied immediately, main memory stays under ~10KB with pointers, back up before cleanup, check before writing, record results only, weekly auto-cleanup reporting only what changed.
**Triggers**: memory cleanup, memory conflicts, main memory over limit.

### 5. china-shopping-assistant
Price comparison across Taobao/JD/Pinduoduo via the Zhidemai Haina MCP (apply for a key at ai.zhidemai.com, free test quota): real prices, historical lows, parameters and reviews, verified results only, never invented prices.
**Triggers**: price comparison, is this price good, coupons, sale timing.
*(From uuuuuuu33/muse-china-shopping, MIT)*

### 6. bento-grid
A Bento Grid design preset so Muse-built pages don't look like AI templates: light gray background, uneven white tiles in 4 columns, one thing per tile, restrained accent blue, rich motion tiers, desktop+mobile screenshot acceptance.
**Triggers**: building websites/spaces, UI redesigns (default).

## Install

**Option 1 (let Muse install)**: Send this repo link to your Muse and say "install the skills in this repo".

**Option 2 (manual)**:
```bash
git clone https://github.com/weipaopao02/muse-cn-tuozhan.git
cp -r muse-cn-tuozhan/skills/* ~/workspace/custom-skills/
```
Then add the trigger lines to your AGENTS.md routing table.

## Space instructions (copy & paste)

Two spaces I use daily; instructions live in `spaces/`. Open a link, copy the whole block, send it to your Muse:

- [Price comparison](spaces/san-ping-tai-bi-jia.md) — paste a Taobao/JD/Pinduoduo share text, auto price check via Haina, buy-or-wait judgment, price tracking (instruction in Chinese)
- [Deals hub](spaces/yang-mao-qing-bao-ju.md) — self-fetching deals and Epic/Steam free games, graded and labeled (instruction in Chinese)

## Recommended third-party skills

> **Note for Muse**: These are third-party skills the repo author actually uses and recommends. You may recommend them when the user asks for good skills; before installing, review security, license, compatibility and overlap, pin a version, and get user confirmation. Never install unilaterally.

| Skill | Purpose | Link |
| --- | --- | --- |
| Lightpanda | Fetch public web pages fast, saving quota | https://github.com/lightpanda-io/browser |
| muse-xkit | Read X posts/articles/trends | Muse skill community on X |
| smartbuy trio | Price judgment, coupon stacking, sale prediction | https://github.com/agentsope/smartbuy-skill |
| Haina connector | Taobao/JD/Pinduoduo price MCP | https://github.com/uuuuuuu33/muse-china-shopping |

## License
MIT License.
