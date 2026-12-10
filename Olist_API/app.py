from pathlib import Path
from contextlib import asynccontextmanager
import math
import joblib
import pandas as pd
import numpy as np
from fastapi import FastAPI, HTTPException
from pydantic import BaseModel, ConfigDict

ROOT = Path(__file__).resolve().parent

class Request(BaseModel):
    model_config = ConfigDict(extra='forbid')
    features: dict[str, object]

@asynccontextmanager
async def lifespan(app):
    # Carregar exclusivamente o artefato confiável do projeto.
    artifact = joblib.load(ROOT / 'model.joblib')
    assert len(artifact['schema']) == 27
    assert artifact['threshold'] == 0.45
    assert list(artifact['model'].classes_) == [0, 1]
    app.state.artifact = artifact
    yield

app = FastAPI(title='Olist — Risco de insatisfação', version='1.0.0', lifespan=lifespan,
              description='Demonstração acadêmica. Escore não calibrado; não usar para decisões automáticas.')

@app.get('/health')
def health():
    return {'status': 'ok', 'features': len(app.state.artifact['schema'])}

@app.post('/predict')
def predict(request: Request):
    a = app.state.artifact
    schema = a['schema']
    values = request.features
    missing = sorted(set(schema) - set(values))
    extra = sorted(set(values) - set(schema))
    if missing or extra:
        raise HTTPException(422, detail={'missing': missing, 'extra': extra})
    row = {}
    for key, kind in schema.items():
        v = values[key]
        if v is None:
            row[key] = np.nan
            continue
        if kind == 'number':
            if type(v) not in (int, float) or not math.isfinite(v):
                raise HTTPException(422, detail=f'{key}: número finito esperado')
        elif kind == 'category':
            if key in ('purchase_hour','purchase_dayofweek','purchase_month'):
                lo, hi = {'purchase_hour': (0,23), 'purchase_dayofweek': (0,6), 'purchase_month': (1,12)}[key]
                if type(v) not in (int,float) or not lo <= v <= hi or int(v) != v:
                    raise HTTPException(422, detail=f'{key}: inteiro entre {lo} e {hi} esperado')
                v = int(v)
            elif not isinstance(v,str) or not v.strip():
                raise HTTPException(422, detail=f'{key}: texto esperado')
        else:
            raise RuntimeError('Schema desconhecido')
        row[key] = v
    frame = pd.DataFrame([row], columns=list(schema))
    score = float(a['model'].predict_proba(frame)[0,1])
    return {'risk_score': score, 'alert': int(score >= a['threshold']), 'threshold': a['threshold'], 'policy': 'global_original'}
