"""API de ajuste y pronóstico; solo recibe historia hasta el origen indicado."""
from pathlib import Path
import os
for variable in ('OPENBLAS_NUM_THREADS','OMP_NUM_THREADS','MKL_NUM_THREADS'):
    os.environ[variable]='1'
import sys,hashlib,json,warnings
BASE=Path(__file__).resolve().parent

import numpy as np
class AjusteRechazado(RuntimeError):
    def __init__(self,message,details=None):
        super().__init__(message);self.details=details or {}
def avanzar(periodo,pasos):
    year,month=map(int,periodo.split('-'));index=year*12+month-1+pasos
    return f'{index//12:04}-{index%12+1:02}'
def validar_historia(rows,origen):
    if not rows:raise ValueError('Historia vacía.')
    series={r['id_serie'] for r in rows}
    if len(series)!=1:raise ValueError('Se requiere una sola serie.')
    periods=[r['fecha_mes'][:7] for r in rows]
    if periods!=sorted(set(periods)):raise ValueError('Historia debe estar ordenada sin claves duplicadas.')
    if periods[-1]!=origen or any(p>origen for p in periods):raise ValueError('Historia posterior al origen o incompleta al corte.')
    if len(periods)<24:raise ValueError('Se requieren al menos 24 meses.')
    if any(avanzar(a,1)!=b for a,b in zip(periods,periods[1:])):raise ValueError('Frecuencia mensual incompleta.')
    y=np.array([float(r['nacidos_vivos']) for r in rows])
    if not np.isfinite(y).all() or (y<0).any():raise ValueError('Conteos no válidos.')
    return y
def huella_historia(rows):
    payload=[(r['id_serie'],r['fecha_mes'][:7],int(r['nacidos_vivos'])) for r in rows]
    return hashlib.sha256(json.dumps(payload,separators=(',',':')).encode()).hexdigest()
def ajustar(rows,config,origen):
    y=validar_historia(rows,origen)
    scale=max(float(np.mean(y)),1.0)
    fitted=None;converged=True;warns=[]
    with warnings.catch_warnings(record=True) as caught:
        warnings.simplefilter('always')
        if config['familia']=='ETS':
            from statsmodels.tsa.exponential_smoothing.ets import ETSModel
            if (config['error']=='mul' or config['seasonal']=='mul') and (y<=0).any():
                raise AjusteRechazado('ETS multiplicativo requiere valores positivos.')
            model=ETSModel(y/scale,error=config['error'],trend=config['trend'],
                damped_trend=config['damped_trend'],seasonal=config['seasonal'],
                seasonal_periods=12,initialization_method='estimated')
            fitted=model.fit(maxiter=500,disp=False)
            ret=fitted.mle_retvals
            converged=bool(ret.get('converged',ret.get('warnflag',0)==0))
        elif config['familia']=='SARIMA':
            from statsmodels.tsa.statespace.sarimax import SARIMAX
            model=SARIMAX(y/scale,order=tuple(config['order']),seasonal_order=tuple(config['seasonal_order']),
                trend=config['trend'],enforce_stationarity=True,enforce_invertibility=True)
            fitted=model.fit(method='lbfgs',maxiter=200,disp=False)
            converged=bool(fitted.mle_retvals.get('converged',False))
        elif config['familia']!='REFERENCIA':
            raise ValueError('Familia fuera del protocolo.')
        warns=[type(w.message).__name__+': '+str(w.message)[:350] for w in caught]
    if fitted is not None:
        if not converged or not np.isfinite(np.asarray(fitted.params)).all():
            raise AjusteRechazado('Convergencia o parámetros no válidos.',{'convergio':converged,'advertencias':warns})
    bundle={'version':1,'configuracion':dict(config),'origen':origen,'id_serie':rows[0]['id_serie'],
        'departamento':rows[0]['departamento'],'periodos':[r['fecha_mes'][:7] for r in rows],
        'historia':y,'escala_entrenamiento':scale,'ajuste':fitted,'convergio':converged,
        'advertencias':warns,'sha256_historia':huella_historia(rows)}
    pronosticar(bundle,6,intervalos=False)
    return bundle
def pronosticar(bundle,horizonte=6,intervalos=True,semilla=42,repeticiones=2000):
    if isinstance(horizonte,bool) or int(horizonte)!=horizonte or not 1<=int(horizonte)<=12:raise ValueError('Horizonte admitido de 1 a 12 meses.')
    h=int(horizonte);family=bundle['configuracion']['familia']
    y=np.asarray(bundle['historia']);scale=bundle['escala_entrenamiento'];fit=bundle['ajuste']
    if family=='REFERENCIA':raw=y[-12:][:h].copy()
    else:raw=np.asarray(fit.forecast(h),dtype=float).reshape(h)*scale
    if not np.isfinite(raw).all():raise AjusteRechazado('Pronóstico no finito.')
    point=np.maximum(raw,0)
    lower=upper=None;method=''
    if intervalos:
        if family=='REFERENCIA':
            errors=y[12:]-y[:-12]
            sigma=float(np.sqrt(np.mean(errors**2)))
            se=sigma*np.sqrt(np.floor(np.arange(h)/12)+1)
            lower=raw-1.959963984540054*se;upper=raw+1.959963984540054*se
            method='Normal aproximado de errores estacionales del entrenamiento'
        elif family=='ETS':
            draws=np.asarray(fit.simulate(nsimulations=h,anchor='end',repetitions=repeticiones,
                                         random_state=np.random.RandomState(semilla)),dtype=float)*scale
            draws=draws.reshape(h,repeticiones)
            if not np.isfinite(draws).all():raise AjusteRechazado('Simulaciones ETS no finitas.')
            lower,upper=np.quantile(draws,[.025,.975],axis=1)
            method=f'ETS: simulación condicional, {repeticiones} trayectorias'
        else:
            ci=np.asarray(fit.get_forecast(steps=h).conf_int(alpha=.05),dtype=float)*scale
            lower,upper=ci[:,0],ci[:,1];method='SARIMA: distribución predictiva gaussiana condicional'
        lower=np.minimum(np.maximum(lower,0),point)
        upper=np.maximum(np.maximum(upper,0),point)
        if not np.isfinite(lower).all() or not np.isfinite(upper).all():raise AjusteRechazado('Intervalo no finito.')
    return {'pronostico':point,'pronostico_sin_restriccion':raw,'limite_inferior':lower,'limite_superior':upper,
            'metodo_intervalo':method,'nivel_nominal':.95,'recortes_cero':int(np.sum(raw<0))}
def metricas(reales,predicciones):
    y=np.asarray(reales,dtype=float);p=np.asarray(predicciones,dtype=float)
    if y.shape!=p.shape or not y.size or not np.isfinite(y).all() or not np.isfinite(p).all():
        raise ValueError('Métricas requieren objetivos idénticos y valores finitos.')
    absolute=np.abs(y-p);den=float(y.sum())
    return {'mae':float(absolute.mean()),'wape':100*float(absolute.sum())/den if den else None,
            'sae':float(absolute.sum()),'suma_real':den,'n':int(y.size)}
def diagnosticos(bundle):
    from statsmodels.stats.diagnostic import acorr_ljungbox
    config=bundle['configuracion'];y=np.asarray(bundle['historia'])
    if config['familia']=='REFERENCIA':res=y[12:]-y[:-12];model_df=0
    else:
        fitted=bundle['ajuste'];res=np.asarray(fitted.resid)*bundle['escala_entrenamiento'] if config['familia']=='SARIMA' else y-np.asarray(fitted.fittedvalues)*bundle['escala_entrenamiento']
        burn=max(12,int(getattr(fitted,'loglikelihood_burn',0)))
        res=res[burn:]
        model_df=(sum((config['order'][0],config['order'][2],config['seasonal_order'][0],config['seasonal_order'][2]))
                  if config['familia']=='SARIMA' else 0)
    res=res[np.isfinite(res)]
    diag={'n_residuos':int(len(res)),'media_residuo':float(res.mean()),'rmse_residuo':float(np.sqrt(np.mean(res**2))),
          'grados_modelo_ljungbox':model_df,'advertencia':'Diagnóstico exploratorio; ETS usa model_df=0 sin corrección completa de estados.'}
    if len(res)>30 and float(np.var(res))>0:
        lb=acorr_ljungbox(res,lags=[12,24],model_df=model_df,return_df=True)
        for lag in (12,24):
            val=float(lb.loc[lag,'lb_pvalue']);diag[f'ljungbox_p_{lag}']=val if np.isfinite(val) else None
    else:diag.update(ljungbox_p_12=None,ljungbox_p_24=None)
    return diag
def parametros(bundle):
    fit=bundle['ajuste']
    if fit is None:return []
    return [{'parametro':name,'valor':float(value),'escala':'Coeficientes y estados del ajuste en y/media(entrenamiento)'}
            for name,value in zip(fit.model.param_names,np.asarray(fit.params))]

