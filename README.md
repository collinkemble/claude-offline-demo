# Claude Offline Demo

A click-through demo of the Claude desktop app for Mac, rebuilt as real HTML/CSS in one file. A marketer plans the NTO **Corvara** running shoe launch in a single chat. Claude does the work through the MCP servers of every platform in the demo: Palmata, Contentful, Listen Labs and Marketing Cloud Next.

## Run it
- **Hosted:** deploy this repo to Heroku (`web: node server.js`, no dependencies).
- **Offline:** double-click `offline/claude-demo-offline.html` (or `index.html`). All images are built in; no internet connection is needed.

## Presenting with the keyboard
→ moves forward, ← goes back, and → on the last step starts over. You can mix clicks and arrow keys. On a typing step you can also click the message box and press any key to type; press again to fill the rest instantly. Clicking **New chat** or **Claude** in the sidebar returns to step 1. Each step has its own URL, so the browser Back and Forward buttons work.

| # | Step | URL |
|---|------|-----|
| 1 | New chat home: "Good afternoon, Aubrey" | `/` |
| 2 | Search and tools menu: Palmata, Contentful, Listen Labs and Marketing Cloud Next connectors switched on | `#connectors` |
| 3 | Marketer types: "We're about to launch our new line of running shoes, Corvara. What do we need to do?" | `#ask` |
| 4 | Claude calls the **Palmata** MCP (list_reports, get_report_overview, get_topic_insights, list_actions): how AI sees NTO for running (63% mentioned, 39% cited, 48% positive), where it trails Cumulus/Tervus, and five product-page changes | `#ai-visibility` |
| 5 | "Yes, go ahead and make those updates." | `#ai-visibility/reply` |
| 6 | **Contentful** MCP updates and publishes the Corvara product page (specs, durability, FAQ, structured data), then suggests testing the offer | `#site-updates` |
| 7 | "Yes, test the launch offer and the email subject lines." | `#site-updates/reply` |
| 8 | **Listen Labs** MCP asks 300 US Runner Twins: 15% off wins 61% vs 34%; subject line ranking 49/36/15 | `#offer-test` |
| 9 | "Love it. Update all of our channels." | `#offer-test/reply` |
| 10 | **Contentful** MCP pushes the offer to web, mobile, app, email, POS and French; confirms every channel | `#all-channels` |
| 11 | "Yes, build the campaign." | `#all-channels/reply` |
| 12 | Campaign brief skill + **Marketing Cloud Next** MCP: brief, segment (427,251), campaign ($250,000 goal, $10,000 budget), 3 emails, 2 SMS, then reads the saved emails and SMS back (get_email_content, get_sms_content) to build the preview document | `#campaign` |
| 13–15 | The document opens in the side panel: Brief, Emails (3), SMS (2) tabs | `#campaign/brief`, `#campaign/emails`, `#campaign/sms` |

Every tool call row can be clicked to show its request and response.

## Editing
The source is `src/demo.src.html`. Run `python3 src/build.py` to embed the images. That writes `src/demo.html` (copy it to `index.html`) and `src/offline.html` (copy it to `offline/claude-demo-offline.html`).
