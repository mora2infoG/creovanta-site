#!/usr/bin/env python3
"""Generates the CREOVANTA LLC static pages from a shared shell."""
import pathlib

ROOT = pathlib.Path(__file__).parent

MARK = """<svg class="brand__mark" viewBox="0 0 26 26" fill="none" aria-hidden="true">
        <rect x="3.75" y="3.75" width="18.5" height="18.5" stroke="currentColor" stroke-width="1.1"/>
        <path d="M3.75 3.75h5.5M3.75 3.75v5.5M22.25 22.25h-5.5M22.25 22.25v-5.5" stroke="#2A34E8" stroke-width="2.2"/>
        <rect x="9.5" y="9.5" width="7" height="7" fill="#2A34E8"/>
      </svg>"""

NAV_ITEMS = [("/services", "Services"), ("/pricing", "Pricing"),
             ("/about", "About"), ("/contact", "Contact")]


def header(active):
    links = "\n      ".join(
        '<a href="{}"{}>{}</a>'.format(
            href, ' aria-current="page"' if href == active else "", label)
        for href, label in NAV_ITEMS)
    return """<a class="skip" href="#main">Skip to content</a>

<header class="masthead">
  <div class="shell masthead__in">
    <a class="brand" href="/">
      {mark}
      <span class="brand__type">Creovanta</span>
      <span class="brand__suffix">LLC</span>
    </a>
    <button class="burger" aria-expanded="false" aria-controls="nav" aria-label="Menu">
      <span></span><span></span><span></span>
    </button>
    <nav class="nav" id="nav" data-open="false" aria-label="Main">
      {links}
      <a class="btn" href="/contact">Start a project <span class="btn__arrow">&rarr;</span></a>
    </nav>
  </div>
</header>""".format(mark=MARK, links=links)


FOOTER = """<footer class="foot">
  <div class="shell">
    <div class="foot__top">
      <div>
        <a class="brand" href="/">
          {mark}
          <span class="brand__type">Creovanta</span>
          <span class="brand__suffix">LLC</span>
        </a>
        <p class="foot__blurb">Digital advertising and creative production for businesses selling online.</p>
      </div>
      <div>
        <h4>Services</h4>
        <ul>
          <li><a href="/services#campaigns">Campaign management</a></li>
          <li><a href="/services#static">Static ad design</a></li>
          <li><a href="/services#video">Video advertising</a></li>
          <li><a href="/services#ugc">UGC-style content</a></li>
          <li><a href="/services#strategy">Creative strategy</a></li>
        </ul>
      </div>
      <div>
        <h4>Company</h4>
        <ul>
          <li><a href="/about">About</a></li>
          <li><a href="/pricing">Pricing</a></li>
          <li><a href="/contact">Contact</a></li>
        </ul>
      </div>
      <div>
        <h4>Legal</h4>
        <ul>
          <li><a href="/terms">Terms of Service</a></li>
          <li><a href="/privacy">Privacy Policy</a></li>
          <li><a href="/refund-policy">Refund &amp; Cancellation</a></li>
        </ul>
      </div>
    </div>
    <div class="foot__bar">
      <span>&copy; <span data-year>2026</span> CREOVANTA LLC. All rights reserved.</span>
      <span>contact@creovantallc.com</span>
    </div>
  </div>
</footer>""".format(mark=MARK)


SHELL = """<!DOCTYPE html>
<html lang="en">
<head>
<meta charset="utf-8">
<meta name="viewport" content="width=device-width, initial-scale=1">
<title>{title}</title>
<meta name="description" content="{desc}">
<link rel="canonical" href="https://creovantallc.com{canon}">
<meta property="og:title" content="{title}">
<meta property="og:description" content="{desc}">
<meta property="og:url" content="https://creovantallc.com{canon}">
<meta property="og:type" content="website">
<meta property="og:site_name" content="CREOVANTA LLC">
{robots}<link rel="icon" href="/assets/favicon.svg" type="image/svg+xml">
<link rel="stylesheet" href="/assets/style.css">
</head>
<body>
{header}

<main id="main">
{body}
</main>

{footer}

<script src="/assets/main.js" defer></script>
</body>
</html>
"""


def page(slug, title, desc, body, active=None, noindex=False):
    canon = "/" if slug == "index" else "/" + slug
    html = SHELL.format(
        title=title, desc=desc, canon=canon,
        robots='<meta name="robots" content="noindex">\n' if noindex else "",
        header=header(active or canon), body=body, footer=FOOTER)
    (ROOT / (slug + ".html")).write_text(html, encoding="utf-8")
    print("built", slug + ".html")


def page_head(eyebrow, title, lede, extra=""):
    return """  <section class="section section--tight">
    <div class="shell">
      <p class="eyebrow rise">{eyebrow}</p>
      <h1 class="display d-xl rise">{title}</h1>
      <p class="lede rise" style="margin-top:26px">{lede}</p>
      {extra}
    </div>
  </section>
""".format(eyebrow=eyebrow, title=title, lede=lede, extra=extra)


# ---------------------------------------------------------------- SERVICES
SERVICES = [
    ("campaigns", "Digital advertising &amp; campaign management",
     "We build and run paid campaigns on the platforms where your customers already are. That means account and campaign structure, audience and placement configuration, budget pacing, a documented testing plan, and weekly optimisation against the metric you actually care about — not a vanity dashboard.",
     ["Account and campaign structure", "Audience, placement and bidding setup",
      "Budget pacing and scaling rules", "Testing plan with named variables",
      "Weekly performance review and written recommendations"],
     ["Meta Ads", "TikTok Ads", "Google Ads"]),
    ("creative-development", "Advertising creative development",
     "Before anything is designed or edited, we develop the ideas. Angles are written out, hooks are drafted, and layouts are sketched so you can approve a direction while it is still a paragraph rather than a finished file. This is the stage that decides whether a batch performs.",
     ["Angle and hook development", "Concept boards per direction",
      "Storyboards for video concepts", "Format mapping per placement",
      "Written rationale for each concept"],
     ["Concepts", "Storyboards", "Art direction"]),
    ("static", "Static ad &amp; graphic design",
     "Product-led statics designed to be read in a scrolling feed: offer cards, comparison layouts, feature callouts, review graphics and lifestyle compositions. Every concept is exported in each ratio your placements require, with text kept clear of platform safe zones.",
     ["Product and offer statics", "Comparison and feature layouts",
      "Review, rating and stat graphics", "Placement-safe resizing across ratios",
      "Editable source files on request"],
     ["1:1", "4:5", "9:16", "16:9"]),
    ("video", "Video advertising",
     "Editing and post-production for paid video. We cut from your footage, from creator material, or from assets we produce — then add motion graphics, captions, sound design and the cutdowns you need to test length against length.",
     ["Editing and post-production", "Motion graphics and text animation",
      "Burned-in and sidecar captions", "Sound design and licensed music",
      "Cutdowns at multiple durations"],
     ["MP4", "Captions", "Cutdowns"]),
    ("short-form", "Short-form content production",
     "Vertical video built around the first three seconds. Each concept ships with alternate hooks so you can isolate what is actually stopping the scroll, plus pacing edits and captioned versions of every cut.",
     ["Hook variants per concept", "Vertical-first edits and pacing",
      "On-screen text and caption styling", "Trend-aware format adaptation",
      "Platform-ready exports"],
     ["Reels", "TikTok", "Shorts"]),
    ("ugc", "UGC-style content",
     "Creator-style video and stills that read as organic in the feed while still doing the job of an ad. Produced to a written brief, delivered with paid usage cleared, and structured so the hook, demonstration and call to action can each be swapped independently.",
     ["Creator-style video to brief", "Unboxing, demo and testimonial formats",
      "Stills in a native, non-studio style", "Paid usage rights confirmed in writing",
      "Modular structure for hook swaps"],
     ["Vertical", "Licensed", "Modular"]),
    ("ai-assisted", "AI-assisted creative production",
     "Generative tools are part of how we hit volume — backgrounds, scene variants, resizes and rapid concept exploration. They are used inside a directed process, not instead of one: a person sets the brief, edits the output and approves what ships, and we tell you which assets were produced this way.",
     ["Generative backgrounds and scenes", "Rapid variant exploration",
      "High-volume resizing and adaptation", "Human direction, editing and approval",
      "Disclosure of AI-assisted assets on request"],
     ["Variants", "Reviewed", "Disclosed"]),
    ("copywriting", "Advertising copywriting",
     "Copy written in variations, because one headline is not a test. You get primary text, headlines and descriptions in sets, on-image copy matched to each layout, and landing page sections that carry the same promise the ad made.",
     ["Primary text and headline sets", "On-image and overlay copy",
      "Landing page sections and hero copy", "Angle-matched variation batches",
      "Tone and terminology guidance"],
     ["Ad copy", "Landing", "Variations"]),
    ("strategy", "Creative strategy",
     "The work that decides what everything else says: offer framing, audience segments, message hierarchy and the order in which claims should be tested. Delivered as a document you can hand to any team, including one that is not us.",
     ["Offer and positioning framing", "Audience and message mapping",
      "Competitor creative teardown", "Prioritised testing roadmap",
      "Written strategy document"],
     ["Positioning", "Roadmap", "Teardown"]),
]


def services_body():
    blocks = []
    for sid, name, desc, deliverables, tags in SERVICES:
        items = "\n            ".join("<li>%s</li>" % d for d in deliverables)
        tagline = "\n          ".join('<span class="tag">%s</span>' % t for t in tags)
        blocks.append("""  <section class="section section--edge" id="{sid}">
    <div class="shell split split--narrow">
      <div>
        <h2 class="display d-md rise">{name}</h2>
        <div class="svc__tags rise" style="justify-content:flex-start;margin-top:16px">
          {tagline}
        </div>
      </div>
      <div>
        <p class="lede rise">{desc}</p>
        <ul class="plan__list rise" style="margin-top:26px">
            {items}
        </ul>
      </div>
    </div>
  </section>
""".format(sid=sid, name=name, desc=desc, items=items, tagline=tagline))
    return page_head(
        "Services",
        "Everything that<br>ships as an ad.",
        "Nine services covering strategy, production and delivery. Engagements are quoted as a fixed set of deliverables with a fixed number of revision rounds, so you know the cost before anything is produced.",
        """<div class="btn-row rise">
        <a class="btn" href="/contact">Request a scope <span class="btn__arrow">&rarr;</span></a>
        <a class="btn btn--ghost" href="/pricing">See pricing</a>
      </div>"""
    ) + "".join(blocks) + """  <section class="section band">
    <div class="shell">
      <p class="eyebrow rise">Next step</p>
      <h2 class="display d-lg rise">Send the brief.<br>Get a fixed price.</h2>
      <p class="lede rise" style="margin-top:20px">Describe the product, the audience and where the ads will run. We reply with a scope, a price and a delivery date.</p>
      <div class="btn-row rise"><a class="btn btn--light" href="/contact">Start a project <span class="btn__arrow">&rarr;</span></a></div>
    </div>
  </section>
"""


# ---------------------------------------------------------------- PRICING
RATES = [
    ("Additional static ad concept", "Original layout, one ratio", "$45"),
    ("Placement resize", "Existing concept adapted to another ratio", "$12"),
    ("UGC-style video, up to 30 seconds", "Creator-style edit, captioned", "$190"),
    ("Video ad edit, up to 60 seconds", "From supplied footage, with motion graphics", "$260"),
    ("Hook variant", "Alternate opening for an existing video", "$60"),
    ("Ad copy pack", "10 primary text and headline variations", "$120"),
    ("Creative strategy document", "Positioning, angles and testing roadmap", "$450"),
    ("Landing page copy", "Hero, benefits, objections and call to action", "$390"),
    ("Rush delivery", "Applied to the project total", "+35%"),
]


def pricing_body():
    rows = "\n        ".join(
        "<tr><td>{}</td><td class=\"muted\">{}</td><td>{}</td></tr>".format(a, b, c)
        for a, b, c in RATES)
    return page_head(
        "Pricing",
        "What it costs,<br>written down.",
        "All prices are in US dollars and exclude any taxes that may apply in your jurisdiction. One-off projects are paid in full before production begins. Retainers are billed monthly in advance and renew until you cancel.",
    ) + """  <section class="section section--edge">
    <div class="shell">
      <div class="plans stagger">
        <article class="plan rise">
          <span class="plan__flag">One-off</span>
          <h3 class="plan__name">Creative Sprint</h3>
          <p class="plan__price"><sup>$</sup>690</p>
          <p class="plan__note">Per project &middot; delivered in 5 business days</p>
          <ul class="plan__list">
            <li>10 static ad concepts</li>
            <li>Each concept resized to 3 placement ratios</li>
            <li>10 primary text and headline variations</li>
            <li>2 revision rounds</li>
            <li>Export-ready files and naming convention</li>
          </ul>
          <a class="btn btn--ghost" href="/contact">Book a sprint</a>
        </article>

        <article class="plan plan--focus rise">
          <span class="plan__flag">Most requested</span>
          <h3 class="plan__name">Growth Retainer</h3>
          <p class="plan__price"><sup>$</sup>1,900</p>
          <p class="plan__note">Per month &middot; weekly delivery</p>
          <ul class="plan__list">
            <li>30 advertising assets per month</li>
            <li>Static, short-form and UGC-style production</li>
            <li>Advertising copy for every concept</li>
            <li>Monthly creative strategy and testing plan</li>
            <li>Unlimited concept directions within scope</li>
            <li>2 revision rounds per delivery</li>
          </ul>
          <a class="btn btn--light" href="/contact">Start a retainer</a>
        </article>

        <article class="plan rise">
          <span class="plan__flag">Managed</span>
          <h3 class="plan__name">Scale Retainer</h3>
          <p class="plan__price"><sup>$</sup>3,800</p>
          <p class="plan__note">Per month &middot; production plus campaigns</p>
          <ul class="plan__list">
            <li>Everything in Growth Retainer</li>
            <li>60 advertising assets per month</li>
            <li>Campaign build, pacing and optimisation</li>
            <li>Weekly reporting call and written summary</li>
            <li>Priority production queue</li>
          </ul>
          <a class="btn btn--ghost" href="/contact">Request a call</a>
        </article>
      </div>

      <p class="form__note rise" style="margin-top:24px">Advertising media spend is paid by you directly to the advertising platform and is never included in these prices. Requirements outside the scopes above are quoted individually before any work starts.</p>
    </div>
  </section>

  <section class="section section--edge">
    <div class="shell">
      <div class="split split--narrow">
        <div>
          <p class="eyebrow rise">Individual items</p>
          <h2 class="display d-lg rise">Buy one thing.</h2>
        </div>
        <p class="lede rise">Add-ons can be bought on their own or alongside a package. Minimum order for a first-time individual purchase is $150.</p>
      </div>
      <table class="rates rise">
        <thead>
          <tr><th scope="col">Item</th><th scope="col">Includes</th><th scope="col">Price</th></tr>
        </thead>
        <tbody>
        {rows}
        </tbody>
      </table>
    </div>
  </section>

  <section class="section section--edge">
    <div class="shell">
      <p class="eyebrow rise">Billing</p>
      <h2 class="display d-lg rise" style="margin-bottom:clamp(28px,4vw,44px)">How payment works</h2>
      <div class="cards stagger">
        <article class="card rise">
          <span class="card__label">Method</span>
          <h3 class="card__t">Card or bank transfer</h3>
          <p>Invoices are issued in US dollars and paid securely through our payment processor. Card details are handled by the processor and are never stored by CREOVANTA LLC.</p>
        </article>
        <article class="card rise">
          <span class="card__label">Timing</span>
          <h3 class="card__t">Paid before production</h3>
          <p>One-off projects are paid in full at booking. Retainers are billed monthly in advance on the same date each month and continue until cancelled.</p>
        </article>
        <article class="card rise">
          <span class="card__label">Cancelling</span>
          <h3 class="card__t">Cancel before renewal</h3>
          <p>Retainers can be cancelled at any time up to 7 days before the next renewal date, with no cancellation fee. See the <a href="/refund-policy">refund and cancellation policy</a>.</p>
        </article>
      </div>
    </div>
  </section>

  <section class="section section--edge">
    <div class="shell">
      <p class="eyebrow rise">Pricing questions</p>
      <h2 class="display d-lg rise" style="margin-bottom:clamp(24px,4vw,40px)">Details worth reading</h2>
      <div class="faq rise">
        <details>
          <summary>Is the price ever higher than what is published?</summary>
          <p>Only if the scope you ask for is larger than a published package, in which case you receive a written quote and approve it before any work begins. We do not add fees after delivery.</p>
        </details>
        <details>
          <summary>What counts as one asset in a retainer?</summary>
          <p>One finished, export-ready file. A static concept exported to three ratios counts as three assets. A video and its captioned version count as two. Your monthly plan states the split before the month starts.</p>
        </details>
        <details>
          <summary>What happens if I need more revisions than included?</summary>
          <p>Additional revision rounds are billed at $60 per round for statics and $110 per round for video, quoted and approved before we start on them.</p>
        </details>
        <details>
          <summary>Do you offer trials or free work?</summary>
          <p>No free work or spec work. The Creative Sprint exists as a small, fixed-price first project so you can evaluate the output before committing to a retainer.</p>
        </details>
        <details>
          <summary>Do prices include advertising spend?</summary>
          <p>No. Media budgets are paid by you directly to Meta, TikTok, Google or any other platform. We never invoice or hold your ad spend.</p>
        </details>
      </div>
    </div>
  </section>

  <section class="section band">
    <div class="shell">
      <p class="eyebrow rise">Ready</p>
      <h2 class="display d-lg rise">Pick a package,<br>or ask for a quote.</h2>
      <div class="btn-row rise"><a class="btn btn--light" href="/contact">Contact us <span class="btn__arrow">&rarr;</span></a></div>
    </div>
  </section>
""".format(rows=rows)


# ---------------------------------------------------------------- ABOUT
ABOUT = page_head(
    "About",
    "A production<br>company, not<br>an agency retainer<br>you can't leave.",
    "CREOVANTA LLC is a digital advertising and creative services company. We produce the advertising assets businesses need in order to sell online, and we manage the campaigns those assets run in.",
) + """  <section class="section section--edge">
    <div class="shell split">
      <div>
        <p class="eyebrow rise">What we do</p>
        <h2 class="display d-lg rise">We make the thing<br>that runs.</h2>
      </div>
      <div>
        <p class="lede rise">Most businesses advertising online do not have a creative problem in the abstract. They have a specific, repeating problem: they need more ads than they can make, in more formats than they have time for, at a quality that clears platform review and holds attention in a feed.</p>
        <p class="lede rise" style="margin-top:20px">That is the problem CREOVANTA LLC is built around. We develop the concepts, produce the statics, videos, short-form and UGC-style content, write the copy that goes with them, and hand over files that are ready to upload. Where clients want it, we also build and manage the campaigns themselves.</p>
        <p class="lede rise" style="margin-top:20px">We work remotely with clients internationally, in English and French. Engagements are quoted as fixed deliverables with fixed revision rounds, and every price we charge is published before you ask for it.</p>
      </div>
    </div>
  </section>

  <section class="section section--edge">
    <div class="shell">
      <p class="eyebrow rise">How we operate</p>
      <h2 class="display d-lg rise" style="margin-bottom:clamp(28px,4vw,44px)">Four commitments</h2>
      <div class="cards stagger">
        <article class="card rise">
          <span class="card__label">01 &middot; Clarity</span>
          <h3 class="card__t">Nothing starts without a written scope</h3>
          <p>Deliverable count, revision rounds, delivery date and price are agreed in writing before production. If the brief changes, we re-quote rather than absorb it quietly or bill you later.</p>
        </article>
        <article class="card rise">
          <span class="card__label">02 &middot; Honesty</span>
          <h3 class="card__t">We describe results we can evidence</h3>
          <p>We do not guarantee revenue, return on ad spend or specific campaign outcomes, because no one honestly can. We commit to the work, the volume and the quality of what we deliver.</p>
        </article>
        <article class="card rise">
          <span class="card__label">03 &middot; Compliance</span>
          <h3 class="card__t">Creative made to clear review</h3>
          <p>Advertising platform policies shape production from the start — claims, restricted categories, imagery and text rules — so campaigns are not delayed by rejections that were predictable.</p>
        </article>
        <article class="card rise">
          <span class="card__label">04 &middot; Ownership</span>
          <h3 class="card__t">The work is yours when it is paid for</h3>
          <p>On full payment, ownership of the final delivered assets transfers to you. Third-party licences such as stock or fonts are identified on delivery so you know exactly what you hold.</p>
        </article>
      </div>
    </div>
  </section>

  <section class="section section--edge">
    <div class="shell split split--narrow">
      <div>
        <p class="eyebrow rise">Who we work with</p>
        <h2 class="display d-lg rise">And who<br>we decline.</h2>
      </div>
      <div>
        <p class="lede rise">We work with e-commerce brands, direct-to-consumer product businesses, subscription services, local service companies and other agencies who need production capacity.</p>
        <p class="lede rise" style="margin-top:20px">We do not accept work involving adult content, counterfeit or replica goods, unlicensed financial, medical or health claims, gambling, multi-level marketing recruitment, or any campaign that depends on misleading the person seeing it. These categories are restricted by our payment processor and by the advertising platforms, and we will not take them on regardless of budget.</p>
        <div class="callout rise">
          <p>If you are not sure whether your category is workable, ask before you brief us. We would rather tell you no in an email than after an invoice.</p>
        </div>
      </div>
    </div>
  </section>

  <section class="section band">
    <div class="shell contact-grid">
      <div>
        <p class="eyebrow rise">Company details</p>
        <h2 class="display d-lg rise">Who you are<br>contracting with.</h2>
        <p class="lede rise" style="margin-top:20px">CREOVANTA LLC is a registered limited liability company in the United States. Our full legal terms are published on this site.</p>
      </div>
      <div class="rise">
        <dl class="deflist">
          <div><dt>Legal name</dt><dd>CREOVANTA LLC</dd></div>
          <div><dt>Entity type</dt><dd>Limited liability company</dd></div>
          <div><dt>Registered in</dt><dd>State of {{STATE}}, United States</dd></div>
          <div><dt>Registered address</dt><dd>{{BUSINESS ADDRESS}}</dd></div>
          <div><dt>Website</dt><dd>creovantallc.com</dd></div>
          <div><dt>Email</dt><dd><a href="mailto:contact@creovantallc.com">contact@creovantallc.com</a></dd></div>
          <div><dt>Support hours</dt><dd>Monday&ndash;Friday, 09:00&ndash;18:00 (UTC)</dd></div>
          <div><dt>Languages</dt><dd>English, French</dd></div>
        </dl>
      </div>
    </div>
  </section>
"""


# ---------------------------------------------------------------- CONTACT
CONTACT = """  <section class="section section--tight">
    <div class="shell">
      <p class="eyebrow rise">Contact</p>
      <h1 class="display d-xl rise">Tell us what<br>you're selling.</h1>
      <p class="lede rise" style="margin-top:26px">Send the product, the audience and the channels you run. You get a scope, a price and a delivery date back &mdash; usually within one business day.</p>
    </div>
  </section>

  <section class="section section--edge" style="padding-top:0">
    <div class="shell contact-grid">
      <div class="rise">
        <h2 class="display d-md" style="margin-bottom:22px">Project enquiry</h2>
        <form class="form" id="enquiry" action="#" method="post">
          <div class="field--row">
            <div class="field">
              <label for="name">Your name</label>
              <input id="name" name="name" type="text" autocomplete="name" required>
            </div>
            <div class="field">
              <label for="company">Company</label>
              <input id="company" name="company" type="text" autocomplete="organization">
            </div>
          </div>
          <div class="field">
            <label for="email">Email</label>
            <input id="email" name="email" type="email" autocomplete="email" required>
          </div>
          <div class="field--row">
            <div class="field">
              <label for="service">Service needed</label>
              <select id="service" name="service">
                <option>Static ad design</option>
                <option>Video advertising</option>
                <option>Short-form / UGC-style content</option>
                <option>Advertising copywriting</option>
                <option>Creative strategy</option>
                <option>Campaign management</option>
                <option>Not sure yet</option>
              </select>
            </div>
            <div class="field">
              <label for="budget">Monthly budget</label>
              <select id="budget" name="budget">
                <option>Under $700</option>
                <option>$700 &ndash; $2,000</option>
                <option>$2,000 &ndash; $5,000</option>
                <option>Over $5,000</option>
              </select>
            </div>
          </div>
          <div class="field">
            <label for="message">What are you advertising?</label>
            <textarea id="message" name="message" placeholder="Product, audience, where the ads will run, and any deadline." required></textarea>
          </div>
          <div>
            <button class="btn" type="submit">Send enquiry <span class="btn__arrow">&rarr;</span></button>
          </div>
          <p class="form__note">By sending this form you agree to our <a href="/privacy">Privacy Policy</a>. We use your details only to reply to your enquiry.</p>
        </form>
      </div>

      <div class="rise">
        <h2 class="display d-md" style="margin-bottom:22px">Direct</h2>
        <p class="muted" style="margin-top:0">Email is the fastest way to reach us, and the right channel for billing, refund and privacy requests.</p>
        <p><a class="mail-link" href="mailto:contact@creovantallc.com" style="color:var(--ink);font-size:clamp(1.1rem,2.4vw,1.5rem)">contact@creovantallc.com</a></p>
        <dl class="deflist" style="margin-top:34px">
          <div><dt>Legal name</dt><dd>CREOVANTA LLC</dd></div>
          <div><dt>Registered in</dt><dd>State of {{STATE}}, United States</dd></div>
          <div><dt>Address</dt><dd>{{BUSINESS ADDRESS}}</dd></div>
          <div><dt>Support hours</dt><dd>Monday&ndash;Friday, 09:00&ndash;18:00 (UTC)</dd></div>
          <div><dt>Response time</dt><dd>Within 1 business day</dd></div>
          <div><dt>Billing currency</dt><dd>USD</dd></div>
        </dl>
        <div class="callout" style="margin-top:34px">
          <p><strong>Billing or refund request?</strong> Email us with the invoice number and we will respond within one business day. Our <a href="/refund-policy">refund and cancellation policy</a> sets out what you are entitled to.</p>
        </div>
      </div>
    </div>
  </section>
"""


# ---------------------------------------------------------------- TERMS
TERMS = """  <section class="section section--tight">
    <div class="shell legal">
      <p class="eyebrow rise">Legal</p>
      <h1 class="display d-xl rise">Terms of<br>Service</h1>
      <div class="legal__meta rise">
        <span>Effective 1 January 2026</span><span>Last updated 1 January 2026</span><span>CREOVANTA LLC</span>
      </div>

      <h2>1. Who these terms are between</h2>
      <p>These Terms of Service ("Terms") form a binding agreement between CREOVANTA LLC, a limited liability company registered in the State of {{STATE}}, United States, with its registered address at {{BUSINESS ADDRESS}} ("CREOVANTA", "we", "us"), and the person or business purchasing services from us ("you", "the Client").</p>
      <p>By requesting a quote, accepting a proposal, paying an invoice or using any service we provide, you accept these Terms. If you are agreeing on behalf of a company, you confirm you are authorised to bind it.</p>

      <h2>2. What we provide</h2>
      <p>CREOVANTA LLC provides digital advertising and creative production services, including campaign management, advertising creative development, static ad and graphic design, video advertising, short-form content production, UGC-style content, AI-assisted creative production, advertising copywriting and creative strategy (together, the "Services").</p>
      <p>The Services are business-to-business professional services. We do not sell physical goods, we do not resell advertising inventory, and we do not hold or process your advertising media budget.</p>

      <h2>3. Quotes, scope and orders</h2>
      <ol>
        <li>Each engagement is defined by a written scope confirming the deliverables, the number of revision rounds, the delivery date and the price.</li>
        <li>A scope becomes an order when you accept it in writing and payment is received, unless otherwise agreed.</li>
        <li>Work outside the agreed scope is not performed until a further written quote has been issued and accepted.</li>
        <li>Published package descriptions and rates on this website are indicative of standard scopes; the written scope for your engagement prevails if there is any inconsistency.</li>
      </ol>

      <h2>4. Fees, invoicing and taxes</h2>
      <ol>
        <li>All prices are stated in US dollars (USD) unless expressly agreed otherwise.</li>
        <li>One-off projects are payable in full before production begins.</li>
        <li>Retainers are billed monthly in advance on the same calendar date each month and renew automatically until cancelled in accordance with clause 12.</li>
        <li>Payments are processed by a third-party payment processor. We do not receive or store your full card details.</li>
        <li>Prices exclude any sales tax, VAT, withholding tax or other duty that may apply in your jurisdiction. Where such amounts are due, they are your responsibility.</li>
        <li>If a payment fails or is reversed, we may suspend work and withhold delivery until the amount due is settled.</li>
        <li>Advertising media spend is paid by you directly to the relevant advertising platform and is never included in our fees.</li>
      </ol>

      <h2>5. What you provide</h2>
      <p>To deliver on time we need timely input from you. You agree to provide: accurate briefing information; product images, footage, logos and brand assets where relevant; access to accounts or platforms where campaign management is in scope; and consolidated feedback within the review windows we specify.</p>
      <p>You confirm that all materials you supply are lawful, accurate, and either owned by you or licensed to you for the use requested. Delays caused by missing materials or late feedback move the delivery date accordingly and do not entitle you to a refund.</p>

      <h2>6. Revisions and acceptance</h2>
      <ol>
        <li>Each scope states the number of revision rounds included. A revision round is one consolidated set of change requests.</li>
        <li>Revision requests must relate to the agreed brief. A change of direction after concept approval is new work and is quoted separately.</li>
        <li>Deliverables are deemed accepted if no revision request is received within 10 business days of delivery.</li>
        <li>Additional revision rounds beyond the included number are chargeable at our published rates.</li>
      </ol>

      <h2>7. Intellectual property</h2>
      <ol>
        <li>You retain all rights in materials you supply to us.</li>
        <li>On receipt of full payment for the relevant engagement, we assign to you the ownership rights we hold in the final delivered advertising assets, for commercial use.</li>
        <li>Until full payment is received, all rights in the work remain with CREOVANTA LLC and the work may not be used commercially.</li>
        <li>Third-party elements such as licensed stock media, music and fonts remain subject to their own licences. We identify these on delivery. Extended or perpetual licences, where required, are your responsibility unless the scope says otherwise.</li>
        <li>Working files, project files, unused concepts and internal processes remain our property unless expressly included in the scope.</li>
        <li>We may display delivered work in our portfolio and marketing materials unless you ask us in writing not to.</li>
      </ol>

      <h2>8. AI-assisted production</h2>
      <p>Some deliverables are produced with the assistance of generative artificial intelligence tools, for example to generate backgrounds, scene variations or format adaptations. All such output is directed, reviewed, edited and approved by a person before delivery.</p>
      <p>We will confirm on request which assets in a delivery were produced using AI-assisted methods. You are responsible for any disclosure obligations that apply to your own use of the assets on a given platform or in a given jurisdiction.</p>

      <h2>9. Acceptable use and restricted categories</h2>
      <p>We do not accept work, and you may not use our Services, in connection with:</p>
      <ul>
        <li>adult or sexually explicit content;</li>
        <li>counterfeit, replica or infringing goods;</li>
        <li>unlicensed financial services, investment schemes, or guaranteed-return claims;</li>
        <li>unlicensed medical, pharmaceutical or health products, or unsubstantiated health claims;</li>
        <li>gambling, betting or lotteries where you do not hold the required licence;</li>
        <li>multi-level marketing or recruitment-based income claims;</li>
        <li>weapons, illegal drugs or regulated substances;</li>
        <li>hate speech, harassment or content that discriminates against a protected group;</li>
        <li>any advertising that is misleading, deceptive, or designed to circumvent an advertising platform's review process.</li>
      </ul>
      <p>You are responsible for ensuring that your products, claims and use of the deliverables comply with all applicable laws and with the policies of the platforms on which you advertise. We may terminate an engagement immediately, without refund of work already performed, if it becomes apparent that it involves any of the above.</p>

      <h2>10. No guarantee of results</h2>
      <p>Advertising performance depends on factors outside our control, including your product, pricing, website, market conditions and platform algorithms. We do not guarantee any specific level of impressions, clicks, conversions, revenue, return on ad spend, account approval or campaign approval. Any figures, examples or projections discussed are illustrative and not a promise of outcome.</p>

      <h2>11. Confidentiality</h2>
      <p>Each party will keep the other's non-public business information confidential and use it only to perform or receive the Services. This obligation does not apply to information that is public through no fault of the receiving party, was already lawfully known, or must be disclosed by law.</p>

      <h2>12. Term, cancellation and termination</h2>
      <ol>
        <li>One-off projects end on delivery and acceptance.</li>
        <li>Retainers continue monthly until cancelled. You may cancel at any time up to 7 days before the next renewal date by emailing contact@creovantallc.com. Cancellation takes effect at the end of the current paid period.</li>
        <li>Either party may terminate immediately if the other commits a material breach and does not remedy it within 10 business days of written notice.</li>
        <li>We may suspend or terminate immediately for non-payment, abusive conduct towards our team, or breach of clause 9.</li>
        <li>Refund entitlements on cancellation are set out in our <a href="/refund-policy">Refund and Cancellation Policy</a>, which forms part of these Terms.</li>
      </ol>

      <h2>13. Warranties and disclaimers</h2>
      <p>We warrant that the Services will be performed with reasonable care and skill by suitably competent personnel. Except as expressly stated in these Terms, the Services and deliverables are provided without further warranties of any kind, whether express or implied, including implied warranties of merchantability or fitness for a particular purpose, to the maximum extent permitted by law.</p>

      <h2>14. Limitation of liability</h2>
      <p>To the maximum extent permitted by law:</p>
      <ul>
        <li>neither party is liable for indirect, incidental, special, consequential or punitive damages, or for loss of profit, revenue, data, goodwill or anticipated savings;</li>
        <li>our total aggregate liability arising out of or in connection with an engagement is limited to the fees you paid to us for that engagement in the three months preceding the event giving rise to the claim;</li>
        <li>nothing in these Terms excludes liability that cannot lawfully be excluded, including liability for fraud or fraudulent misrepresentation.</li>
      </ul>

      <h2>15. Indemnity</h2>
      <p>You will indemnify CREOVANTA LLC against claims, losses and reasonable costs arising from: materials you supplied to us; claims made about your products or services; your use of deliverables in a way not agreed in the scope; or your breach of clause 9.</p>

      <h2>16. Third-party platforms</h2>
      <p>Where we manage campaigns, we act on your instructions within the accounts and platforms you control or authorise. We are not responsible for the acts, outages, policy changes, account restrictions or decisions of any advertising platform, hosting provider or payment processor.</p>

      <h2>17. Events outside our control</h2>
      <p>Neither party is liable for delay or failure to perform caused by events beyond its reasonable control, including natural disasters, war, civil unrest, epidemics, strikes, internet or utility failures, or acts of government. Deadlines are extended for the duration of the event.</p>

      <h2>18. Governing law and disputes</h2>
      <p>These Terms are governed by the laws of the State of {{STATE}}, United States, without regard to conflict of law rules. The parties will attempt in good faith to resolve any dispute by negotiation. Any dispute that cannot be resolved will be subject to the exclusive jurisdiction of the courts located in the State of {{STATE}}.</p>
      <p>Before initiating a chargeback or payment dispute, you agree to contact us at contact@creovantallc.com so we can attempt to resolve the matter directly.</p>

      <h2>19. Changes to these Terms</h2>
      <p>We may update these Terms from time to time. The version in force is the one published on this page on the date your scope is accepted. Material changes affecting an active retainer take effect at the next renewal date, and we will notify you by email.</p>

      <h2>20. General</h2>
      <p>These Terms, together with the accepted scope, the Refund and Cancellation Policy and the Privacy Policy, form the entire agreement between us. If any provision is found unenforceable, the remainder continues in force. Failure to enforce a right is not a waiver of it. You may not assign this agreement without our written consent.</p>

      <h2>21. How to contact us</h2>
      <p>CREOVANTA LLC<br>{{BUSINESS ADDRESS}}<br>Email: <a href="mailto:contact@creovantallc.com">contact@creovantallc.com</a><br>Website: creovantallc.com</p>
    </div>
  </section>
"""


# ---------------------------------------------------------------- PRIVACY
PRIVACY = """  <section class="section section--tight">
    <div class="shell legal">
      <p class="eyebrow rise">Legal</p>
      <h1 class="display d-xl rise">Privacy<br>Policy</h1>
      <div class="legal__meta rise">
        <span>Effective 1 January 2026</span><span>Last updated 1 January 2026</span><span>CREOVANTA LLC</span>
      </div>

      <p style="margin-top:34px">This policy explains what personal information CREOVANTA LLC collects, why we collect it, who we share it with and what rights you have. It applies to creovantallc.com and to our client relationships.</p>

      <h2>1. Who we are</h2>
      <p>CREOVANTA LLC, a limited liability company registered in the State of {{STATE}}, United States, registered address {{BUSINESS ADDRESS}}, is the controller of the personal information described in this policy. You can reach us at <a href="mailto:contact@creovantallc.com">contact@creovantallc.com</a>.</p>

      <h2>2. Information we collect</h2>
      <h3>Information you give us</h3>
      <ul>
        <li>Contact details: name, business name, email address and, if you provide it, phone number.</li>
        <li>Enquiry content: the service you are interested in, budget range and the project details you write to us.</li>
        <li>Client and billing details: billing name and address, invoice records and correspondence.</li>
        <li>Project materials: any files, images, footage, copy or account information you send us to complete the work.</li>
      </ul>
      <h3>Information collected automatically</h3>
      <ul>
        <li>Technical data from your visit: IP address, browser type, device type, referring page, pages viewed and timestamps, collected by our hosting provider for security and reliability.</li>
      </ul>
      <p>We do not collect or store payment card numbers. Card data is entered directly with our payment processor and handled under its own security standards.</p>

      <h2>3. Why we use it</h2>
      <ul>
        <li>To respond to enquiries and prepare quotes.</li>
        <li>To deliver the services you have engaged us for.</li>
        <li>To issue invoices, take payment and keep accounting records.</li>
        <li>To communicate about active projects, renewals and support requests.</li>
        <li>To keep the website secure, available and free of abuse.</li>
        <li>To comply with legal, tax and regulatory obligations.</li>
      </ul>
      <p>We do not sell personal information, and we do not share it for cross-context behavioural advertising.</p>

      <h2>4. Legal bases (UK and EEA visitors)</h2>
      <ul>
        <li><strong>Performance of a contract</strong> &mdash; to deliver services you have ordered and to bill for them.</li>
        <li><strong>Legitimate interests</strong> &mdash; to respond to enquiries, secure our site and manage our business, balanced against your rights.</li>
        <li><strong>Legal obligation</strong> &mdash; to retain financial and tax records.</li>
        <li><strong>Consent</strong> &mdash; where we ask for it, for example optional analytics. Consent can be withdrawn at any time.</li>
      </ul>

      <h2>5. Who we share it with</h2>
      <p>We share personal information only with service providers who help us operate, and only as far as needed:</p>
      <ul>
        <li><strong>Hosting and delivery</strong> &mdash; our website is hosted and served by a cloud hosting provider.</li>
        <li><strong>Payment processing</strong> &mdash; our payment processor handles card and bank payments and holds the card data itself.</li>
        <li><strong>Email and productivity</strong> &mdash; email, file storage and project tools used to correspond with you and manage delivery.</li>
        <li><strong>Professional advisers</strong> &mdash; accountants and, where necessary, legal advisers.</li>
        <li><strong>Authorities</strong> &mdash; where we are legally required to disclose.</li>
      </ul>
      <p>Where we manage advertising campaigns for you, we act within your own platform accounts under your instructions. We do not transfer your customer data between clients.</p>

      <h2>6. Cookies</h2>
      <p>This website does not use advertising or tracking cookies and does not run third-party advertising pixels. Cookies or similar storage may be set by our hosting provider strictly to keep the site secure and functioning. If we add optional analytics in future, this policy will be updated and consent requested where the law requires it.</p>
      <p>Fonts on this site are loaded from Google Fonts, which may receive your IP address as part of that request. You can block third-party font loading in your browser if you prefer.</p>

      <h2>7. International transfers</h2>
      <p>We are based in the United States and use service providers that may process data in the United States and elsewhere. Where personal information is transferred out of the UK or EEA, we rely on appropriate safeguards such as the European Commission's standard contractual clauses.</p>

      <h2>8. How long we keep it</h2>
      <ul>
        <li>Enquiries that do not become projects: up to 24 months.</li>
        <li>Client records, contracts and correspondence: for the relationship plus 6 years.</li>
        <li>Invoices and financial records: at least 7 years, as required for tax purposes.</li>
        <li>Project files: up to 12 months after delivery unless you ask us to delete them sooner.</li>
        <li>Server logs: typically up to 30 days.</li>
      </ul>

      <h2>9. Your rights</h2>
      <p>Depending on where you live, you may have the right to: access the personal information we hold about you; correct it; delete it; restrict or object to how we use it; receive it in a portable format; and withdraw consent where processing is based on consent.</p>
      <p>If you are a California resident, you have the right to know what we collect, to request deletion or correction, and not to be discriminated against for exercising those rights. We do not sell or share personal information as those terms are defined under California law.</p>
      <p>To exercise any right, email <a href="mailto:contact@creovantallc.com">contact@creovantallc.com</a>. We respond within 30 days and may need to verify your identity first. If you are in the UK or EEA and are not satisfied with our response, you may complain to your local data protection authority.</p>

      <h2>10. Security</h2>
      <p>We use encrypted connections (HTTPS), access controls, multi-factor authentication on business accounts, and reputable service providers. No method of transmission or storage is completely secure, but we take reasonable steps appropriate to the sensitivity of the information we hold.</p>

      <h2>11. Children</h2>
      <p>Our services are intended for businesses. We do not knowingly collect personal information from anyone under 16. If you believe a child has provided us with information, contact us and we will delete it.</p>

      <h2>12. Changes to this policy</h2>
      <p>We may update this policy as our services or legal obligations change. The effective date at the top of this page shows the current version. Material changes affecting existing clients are notified by email.</p>

      <h2>13. Contact</h2>
      <p>CREOVANTA LLC<br>{{BUSINESS ADDRESS}}<br>Email: <a href="mailto:contact@creovantallc.com">contact@creovantallc.com</a></p>
    </div>
  </section>
"""


# ---------------------------------------------------------------- REFUNDS
REFUND = """  <section class="section section--tight">
    <div class="shell legal">
      <p class="eyebrow rise">Legal</p>
      <h1 class="display d-xl rise">Refund &amp;<br>Cancellation<br>Policy</h1>
      <div class="legal__meta rise">
        <span>Effective 1 January 2026</span><span>Last updated 1 January 2026</span><span>CREOVANTA LLC</span>
      </div>

      <div class="callout rise" style="margin-top:34px">
        <p><strong>In short:</strong> cancel before we start and you get everything back. Once production has begun, you are refunded for the part we have not delivered. Retainers can be stopped before any renewal, and unused paid months are always refunded.</p>
      </div>

      <h2>1. Scope of this policy</h2>
      <p>This policy applies to all services purchased from CREOVANTA LLC and forms part of our <a href="/terms">Terms of Service</a>. It covers one-off projects, monthly retainers and individually purchased items.</p>

      <h2>2. Before production begins</h2>
      <p>If you cancel an order before we have started production, you receive a <strong>100% refund</strong> of the amount paid for that order. "Production begins" means the point at which we start concept or design work on your brief, which is never earlier than the kickoff confirmation we send you by email.</p>

      <h2>3. After production begins, before first delivery</h2>
      <p>If you cancel after production has begun but before the first delivery, you are refunded the portion of the fee corresponding to work not yet performed. We provide a written breakdown of the work completed with the refund calculation. A minimum of 25% of the order value is retained to cover work already carried out.</p>

      <h2>4. After delivery</h2>
      <p>Once deliverables have been supplied, the remedy for work that does not match the agreed brief is revision, not refund. You are entitled to the revision rounds stated in your scope, and we will correct anything that does not meet the written brief at no charge.</p>
      <p>Refunds are not available for delivered work that meets the agreed brief but does not achieve a commercial result, because advertising performance depends on factors outside our control (see clause 10 of the Terms of Service).</p>
      <p>If a delivery objectively fails to meet the agreed brief and we are unable to correct it within a reasonable time, a partial or full refund of the affected deliverables will be issued.</p>

      <h2>5. Monthly retainers</h2>
      <ol>
        <li>Retainers renew automatically each month until cancelled.</li>
        <li>You may cancel at any time up to <strong>7 days before the next renewal date</strong> by emailing contact@creovantallc.com. There is no cancellation fee and no minimum term beyond the current paid month.</li>
        <li>Any future month that has been paid for but not started is refunded in full.</li>
        <li>The current month is refundable on a pro-rata basis for deliverables not yet produced, provided you notify us within the first 7 days of that month.</li>
        <li>Unused deliverables do not roll over into the following month unless we have agreed this in writing.</li>
      </ol>

      <h2>6. Duplicate, incorrect and unauthorised charges</h2>
      <p>Duplicate charges and amounts billed in error are refunded in full as soon as they are confirmed. If you believe a charge on your statement was not authorised, contact us immediately and we will investigate and refund where appropriate.</p>

      <h2>7. How to request a refund</h2>
      <p>Email <a href="mailto:contact@creovantallc.com">contact@creovantallc.com</a> with:</p>
      <ul>
        <li>the invoice or order number;</li>
        <li>the email address used for the purchase;</li>
        <li>the reason for the request.</li>
      </ul>
      <p>We acknowledge every request within <strong>1 business day</strong> and give a decision within <strong>5 business days</strong>.</p>

      <h2>8. How refunds are paid</h2>
      <p>Approved refunds are returned to the original payment method in the original currency (USD). Once issued, funds typically appear within 5&ndash;10 business days, depending on your bank or card issuer. We do not charge a processing fee on refunds. Currency conversion differences applied by your bank are outside our control.</p>

      <h2>9. Services we cannot refund</h2>
      <ul>
        <li>Third-party costs already incurred on your behalf and approved by you, such as stock media licences, fonts or music.</li>
        <li>Advertising media spend, which is paid by you directly to the advertising platform and never held by us.</li>
        <li>Work terminated because of a breach of the acceptable use clause in our Terms of Service.</li>
      </ul>

      <h2>10. Talk to us before a chargeback</h2>
      <p>If something has gone wrong, contact us first. We resolve almost every billing issue directly and quickly, and a chargeback filed without contacting us delays a resolution for both sides. Nothing in this policy affects any statutory rights you may have under applicable law.</p>

      <h2>11. Contact</h2>
      <p>CREOVANTA LLC<br>{{BUSINESS ADDRESS}}<br>Email: <a href="mailto:contact@creovantallc.com">contact@creovantallc.com</a><br>Support hours: Monday&ndash;Friday, 09:00&ndash;18:00 (UTC)</p>
    </div>
  </section>
"""


# ---------------------------------------------------------------- 404
NOT_FOUND = """  <section class="section">
    <div class="shell">
      <p class="eyebrow">Error 404</p>
      <h1 class="display d-xl">This page<br>isn't here.</h1>
      <p class="lede" style="margin-top:26px">The link may be out of date, or the address may be mistyped. Everything on the site is reachable from the menu above.</p>
      <div class="btn-row">
        <a class="btn" href="/">Back to home <span class="btn__arrow">&rarr;</span></a>
        <a class="btn btn--ghost" href="/contact">Contact us</a>
      </div>
    </div>
  </section>
"""


page("services", "Services — CREOVANTA LLC",
     "Campaign management, ad creative development, static and video ad production, short-form and UGC-style content, AI-assisted production, copywriting and creative strategy.",
     services_body(), active="/services")

page("pricing", "Pricing — CREOVANTA LLC",
     "Published rates for advertising creative production and campaign management. Fixed-scope projects and monthly retainers, billed in US dollars.",
     pricing_body(), active="/pricing")

page("about", "About — CREOVANTA LLC",
     "CREOVANTA LLC is a digital advertising and creative services company producing advertising assets and managing campaigns for businesses selling online.",
     ABOUT, active="/about")

page("contact", "Contact — CREOVANTA LLC",
     "Contact CREOVANTA LLC at contact@creovantallc.com for advertising creative production, campaign management, billing and support enquiries.",
     CONTACT, active="/contact")

page("terms", "Terms of Service — CREOVANTA LLC",
     "The terms governing services purchased from CREOVANTA LLC, including scope, fees, intellectual property, acceptable use and liability.",
     TERMS)

page("privacy", "Privacy Policy — CREOVANTA LLC",
     "How CREOVANTA LLC collects, uses, shares and protects personal information, and the rights you have over it.",
     PRIVACY)

page("refund-policy", "Refund & Cancellation Policy — CREOVANTA LLC",
     "How refunds and cancellations work at CREOVANTA LLC, including retainer cancellation, refund timelines and how to request one.",
     REFUND)

page("404", "Page not found — CREOVANTA LLC",
     "The page you requested could not be found.", NOT_FOUND, noindex=True)
