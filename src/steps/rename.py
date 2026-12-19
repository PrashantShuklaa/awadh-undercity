H='/home/claude/game/head.html'; J='/home/claude/game/game.js'
h=open(H).read(); s=open(J).read()
for a,b in (('<title>Lucknow Rush prototype</title>','<title>Awadh Undercity</title>'),('<header><h1>Lucknow Rush</h1>','<header><h1><span class="aw">Awadh</span> Undercity</h1>')):
    assert h.count(a)==1; h=h.replace(a,b)
css='''<style>
#menu h1 .aw{display:block;font-size:.42em;line-height:1;letter-spacing:.32em;color:#ffc21a;-webkit-text-stroke:0;text-shadow:0 2px 0 #1c1418,0 0 18px rgba(255,194,26,.35);margin-bottom:.06em}
</style>
'''
e=h.rindex('</style>')+8; h=h[:e]+'\n'+css+h[e:]
a="const t='Lucknow Rush feel: '"; assert s.count(a)==1; s=s.replace(a,"const t='Awadh Undercity feel: '")
open(H,'w').write(h); open(J,'w').write(s)
h=open(H).read(); s=open(J).read()
h=h.replace('a giant-fighting rescue mode called Attack on Lucknow','a giant-fighting rescue mode called Raat-e-Qayamat').replace('<b>Attack on Lucknow</b>','<b>Raat-e-Qayamat</b>')
s=s.replace("dev:{n:'Attack on Lucknow'","dev:{n:'Raat-e-Qayamat'").replace('/* ================= Attack on Lucknow:','/* ================= Raat-e-Qayamat (was Attack on Lucknow):')
assert 'Attack on Lucknow' not in h and "n:'Attack on Lucknow'" not in s
open(H,'w').write(h); open(J,'w').write(s)
