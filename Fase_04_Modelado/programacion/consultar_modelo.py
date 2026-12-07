"""Consulta explicada y reproducción de un modelo entrenado, sin nuevo ajuste."""
from pathlib import Path
import argparse,csv,gzip,hashlib,json,pickle,sys,unicodedata
BASE=Path(__file__).resolve().parent.parent

def read_csv(path):
 with Path(path).open(encoding='utf-8-sig',newline='') as f:return list(csv.DictReader(f))
def normal(text):return ''.join(c for c in unicodedata.normalize('NFD',text.strip().casefold()) if unicodedata.category(c)!='Mn')
def sha(path):return hashlib.sha256(path.read_bytes()).hexdigest()
def selected():return json.loads((BASE/'configuracion/seleccion_congelada.json').read_text(encoding='utf-8'))['seleccion']

def identify(value):
 token=normal(value)
 if token in ('peru','nacional'):token='pe'
 if token.isdigit():token=token.zfill(2)
 candidates=[s for s in selected() if normal(s['departamento'])==token or s['id_serie'].casefold()==token]
 if len(candidates)!=1:raise ValueError('Territorio no reconocido. Usa --listar para ver nombres y códigos.')
 return candidates[0]

def describe(c):
 if c['familia']=='REFERENCIA':return 'Referencia anual: repite el conteo del mismo mes del año anterior.'
 if c['familia']=='SARIMA':return 'SARIMA '+str(tuple(c['order']))+str(tuple(c['seasonal_order'][:3]))+'12: combina dependencias mensuales/anuales y diferencias para representar el conteo.'
 trend='sin tendencia' if c['trend'] is None else 'con tendencia amortiguada' if c['damped_trend'] else 'con tendencia aditiva'
 return 'ETS: nivel y patrón anual, '+trend+'. Error y estacionalidad '+('multiplicativos (proporcionales al nivel).' if c['error']=='mul' else 'aditivos (en la escala del conteo).')

def consult(value,reproduce=True):
 s=identify(value);sid=s['id_serie'];level=s['nivel'];config=json.loads(s['configuracion_json']);file=BASE/s['archivo_modelo']
 if sha(file)!=s['sha256_modelo']:raise ValueError('El artefacto no coincide con la huella de la selección fijada.')
 stored=sorted([r for r in read_csv(BASE/'predicciones/reservados_2025_S1_sin_objetivos.csv') if (r['nivel'],r['id_serie'])==(level,sid)],key=lambda r:int(r['horizonte']))
 if len(stored)!=6:raise ValueError('Se requieren los seis pronósticos del modelo guardado.')
 points=[float(r['pronostico']) for r in stored];lower=[float(r['limite_inferior_95']) for r in stored];upper=[float(r['limite_superior_95']) for r in stored]
 if reproduce:
  try:import modelos_pronostico as api
  except ImportError as exc:raise RuntimeError('Faltan bibliotecas. Abre Consultar_modelo.cmd, que usa el entorno local; ejecuta Instalar_dependencias.cmd en la carpeta principal.') from exc
  with gzip.open(file,'rb') as f:bundle=pickle.load(f)
  if bundle['origen']!='2024-12' or bundle['configuracion']!=config or len(bundle['historia'])!=120 or bundle['sha256_historia']!=s['sha256_historia_refit']:raise ValueError('Modelo, configuración o historia incompatibles.')
  fc=api.pronosticar(bundle,6,semilla=int(stored[0]['semilla']),repeticiones=2000)
  for expected,actual in [(points,fc['pronostico']),(lower,fc['limite_inferior']),(upper,fc['limite_superior'])]:
   if any(abs(a-float(b))>1e-6*max(1,abs(a)) for a,b in zip(expected,actual)):raise ValueError('La reproducción no coincide con los resultados fijados.')
  points=list(map(float,fc['pronostico']));lower=list(map(float,fc['limite_inferior']));upper=list(map(float,fc['limite_superior']))
 f5=BASE.parent/'Fase_05_Evaluacion';metrics={};real={};alerts=[]
 if (f5/'resultados/comparacion_con_referencia.csv').exists():
  rows=[r for r in read_csv(f5/'resultados/comparacion_con_referencia.csv') if (r['nivel'],r['id_serie'])==(level,sid)]
  for r in rows:
   metrics[r['periodo']]={k:(float(r[k]) if k!='resultado' else r[k]) for k in ('wape_seleccion','wape_referencia','mae_seleccion','mae_referencia','cobertura_95','resultado')}
   if r['resultado']=='empeora':alerts.append('La selección empeora frente a la referencia en '+('2025.' if r['periodo']=='PRUEBA_2025' else 'el contraste enero-mayo de 2026.'))
  real={(r['fecha_mes']):int(r['real']) for r in read_csv(f5/'predicciones/evaluacion_2025_y_contraste_2026.csv') if (r['nivel'],r['id_serie'],r['estrategia'],r['ventana'])==(level,sid,'seleccion','T2025_S1')}
 return dict(territorio=s['departamento'],id_serie=sid,nivel=level,modelo=config['id'],explicacion=describe(config),motivo_seleccion=s['motivo'],detalle_respaldo=s['fallback_refit'],historia='2015-01 a 2024-12',meses_entrenamiento=120,origen='2024-12',horizonte=6,caracter='Pronóstico histórico de enero-junio 2025; no es un pronóstico actual.',reproducido_desde_modelo=reproduce,intervalo='95 % nominal; cobertura futura no garantizada.',predicciones=[dict(mes=r['fecha_mes'][:7],pronostico=points[i],inferior_95=lower[i],superior_95=upper[i],observado=real.get(r['fecha_mes'])) for i,r in enumerate(stored)],evaluacion=metrics,alertas=alerts)

def show(data):
 print('\n'+data['territorio']+' | '+data['modelo']);print(data['explicacion'])
 print('Entrenamiento: '+data['historia']+' (120 meses). Origen: diciembre 2024.')
 print(data['caracter']);print('Reproducción desde el modelo: '+('comprobada' if data['reproducido_desde_modelo'] else 'no solicitada; consulta de resultados guardados'))
 if data['detalle_respaldo']:print('Respaldo de selección: '+data['detalle_respaldo'])
 print('\nMes       Pronóstico       LI 95       LS 95    Observado')
 for r in data['predicciones']:
  print(f"{r['mes']} {r['pronostico']:12.2f} {r['inferior_95']:11.2f} {r['superior_95']:11.2f} {str(r['observado']) if r['observado'] is not None else 'No cargado':>11}")
 print('\nPronóstico: cantidad esperada de nacidos vivos registrados. LI/LS: límites nominales.')
 print('Observado: dato usado después para evaluar; no entró al modelo de ese horizonte.')
 if 'PRUEBA_2025' in data['evaluacion']:
  m=data['evaluacion']['PRUEBA_2025'];print(f"\nPrueba 2025: WAPE {m['wape_seleccion']:.2f}% frente a {m['wape_referencia']:.2f}% de referencia.");print(f"MAE {m['mae_seleccion']:.2f} nacimientos. Resultado: {m['resultado']}.")
 for alert in data['alertas']:print('Resultado a revisar: '+alert)
 print('Los límites y resultados se interpretan con el informe de evaluación de fase 5.')

def listing():
 for s in selected():print(s['id_serie']+'  '+s['departamento']+'  | '+s['candidato'])

def main():
 ap=argparse.ArgumentParser(description=__doc__);ap.add_argument('--territorio');ap.add_argument('--listar',action='store_true');ap.add_argument('--json',action='store_true');ap.add_argument('--solo-consulta',action='store_true',help='Lee resultados guardados sin cargar el modelo ni necesitar bibliotecas científicas.');ap.add_argument('--interactivo',action='store_true');args=ap.parse_args()
 try:
  if args.listar:listing();return
  if args.territorio:
   data=consult(args.territorio,not args.solo_consulta);print(json.dumps(data,ensure_ascii=False,indent=2)) if args.json else show(data);return
  if args.interactivo or sys.stdin.isatty():
   print('MODELOS DE NACIDOS VIVOS REGISTRADOS · FASE 4\nConsulta y reproducción de modelos ya entrenados.');listing()
   while True:
    value=input('\nEscribe código o nombre; 0 para salir: ').strip()
    if value=='0':return
    if not value:continue
    try:print('Cargando modelo...',flush=True);show(consult(value,not args.solo_consulta))
    except (ValueError,RuntimeError,ImportError) as exc:print('No se pudo consultar: '+str(exc))
  else:listing();print('\nEjemplo: python programacion/consultar_modelo.py --territorio Moquegua')
 except (ValueError,RuntimeError,ImportError) as exc:print('No se pudo consultar: '+str(exc),file=sys.stderr);raise SystemExit(2)
if __name__=='__main__':main()
