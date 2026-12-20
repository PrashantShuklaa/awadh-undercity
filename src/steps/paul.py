# AKKI -> Paul: only the shown name (store keys, files and code names stay)
for P in ('/home/claude/game/game.js','/home/claude/game/head.html'):
    t=open(P).read(); n=t.count('AKKI'); t=t.replace('AKKI','Paul'); open(P,'w').write(t); print(P.split('/')[-1],'AKKI->Paul',n)
# new Paul photo (long hair + aviators): face crops show hair and glasses
H='/home/claude/game/head.html'; t=open(H).read()
for a in ['72.6% 16%/1100%','72.6% 15%/1050%']:
    assert t.count(a)==1,a; t=t.replace(a,'74.1% 12.1%/750%')
open(H,'w').write(t)
