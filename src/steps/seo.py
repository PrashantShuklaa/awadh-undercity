import json
H=open('/home/claude/game/head.html').read()
U='https://sssricky97.github.io/awadh-undercity/'
T='Awadh Undercity – Lucknow ka Free 3D Bike Game | GTA-style Browser Game'
D='Lucknow ki galiyon mein bike chalao, race jeeto, police chase se bhaago aur Rumi Darwaza par danavon se lado. Free 3D game – phone aur browser par, bina download.'
ld={"@context":"https://schema.org","@type":"VideoGame","name":"Awadh Undercity","alternateName":["Lucknow game","Lucknow Rush","Awadh Undercity game"],
 "url":U,"image":U+"data/og.jpg","description":D,"inLanguage":["hi","en"],"genre":["Racing","Action","Open world"],
 "gamePlatform":["Web browser","Android","iOS"],"applicationCategory":"Game","operatingSystem":"Any","isAccessibleForFree":True,
 "offers":{"@type":"Offer","price":"0","priceCurrency":"INR"},
 "author":{"@type":"Person","name":"Ricky","url":"https://rickylaserart.com"},
 "keywords":"Lucknow game, Lucknow bike game, Rumi Darwaza, Hazratganj, Bara Imambara, Indian GTA style game, free browser game, Awadh",
 "contentLocation":{"@type":"Place","name":"Lucknow, Uttar Pradesh, India"}}
NEW=f'''<title>{T}</title>
<meta name="description" content="{D}">
<meta name="keywords" content="Lucknow game, Lucknow bike game, Awadh Undercity, GTA style Indian game, Rumi Darwaza game, Hazratganj, free browser game, mobile bike race game, Lucknow ka game">
<link rel="canonical" href="{U}">
<meta name="robots" content="index,follow,max-image-preview:large">
<meta name="theme-color" content="#0b1020">
<link rel="icon" type="image/png" href="data/favicon.png">
<link rel="apple-touch-icon" href="data/apple-touch-icon.png">
<link rel="manifest" href="manifest.webmanifest">
<meta property="og:type" content="website">
<meta property="og:site_name" content="Awadh Undercity">
<meta property="og:locale" content="hi_IN">
<meta property="og:title" content="Awadh Undercity – Lucknow ka Free 3D Game">
<meta property="og:description" content="Race, police chase aur Rumi Darwaza par danavon se ladaai. Phone par free khelo – bina download.">
<meta property="og:url" content="{U}">
<meta property="og:image" content="{U}data/og.jpg">
<meta property="og:image:width" content="1200">
<meta property="og:image:height" content="630">
<meta property="og:image:alt" content="Awadh Undercity game: Lucknow ki raat mein Rumi Darwaza ke paas bada danav">
<meta name="twitter:card" content="summary_large_image">
<meta name="twitter:title" content="Awadh Undercity – Lucknow ka Free 3D Game">
<meta name="twitter:description" content="Race, police chase aur danavon se ladaai. Phone par free khelo.">
<meta name="twitter:image" content="{U}data/og.jpg">
<script type="application/ld+json">{json.dumps(ld,ensure_ascii=False)}</script>'''
a='<title>Awadh Undercity</title>'; assert H.count(a)==1; H=H.replace(a,NEW)
a='<html lang="hi-Latn">'; assert H.count(a)==1; H=H.replace(a,'<html lang="hi">')
open('/home/claude/game/head.html','w').write(H)
