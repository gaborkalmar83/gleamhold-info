"""Builds the Gleamhold info site (static HTML for GitHub Pages).

    python build.py            # before launch: "Coming soon to Google Play" button
    python build.py --live     # after the Play listing is live: official badge (img/google-play-badge.png)

Edit copy here, rebuild, commit. Writes index.html, privacy-policy.html, delete-data.html, 404.html,
sitemap.xml next to this file. No long dashes anywhere, no hues between blue and red, no third-party scripts except
the OverWatch visit counter.
"""
import html
import json
import os
import sys

HERE = os.path.dirname(os.path.abspath(__file__))
LIVE = "--live" in sys.argv
HOST = "gleamhold.kalmarium.com"
SITE = "https://" + HOST
NAME = "Gleamhold"
PKG = "com.kalmarium.gleamhold"
EMAIL = "kalmariumservices@gmail.com"
TODAY = "2026-12-08"
APPSTORE = "https://apps.apple.com/app/id6844777391"
PLAY_BASE = "https://play.google.com/store/apps/details?id=" + PKG


def play(medium):
    return PLAY_BASE + "&referrer=utm_source%3Dwebsite%26utm_medium%3D" + medium


def e(s):
    return html.escape(s, quote=True)


TITLE = "Gleamhold: 3D Idle Tower Defense Roguelite for Android and iPhone"
DESC = ("Gleamhold is a free 3D idle tower defense for Android and iPhone: 99 levels, an endless 99-wave island, "
        "build anywhere, live damage numbers and no ads during battle.")
OG_ALT = "Gleamhold key art: a glowing citadel on a floating low-poly island with turrets firing at a line of enemies"

FAQ = [
    ("Is Gleamhold free?",
     "Yes. It is free to play with ads from Google AdMob: a banner on menus and end screens, never during a level, "
     "and optional rewarded videos that you start yourself. Optional one-time purchases remove the ads or add extras, "
     "and gem packs are available for convenience and cosmetics. There is no subscription and no battle pass."),
    ("Where can I get it?",
     "Gleamhold is on Google Play for Android and on the App Store for iPhone. Progress is saved "
     "on each device and does not sync between them.") if LIVE else
    ("When is it out?",
     "Gleamhold is in development and is not on Google Play yet. This page will show the Google Play button when "
     "the listing is live. An iPhone version may follow after the Android version has been tested."),
    ("Do I need an account or an internet connection?",
     "No account, ever: progress is saved on your device. The game itself runs from the app, and ads and purchases "
     "need a connection when they are used."),
    ("Does it work while I am away?",
     "Yes, in the idle way: your defences earn coins while the app is closed, up to a cap, and you collect them when "
     "you return. You can double that claim by watching a rewarded video, or skip it."),
    ("Can I pay to skip levels or win?",
     "No level is locked behind a timer or a payment. Gems buy convenience and cosmetics, not exclusive power, and the "
     "difficulty loop of easy, easy, medium and hard is the same for everyone."),
    ("What is Endless Isles?",
     "Endless Isles is a single huge island, about five times the size of a normal map, with four lanes and 99 "
     "waves. A boss arrives on waves 33, 66 and 99. You can place turrets on any free ground there with no "
     "placement fee, up to 40 extra turrets, and you earn coins for every wave you clear. It opens after you clear "
     "level 10."),
    ("What is Endless Crossing?",
     "Endless Crossing is a second 99-wave map, about twice the size of a normal level, with three lanes. The same "
     "rules as Endless Isles apply: boss waves at 33, 66 and 99, free placement on open ground up to 24 extra "
     "turrets, and coins for every wave. It opens after you clear level 20."),
    ("Does Gleamhold have leaderboards and achievements?",
     "Yes, through Google Play Games services: leaderboards for your best wave on each endless map and your total "
     "stars, and 8 achievements. Signing in is optional; the game works the same without it."),
    ("How many rounds does a level have?",
     "Easy levels have 7 rounds, medium levels 8, hard levels 9 and boss levels 10, with the boss in the last round."),
    ("Is the art made by AI?",
     "Yes. The art in Gleamhold, in the store listing and on this website is AI-generated, then edited by us. The "
     "music and sound effects are original and generated. Nothing in the game talks to an AI service while you play."),
    ("What data does it collect?",
     "We run no server and no account system, and add no analytics of our own. The free version uses Google AdMob, "
     "which receives your advertising ID, approximate location and ad interaction data, after your consent where the "
     "law asks for it. Details are in the privacy policy."),
]

FEATURES = [
    ("00", "Endless Isles: 99 waves on a huge island",
     "One island about five times the size of a normal map, four lanes that open up as the waves climb, and a boss "
     "on waves 33, 66 and 99. Build anywhere on free ground, no placement fee, and earn coins for every wave."),
    ("00", "Endless Crossing and Play Games",
     "A second 99-wave map with three lanes, plus Google Play Games leaderboards and 8 achievements. Signing in is "
     "optional."),
    ("00", "See what every upgrade does",
     "Each turret shows its tier and damage per second above it, with a pop when an upgrade or perk makes it "
     "stronger. The turret sheet shows the real numbers, permanent upgrades and perks included."),
    ("00", "Build anywhere",
     "Tap free ground to place a turret off the pads for 100 gold extra on normal levels (up to 8), and for free on "
     "Endless Isles."),
    ("01", "A 3D diorama you can read at a glance",
     "A citadel in the middle of a floating low-poly island, turret slots on the tiles, and enemies that arrive "
     "along several paths with proper walk, attack and death animations."),
    ("02", "Idle, but with real choices",
     "Turrets fire on their own and waves roll on their own. You decide what to build and upgrade, draft a perk "
     "between waves, and spend permanent upgrades between runs."),
    ("03", "99 levels in 10 worlds",
     "Each world has its own map style, enemy roster and a boss at the end. Difficulty follows an easy, easy, "
     "medium, hard loop so a hard level is followed by a breather."),
    ("04", "Honest offline earnings",
     "Close the app and your citadel keeps earning coins, up to a cap. Coins are the only thing earned offline."),
    ("05", "Ads that stay out of the way",
     "A banner on menus and end screens, never during play. Rewarded videos only when you tap. No pop-up "
     "interstitials. One purchase removes the banner and auto-claims the rewarded boosts."),
    ("06", "No account, saved on your device",
     "Your progress lives on your phone. No sign-up, no server of ours, and a short privacy policy that says exactly "
     "what the ads library does."),
]

FEATURES = [(f"{i + 1:02d}", h, t) for i, (_, h, t) in enumerate(FEATURES)]

MORE = [
    ("tankageddon", "Tankageddon - offline tank shooter"),
    ("mahjong365", "Mahjong365 - mahjong solitaire with a level every day"),
    ("knowdrop", "Knowdrop - daily trivia quiz"),
    ("lingua", "Lingua Pairs - translation memory game"),
    ("bilingua", "Multilingual Reader - bilingual EPUB reader"),
    ("tutor", "Bilingua Tutor - grammar with an AI tutor"),
    ("netcheck", "Ultimate Network Troubleshooter - Wi-Fi analyzer"),
    ("prep4cert", "Prep 4 Cert - certification exam practice"),
    ("crackafold", "Crack A Fold - foldable crack prank"),
]

ORG = {
    "@type": "Organization", "@id": "https://apps.kalmarium.com/#org", "name": "Kalmarium Services",
    "legalName": "Kalmarium Services B.V.", "alternateName": ["Kalmarium", "Kalmarium Apps"],
    "url": "https://apps.kalmarium.com/", "logo": "https://apps.kalmarium.com/brand/dev-icon-512.png",
    "email": EMAIL,
    "sameAs": ["https://play.google.com/store/apps/developer?id=Kalmarium+Services",
               "https://www.youtube.com/@kalmariumservices", "https://kalmarium.com"],
}


def head(title, desc, path, extra="", og_image=True, robots=""):
    url = SITE + path
    rel = "" if path != "/404.html" else "/"
    css = rel + "style.css" if rel else "style.css"
    img = (rel + "img/") if rel else "img/"
    og = ""
    if og_image:
        og = f"""<meta property="og:image" content="{SITE}/og-image.jpg">
<meta property="og:image:width" content="1200">
<meta property="og:image:height" content="630">
<meta property="og:image:alt" content="{e(OG_ALT)}">
<meta name="twitter:card" content="summary_large_image">
<meta name="twitter:title" content="{e(title)}">
<meta name="twitter:description" content="{e(desc)}">
<meta name="twitter:image" content="{SITE}/og-image.jpg">
"""
    return f"""<!doctype html>
<html lang="en">
<head>
<meta charset="utf-8">
<meta name="viewport" content="width=device-width, initial-scale=1">
<title>{e(title)}</title>
<meta name="description" content="{e(desc)}">
{robots}<link rel="canonical" href="{url}">
<meta name="theme-color" content="#0E1A1D">
<meta name="color-scheme" content="light dark">
<link rel="icon" type="image/png" sizes="48x48" href="{img}favicon.png">
<link rel="apple-touch-icon" href="{img}apple-touch-icon.png">
<meta property="og:site_name" content="{NAME}">
<meta property="og:type" content="website">
<meta property="og:title" content="{e(title)}">
<meta property="og:description" content="{e(desc)}">
<meta property="og:url" content="{url}">
{og}<link rel="stylesheet" href="{css}">
{extra}<script defer src="https://overwatch.kalmarium.com/h.js" data-app="gleamhold"></script>
</head>
<body>
<a class="skip" href="#main">Skip to content</a>
"""


def header(prefix=""):
    return f"""<header class="top">
<div class="wrap">
<div class="brandwrap">
<a class="brand" href="{prefix}./"><img src="{prefix}img/icon-192.png" width="36" height="36" alt="{NAME} app icon, a crystal tower on a floating island"><span>{NAME}</span></a>
<a class="byline" href="https://apps.kalmarium.com/?utm_source=gleamhold&amp;utm_medium=byline">By Kalmarium Services</a>
</div>
<nav aria-label="Page sections"><ul>
<li><a href="{prefix}./#features">Features</a></li>
<li><a href="{prefix}./#screenshots">Screenshots</a></li>
<li><a href="{prefix}endless-isles.html">Endless Isles</a></li>
<li><a href="{prefix}how-to-play.html">How to play</a></li>
<li><a href="{prefix}./#faq">FAQ</a></li>
<li><a href="{prefix}privacy-policy.html">Privacy</a></li>
</ul></nav>
</div>
</header>
"""


def footer(prefix=""):
    more = "\n".join(
        f'<li><a href="https://{sub}.kalmarium.com/?utm_source=gleamhold&amp;utm_medium=footer&amp;utm_campaign=sister">{e(txt)}</a></li>'
        for sub, txt in MORE)
    return f"""<footer class="site">
<div class="wrap">
<p>{NAME} is published by Kalmarium Services B.V., the Netherlands. Contact: <a href="mailto:{EMAIL}">{EMAIL}</a></p>
<p><a href="{prefix}privacy-policy.html">Privacy policy</a> &middot; <a href="{prefix}delete-data.html">Delete your data</a> &middot; <a href="https://apps.kalmarium.com/?utm_source=gleamhold&amp;utm_medium=footer">All Kalmarium apps</a></p>
<p>Art on this page and in the game is AI-generated. Google Play and the Google Play logo are trademarks of Google LLC. Apple and the App Store are trademarks of Apple Inc.</p>
<h2>More from Kalmarium</h2>
<ul>
{more}
</ul>
<p>&copy; 2026 Kalmarium Services B.V.</p>
</div>
</footer>
</body>
</html>
"""


def play_button(medium, size=""):
    if LIVE:
        lazy = "" if medium == "hero" else ' loading="lazy"'
        return (f'<a class="badge" href="{e(play(medium))}" aria-label="Get it on Google Play: {NAME}" rel="noopener">'
                f'<img src="img/google-play-badge.png" alt="Get it on Google Play" width="646" height="250" '
                f'style="width:200px;height:auto"{lazy}></a>'
                f'<a class="badge badge-apple" href="{e(APPSTORE)}" aria-label="Download on the App Store: {NAME}" rel="noopener">'
                f'<img src="img/app-store-badge.svg" alt="Download on the App Store" width="120" height="40" '
                f'style="width:auto;height:60px"{lazy}></a>')
    return (f'<a class="btn soon" href="{e(play(medium))}" aria-label="Coming soon to Google Play: {NAME}" '
            f'rel="noopener">Coming soon to Google Play</a>')


def index():
    ld = {
        "@context": "https://schema.org",
        "@graph": [
            {
                "@type": ["VideoGame", "MobileApplication"], "@id": SITE + "/#app", "name": NAME,
                "description": ("Gleamhold is a free 3D idle tower defense roguelite for Android and iPhone. A glowing citadel stands "
                                "on a floating low-poly island, turrets fire on their own, and 99 levels in 10 worlds "
                                "follow an easy, easy, medium, hard loop. Ads by Google AdMob, optional one-time "
                                "purchases, no account."),
                "operatingSystem": "Android", "applicationCategory": "GameApplication", "gamePlatform": "Android",
                "genre": ["Tower defense", "Idle", "Roguelite"], "playMode": "SinglePlayer", "inLanguage": "en",
                "offers": {"@type": "Offer", "price": "0", "priceCurrency": "EUR"},
                "installUrl": play("hero"), "url": SITE + "/", "image": SITE + "/og-image.jpg",
                "publisher": {"@id": "https://apps.kalmarium.com/#org"},
            },
            {
                "@type": "FAQPage",
                "mainEntity": [{"@type": "Question", "name": q,
                                "acceptedAnswer": {"@type": "Answer", "text": a}} for q, a in FAQ],
            },
            ORG,
            {"@type": "WebSite", "@id": SITE + "/#website", "name": NAME, "url": SITE + "/",
             "publisher": {"@id": "https://apps.kalmarium.com/#org"}},
        ],
    }
    extra = '<script type="application/ld+json">\n' + json.dumps(ld, indent=1, ensure_ascii=False) + "\n</script>\n"
    feats = "\n".join(
        f'<article class="card"><p class="num">{n}</p><h3>{e(t)}</h3><p>{e(d)}</p></article>' for n, t, d in FEATURES)
    faq = "\n".join(f"<details><summary>{e(q)}</summary><p>{e(a)}</p></details>" for q, a in FAQ)
    body = head(TITLE, DESC, "/", extra) + header() + f"""<main id="main">
<section class="hero" aria-labelledby="top-h">
<div class="wrap">
<div>
<p class="eyebrow">{"Android and iPhone game" if LIVE else "Android game, coming soon"}</p>
<h1 id="top-h">Gleamhold: a 3D <em>idle tower defense</em> roguelite on a floating island</h1>
<p class="lead">Hold the light as the dark rises. Build turrets around a glowing citadel, watch fully animated enemies march in along several paths, and grow stronger run after run. Free to play, with ads that never interrupt a level.</p>
<div class="cta">
{play_button("hero")}
{"" if LIVE else "<small>Not on Google Play yet. The button goes live at launch.</small>"}
</div>
<ul class="chips" aria-label="At a glance">
<li>99 levels, 10 worlds</li>
<li>No account</li>
<li>No pop-up ads</li>
<li>No subscription</li>
</ul>
</div>
<figure class="art">
<img src="img/hero-art.webp" width="1100" height="733" fetchpriority="high" alt="{e(OG_ALT)}">
<figcaption>Key art. AI-generated; the in-game look may differ.</figcaption>
</figure>
</div>
</section>

<section id="features" aria-labelledby="features-h">
<div class="wrap">
<h2 id="features-h">What Gleamhold is built around</h2>
<p class="lead">{"This is what the game does." if LIVE else "Gleamhold is still in development. This is what the game is designed to do."}</p>
<div class="grid">
{feats}
</div>
<p class="more-links">Read more: <a href="endless-isles.html">Endless Isles, the 99-wave island</a> &middot; <a href="how-to-play.html">How to play Gleamhold</a></p>
</div>
</section>

<section id="screenshots" class="band" aria-labelledby="shots-h">
<div class="wrap">
<h2 id="shots-h">Screenshots</h2>
<div class="shots">
<figure><img src="img/screenshots/meadow.webp" width="320" height="640" loading="lazy" alt="Turrets guard a stone road to the citadel on a green floating island"><figcaption>Meadow</figcaption></figure>
<figure><img src="img/screenshots/lava.webp" width="320" height="640" loading="lazy" alt="Turrets and enemies on a burning island in Gleamhold"><figcaption>Burning isles</figcaption></figure>
<figure><img src="img/screenshots/ice.webp" width="320" height="640" loading="lazy" alt="A snowy island with an icy road around a frozen lake"><figcaption>Ice</figcaption></figure>
<figure><img src="img/screenshots/perk.webp" width="320" height="640" loading="lazy" alt="Three perk cards to choose from between waves"><figcaption>Perks</figcaption></figure>
<figure><img src="img/screenshots/upgrades.webp" width="320" height="640" loading="lazy" alt="Gleamhold upgrades screen with permanent upgrades bought with coins"><figcaption>Upgrades</figcaption></figure>
</div>
<p class="shots-note">{"Real screenshots from the game." if LIVE else "Real screenshots from the Android build. The in-game look may change before release."}</p>
</div>
</section>

<section id="price" aria-labelledby="price-h">
<div class="wrap">
<h2 id="price-h">Price and ads, stated plainly</h2>
<div class="card"><p><strong>Free to play.</strong> The free version shows a banner on menus and end screens, never during a level, and offers rewarded videos only when you tap for them (for example to double offline earnings or to revive once). There are no interstitial ads, no timer gates and no paywall on any level. One-time purchases remove ads or add extras such as a larger offline cap and cosmetics, and gem packs buy convenience and cosmetics only. Prices are shown in Google Play for your country. Ads come from Google AdMob; see the <a href="privacy-policy.html">privacy policy</a>.</p></div>
</div>
</section>

<section id="faq" class="band" aria-labelledby="faq-h">
<div class="wrap">
<h2 id="faq-h">Questions and answers</h2>
{faq}
</div>
</section>

<section aria-labelledby="more-h">
<div class="wrap">
<h2 id="more-h">Play today</h2>
<p class="related-app">Like tanks more than towers? Try <a href="https://tankageddon.kalmarium.com/?utm_source=gleamhold&amp;utm_medium=related">Tankageddon, an offline tank shooter</a> from the same developer.</p>
<div class="cta">{play_button("bottom")}</div>
</div>
</section>
</main>
""" + footer()
    return body


def doc_page(title, desc, path, h1, inner):
    return head(title, desc, path, og_image=True) + header() + f'<main id="main" class="doc">\n<h1>{e(h1)}</h1>\n{inner}\n</main>\n' + footer()


PRIVACY = f"""<p><em>Last updated: {TODAY}. Applies to {NAME} for Android (package <code>{PKG}</code>), version 0.1.0 and later.</em></p>
<p>{NAME} is published by <strong>Kalmarium Services B.V.</strong>, the Netherlands ("we"). Contact: <a href="mailto:{EMAIL}">{EMAIL}</a></p>

<h2>1. Summary</h2>
<ul>
<li>{NAME} has no accounts and no server run by us. Your progress is stored on your device only.</li>
<li>The free version shows ads from <strong>Google AdMob</strong>. Google receives data for that purpose (section 3). Where the law requires it, you are asked for consent first.</li>
<li>Buying <strong>Remove ads</strong> or <strong>Premium</strong> stops the ads library from starting.</li>
<li>Purchases are processed by Google Play. We never see your payment details.</li>
<li>We add no analytics of our own. Problem reports are mailed to us only when you tap Send.</li>
<li>{NAME} is not directed at children under 13.</li>
</ul>

<h2>2. Data that stays on your device</h2>
<p>The game stores these in its private app storage and nowhere else:</p>
<ul>
<li>your progress, wallet (coins and gems), upgrades, unlocked turrets, settings, tutorial step and a purchase and ad ledger (for example how many rewarded ads you watched today), saved as two alternating save files and as browser-style local storage inside the game view;</li>
<li>the snapshot of a run in progress, so the game can resume;</li>
<li>a short problem log (the last 60 lines: errors, frame stalls and freezes) that you can read in Settings, Diagnostics. It can be switched off there. It stays on the device unless you send it (section 3);</li>
<li>the ad consent choice you made (stored by Google's consent library).</li>
</ul>
<p>The game is served to the game view from a small web server inside the app that listens only on the device itself (address 127.0.0.1). It is not reachable from other devices, and the game view refuses to open any other address.</p>
<p><strong>Android backup.</strong> The app does not switch Android backup off. If backup is turned on for your device, Android may copy the app's files into your own Google backup. That backup is run by Android and Google, not by us, and we cannot see it.</p>

<h2>3. Data that leaves your device</h2>
<h3>Advertising (free version)</h3>
<p>Ads are served by Google AdMob through the Google Mobile Ads SDK: a banner on menus and end screens, and rewarded videos that start only when you tap for one. There are no ads during a level and no interstitials. According to Google, the SDK collects and shares with Google:</p>
<div class="table-wrap"><table>
<thead><tr><th>Data</th><th>Purpose</th></tr></thead>
<tbody>
<tr><td>Advertising ID and other device identifiers</td><td>Showing ads, fraud prevention</td></tr>
<tr><td>Approximate location, derived from your IP address</td><td>Showing ads, fraud prevention</td></tr>
<tr><td>App interactions: ad requests, impressions and taps</td><td>Showing and measuring ads, analytics</td></tr>
<tr><td>Diagnostics: technical performance and crash data of the ads library, device and OS information</td><td>Keeping ads working, fraud prevention, analytics</td></tr>
</tbody></table></div>
<p>This data goes from your device straight to Google over an encrypted connection. We do not receive it as personal data. Google's privacy policy: <a href="https://policies.google.com/privacy">https://policies.google.com/privacy</a>; how Google uses data from apps that use its services: <a href="https://policies.google.com/technologies/partner-sites">https://policies.google.com/technologies/partner-sites</a>.</p>
<p><strong>Consent.</strong> In the European Economic Area, the United Kingdom and Switzerland, Google's consent form (User Messaging Platform) is shown at the start and the ads library only starts if consent allows it. Where the law requires that you can change your choice, Settings in the game has a Privacy options entry that reopens the form. You can also reset or delete your advertising ID in Android settings (see <a href="delete-data.html">Delete your data</a>).</p>
<p><strong>Ad-free.</strong> If you own Remove ads or Premium, the game does not start the ads library and no advertising data is sent.</p>

<h3>Purchases</h3>
<p>Remove ads, Premium, the starter pack and gem packs are bought through Google Play Billing. Google processes the payment and holds your purchase history; we receive only a confirmation that a purchase exists so the game can unlock it and restore it on a new device. We never see your card or account details. Google Play's privacy policy applies to the purchase.</p>

<h3>Google Play Games (leaderboards and achievements)</h3>
<p>From version 0.3.1 the game can sign you in to Google Play Games services to show leaderboards and achievements. The sign-in is run by Google and you can decline it; the game then works as before and sends nothing to Play Games. If you sign in, the game sends Google your best wave on Endless Isles and Endless Crossing, your total number of stars and the achievements you earn. Google processes this together with your Play Games profile (player ID and display name) under Google's privacy policy. We do not receive your profile or your scores on any server of our own. You can manage or delete your Play Games data in the Play Games app and in your Google account.</p>

<h3>Rating prompt</h3>
<p>The game may rarely ask you to rate it using Google Play's own in-app review dialog. Google runs that dialog; the game is not told what you answered.</p>

<h3>Problem reports you choose to send</h3>
<p>If you tap Send in Settings, Diagnostics, your mail app opens with a draft addressed to {EMAIL}. The draft contains the app version, your operating system name and version, your language setting, the number of CPU cores and the problem log. You see it and decide whether to send it. We use it only to fix the problem and delete it after that. Nothing is sent automatically.</p>

<h3>What we do not do</h3>
<p>The game has no account system, no analytics of our own, no crash-reporting library of our own, no access to your contacts, microphone, camera or precise location, and no code that sends your game progress anywhere.</p>

<h2>4. AI transparency</h2>
<ul>
<li><strong>Art.</strong> The artwork in {NAME} (key art, textures, icons and card pictures), in its store listing and on this website was generated with an AI image model and then edited, sliced and arranged by us. It is labelled as AI-generated here, in the store listing and in the game's About text.</li>
<li><strong>Audio.</strong> The music and sound effects are original and generated for the game.</li>
<li><strong>No AI while you play.</strong> The game contains no chat, text generation or other AI feature, and sends nothing to an AI provider.</li>
<li>If you think an image is wrong, offensive or infringes your rights, write to <a href="mailto:{EMAIL}">{EMAIL}</a> and we will look at it.</li>
</ul>

<h2>5. Permissions</h2>
<ul>
<li><strong>Internet access (INTERNET):</strong> for ads and for the on-device server that runs the game.</li>
<li><strong>Advertising ID (AD_ID):</strong> added by the ads library so ads can be served. You can reset it or switch personalised ads off in Android settings.</li>
<li><strong>Network state and Google Play billing:</strong> added by the ads and billing libraries so they can tell whether a network is available and process purchases.</li>
</ul>
<p>The game does not ask for location, storage, camera, microphone, contacts or notification permissions.</p>

<h2>6. Children</h2>
<p>{NAME} is not directed at children under 13 and is not part of Google's Families programme. We do not knowingly collect data from children under 13. If you believe a child has used the app, contact us, and note that Google's own tools control advertising data for that device.</p>

<h2>7. Your rights and deleting data</h2>
<p>We hold no personal data about you on our own servers. Uninstalling the app, or clearing its storage, removes everything the game keeps on your device; see <a href="delete-data.html">Delete your data</a>. Under the GDPR you may ask us about access, correction, deletion or restriction of any personal data we hold, and you may object to processing or withdraw consent at any time (for ads, through the Privacy options form or your Android advertising settings). Write to <a href="mailto:{EMAIL}">{EMAIL}</a>; we answer within 30 days. For data held by Google (ads, Google Play purchases, backups) use your Google account controls at <a href="https://myaccount.google.com/">myaccount.google.com</a>. You also have the right to complain to your national data protection authority; in the Netherlands that is the Autoriteit Persoonsgegevens.</p>
<p>Where the GDPR applies, our legal basis for ads data in the EEA, UK and Switzerland is your consent through the consent form, which Google processes as an independent controller.</p>

<h2>8. Website visits</h2>
<p>This website counts page views with a cookie-free script that stores nothing on your device and sends only the page address, the referring website and the country (derived from your network address, which is not kept). It is switched off if your browser sends Do Not Track. The website sets no cookies and loads no third-party fonts or scripts.</p>

<h2>9. Changes</h2>
<p>We update this page when the game changes what it does with data. The date at the top shows the latest version. This is the first version of the policy.</p>
"""

DELETE = f"""<p><em>Last updated: {TODAY}.</em></p>
<p>{NAME} has no account and no server of ours, so what it stores is on your own device or in your own Google account. This page shows how to remove each part and how to withdraw ad consent.</p>

<h2>1. Your game data (on your device)</h2>
<p>Your progress, coins, gems, upgrades, settings and problem log are stored only on your phone or tablet. To delete them: open Android Settings, Apps, {NAME}, Storage, Clear storage (the wording varies by device). Uninstalling the app removes them too. We cannot see or recover this data, so deleting it cannot be undone by us.</p>

<h2>2. Android backup</h2>
<p>If Android backup is on for your device, a copy of the app's files may be in your Google backup. Manage or delete backups in your Google account or in Android Settings, System, Backup. This is held by Google, not by us.</p>

<h2>3. Ad consent and advertising ID</h2>
<ul>
<li><strong>Change your consent:</strong> in the game, open Settings and choose Privacy options (shown where the law requires it, for example in the EEA, UK and Switzerland). You can also clear the app's storage to be asked again.</li>
<li><strong>Reset or delete your advertising ID:</strong> Android Settings, Privacy, Ads (on some phones Settings, Google, Ads), then Delete advertising ID or Reset advertising ID.</li>
<li><strong>Stop ads altogether:</strong> the Remove ads and Premium purchases stop the ads library from starting.</li>
<li>Ad data held by Google: <a href="https://myaccount.google.com/data-and-privacy">myaccount.google.com/data-and-privacy</a>.</li>
</ul>

<h2>4. Purchases</h2>
<p>Purchases belong to your Google account and are handled by Google Play. Use Google Play's order history and refund options. Deleting the game data does not delete a purchase; it can be restored after you reinstall.</p>

<h2>5. Problem reports you mailed to us</h2>
<p>If you sent a problem report from Settings, Diagnostics and want it deleted, email <a href="mailto:{EMAIL}?subject=Gleamhold%20data%20deletion%20request">{EMAIL}</a> with the subject "Gleamhold data deletion request" from the same address. We confirm within 30 days.</p>

<h2>6. Ask us</h2>
<p>If you think we hold personal data about you, email the same address. In practice we hold none apart from mails you chose to send, and we will tell you which of the steps above applies to you.</p>
<p><a href="privacy-policy.html">Read the full privacy policy</a></p>
"""


ENDLESS = f"""<p class="lead">Endless Isles is the long-run mode of {NAME}: one huge island, four lanes into the citadel and 99 waves. It is built for people who like to plan a defence that has to last.</p>
<h2>How it works</h2>
<ul>
<li><strong>A huge island.</strong> The map is about five times the size of a normal level map. Four winding lanes start in the four corners and meet at the citadel in the middle.</li>
<li><strong>Lanes open up.</strong> The first waves use a single lane. More lanes join as the waves climb, and from wave 36 on enemies can come from all four corners.</li>
<li><strong>99 waves, three bosses.</strong> A boss arrives on waves 33, 66 and 99. Each wave is as hard as one round of the matching level, so the difficulty keeps climbing the whole way.</li>
<li><strong>Build anywhere, no fee.</strong> On normal levels a turret off the pads costs 100 gold extra. On Endless Isles it costs nothing extra: tap any free ground and build, up to 40 turrets on top of the pads. Pinch to zoom in for precise placement.</li>
<li><strong>Coins for every wave.</strong> Win or lose, you earn coins for each wave you cleared, and the game keeps your best wave. A full clear also pays gems.</li>
<li><strong>Unlock.</strong> Endless Isles opens on the world map once you have cleared level 10.</li>
</ul>
<h2>Tips for a long run</h2>
<ul>
<li>Cover the lane that opens first, then add turrets near the citadel where all four lanes meet.</li>
<li>Mix damage types: single-target turrets for bosses, splash and slow towers for the crowds, and a beacon or two to boost the rest.</li>
<li>Keep gold for the boss waves. The bosses on waves 33 and 66 are the first real checks.</li>
<li>Your permanent upgrades from the normal levels carry over, so every upgrade you buy makes a longer run possible.</li>
</ul>
<p>New to the game? Start with <a href="how-to-play.html">how to play</a>. {"Gleamhold is on Google Play." if LIVE else "Gleamhold is not on Google Play yet; this page will show the Play button when the listing is live."}</p>
"""

GUIDE = f"""<p class="lead">{NAME} is an idle tower defense: turrets fire on their own, and your job is to decide what to build, what to upgrade and which perk to take. This is the short version of how a run works.</p>
<h2>The goal</h2>
<p>Keep the citadel standing until the last wave is cleared. Enemies follow the stone paths toward it and damage it when they get through. Levels have 7 rounds on easy, 8 on medium, 9 on hard and 10 on boss levels, with the boss in the last round.</p>
<h2>Build and upgrade</h2>
<ul>
<li>Tap a pad to open the build sheet. You start with the Bolt tower and unlock more turret types as you clear levels: cannon, frost spire, tesla, flame, mortar, prism, spore, rail and beacon.</li>
<li>Every turret has three tiers. Upgrading costs gold and shows the new damage per second before you pay.</li>
<li>Each turret shows its tier and damage per second above it, so you can see what an upgrade or a perk really did.</li>
<li>Tap free ground to build off the pads for 100 gold extra on normal levels.</li>
</ul>
<h2>Perks between waves</h2>
<p>After some waves you pick one of three perks. They shape the run: more damage, faster fire, bonus gold or a safety net for the citadel. A free reroll is offered through an optional rewarded video, and gems can buy a reroll as well.</p>
<h2>Permanent upgrades and offline coins</h2>
<p>Coins from levels and from your offline earnings buy permanent upgrades: damage, fire rate, range, critical hits, citadel health, starting gold and more. They apply to every run. Close the app and the citadel keeps earning coins up to a cap, which you collect when you return.</p>
<h2>Spells and speed</h2>
<p>Two spells help in tight moments: Meteor and Freeze, each with a cooldown that gems can skip. Use 1x or 2x speed to move faster through easy waves.</p>
<h2>Gems and ads</h2>
<p>Gems buy convenience: a revive without an ad, an instant spell recharge, a perk reroll or a coin cache. They never buy exclusive power. Ads never appear during a level, and no level is behind a timer or a payment.</p>
<p>Looking for a bigger challenge? Try <a href="endless-isles.html">Endless Isles</a>.</p>
"""


def page404():
    return (head("Page not found - Gleamhold", "This page does not exist. Go to the Gleamhold home page.", "/404.html",
                 robots='<meta name="robots" content="noindex">\n', og_image=False)
            + header("/") + '<main id="main" class="nf"><h1>Page not found</h1><p>That page does not exist.</p>'
            '<p><a class="btn" href="/">Go to the Gleamhold home page</a></p></main>\n' + footer("/"))


def sitemap():
    urls = ["", "endless-isles.html", "how-to-play.html", "privacy-policy.html", "delete-data.html"]
    items = "\n".join(f"  <url>\n    <loc>{SITE}/{u}</loc>\n    <lastmod>{TODAY}</lastmod>\n  </url>" for u in urls)
    return '<?xml version="1.0" encoding="UTF-8"?>\n<urlset xmlns="http://www.sitemaps.org/schemas/sitemap/0.9">\n' + items + "\n</urlset>\n"


# promo video
PROMO = '<!-- promo-video --><section class="promo-video" itemscope itemtype="https://schema.org/VideoObject" style="max-width:46rem;margin:2rem auto;padding:0 1rem;box-sizing:border-box;min-width:0"><meta itemprop="name" content="Gleamhold: Hold the light as the dark rises"><meta itemprop="description" content="Gleamhold is a 3D idle tower defense on floating low-poly islands. A glowing citadel sits in the middle, enemies march in along several paths, and your turrets fire on their own. You decide what to build and upgrade, pick one of three perks between waves and spend permanent upgrades between runs. There are 99 levels in 10 worlds, each with a boss, and two endless maps with 99 waves where you can build anywhere on free ground. Turrets show their damage per second above them. Ads never appear during a level, and the citadel keeps earning coins, up to a cap, while the app is closed. Some artwork is AI-generated."><meta itemprop="thumbnailUrl" content="https://gleamhold.kalmarium.com/promo.webp"><meta itemprop="contentUrl" content="https://gleamhold.kalmarium.com/promo.mp4"><meta itemprop="uploadDate" content="2027-01-01T12:00:00+01:00"><meta itemprop="duration" content="PT31S"><h2>Watch the video</h2><video controls playsinline preload="none" poster="promo.webp" width="1280" height="720" aria-label="Gleamhold: Hold the light as the dark rises" style="display:block;width:100%;max-width:100%;height:auto;aspect-ratio:16/9;border-radius:14px;background:#000"><source src="promo.mp4" type="video/mp4"></video></section><!-- /promo-video -->\n'
PROMO_BEFORE = '<section id="screenshots"'


def write(name, text):
    if name == "index.html" and PROMO not in text:
        text = text.replace(PROMO_BEFORE, PROMO + PROMO_BEFORE, 1)
    with open(os.path.join(HERE, name), "w", encoding="utf-8", newline="\n") as f:
        f.write(text)


write("index.html", index())
write("privacy-policy.html", doc_page(
    "Privacy Policy - Gleamhold",
    "Privacy policy for Gleamhold: ads by Google AdMob with consent, purchases through Google Play, game data on your device, AI-generated art.",
    "/privacy-policy.html", "Privacy Policy - Gleamhold", PRIVACY))
write("endless-isles.html", doc_page(
    "Endless Isles: 99-wave tower defense island - Gleamhold",
    "Endless Isles is Gleamhold's huge island mode: four lanes, 99 waves, bosses on waves 33, 66 and 99, and free turret placement anywhere.",
    "/endless-isles.html", "Endless Isles: 99 waves on a huge island", ENDLESS))
write("how-to-play.html", doc_page(
    "How to play Gleamhold: idle tower defense guide",
    "How to play Gleamhold: build and upgrade turrets, draft perks, buy permanent upgrades and earn offline coins in this 3D idle tower defense.",
    "/how-to-play.html", "How to play Gleamhold", GUIDE))
write("delete-data.html", doc_page(
    "Delete your data - Gleamhold",
    "How to delete your Gleamhold data: it stays on your device, uninstalling removes it, and how to withdraw ad consent or reset your advertising ID.",
    "/delete-data.html", "Delete your data - Gleamhold", DELETE))
write("404.html", page404())
write("sitemap.xml", sitemap())
print("built", "live" if LIVE else "pre-launch")
