document.addEventListener('DOMContentLoaded',()=>{
  const search = document.getElementById('search');
  const grid = document.getElementById('grid');
  let games = [];

  function createCard(game){
    const article = document.createElement('article');
    article.className = 'card';
    article.dataset.title = game.title || '';
    article.innerHTML = `
      <img src="${game.thumb||'assets/placeholder.png'}" alt="${game.title}" class="thumb" />
      <h2>${game.title}</h2>
      <p>${game.description||''}</p>
      <div class="actions">
        <a class="btn play" href="#" data-web="${game.web||''}" data-nowgg="${game.nowgg||''}" data-app="${game.app||''}" data-android="${game.android||''}" data-ios="${game.ios||''}">Play</a>
        <a class="btn" href="${game.nowgg||game.web||'#'}" target="_blank" rel="noopener">Play on now.gg</a>
        <a class="btn ghost" href="https://www.google.com/search?q=${encodeURIComponent(game.title||'')}" target="_blank" rel="noopener">Info</a>
      </div>`;
    return article;
  }

  function renderCards(list){
    grid.innerHTML='';
    list.forEach(g=> grid.appendChild(createCard(g)));
    // rebind play buttons
    document.querySelectorAll('.btn.play').forEach(btn=>{
      btn.addEventListener('click', playButtonHandler);
    });

    // --- catalog loading and admin UI ---
    const ADMIN_TOGGLE = document.getElementById('admin-toggle');
    const ADMIN_PANEL = document.getElementById('admin-panel');
    const ADMIN_FORM = document.getElementById('admin-form');
    const EXPORT_BTN = document.getElementById('export-json');
    const IMPORT_BTN = document.getElementById('import-json');
    const CLEAR_LOCAL = document.getElementById('clear-local');

    function loadCatalog(){
      const local = localStorage.getItem('arcade_catalog');
      if(local){
        try{ games = JSON.parse(local); renderCards(games); return; }catch(e){}
      }
      fetch('games.json').then(r=>r.json()).then(data=>{ games = data; renderCards(games); }).catch(()=>{ games=[]; renderCards([]); });
    }

    ADMIN_TOGGLE.addEventListener('click', ()=> ADMIN_PANEL.classList.toggle('hidden'));

    ADMIN_FORM.addEventListener('submit', e=>{
      e.preventDefault();
      const fd = new FormData(ADMIN_FORM);
      const obj = {};
      for(const [k,v] of fd.entries()) if(v) obj[k]=v;
      // replace or add
      const idx = games.findIndex(x=>x.id===obj.id);
      if(idx>=0) games[idx]=obj; else games.push(obj);
      localStorage.setItem('arcade_catalog', JSON.stringify(games, null, 2));
      renderCards(games);
      ADMIN_FORM.reset();
    });

    EXPORT_BTN.addEventListener('click', ()=>{
      const data = localStorage.getItem('arcade_catalog') || JSON.stringify(games, null, 2);
      const blob = new Blob([data], {type:'application/json'});
      const url = URL.createObjectURL(blob);
      const a = document.createElement('a'); a.href=url; a.download='games.json'; a.click(); URL.revokeObjectURL(url);
    });

    IMPORT_BTN.addEventListener('click', ()=>{
      const txt = prompt('Paste games.json here');
      if(!txt) return; try{ const imported = JSON.parse(txt); games = imported; localStorage.setItem('arcade_catalog', JSON.stringify(games, null, 2)); renderCards(games); alert('Imported'); }catch(e){ alert('Invalid JSON'); }
    });

    CLEAR_LOCAL.addEventListener('click', ()=>{ localStorage.removeItem('arcade_catalog'); loadCatalog(); });

    // initial load
    loadCatalog();
  }

  // search uses dynamic cards
  const cards = [];
  search.addEventListener('input',()=>{
    const q = search.value.trim().toLowerCase();
    const filtered = games.filter(g=> (g.title||'').toLowerCase().includes(q));
    renderCards(filtered);
  });

  // prefetch links on hover for perceived speed
  document.addEventListener('mouseover', e=>{
    const a = e.target.closest('a');
    if(a && a.href) {
      const l = document.createElement('link');
      l.rel = 'prefetch'; l.href = a.href; document.head.appendChild(l);
    }
  });
  
  // Play button logic: device detection, now.gg fallback, emulator modal
  const modal = document.createElement('div');
  modal.id = 'modal';
  modal.className = 'modal hidden';
  modal.innerHTML = `
    <div class="modal-content">
      <button class="modal-close">&times;</button>
      <div id="modal-body"></div>
    </div>`;
  document.body.appendChild(modal);

  function showModal(html){
    modal.querySelector('#modal-body').innerHTML = html;
    modal.classList.remove('hidden');
  }
  modal.addEventListener('click', e=>{ if(e.target.classList.contains('modal-close')||e.target===modal) modal.classList.add('hidden'); });

  function isMobile(){ return /Mobi|Android|iPhone|iPad|iPod/i.test(navigator.userAgent); }
  function isAndroid(){ return /Android/i.test(navigator.userAgent); }
  function isIOS(){ return /iPhone|iPad|iPod/i.test(navigator.userAgent); }

  // handler moved out to reuse for dynamic cards
  function playButtonHandler(e){
    e.preventDefault();
    const btn = e.currentTarget;
    const web = btn.dataset.web;
    const nowgg = btn.dataset.nowgg;
    const app = btn.dataset.app;
    const android = btn.dataset.android;
    const ios = btn.dataset.ios;

    if(isMobile()){
      if(app){
        window.location = app;
        setTimeout(()=>{
          showModal(`<h3>App not detected</h3><p>If the app didn't open, install from the store or try now.gg.</p><p><a href="${isAndroid()?android:ios}" target="_blank" class="btn">Install</a> <a href="${nowgg}" target="_blank" class="btn">Play on now.gg</a></p>`);
        }, 1200);
        return;
      }
      window.open(web || nowgg, '_blank');
      return;
    }

    if(nowgg){ window.open(nowgg, '_blank'); return; }
    if(web){ window.open(web, '_blank'); return; }

    const html = `
      <h3>Play options</h3>
      <p>This title is mobile-first. You can:</p>
      <ol>
        <li>Use <strong>now.gg</strong> (play in browser) — recommended for quick play.</li>
        <li>Install an Android emulator on your PC (BlueStacks/LDPlayer) — steps below.</li>
      </ol>
      <h4>Emulator quick-start</h4>
      <p>1) Download BlueStacks: <a href="https://www.bluestacks.com/" target="_blank">bluestacks.com</a></p>
      <p>2) Install and sign in to Google Play, then install the game from Play Store.</p>
      <p>3) If you prefer, use <a href="https://www.ldplayer.net/" target="_blank">LDPlayer</a> instead.</p>
    `;
    showModal(html);
  }
});
