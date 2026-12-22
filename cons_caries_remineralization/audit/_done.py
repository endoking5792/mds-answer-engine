# usage: python3 audit/_done.py Qnn marks next -> ticks progress in the handoff
import sys,re
q,m,n=sys.argv[1:4]; f='HANDOFF_cons_caries_remineralization.md'; s=open(f).read()
s=re.sub(r'- \[ \] .*\(next\)\n',f'- [x] {q} {m}\n- [ ] {n} (next)\n',s); open(f,'w').write(s)
