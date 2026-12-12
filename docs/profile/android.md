# sgawser on Android, phase 1: Cromite set up to be as quiet as its settings allow

> **Out of date since 2026-11-24.** This page was last checked on 2026-11-10. By its own rule (end of "Know this before installing" below), a check date more than 14 days old means nobody has checked since. Every fact below must be checked again before you follow the guide, starting with Cromite's releases page. If there is still no release newer than v153.0.8010.37, the ten week limit described below has already passed.

Status: draft, not yet verified. sgawser, before it is a build, is a profile: a documented setup of Cromite for Android, plus a ten minute check anyone can run on their own phone. No binary.

The checklist is written from Cromite's documentation, not from a run, and Cromite's settings move between versions. Every row stays a claim until the emulator lab measurement of Cromite (first run, defaults, trackers, private tab, uninstall) confirms it; this page is updated with the measured results and the Cromite version they apply to.

**Know this before installing (checked on 2026-11-10).** Cromite's latest release is v153.0.8010.37 of 15 September 2026; the stable release before it was 21 May 2026. The engine inside it is older than the release: the Chromium version it is built from dates from 7 September 2026. Chrome, which is built from the same engine, was at version 157 on the day of the check, gets a new version every two weeks and security fixes every week. On 10 November 2026 the engine of this Cromite was nine weeks old, so the warning applies now: do not use it for banking or other sensitive things until a newer release is out. After about ten weeks without an update (around 16 to 24 November 2026 for this release: the count starts from a date inside the app that was not read) the engine is also expected to stop one of its certificate checks and to stop using its built-in list of sites that must always use HTTPS; neither is tested on Cromite yet. This page prints the gap every time it is updated. If the check date above is more than 14 days old, nobody has checked since.

## 1. Install without the Play Store

Limit: on most phones Google's Play Protect still checks every app you install, and may tell Google about it or warn you. Do not switch it off for this guide. Cromite's files are hosted on GitHub, which belongs to Microsoft.

1. Easiest: install the F-Droid app from f-droid.org and add Cromite's repository to it (the link is on Cromite's page). F-Droid then checks each download and offers updates. By hand: on Cromite's releases page download the file named `arm64_ChromePublic.apk` (for almost every phone since 2016). Do not take the `SystemWebView` files: they are a different thing. Never from Google Play: Cromite is not there.
2. Before installing, check each download against a value published somewhere else. This guide copies no value: look each one up where it is named. On a computer, `apksigner verify --print-certs <file>` (it comes with Google's Android build tools and needs Java) prints a line `Signer #1 certificate SHA-256 digest`: that is the value to compare, ignoring letter case, spaces and colons.
   - The F-Droid app: compare that line with the SHA-256 fingerprint of the certificate that signs it, which F-Droid publishes on f-droid.org (which page is to be checked there; make sure the value is for the app's signing certificate and not for another key).
   - Cromite's repository, when you add it to F-Droid: F-Droid shows the repository's fingerprint (where depends on the F-Droid version). Compare it with the fingerprint Cromite publishes in its own README on GitHub. The repository is served from www.cromite.org and the README from GitHub, two separate sources. After that F-Droid checks each Cromite download itself.
   - The Cromite file downloaded by hand: compare that line with the certificate SHA-256 that Cromite publishes (where is to be checked on Cromite's GitHub pages). Limit: the file and that value both come from GitHub under the same account, so this catches a file signed by someone else, not a takeover of the account. The SHA-256 shown next to each file on the releases page is a different value: it sits on the same page as the file, so it only proves that the file was not damaged on the way (on Windows: `certutil -hashfile <file> SHA256`).
   - Without a computer, or if you cannot find the published value: this download is not verified against a second source. This guide names no phone app for these checks yet. Android refuses a later update signed by another key, so the check matters most on the first install.
3. Install. Android asks to allow installs from that source once. When the install is done, switch that permission ("Install unknown apps") off again for the browser or file manager you opened the file with; F-Droid keeps it, to install updates. The menu names vary by phone.

## 2. The checklist

| Default | Where in Cromite | Set to |
|---|---|---|
| Usage data, telemetry | none exists in Cromite (removed by patches) | nothing to do; the ten minute check below confirms it |
| Crash reports | none uploaded | nothing to do |
| Default search engine | Settings > Search engine | Cromite starts with a search engine of its own choice (which one is to be checked in the lab). No engine has yet been checked against the project's rules, so this guide recommends none: MetaGer, the first candidate, needs a paid key since September 2024. Whatever you use, switch suggestions off (next row). |
| Search suggestions | Settings > Privacy and security > "Search and URL suggestions" (name to verify) | off |
| Safe Browsing | Settings > Privacy and security > Safe Browsing (name to verify) | Unverified: skip if the setting is absent. Cromite states that Safe Browsing is off; if the setting is there and shows anything other than "No protection", choose "No protection". Limit: after this the browser gives no warning about malware pages and almost none about fake login pages. Cromite's ad-block lists do not replace it. |
| DNS over HTTPS | Settings > Privacy and security > Use secure DNS | on, "With: custom provider", `https://dns.digitale-gesellschaft.ch/dns-query` (address taken from the operator's own page). Limits: this service sees the name of every site you open, and it is run by volunteers who promise no availability. If pages stop opening it may be down: switch this setting off for a while and on again later. While it is off, the operator of the network you are on (mobile or Wi-Fi) sees the name of every site you open. |
| Third-party cookies | Settings > Site settings > Third-party cookies | Block |
| Tracking protection | Cromite's ad blocker (on by default). It is the engine of eyeo, the company behind Adblock Plus, and by default it downloads its filter lists every day from the Adblock Plus download server | on; the daily download is a known connection (section 3); the blocking itself is to be confirmed by the lab's tracker test. If its settings show a list called Acceptable Ads, switch it off (not yet checked whether Cromite has one) |
| Do Not Track, GPC | Settings > Privacy and security | GPC on if offered; DNT off |
| Sponsored new tab | Cromite's new tab has no feed | nothing to do |
| AI feature | none in Cromite | nothing to do |
| Password and payment prompts | Settings > Passwords, Payment methods, Addresses | Save passwords off, Save and fill payment methods off, Save and fill addresses off. With saving off, use a password manager you trust |
| Sign-in, account prompts | none in Cromite | nothing to do |
| Auto-update | Cromite's own update check. Its privacy policy says it is off by default and checks once a day when on (setting name to verify) | If you added Cromite's repository to F-Droid: leave it off and update through F-Droid. If you installed the file by hand: switch it on. It then contacts github.com once a day, which is a smaller risk than an old engine |
| Extras | Cromite flags page (`chrome://flags`) | leave Cromite's defaults; note every flag you change |

Rows marked "nothing to do" are claims from Cromite's documentation until the first run measurement proves them.

## 3. The ten minute check on your own phone

Tool: PCAPdroid (open source, written by one developer, in Italy according to his profile, on F-Droid). It sells optional extras, through Google Play or a licence code, and names a company sponsor; nothing this check uses is paid. It captures the phone's own traffic through Android's VPN interface, without root, and its author states that the data is processed on the phone.

1. Install PCAPdroid from F-Droid. In its settings choose "Target app": Cromite, so only the browser's traffic is recorded.
2. Make sure Cromite is fully closed (Settings > Apps > Cromite > Force stop).
3. In PCAPdroid press Start. Accept the VPN prompt (this VPN is local to the phone, it is how the capture works). Android runs one VPN at a time: if you use a VPN of your own, starting the capture switches it off.
4. Open Cromite. Do nothing: no tap, no typing, no page. Lock the screen if you like. Wait ten minutes.
5. Return to PCAPdroid and press Stop. Open the Connections tab. If you use a VPN of your own, switch it back on now.

Reading the result. Zero connections is the goal, and stock Cromite is not expected to reach it. Its own privacy policy lists: a filter-list download from `easylist-downloads.adblockplus.org` once a day (on by default); a font archive from `www.cromite.org`, fetched once; and, only when the connection seems broken, a test request to `www.ripe.net` and `k.root-servers.net`. Because you set secure DNS in section 2, rows to `dns.digitale-gesellschaft.ch` are expected too, and rows to `github.com` if you switched the update check on. These rows are expected until the lab has measured which settings stop them. Any other row is a finding worth reporting, not something you did wrong.

Every row shows the host, the bytes and the app. With secure DNS on, PCAPdroid may not see the name lookups, so some rows may show only an address instead of a host name (to verify against PCAPdroid's docs). PCAPdroid can export the list as CSV. The file holds the names of the sites the browser contacted, which is browsing history: read it before sharing it in a public issue.

Limit: this is the self-check of a single phone, not a lab measurement. The emulator lab repeats it on a clean emulator with the capture outside the phone, where nothing on the device can hide a connection.

## 4. What this profile cannot do (work for a later sgawser build)

- Remove the in-app update check if the installed build has one, or guarantee every default from the first start. A settings checklist is something a user does; a build is something a user receives.
- Show the browser's own network log inside the browser (PCAPdroid plays that role here).
- Offer a signed sgawser download: that needs the build first.
