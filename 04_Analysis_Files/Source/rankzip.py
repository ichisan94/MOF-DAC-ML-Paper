import zipfile,pandas as pd
from pathlib import Path
p=Path('results')
t=pd.read_csv(p/'inventory.csv')
assert len(t)==t.ID.nunique()==240435 and t.pareto.sum()==8
with zipfile.ZipFile('sorbaMOF_Rankings.zip','w',zipfile.ZIP_DEFLATED,compresslevel=4) as z:
 for f in ['inventory','leaders','pareto','source_gate','constraints','gates','weights','frequency','discrepancies','perturb','priority_original','priority_water','priority_water_access','priority_strict','priority_reported']:
  z.write(p/(f+'.csv'),f+'.csv')
 for j,k in enumerate(['Qc','Kc','Qw','Kw','S','U','overall']):
  field=k+'_rank' if j<6 else k
  z.writestr('Top_100/'+k+'.csv',t.nsmallest(100,field).to_csv(index=False))
 z.writestr('README.txt','''sorbaMOF v1.0 | Candidate rankings at 298 K
Data derived from S. Bonakala et al., sorbaMOF DB, Zenodo, doi: 10.5281/zenodo.20848031, CC BY 4.0 (https://creativecommons.org/licenses/by/4.0/). Source values retained. Added ranks, audit columns and filters are secondary analyses.
Start with inventory.csv. One row per framework, sorted by joint rank. Lower rank numbers are preferred. All results are based on simulated values. None certify wet operation or synthesis.
Qc and Qw are signed CO2 and H2O heats in kJ/mol. More negative Qc and less negative Qw rank first. Kc and Kw use mol/kg/Pa. Larger Kc and smaller Kw rank first. S is the supplied Henry selectivity and U is CO2 uptake at 40 Pa (mmol/g). Both rank from largest to smallest. Equal values receive average ranks. leaders.csv uses original row order at ties. The Top_100 folder uses joint score to order tied individual ranks.
Overall is the rank of the geometric mean of the ascending desirability percentiles of U and S. For each, use (240435 - descending midrank)/240434. The highest score wins. This two-objective preference avoids counting the Henry constants twice. Ratio = Kc/Kw. Recomputed_rank substitutes ratio for S. Pareto marks members of the unconstrained U and S frontier.
PLD, LCD, GCD in angstrom. Density in g/cm^3. ASA and NASA are accessible and nonaccessible area in m^2/g. AVF and NAVF are corresponding volume fractions, AV and NAV are specific volumes in cm^3/g. Geometry uses float32 coordinates.
priority files include the first 100 eligible frameworks plus every member of the recalculated frontier. Constrained_front records the latter. Original = all. Water = absolute Qw below 44. Water_access adds ASA above zero. Strict adds PLD at least 3.5 angstrom. Reported uses U above 0.5, absolute Qc above 40 and absolute Qw below 44. Source_gate lists the initial 111 before the water criterion.
Frequency counts top 100 and frontier occurrences across 500 independent uniform +/-5% scenarios. Missing IDs have zero occurrences. Discrepancies lists relative differences over 1% in S vs Kc/Kw.
''')
