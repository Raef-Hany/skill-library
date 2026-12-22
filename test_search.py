"""Checks search quality on tasks worded differently from the skills' own trigger phrases.

    python test_search.py

When you add a skill, add a task for it here.
"""
from concurrent.futures import ProcessPoolExecutor

import search

# (task, skills that would be a right answer)
TASKS = [
    ("our bakery never appears when people nearby look for bread on their phone", ["seo-tools-and-audits"]),
    ("find out why google has not picked up my new pages", ["seo-tools-and-audits"]),
    ("I want chatbots to mention our company when people ask for recommendations", ["ai-seo-11-concepts", "seo-tools-and-audits"]),
    ("reach out to 50 local dentists who have never heard of us", ["sellbird-cold-email-outreach"]),
    ("the dashboard takes 8 seconds to open and hits the database hundreds of times", ["speed-up-slow-web-app"]),
    ("postgres does a full table scan every time users search orders", ["speed-up-slow-web-app"]),
    ("make sure one user can't run up our OpenAI costs", ["prevent-surprise-app-bills"]),
    ("people create dozens of accounts to keep getting the free plan", ["prevent-surprise-app-bills"]),
    ("two requests at the same time let a user spend the same balance twice", ["prevent-surprise-app-bills"]),
    ("check whether strangers can read other customers' rows in our supabase database", ["vibe-coded-app-prelaunch-risk-audit", "cloudflare-security-audit-skill"]),
    ("look for exploitable holes in this repository before we go live", ["cloudflare-security-audit-skill", "vibe-coded-app-prelaunch-risk-audit"]),
    ("are we allowed to send promotional SMS to everyone who signed up", ["vibe-coded-app-prelaunch-risk-audit"]),
    ("build the page where users type the code we texted them", ["otp-verification-screen"]),
    ("the assistant keeps editing files it shouldn't and loses track of decisions from yesterday", ["vibe-coding-project-docs-system"]),
    ("write documentation files so a new AI session understands this project", ["vibe-coding-project-docs-system"]),
    ("rewrite this newsletter, it reads like a robot wrote it", ["human-writing-skill-from-wikipedia"]),
    ("which add-ons are worth adding to my coding assistant", ["claude-skills-by-job", "most-installed-claude-skills", "claude-code-plugins-top-5"]),
    ("I have too many extensions loaded and the context window fills up fast", ["claude-skills-by-job", "claude-code-plugins-top-5"]),
    ("how can I tell if a skill from github is malicious before adding it", ["most-installed-claude-skills", "claude-skills-by-job"]),
    ("the landing page screams that a chatbot designed it", ["ai-slop-design-tells", "claude-website-design-stack", "design-polish-checklist", "fix-ai-slop-ui-component-kits", "deslop-ui-redesign-passes", "claude-design-plugins"]),
    ("swap our handmade dialogs and dropdowns for a proper accessible library", ["fix-ai-slop-ui-component-kits"]),
    ("the admin panel spacing and colours are a mess, restyle it step by step", ["deslop-ui-redesign-passes"]),
    ("final visual pass on the marketing site before we publish", ["design-polish-checklist"]),
    ("inner corners of the card don't line up with the outer corners", ["css-details-10-rules"]),
    ("full height section gets cut off by the mobile browser toolbar", ["css-details-10-rules", "design-polish-checklist"]),
    ("elements in the dark theme all look flat", ["css-details-10-rules"]),
    ("require users to keep pressing the button for two seconds before removing data", ["high-craft-ui-transitions"]),
    ("the on/off switch feels lifeless when clicked", ["high-craft-ui-transitions", "web-microinteractions", "ux-animation-20-principles"]),
    ("throw paper streamers on screen when the user finishes onboarding", ["ui-transitions-named-list-20", "ux-animation-19-terms"]),
    ("wiggle the input when the password is wrong", ["ui-transitions-named-list-20"]),
    ("let people drag cards into a new order smoothly", ["web-microinteractions"]),
    ("how many milliseconds should a modal take to open", ["ux-animation-20-principles"]),
    ("draw attention to the middle plan on the pricing page", ["ux-animation-19-terms"]),
    ("clicking a thumbnail should grow it into the full detail page", ["ui-before-after-tips", "web-microinteractions"]),
    ("show the like instantly instead of waiting for the server", ["ui-before-after-tips", "speed-up-slow-web-app"]),
    ("product breaks apart into its components as you scroll", ["named-website-effects"]),
    ("turn a portrait photo into thousands of moving dots", ["named-website-effects"]),
    ("background moves slower than the foreground while scrolling", ["website-skills-designer-animator-library", "named-website-effects"]),
    ("let the agent read our design files and compare screenshots with what it built", ["claude-website-design-stack"]),
    ("set up a react design system made by a big tech company", ["claude-design-plugins"]),
    ("rank higher when someone searches plumber near me", ["seo-tools-and-audits"]),
    ("get our startup quoted in answers from perplexity", ["ai-seo-11-concepts", "seo-tools-and-audits"]),
    ("contact potential buyers by email and let me approve each message", ["sellbird-cold-email-outreach"]),
    ("our list page fires a separate SQL statement for every row", ["speed-up-slow-web-app"]),
    ("photos at the bottom of the page slow down the first load", ["speed-up-slow-web-app"]),
    ("a bot is requesting text codes to thousands of foreign numbers", ["prevent-surprise-app-bills"]),
    ("limit how big the files are that customers can send us", ["prevent-surprise-app-bills"]),
    ("a blind customer says they can't use our checkout", ["vibe-coded-app-prelaunch-risk-audit"]),
    ("anyone can call our admin API without logging in", ["cloudflare-security-audit-skill", "vibe-coded-app-prelaunch-risk-audit"]),
    ("phone keyboard should offer the login code automatically", ["otp-verification-screen"]),
    ("keep a log of why we made each technical choice for the AI to read", ["vibe-coding-project-docs-system"]),
    ("my instagram captions sound fake", ["human-writing-skill-from-wikipedia"]),
    ("challenge my plan with hard questions before I start coding", ["most-installed-claude-skills", "claude-skills-by-job"]),
    ("have the assistant produce shorter simpler code", ["claude-code-plugins-top-5", "claude-skills-by-job"]),
    ("remove the purple gradients and emoji from this app", ["deslop-ui-redesign-passes", "ai-slop-design-tells", "claude-website-design-stack", "website-skills-designer-animator-library"]),
    ("why does every AI site have a small uppercase label above the title", ["ai-slop-design-tells"]),
    ("product photos show an ugly white rectangle on our grey page", ["css-details-10-rules"]),
    ("shadows and gradients look dirty in the middle", ["css-details-10-rules", "design-polish-checklist"]),
    ("link shared on whatsapp shows no picture", ["design-polish-checklist"]),
    ("search icon that widens into a text field", ["high-craft-ui-transitions"]),
    ("submit button should fill up as the file uploads", ["high-craft-ui-transitions"]),
    ("plus button that splits into several round buttons like blobs", ["ui-transitions-named-list-20"]),
    ("card leans toward the mouse in perspective", ["ui-transitions-named-list-20"]),
    ("numbers should count up when the stats change", ["web-microinteractions", "ui-transitions-named-list-20"]),
    ("highlight slides from one tab to the next", ["web-microinteractions", "high-craft-ui-transitions"]),
    ("our menu has too many choices and people freeze", ["ux-animation-20-principles", "ui-before-after-tips", "ux-animation-19-terms"]),
    ("list should bounce a little when dragged past the end", ["ux-animation-19-terms", "ui-before-after-tips"]),
    ("make the last step of the flow memorable", ["ux-animation-19-terms"]),
    ("show old and new kitchen photos with a draggable divider", ["named-website-effects"]),
    ("video made out of text characters", ["named-website-effects"]),
    ("sentences light up word by word while reading down the page", ["website-skills-designer-animator-library", "ui-transitions-named-list-20"]),
    ("we expect a hundred times more visitors next year, what should our backend look like", ["system-design-7-levels"]),
    ("sending the welcome email makes signup hang, do it after responding", ["system-design-7-levels"]),
    ("one postgres machine can no longer hold all our customers' data", ["system-design-7-levels"]),
    ("practise explaining how to build twitter for a job interview", ["system-design-7-levels"]),
    ("let the assistant buy and sell shares by itself", ["claude-day-trading-skills"]),
    ("someone claims their bot made 6 percent in three days, should I believe it", ["claude-day-trading-skills"]),
    ("try my stock strategy with pretend money first", ["claude-day-trading-skills"]),
    ("make short product videos from code", ["most-installed-claude-skills", "claude-skills-by-job"]),
]


def top_five(task):
    return [skill["name"] for skill in search.search(task, search.load_skills())]


if __name__ == "__main__":
    skills = search.load_skills()
    known = {skill["name"] for skill in skills}
    search.load_index(skills)  # index new skills once, before the workers start
    with ProcessPoolExecutor(4) as pool:
        results = list(pool.map(top_five, [task for task, _ in TASKS]))
    first = in_five = 0
    for (task, right), names in zip(TASKS, results):
        assert known.issuperset(right), f"unknown skill in {right}"
        first += names[0] in right
        if set(names) & set(right):
            in_five += 1
        else:
            print(f"missed: {task!r}\n  got {names}")
    print(f"right skill first: {first}/{len(TASKS)}, in top 5: {in_five}/{len(TASKS)}")
    assert in_five >= 0.95 * len(TASKS), "search quality dropped"
