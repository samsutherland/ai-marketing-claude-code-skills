Connecting Claude to Shopify + Meta Ads
From Cat Labs
What this setup does
This workflow gives Claude the ability to analyze, optimize, and publish Meta ads on your behalf using data from your Shopify store. There are three core components:
Claude Ads is an open-source project that gives Claude a paid-media audit and optimization playbook
Shopify gives Claude access to your store data, including sales, orders, products, inventory, and analytics
Meta Ads gives Claude access to your Meta ad account so it can inspect campaign performance and, with your approval, make changes or publish ads
By connecting these pieces, you’re able to leverage Claude to create impactful, data-driven ads for your business.
Prerequisites
Claude with access to Claude Code if you want to install and use the Claude Ads plugin
A Shopify account with access to the store you want Claude to analyze
A Meta account with access to the correct Business Portfolio / ad account
Step 1 — Install Claude Ads
Claude Ads acts as the “marketing brain” in this setup. It adds structured commands and checks for auditing Meta, Google, TikTok, LinkedIn, and other ad platforms.
How to set Claude Ads up in Claude Code
1. Open Claude Code.
2. Run /plugin marketplace add AgriciDaniel/claude-ads
3. Run /plugin install claude-ads@ai-marketing-hub-claude-ads
4. Restart Claude Code if needed
5. Confirm it works by typing /claude-ads:ads


If connected properly, you will see a message in Claude Code like “I see you've installed the Claude Ads plugin. What would you like to do with it — set up a client/account, run an audit, build a plan, or something else?”
Step 2 — Connect Shopify
You can either use the official Shopify connector in Claude or set up Shopify through the developer MCP command.
Setting up the Shopify connector:
1. In Claude, open Customize → Connectors
2. Find Shopify in the connector directory.
3. Click Connect.
4. Sign in to Shopify.
5. Choose/authorize the store you want Claude to access.
6. Review the requested permissions and approve them.
7. Return to Claude and make sure Shopify is enabled for the conversation you are using.

Setting up via the developer MCP:
1. Exit Claude Code or open a new Terminal window. At the normal terminal prompt, run claude mcp add --transport stdio shopify-dev-mcp -- npx -y @shopify/dev-mcp@latest
2. Provide Claude with your Shopify store URL and Admin API access token when you’re ready for it to access your live store data. Ask Claude to use that token for authenticated Shopify Admin API requests.

Test the connection
Try asking Claude:
“Using Shopify, show me total sales, number of orders, and conversion rate for the last 30 days.”
If Claude can return store data, Shopify is connected correctly.
Step 3 — Connect Meta Ads
1. In Claude, open Customize → Connectors.
2. Click the + button, then Add custom connector.
3. Name it something clear, such as “Meta Ads.”
4. Paste the URL https://mcp.facebook.com/ads 
5. Click Add.
6. Click Connect to start authentication.
7. Sign in with the Facebook/Meta profile that has access to the Business Portfolio and ad account you want to analyze.
8. Review the permissions Meta requests and approve them.
Test the Meta connection
Start with a read-only request:
“Using Meta Ads, list the ad accounts I can access. Then summarize spend across my top campaigns for the last 30 days.”
If Claude can see the expected ad account and return campaign metrics, the connection is working.
Step 4 — Make sure Claude can use everything together
At this point, Claude should have:
Claude Ads for the audit framework and advertising expertise
Shopify for the source-of-truth store and revenue data
Meta Ads for campaign, spend, creative, and attribution data
Step 5 — Run the analysis
Once the connections are working, you can use the Claude Ads workflows with your live account context. Try the same prompt that generated $16,000+ for Physical Phones:
“I want to use Meta ads to sell through my inventory. I’ve never run paid ads before, but I have a library of high-performing organic content. Review what content and Meta assets you can access, identify what can be repurposed into ads, tell me what additional information you need from me (including things like COGS), and create a plan for using Meta ads to sell through the remaining inventory.”
If you don’t have organic content at the ready, consider using:
“I want to use Meta ads to sell through my remaining inventory. I want you to help me determine what creative we should make from scratch. Review the Meta and Shopify data you have access to, tell me what additional business context you need from me—such as COGS, margins, target customer, or product positioning—and build a plan for launching Meta ads. Recommend the campaign structure, the types of ads and creative concepts we should test, the messaging angles to prioritize, and what assets I need to create in order to get the campaigns running.”
