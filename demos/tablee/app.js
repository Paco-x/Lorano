
const $=id=>document.getElementById(id), eur=c=>(c/100).toLocaleString('fr-FR',{style:'currency',currency:'EUR'});
const vide=()=>({gens:[],plats:[],tip:0});
let s=vide(), choix=new Set(), n=1;
try{const v=JSON.parse(localStorage.getItem('tablee'));if(v&&v.gens){s=v;n=Date.now()}}catch(e){}
function el(tag,txt,cls){const e=document.createElement(tag);if(txt)e.textContent=txt;if(cls)e.className=cls;return e}
function ligne(a,b,suppr){const d=el('div','','l'),r=el('span');r.append(el('b',b));
if(suppr){const x=el('button','×','x');x.setAttribute('aria-label','Retirer '+a);x.onclick=suppr;r.append(x)}d.append(el('span',a),r);return d}
function calc(){const parts=s.gens.map(()=>0);
s.plats.forEach((p,i)=>p.qui.forEach((g,k)=>{const q=p.qui.length;parts[s.gens.indexOf(g)]+=Math.floor(p.c/q)+(((k-i%q+q)%q)<p.c%q?1:0)}));
const base=parts.reduce((a,b)=>a+b,0),tip=Math.round(base*s.tip/100);
if(tip){const ex=parts.map(v=>v*tip/base),add=ex.map(Math.floor);let reste=tip-add.reduce((a,b)=>a+b,0);
ex.map((v,i)=>[v-add[i],i]).sort((a,b)=>b[0]-a[0]).slice(0,reste).forEach(([,i])=>add[i]++);add.forEach((v,i)=>parts[i]+=v)}
return{parts,total:base+tip}}
function chip(nom,on,fn){const b=el('button',nom,'chip');if(on!==null)b.setAttribute('aria-pressed',on);b.onclick=fn;return b}
function rendu(){
$('gens').replaceChildren(...s.gens.map(g=>chip(g+' ×',null,()=>{s.gens=s.gens.filter(x=>x!==g);choix.delete(g);s.plats.forEach(p=>p.qui=p.qui.filter(x=>x!==g));const av=s.plats.length;s.plats=s.plats.filter(p=>p.qui.length);$('msg').textContent=av>s.plats.length?'Les plats de '+g+' seul ont été retirés.':'';rendu()})));
$('qui').replaceChildren(...s.gens.map(g=>chip(g,choix.has(g),()=>{choix.has(g)?choix.delete(g):choix.add(g);rendu()})));
$('lignes').replaceChildren(...(s.plats.length?s.plats.map(p=>ligne(p.nom+' ('+p.qui.join(', ')+')',eur(p.c),()=>{s.plats=s.plats.filter(x=>x!==p);rendu()})):[el('div','Ajoutez des personnes puis un premier plat.','l')]));
const r=calc();$('total').textContent=eur(r.total);$('tip').value=s.tip;$('txt').hidden=true;
$('parts').replaceChildren(...s.gens.map((g,i)=>ligne(g,eur(r.parts[i]))));
try{localStorage.setItem('tablee',JSON.stringify(s))}catch(e){}}
$('addP').onclick=()=>{const v=$('nom').value.trim();if(!v||s.gens.includes(v)){$('msg').textContent='Entrez un prénom différent des autres.';return}s.gens.push(v);choix.add(v);$('nom').value='';$('msg').textContent=v+' est à table.';rendu();$('nom').focus()};
$('addA').onclick=()=>{const c=Math.round(Number($('prix').value.replace(',','.').replace(/[€\s]/g,''))*100);
if(!(c>0&&c<10000000)){$('msg').textContent='Entrez un prix valide, par exemple 14,50.';return}
if(!choix.size){$('msg').textContent='Choisissez au moins une personne.';return}
s.plats.push({id:n++,nom:$('plat').value.trim()||'Plat',c,qui:s.gens.filter(g=>choix.has(g))});$('plat').value=$('prix').value='';$('msg').textContent='Plat ajouté.';rendu()};
$('nom').onkeydown=e=>{if(e.key==='Enter')$('addP').click()};
$('prix').onkeydown=e=>{if(e.key==='Enter')$('addA').click()};
$('tip').onchange=e=>{s.tip=+e.target.value;rendu()};
$('copier').onclick=async e=>{const r=calc(),t='Addition : '+eur(r.total)+'\n'+s.gens.map((g,i)=>g+' : '+eur(r.parts[i])).join('\n');
try{await navigator.clipboard.writeText(t);e.target.textContent='Récapitulatif copié';setTimeout(()=>e.target.textContent='Copier le récapitulatif',2000)}catch(x){$('txt').hidden=false;$('txt').value=t;$('txt').select()}};
let sur=false;$('raz').onclick=e=>{if(!sur){sur=true;e.target.textContent='Confirmer l’effacement';return}sur=false;e.target.textContent='Tout effacer';s=vide();choix.clear();$('msg').textContent='';rendu()};
rendu();
