{
const $=s=>document.querySelector(s);
const menu=$('#menuAc'),nav=$('#nav');
if(menu)menu.onclick=()=>{nav.classList.toggle('acik');menu.setAttribute('aria-expanded',nav.classList.contains('acik'))};

const vid=$('#vid'),oynat=$('#oynat'),ses=$('#ses');
if(vid&&oynat&&ses){
  const ik={dur:'<svg viewBox="0 0 24 24"><rect class="dolu" x="6" y="5" width="4" height="14" rx="1.2"/><rect class="dolu" x="14" y="5" width="4" height="14" rx="1.2"/></svg>',
  oyn:'<svg viewBox="0 0 24 24"><path class="dolu" d="M8 5.5v13a1 1 0 0 0 1.5.86l10.2-6.5a1 1 0 0 0 0-1.72L9.5 4.64A1 1 0 0 0 8 5.5Z"/></svg>',
  kapali:'<svg viewBox="0 0 24 24"><path d="M4 9.5h3.2L12 5.5v13l-4.8-4H4z"/><path d="M16.5 9.5l5 5M21.5 9.5l-5 5"/></svg>',
  acik:'<svg viewBox="0 0 24 24"><path d="M4 9.5h3.2L12 5.5v13l-4.8-4H4z"/><path d="M16 9a4 4 0 0 1 0 6M18.6 6.5a7.5 7.5 0 0 1 0 11"/></svg>'};
  const ciz=()=>{oynat.innerHTML=vid.paused?ik.oyn:ik.dur;oynat.setAttribute('aria-label',vid.paused?'Videoyu oynat':'Videoyu duraklat');ses.innerHTML=vid.muted?ik.kapali:ik.acik;ses.setAttribute('aria-label',vid.muted?'Sesi aç':'Sesi kapat')};
  ['play','pause','volumechange'].forEach(t=>vid.addEventListener(t,ciz));
  oynat.onclick=()=>{vid.paused?vid.play().catch(()=>{}):vid.pause()};
  ses.onclick=()=>{vid.muted=!vid.muted;if(!vid.muted&&vid.paused)vid.play().catch(()=>{})};
  if(matchMedia('(prefers-reduced-motion:reduce)').matches)vid.pause();
  ciz();
}

const suz=$('#suzgec'),liste=$('#tumYayin');
if(suz&&liste)suz.onclick=ev=>{const b=ev.target.closest('button');if(!b)return;const k=b.dataset.k;
  liste.querySelectorAll('li').forEach(li=>li.hidden=!(k==='hepsi'||li.dataset.k===k));
  suz.querySelectorAll('button').forEach(x=>x.setAttribute('aria-pressed',x===b))};

document.querySelectorAll('[data-kopyala]').forEach(b=>b.onclick=async()=>{
  const t=b.parentElement.querySelector('pre').textContent;
  try{await navigator.clipboard.writeText(t);b.textContent='Kopyalandı'}catch(e){const r=document.createRange();r.selectNodeContents(b.parentElement.querySelector('pre'));const s=getSelection();s.removeAllRanges();s.addRange(r);b.textContent='Seçildi'}
  setTimeout(()=>b.textContent='Kopyala',2000)});
}
