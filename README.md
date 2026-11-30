# Real Reel Skill

One AI skill that takes an Instagram Reel from a topic to a script you can record.

Shaped by pattern research on over 8,000 real Instagram Reels from top AI and coaching creators.

On your phone? Open this on a computer to install it.

Tell your AI what the Reel is about, or paste a script you already have. It picks the right steps and runs them in order:

1. **Angles:** turns your topic into a few genuinely different concepts. You pick one.
2. **Hook:** writes the first two seconds as distinct options, each with the spoken line, the on-screen text and the visual. You pick one.
3. **Draft:** builds the draft from your words. Type a few rough bullet points or paste a voice-note transcript, and it shapes them into a timed script.
4. **Sharpen:** makes the script more shareable, or turns a belief you hold into a bold take that names the other side.
5. **Re-hooks:** finds where viewers would swipe away and writes a beat to win them back at each point.
6. **Final script:** every spoken line with its timing, the on-screen text beside it, and the one thing to check before you hit record.

It stops where you have a real choice: picking the concept and picking the opening. Say "run it all" and it makes those picks for you and runs to the final script, pausing once to ask for your own words if you have not given them yet. Ask for one step by name, like "just give me reel hooks", and you get only that.

Built for coaches and online business owners who script and record their own talking-head Reels. It works on the spoken script and the on-screen text. Written posts, carousels, LinkedIn, X and Reel captions are out of scope.

By Engine For Impact (Joe Olive). Community: https://www.skool.com/mastering-claude-for-coaches/about

## Install

**Recommended: the Claude app, on the web or desktop.**

1. Turn on code execution, which skills need: Settings, then Capabilities, then **Code execution and file creation** (called **Create and edit files** in the newer Settings layout).
2. Open **Customize**, then **Plugins**, then **Add**, then **Add marketplace**, and paste `https://github.com/joeoliveimpact/real-reel-skill`.
3. Select Real Reel Skill and add it.

This skill gets improved over time. To pull the newest version, open **Customize**, then **Plugins**, and click **Update** on the real-reel-skill marketplace.

It is saved to your account, so it also works in Cowork, and in Claude Code when you sign in with the same account. On Team and Enterprise plans, an Owner decides whether you can add your own marketplaces, and on Enterprise an Owner turns on skills and code execution for everyone.

Other ways in:

- **Claude Code:** run `/plugin marketplace add joeoliveimpact/real-reel-skill`, then `/plugin install real-reel-skill@real-reel-skill`. To get every update automatically, run `/plugin`, open the **Marketplaces** tab, select **real-reel-skill** and turn on **auto-update**. It is off by default for marketplaces outside Anthropic's own.
- **Upload the zip (every plan, Free included, but it never updates):** with code execution on, download [real-reel-skill.zip](https://github.com/joeoliveimpact/real-reel-skill/raw/main/real-reel-skill.zip). In Claude, open **Customize**, then **Skills**, click **+**, then **Create skill**, then **Upload a skill**, and choose the zip. On a Mac, Safari may unzip the download automatically: right-click the folder, choose **Compress**, and upload that zip.
- **Any other agent (Codex, Cursor and others), untested:** needs Node.js. Run `npx skills add joeoliveimpact/real-reel-skill`.

## Try it

- "I want to make a Reel about why coaches should stop posting every day. Run it all. My points:
  - going daily burned me out by month 3
  - 3 good reels a week beat 7 lazy ones"
- "Here's my Reel script. Make this more viral without losing my voice."
- "Unpopular opinion: discovery calls are a waste of time. Turn this into a Reel."
- "People drop off halfway through this one. Keep them watching."

## What it will not do

- **Invent evidence.** No statistics, client results, studies or quotes you did not give it. A claim without support gets a question or a bracketed gap, not a made-up number.
- **Fake your voice.** The script is built from your words. Where a line needs something only you know, it asks.
- **Rewrite a frozen script.** Say a script is final, or ask for suggestions, and you get proposals paired with the exact lines they would replace.

It also refuses to sanitize your words. Blunt, funny and crude lines are yours to keep: the guardrails limit factual claims, not vocabulary.

## Licence and credits

MIT. See `LICENSE` for the full text. The methods it adapts are credited in `CREDITS.md`.
