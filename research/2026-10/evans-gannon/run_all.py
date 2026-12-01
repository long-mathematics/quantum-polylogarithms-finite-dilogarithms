"""Rebuild all exact certificates and run the comparison and phase checks."""
from solve_eg import solve
from pathlib import Path
import subprocess,sys
P=Path(__file__).parent
rows=[(4,1,1,1,10,'order8_row1'),(4,-1,-1,1,14,'order8_row2_corrected'),(4,1,1,-1,14,'order8_row3'),(4,-1,-1,-1,10,'order8_row4'),(6,-1,1,1,16,'order12_row1'),(6,1,-1,1,8,'order12_row2')]
try:
    solve(4,1,-1,1,14,'order8_row2_printed')
except ValueError:
    print('Printed second order-8 row: inconsistent, as expected.')
else:
    raise AssertionError('Expected the uncorrected printed row to be inconsistent.')
for row in rows:solve(*row)
for name in ['verify_comparison.py','numeric_rows.py']:
    subprocess.run([sys.executable,str(P/name)],check=True)
