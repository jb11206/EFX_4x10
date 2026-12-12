from pathlib import Path
import runpy,sys
D=Path(__file__).resolve().parent
for name in ('replay.py','replay-extra.py'):runpy.run_path(str(D/name),run_name='__main__')

