# 🔍 Findings

> Research, discoveries, and constraints uncovered during the project.

---

## Discovery Answers

1. **🎯 North Star**: Auto-post Instagram content to X account 3x/day.
2. **🔗 Integrations**: X (Twitter) API (Access Token & Secret ready).
3. **📦 Source of Truth**: Instagram public account.
4. **🚀 Delivery Payload**: Post to X.
5. **⚖️ Behavioral Rules**: Don't post the same reel twice.

---

## Research Notes

1. **Instagram Public Scraping**: 
   - Official API requires Facebook Login and Business Accounts.
   - Public scraping (e.g., `instaloader` or `apify` via public endpoints) is often needed for simple public account scraping without auth. We will need to decide on the most stable approach for this.
2. **X API**: 
   - Requires API Key, API Key Secret, Access Token, Access Token Secret.
   - Media upload is a 3-step process (INIT, APPEND, FINALIZE) before creating the tweet. Requires `tweepy` or similar library.

---

## Constraints & Gotchas

> Will be populated as issues are discovered.
