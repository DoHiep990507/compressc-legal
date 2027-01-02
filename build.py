"""Builds the pages. Edit the text here or in licenses.txt, then run: python3 build.py"""
from html import escape
from pathlib import Path

HERE = Path(__file__).parent
DATE = "January 2, 2027"
EMAIL = "hiepzxc16@gmail.com"
NAV = [("faq", "FAQ"), ("privacy", "Privacy Policy"), ("terms", "Terms of Use"), ("licenses", "Licenses")]


def page(name, title, intro, body, dated=False, contact=True, hero=""):
    help_card = f'''
    <section class="card contact"><h2>Still need help?</h2>
      <p>Send us an email at {EMAIL} and tell us your iPhone model and iOS version.</p>
      <a class="button" href="mailto:{EMAIL}?subject=Cleaner%20Duo%20support">Contact support</a></section>''' if contact else ""
    date = f'<p class="date">Effective date: {DATE}</p>' if dated else ""
    links = "".join(f'<a href="{n}.html">{t}</a>' for n, t in NAV)
    (HERE / f"{name}.html").write_text(f'''<!DOCTYPE html>
<html lang="en">
<head>
  <meta charset="UTF-8">
  <meta name="viewport" content="width=device-width, initial-scale=1, viewport-fit=cover">
  <meta name="color-scheme" content="light">
  <meta name="theme-color" content="#E9EFFD">
  <meta name="description" content="{intro}">
  <title>{title} | Cleaner Duo</title>
  <link rel="icon" type="image/png" href="favicon.png">
  <link rel="apple-touch-icon" href="app-icon.png">
  <link rel="stylesheet" href="style.css?2">
</head>
<body>
  <div class="shell">
    <header><a class="brand" href="index.html"><img src="app-icon.png" width="44" height="44" alt="">Cleaner Duo</a></header>
    <main>
    {hero}<h1>{title}</h1>
    {date}<p class="intro">{intro}</p>
{body}{help_card}
    </main>
    <footer><span>© 2027 Cleaner Duo</span>{links}</footer>
  </div>
</body>
</html>
''', encoding="utf-8")


def cards(sections):
    return "\n".join(f'    <section class="card"><h2>{t}</h2>{b}</section>' for t, b in sections)


def faq(groups):
    return "\n".join(f'    <section class="card"><h2>{t}</h2>' + "".join(
        f"<details><summary>{q}</summary><div>{a}</div></details>" for q, a in items) + "</section>" for t, items in groups)


page("index", "Help and privacy", "Answers about Cleaner Duo, and how it treats your photos and videos.", '    <nav class="links" aria-label="Pages">' + "".join(
    f'<a href="{n}.html"><span><b>{t}</b><small>{d}</small></span></a>' for (n, t), d in zip(NAV, [
        "Compressing, similar photos and where files go", "What the app does with your photos",
        "The rules for using the app", "Open-source software inside the app"])) + "</nav>", hero='''<video class="sphere" autoplay muted loop playsinline poster="sphere.jpg" width="720" height="806" aria-label="A turning sphere made of photos"><source src="sphere.mp4" type="video/mp4"></video>
    <script>if (matchMedia("(prefers-reduced-motion: reduce)").matches) { const v = document.querySelector(".sphere"); v.autoplay = false; v.pause(); }</script>
    ''')

page("faq", "Frequently asked questions", "How compressing and cleaning work, and where your files go.", faq([
    ("Compressing", [
        ("Where is the compressed copy?", "<p>In the Photos app. It keeps the date and location of the original, so it appears next to it in your library and not at the end. It is also added to the same albums, when those albums allow it.</p>"),
        ("Does compressing change the original?", "<p>No. Cleaner Duo saves a new file and leaves the original alone until you decide to delete it.</p>"),
        ("How much smaller will a file get?", "<p>Cleaner Duo aims for 70% of the original size or less. Some files can’t get that small, so it keeps the smallest copy it can make. The result screen shows the actual size.</p>"),
        ("Will I see a difference in quality?", "<p>Compression always removes some detail. Before you start, compare the original and the compressed version side by side on the quality screen.</p>"),
        ("Why is a photo or video not in the list?", "<p>Cleaner Duo leaves out files that would not get much smaller, files it has already compressed, and files that would lose something: RAW photos, portraits, edited Live Photos, and slow-motion, time-lapse and cinematic videos.</p>"),
        ("Do Live Photos stay live?", "<p>Yes. Only the still photo is compressed. The video is copied as it is. Sizes in Cleaner Duo count only the still photo, like the Photos app does.</p>"),
        ("Can I compress several files together?", "<p>Photos: yes. Open Compress, choose Photos, then tap Select. Videos go one at a time, because each can take minutes.</p>"),
    ]),
    ("Deleting", [
        ("I deleted photos but my storage did not change. Why?", "<p>Deleted files go to Recently Deleted in the Photos app and still take up space there. iOS removes them for good after about 30 days. To free the space now, open Photos, go to Recently Deleted and delete them there.</p>"),
        ("Can I get a deleted photo back?", "<p>Yes, as long as it is still in Recently Deleted in the Photos app.</p>"),
        ("Does Cleaner Duo delete anything by itself?", "<p>No. iOS asks you to confirm every time. If you set Originals to “Move to Recently Deleted” in Settings, Cleaner Duo starts that step after compressing, and iOS still asks.</p>"),
        ("How does it pick the best of similar photos?", "<p>It keeps the photo with the highest resolution. If several match, it keeps the largest file. You can open a group and change the choice.</p>"),
        ("Why are my favorites not suggested?", "<p>Cleaner Duo leaves favorites out at first. To include them, turn off “Never suggest favorites” in Settings.</p>"),
    ]),
    ("Cleaner Duo Pro", [
        ("What can I use without a subscription?", "<p>You can scan your library and see how much space it could free. Reviewing, deleting and compressing need Cleaner Duo Pro, which starts with a free trial if you have not used it yet.</p>"),
        ("How do I cancel?", "<p>Open Settings on your iPhone, tap your name, then Subscriptions, and choose Cleaner Duo. Cancel at least 24 hours before the trial or the current period ends, so you are not charged for the next one. Deleting the app does not cancel the subscription.</p>"),
        ("I subscribed, but the app is still locked. What can I do?", "<p>Open any locked feature and tap Restore purchases at the bottom. Use the same Apple Account you subscribed with.</p>"),
        ("How do I get a refund?", "<p>Apple handles payments and refunds. Ask for one at <a href=\"https://reportaproblem.apple.com\">reportaproblem.apple.com</a>.</p>"),
    ]),
    ("Access and iCloud", [
        ("Some photos are missing. What can I do?", "<p>Cleaner Duo only sees the photos you allow. In Cleaner Duo, open Settings and tap Photo access to allow more.</p>"),
        ("Does it work with iCloud Photos?", "<p>Yes. If an original is only in iCloud, iOS downloads it before Cleaner Duo compresses it, so you need a connection.</p>"),
        ("Are my photos uploaded?", '<p>Cleaner Duo does not upload them. See the <a href="privacy.html">Privacy Policy</a>.</p>'),
    ]),
]))

page("privacy", "Privacy Policy", "Cleaner Duo works on your iPhone. We never receive your photos or videos.", cards([
    ("In short", "<ul><li>Your photos and videos are compared and compressed on your iPhone.</li><li>There is no account, no advertising, no analytics and no tracking.</li><li>We do not collect any personal data through the app.</li></ul>"),
    ("Photos and videos", "<p>With your permission, Cleaner Duo reads your photo library to find similar photos, screenshots and files that can be smaller. It saves compressed copies to your library, with the date, location and albums of the original. It deletes items only after you confirm in iOS.</p>"),
    ("iCloud", "<p>If you use iCloud Photos, iOS may download an original so Cleaner Duo can compress it, and may sync the compressed copy to your iCloud library. Apple provides that service under <a href=\"https://www.apple.com/legal/privacy/\">Apple’s Privacy Policy</a>.</p>"),
    ("What the app stores", "<p>Cleaner Duo stores your settings, a list of the files it has already handled, and scan results such as file sizes and numbers that describe how a photo looks. They make the next scan faster. This data is not sent to us. Deleting the app removes it. Compressed copies stay in your photo library.</p>"),
    ("Purchases", "<p>Cleaner Duo Pro is sold through the App Store. Apple processes the payment. We never receive your name, card number or Apple Account details.</p><p>The app asks Apple on your iPhone whether you have an active subscription or can still get the free trial, and uses the answer only to unlock features. It does not send this to us. Apple gives us sales and subscription reports that do not identify you. Apple handles your purchase data under <a href=\"https://www.apple.com/legal/privacy/\">Apple’s Privacy Policy</a>.</p>"),
    ("Contacting support", "<p>If you email us, we receive your address and what you write. We use them only to answer you and fix the problem.</p>"),
    ("This website", "<p>This website is hosted by GitHub, which may process technical data such as your IP address. See <a href=\"https://docs.github.com/en/site-policy/privacy-policies/github-general-privacy-statement\">GitHub’s Privacy Statement</a>.</p>"),
    ("Children", "<p>Cleaner Duo does not knowingly collect personal information from anyone, including children.</p>"),
    ("Your choices", "<p>You can change or remove photo access at any time in iPhone Settings, under Privacy &amp; Security, Photos. Without access, Cleaner Duo can’t scan or compress your library.</p>"),
    ("Changes", "<p>If this policy changes, we will update this page and its effective date.</p>"),
]), dated=True)

page("terms", "Terms of Use", "By downloading or using Cleaner Duo, you agree to these terms.", cards([
    ("Using Cleaner Duo", "<p>Cleaner Duo helps you find similar photos and screenshots, and make photos and videos smaller. These terms apply together with Apple’s <a href=\"https://www.apple.com/legal/internet-services/itunes/dev/stdeula/\">Licensed Application End User License Agreement</a>.</p>"),
    ("Cleaner Duo Pro", "<p>Cleaner Duo Pro is an auto-renewing subscription, offered weekly or yearly. It unlocks reviewing similar photos and screenshots, deleting them, and compressing photos and videos. Without it, you can only scan your library and see the result.</p><p>The app shows the price in your currency before you subscribe.</p>"),
    ("Billing and renewal", "<ul><li>Payment is charged to your Apple Account when you confirm the purchase, or when the free trial ends.</li><li>The subscription renews automatically at the same price and for the same period, unless you cancel at least 24 hours before the current period ends.</li><li>Your account is charged for the renewal within 24 hours before the current period ends.</li><li>If the price goes up, Apple tells you in advance and asks for your consent where that is required.</li></ul>"),
    ("Free trial", "<p>New subscribers can get a free trial. The app shows its length before you start. If you do not cancel at least 24 hours before it ends, it becomes a paid subscription. Apple allows one free trial per Apple Account for Cleaner Duo Pro.</p>"),
    ("Canceling and refunds", "<p>To cancel, open Settings on your iPhone, tap your name, then Subscriptions. After you cancel, Cleaner Duo Pro works until the end of the period you paid for. Deleting the app does not cancel the subscription.</p><p>Apple handles refunds. Ask for one at <a href=\"https://reportaproblem.apple.com\">reportaproblem.apple.com</a>. These terms do not limit any legal right you have to withdraw or get a refund.</p>"),
    ("Your photos and videos", "<p>Your files stay yours. You are responsible for having the right to copy and change the files you compress.</p>"),
    ("Check before you delete", "<p>Compression removes some detail and can’t be undone on the copy. Suggestions for similar photos can be wrong. Look at the result before you delete an original, and keep a backup of files that matter to you.</p><p>Deleted items go to Recently Deleted in the Photos app. Once they are removed from there, Cleaner Duo can’t bring them back.</p>"),
    ("Sizes are estimates", "<p>Sizes shown before compressing are estimates. The actual saving depends on each file.</p>"),
    ("What you agree not to do", "<ul><li>Use the app to break the law or someone else’s rights.</li><li>Copy, modify or reverse engineer the app, except where the law or an open-source license allows it.</li></ul>"),
    ("Open-source software", "<p>Cleaner Duo includes open-source software under its own terms. See <a href=\"licenses.html\">Licenses</a>.</p>"),
    ("Disclaimer and liability", "<p>Cleaner Duo is provided “as is” and “as available”. To the extent the law allows, we give no warranty that it will be free of errors, and we are not liable for indirect or consequential losses, including lost files. Nothing in these terms limits rights that the law does not let us limit.</p>"),
    ("Changes", "<p>We may update the app and these terms. If the terms change, we will update this page and its effective date.</p>"),
]), dated=True)

# One card per component. licenses.txt is the same file as CompressC/Resources/Licenses.txt in the app.
parts = (HERE / "licenses.txt").read_text(encoding="utf-8").split("\n----------------\n")
page("licenses", "Licenses", "Cleaner Duo includes the open-source software below. Thank you to the people who make it.", "\n".join(
    f'    <section class="card"><h2>{escape(name)}</h2><pre>{escape(text.strip())}</pre></section>'
    for name, _, text in (p.strip().partition("\n") for p in parts)), contact=False)
