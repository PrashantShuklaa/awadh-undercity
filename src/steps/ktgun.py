H='/home/claude/game/head.html'; h=open(H).read()
svg="%3Csvg xmlns='http://www.w3.org/2000/svg' viewBox='0 0 64 40'%3E%3Cdefs%3E%3ClinearGradient id='g' x1='0' y1='0' x2='0' y2='1'%3E%3Cstop offset='0' stop-color='%23ffe9a6'/%3E%3Cstop offset='.55' stop-color='%23ffc21a'/%3E%3Cstop offset='1' stop-color='%23b8800a'/%3E%3C/linearGradient%3E%3C/defs%3E%3Cpath fill='url(%23g)' d='M4 9h44l2-3h6v3h4v6H31l-2 2h-5l1 4c.3 1.3-.3 2.4-1.5 2.8L18 25.6 21 36c.3 1-.4 2-1.5 2H11c-.9 0-1.6-.6-1.9-1.4L5.5 22.4C5 20.8 4.6 19 4.6 17.3V15H4z'/%3E%3Cpath fill='none' stroke='%231c1418' stroke-width='1.6' d='M19 15v5.5c0 1.6 1.2 2.6 2.7 2.4M8 12h40'/%3E%3Ccircle cx='54' cy='12' r='1.4' fill='%231c1418'/%3E%3C/svg%3E"
css='''<style>
/* Katta Market button: a desi pistol mark, no face */
#menu .kt{background:linear-gradient(180deg,rgba(60,38,16,.92),rgba(26,16,8,.94))!important;padding-left:62px!important}
#menu .kt::before{background:radial-gradient(circle at 30px 50%,rgba(255,194,26,.18),rgba(255,194,26,0) 46px)!important}
#menu .kt::after{left:9px!important;width:46px!important;height:30px!important;margin-top:-15px!important;border:0!important;border-radius:0!important;background:url("data:image/svg+xml,SVG") center/contain no-repeat!important;filter:drop-shadow(0 2px 3px rgba(0,0,0,.6))}
</style>
'''.replace('SVG',svg)
e=h.rindex('</style>')+8; h=h[:e]+'\n'+css+h[e:]
open(H,'w').write(h)
