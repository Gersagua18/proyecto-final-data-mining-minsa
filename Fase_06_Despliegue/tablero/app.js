'use strict';
(() => {
 const data=window.PROYECTO_DATA, $=id=>document.getElementById(id), ns='http://www.w3.org/2000/svg';
 const nf=new Intl.NumberFormat('es-PE',{maximumFractionDigits:1}), n=v=>nf.format(v), pct=v=>n(v)+' %';
 const names=['enero','febrero','marzo','abril','mayo','junio','julio','agosto','septiembre','octubre','noviembre','diciembre'];
 const month=(m,short=false)=>{const [y,k]=m.slice(0,7).split('-');return (short?names[+k-1].slice(0,3):names[+k-1])+' '+y;};
 let territory=data.territorios.find(t=>t.id==='18'),period='demo';
 data.territorios.forEach(t=>{const o=document.createElement('option');o.value=t.id;o.textContent=t.nombre+(t.nivel==='nacional'?' · serie nacional':'');$('territorio').append(o);});
 $('territorio').value=territory.id;
 const create=(tag,attrs={},parent=$('chart'))=>{const el=document.createElementNS(ns,tag);Object.entries(attrs).forEach(([k,v])=>el.setAttribute(k,v));parent.append(el);return el;};
 const text=(x,y,value,attrs={})=>{const el=create('text',{x,y,fill:'#586674',...attrs});el.textContent=value;return el;};
 function chart(rows){
  const svg=$('chart');svg.replaceChildren();$('tooltip').hidden=true;
  const end=rows.at(-1).mes,first=rows[0].mes;
  let hist=territory.historia.filter(r=>r[0]<=end);
  if($('rango').value==='reciente'){let cut=territory.historia.findIndex(r=>r[0]>=first);if(cut<0)cut=territory.historia.length;hist=hist.slice(Math.max(0,cut-18));}
  const dates=[...new Set([...hist.map(r=>r[0]),...rows.map(r=>r.mes)])].sort();
  const ref=$('referencia').checked,values=[...hist.map(r=>r[1]),...rows.flatMap(r=>[r.superior,ref?r.referencia:0])];
  const max=Math.ceil(Math.max(...values)*1.13/10)*10||10,L=80,R=978,T=20,B=292;
  const x=m=>L+(dates.indexOf(m)/(Math.max(1,dates.length-1)))*(R-L),y=v=>B-v/max*(B-T);
  for(let k=0;k<=4;k++){const v=max*k/4;create('line',{x1:L,x2:R,y1:y(v),y2:y(v),stroke:'#e3e9ed'});text(L-12,y(v)+5,n(v),{'text-anchor':'end'});}
  const step=Math.max(1,Math.ceil(dates.length/7));dates.forEach((m,i)=>{if(i%step===0||i===dates.length-1)text(x(m),B+29,month(m,true),{'text-anchor':i===dates.length-1?'end':'middle'});});
  const path=points=>points.map((p,i)=>(i?'L':'M')+x(p[0]).toFixed(2)+','+y(p[1]).toFixed(2)).join(' ');
  // Cada semestre de prueba tiene un origen distinto; sus intervalos se trazan por separado.
  const groups=[...new Set(rows.map(r=>r.origen))].map(o=>rows.filter(r=>r.origen===o));
  groups.forEach(g=>{
   const upper=g.map(r=>[r.mes,r.superior]),lower=g.slice().reverse().map(r=>[r.mes,r.inferior]);
   create('path',{d:path(upper)+' '+path(lower).replace(/^M/,'L')+' Z',fill:'#cdeee6','fill-opacity':'.8'});
   const start=x(g[0].mes);create('line',{x1:start,x2:start,y1:T,y2:B,stroke:'#79928f','stroke-dasharray':'4 5'});
  });
  create('path',{d:path(hist),fill:'none',stroke:'#263d54','stroke-width':'2.4'});
  if(ref)create('path',{d:path(rows.map(r=>[r.mes,r.referencia])),fill:'none',stroke:'#a57938','stroke-width':'2','stroke-dasharray':'6 5'});
  create('path',{d:path(rows.map(r=>[r.mes,r.pronostico])),fill:'none',stroke:'#087f72','stroke-width':'2.8'});
  rows.forEach(r=>{
   const circle=create('circle',{cx:x(r.mes),cy:y(r.pronostico),r:4.5,fill:'#087f72',stroke:'white','stroke-width':1.5,tabindex:0,role:'img','aria-label':`${month(r.mes)}: pronóstico ${n(r.pronostico)}, intervalo ${n(r.inferior)} a ${n(r.superior)}${r.real===null?', sin observación':', observado '+n(r.real)}`});
   const tip=()=>{const p=$('tooltip');p.textContent=`${month(r.mes)} · ${n(r.pronostico)} [${n(r.inferior)}–${n(r.superior)}]${r.real===null?' · Sin observación':' · Observado: '+n(r.real)}`;p.hidden=false;p.style.left=Math.min(x(r.mes)/1000*100,65)+'%';p.style.top='12px';};
   circle.addEventListener('mouseenter',tip);circle.addEventListener('focus',tip);circle.addEventListener('mouseleave',()=>$('tooltip').hidden=true);circle.addEventListener('blur',()=>$('tooltip').hidden=true);
  });
  text(L,14,'Nacidos vivos registrados',{'font-size':13});
 }
 function render(){
  territory=data.territorios.find(t=>t.id===$('territorio').value);period=$('periodo').value;
  const rows=territory[period],demo=period==='demo',metric=territory.metricas[period],total=rows.reduce((a,r)=>a+r.pronostico,0),national=territory.nivel==='nacional';
  const label=demo?'Demostración histórica':period==='prueba'?'Prueba de 2025':'Contraste parcial de 2026';
  $('periodBadge').textContent=label;
  $('contextDates').textContent=demo?`Origen: ${month(data.meta.origen)} · Horizonte: ${month(data.meta.inicio)}–${month(data.meta.fin)}`:period==='prueba'?'Dos orígenes: diciembre de 2024 y junio de 2025 · 12 meses observados':'Origen: diciembre de 2025 · Enero–mayo de 2026, cinco meses observados';
  const kpis=[['Volumen esperado',n(total),`${rows.length} meses · suma de pronósticos puntuales`],['Promedio mensual',n(total/rows.length),'Nacidos vivos registrados'],demo?['Observaciones del horizonte','No disponibles','No calculamos precisión para esta demostración']:['WAPE del período',pct(metric.wape),'Error relativo al volumen observado'],['Modelo en la vista',[...new Set(rows.map(r=>r.modelo))].join(' / '),demo?'Reajustado hasta '+month(data.meta.origen):'Configuración elegida con 2024']];
  $('kpis').replaceChildren(...kpis.map(k=>{const el=document.createElement('article');el.className='card kpi';k.forEach((v,i)=>{const p=document.createElement('p');p.className=['label','value','help'][i];p.textContent=v;el.append(p);});return el;}));
  $('chartTitle').textContent=territory.nombre+' · '+label.toLowerCase();
  $('chartSubtitle').textContent=national?'Serie nacional independiente; incluye domicilios desconocidos.':'Nacidos vivos registrados por domicilio materno, departamento-mes.';
  $('selectionNotes').textContent=demo?'La línea observada termina en '+month(data.meta.origen)+'. Los seis meses siguientes son pronósticos sin observaciones en este corte.':period==='prueba'?'Las líneas verticales delimitan los dos horizontes semestrales. No se eligen nuevas configuraciones con los resultados de 2025.':'Contraste de cinco meses; no constituye un nuevo semestre completo de prueba.';
  $('refLegend').hidden=!$('referencia').checked;
  $('forecastBody').replaceChildren(...rows.map(r=>{const tr=document.createElement('tr');[month(r.mes),n(r.pronostico),n(r.inferior),n(r.superior),r.real===null?'Sin observación':n(r.real)].forEach((v,i)=>{const td=document.createElement(i===0?'th':'td');if(i===0)td.scope='row';td.textContent=v;tr.append(td);});return tr;}));
  $('totalPoint').textContent=n(total);$('tableTitle').textContent=demo?'Pronósticos mensuales':'Pronósticos y observaciones';
  $('modelName').textContent=[...new Set(rows.map(r=>r.modelo))].join(' / ');
  const model=rows[0].modelo;
  $('modelExplanation').textContent=model.startsWith('ETS')?'ETS actualiza el nivel, la tendencia y el patrón estacional mediante suavizamiento exponencial.':model.startsWith('SARIMA')?'SARIMA relaciona la serie con sus valores y errores anteriores, incorporando diferencias y una estructura anual.':'La referencia anual utiliza el conteo del mismo mes del año anterior. Se conserva cuando la selección o el ajuste así lo requiere.';
  $('modelDetails').replaceChildren();
  [['Selección','Validación temporal de 2024'],['Origen',demo?month(data.meta.origen):[...new Set(rows.map(r=>month(r.origen)))].join(' / ')],['Horizonte',demo?'6 meses':period==='prueba'?'2 × 6 meses':'5 meses'],['Referencia','Mismo mes del año anterior'],['Uso previsto','Planificación de servicios y recursos']].forEach(([a,b])=>{const div=document.createElement('div'),dt=document.createElement('dt'),dd=document.createElement('dd');dt.textContent=a;dd.textContent=b;div.append(dt,dd);$('modelDetails').append(div);});
  const alerts=[];
  if(national)alerts.push('El total nacional incluye domicilios desconocidos y se modela por separado. No debe sumarse a los departamentos.');
  if(territory.metricas.prueba.resultado==='empeora')alerts.push('En 2025 este territorio obtuvo mayor WAPE que la referencia anual. La mejora conjunta no asegura mejora local.');
  if(national)alerts.push('En el contraste de enero–mayo de 2026, el WAPE nacional fue 1,77 % frente a 1,01 % de la referencia.');
  if(period==='contraste'&&territory.id==='25')alerts.push('En este contraste, Ucayali utilizó REF_12 por fallo de reajuste de SARIMA.');
  $('territoryAlert').hidden=!alerts.length;$('territoryAlert').textContent=alerts.join(' ');
  $('evaluationTitle').textContent='Evaluación · '+territory.nombre;
  $('comparisonSummary').textContent=`En 2025, el WAPE fue ${pct(territory.metricas.prueba.wape)} frente a ${pct(territory.metricas.prueba.wape_referencia)} de la referencia. ${territory.metricas.prueba.resultado==='mejora'?'La estrategia redujo el error relativo.':territory.metricas.prueba.resultado==='empeora'?'La estrategia aumentó el error relativo.':'Ambas estrategias obtuvieron el mismo resultado.'} La precisión de estos períodos no corresponde al horizonte sin observaciones de la demostración.`;
  $('evaluationBody').replaceChildren();
  ['prueba','contraste'].forEach(key=>{const m=territory.metricas[key];[false,true].forEach(ref=>{const tr=document.createElement('tr');[key==='prueba'?'2025 · 12 meses':'2026 · 5 meses',ref?'Referencia anual':'Selección fija',pct(ref?m.wape_referencia:m.wape),n(ref?m.mae_referencia:m.mae),pct(ref?m.cobertura_referencia:m.cobertura_95),n(ref?m.amplitud_referencia:m.amplitud_media_95)].forEach(v=>{const td=document.createElement('td');td.textContent=v;tr.append(td);});$('evaluationBody').append(tr);});});
  $('footerSource').textContent=`Fuente: CNV · Corte: ${month(data.meta.corte)} · Domicilio materno`;
  chart(rows);
 }
 ['territorio','periodo','rango','referencia'].forEach(id=>$(id).addEventListener('change',render));
 document.querySelectorAll('[data-page]').forEach(button=>button.addEventListener('click',()=>{document.querySelectorAll('.page-section').forEach(s=>s.hidden=s.id!==button.dataset.page);document.querySelectorAll('[data-page]').forEach(b=>{b.classList.toggle('active',b===button);if(b===button)b.setAttribute('aria-current','page');else b.removeAttribute('aria-current');});}));
 $('descargar').addEventListener('click',()=>{
  const cols=['territorio','nivel','periodo','origen','mes','horizonte','modelo','pronostico','limite_inferior_95','limite_superior_95','referencia','observado'];
  const values=territory[period].map(r=>[territory.nombre,territory.nivel,period,r.origen,r.mes,r.horizonte,r.modelo,r.pronostico,r.inferior,r.superior,r.referencia,r.real===null?'':r.real]);
  const quote=v=>'"'+String(v).replaceAll('"','""')+'"',csv='\ufeff'+[cols,...values].map(r=>r.map(quote).join(',')).join('\r\n');
  const url=URL.createObjectURL(new Blob([csv],{type:'text/csv;charset=utf-8'})),a=document.createElement('a');a.href=url;a.download=`CNV_${territory.id}_${period}.csv`;a.click();setTimeout(()=>URL.revokeObjectURL(url),1000);
 });
 $('imprimir').addEventListener('click',()=>window.print());
 render();
})();
