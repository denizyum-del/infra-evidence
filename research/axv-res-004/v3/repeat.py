from pathlib import Path
for k in 'HI':
 h,*ls=Path(k+'.txt').read_text().splitlines()
 Path('repeat'+k+'.txt').write_text('\n'.join([h]+sorted(ls)))
