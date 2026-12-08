"""Run the complete four-file study design. Write results to a local output directory."""
import hashlib
import json
import re
import sys
from pathlib import Path

import numpy as np
import pandas as pd
from scipy.stats import norm
from pitching import normalize_timeseries, per_pitch_features, make_block_sep, quadrant_table

source = Path(sys.argv[1])
out = Path(sys.argv[2])
out.mkdir(parents=True, exist_ok=True)
manifest = []
for file in ['pitcher001_start1.csv','pitcher001_start2.csv','pitcher002_velo_biomech.csv','pitcher002_cmj_data.csv']:
    path = source / file
    if file == 'pitcher001_start1.csv' and (source / 'pitcher001_start1(1).csv').exists():
        path = source / 'pitcher001_start1(1).csv'
    frame = pd.read_csv(path)
    info = dict(file=file, rows=len(frame), columns=len(frame.columns), sha256=hashlib.sha256(path.read_bytes()).hexdigest())
    if 'start' in file:
        n = normalize_timeseries(frame)
        feats = per_pitch_features(n)
        q = quadrant_table(make_block_sep(feats,'session'),'session')
        info.update(frames=len(n), pitches=len(feats), quadrants=list(q.session_count), means=feats.drop(columns='pitch_id').mean().to_dict())
    manifest.append(info)
v = pd.read_csv(source / manifest[2]['file'])
j = pd.read_csv(source / manifest[3]['file'])
v = v[v.pitch_type.isin(['2S','4S'])].copy()
v['date'] = pd.to_datetime(v.game_date,format='%m/%d/%y').dt.strftime('%Y-%m-%d')
j['date'] = pd.to_datetime(j.date,format='%m/%d/%y').dt.strftime('%Y-%m-%d')
daily = v.groupby('date').mean(numeric_only=True).reset_index()
data = daily.merge(j,on='date',how='left',validate='one_to_one')
cm = ['Jump_Height_Imp_Mom','RSI_modified','Relative_Power','Concentric_Impulse','Force_at_Zero_Velocity']
matched = data.dropna(subset=cm).copy()
cuts = data[cm[0]].quantile([.33,.66]).values
matched['band'] = np.select([matched[cm[0]] <= cuts[0],matched[cm[0]] <= cuts[1]],['Down','Flat'],default='Up')
bands = matched.groupby('band')[['velo','pelvis_rot_vel_max','torso_rot_glob_vel_max','glove_knee_vel_pmhv']].mean()
cand = [c for c in daily if any(re.search(p,c,re.I) for p in [r'pelvis.*rot.*vel',r'torso.*rot.*(glob|)_(vel|max|pmhv)',r'(lead|glove).*knee.*(vel|max|pmhv)',r'torso_side(_|).*pmhv|torso_side$',r'shoulder.*ER|external|layback',r'arm_slot|slot_deg'])]
corr = data[cand].corrwith(data.velo)
def model(cols):
    subset=data[['velo',*cols]].dropna()
    x=np.column_stack([np.ones(len(subset)),subset[cols]])
    y=subset.velo.to_numpy()
    inv=np.linalg.pinv(x); beta=inv@y; residual=y-x@beta
    lev=np.einsum('ij,ji->i',x,inv)
    adjusted=inv*(residual/(1-lev))
    se=np.sqrt(np.diag(adjusted@adjusted.T))
    return dict(r2=1-residual.dot(residual)/sum((y-y.mean())**2),n=len(y),coefficients=[dict(variable=k,b=b,se=s,p=2*norm.sf(abs(b/s))) for k,b,s in zip(['Intercept',*cols],beta,se)])
models=[model(corr.abs().nlargest(3).index.tolist()),model(['glove_knee_vel_pmhv','torso_rot_glob_vel_max','pelvis_rot_vel_max'])]
result=dict(files=manifest,fastballs=len(v),daily=json.loads(data.to_json(orient='records')),matched=len(matched),bands=bands.to_dict('index'),cmj=matched[cm].corrwith(matched.velo).to_dict(),mechanics=corr.to_dict(),models=models)
(out/'study.json').write_text(json.dumps(result,allow_nan=False,default=lambda n:n.item()))
print([(f['rows'],f.get('frames'),f.get('quadrants')) for f in manifest],len(v),len(data),len(matched),result['cmj'],[m['r2'] for m in models])
