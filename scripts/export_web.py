import argparse,json
from pathlib import Path
import pandas as pd
p=argparse.ArgumentParser();p.add_argument('source',type=Path);p.add_argument('--origin',choices=['center','corner'],required=True);p.add_argument('--length',type=float,default=105);p.add_argument('--width',type=float,default=68);p.add_argument('--label',default='Datos de tracking');a=p.parse_args()
df=pd.read_parquet(a.source/'frames.parquet');cols=['t','track_id','role','x','y'];missing=set(cols)-set(df.columns)
if missing:raise ValueError(f'Columnas ausentes: {missing}')
df=df[cols].copy();df=df.dropna(subset=['t','x','y']);df['track_id']=df.track_id.astype(str);df['role']=df.role.astype(str).str.lower();print(df[['x','y']].describe());print('Roles:',df.role.unique())
out=Path(__file__).resolve().parents[1]/'web/public/data';out.mkdir(parents=True,exist_ok=True);df.to_json(out/'frames.json',orient='records');meta=json.loads((a.source/'match.json').read_text());meta.update(web_origin=a.origin,web_pitch_length=a.length,web_pitch_width=a.width,web_label=a.label);(out/'match.json').write_text(json.dumps(meta,ensure_ascii=False));print('Exportado:',out)
