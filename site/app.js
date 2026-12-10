const $=id=>document.getElementById(id);if($('search')){const apply=()=>{let n=0;document.querySelectorAll('#projects article').forEach(x=>{x.hidden=!(x.textContent.toLowerCase().includes($('search').value.toLowerCase())&&(!$('kind').value||x.dataset.kind===$('kind').value));if(!x.hidden)n++});$('count').textContent=n+' projects';};$('search').addEventListener('input',apply);$('kind').addEventListener('change',apply);apply()}document.querySelectorAll('[data-tool]').forEach(b=>b.addEventListener('click',async()=>{try{const v=$('input').value;let out='';switch(b.dataset.tool){case'json':out=JSON.stringify(JSON.parse(v),null,2);break;case'base64':out=btoa(Array.from(new TextEncoder().encode(v),x=>String.fromCharCode(x)).join(''));break;case'decode':out=new TextDecoder().decode(Uint8Array.from(atob(v),x=>x.charCodeAt(0)));break;case'uuid':out=crypto.randomUUID();break;case'sha':out=Array.from(new Uint8Array(await crypto.subtle.digest('SHA-256',new TextEncoder().encode(v))),x=>x.toString(16).padStart(2,'0')).join('');} $('output').textContent=out}catch(e){$('output').textContent=e.message}}));if($('copy'))$('copy').onclick=async()=>{try{await navigator.clipboard.writeText($('subject').value+'\n'+$('message').value);$('notice').textContent='Copied. Paste into your chosen contact channel.'}catch{$('notice').textContent='Clipboard unavailable; select and copy manually.'}}
if('serviceWorker' in navigator){navigator.serviceWorker.register('./sw.js').catch(()=>{})}
if(document.getElementById('refresh')){const $=id=>document.getElementById(id);const refresh=async()=>{const b=$('refresh');b.disabled=true;$('updated').textContent='Loading public GitHub data…';try{const response=await fetch('https://api.github.com/users/YBTech7/repos?per_page=100&type=owner',{headers:{Accept:'application/vnd.github+json'}});if(!response.ok)throw new Error('GitHub API returned '+response.status);const d=(await response.json()).filter(x=>!x.private);$('repo-count').textContent=String(d.length);$('stars').textContent=String(d.reduce((n,x)=>n+(x.stargazers_count||0),0));const limit=Date.now()-30*86400000;$('updated-repos').textContent=String(d.filter(x=>Date.parse(x.pushed_at)>=limit).length);$('updated').textContent='Loaded '+new Date().toLocaleString();const target=$('live-repos');target.textContent='';d.sort((a,b)=>(b.pushed_at||'').localeCompare(a.pushed_at||'')).forEach(x=>{const art=document.createElement('article');art.className='feature-card';const h=document.createElement('h3');h.textContent=x.name;const p=document.createElement('p');p.textContent='Language: '+(x.language||'Not specified')+' · Public stars: '+x.stargazers_count+' · Last push: '+(x.pushed_at||'unknown');const link=document.createElement('a');link.href=x.html_url;link.textContent='Explore repository';art.append(h,p,link);target.append(art)})}catch(e){$('updated').textContent='Live data unavailable: '+e.message;$('live-repos').textContent='Cannot load GitHub right now. Historical evidence is still linked below.'}finally{b.disabled=false}};b.addEventListener('click',refresh)}
if(document.getElementById('knowledge-search')){const q=document.getElementById('knowledge-search'),cards=[...document.querySelectorAll('[data-searchable]')],count=document.getElementById('knowledge-count');const apply=()=>{let found=0;cards.forEach(x=>{x.hidden=!x.textContent.toLowerCase().includes(q.value.toLowerCase());if(!x.hidden)found++});count.textContent=found+' notes found'};q.addEventListener('input',apply);apply()}

if(document.getElementById('workflow-refresh')){
  const btn=document.getElementById('workflow-refresh');
  btn.addEventListener('click',async()=>{
    btn.disabled=true;
    const state=document.getElementById('workflow-state'),list=document.getElementById('workflow-list');
    state.textContent='Loading GitHub Actions evidence…';
    list.textContent='';
    try{
      const response=await fetch('https://api.github.com/repos/YBTech7/YBTech7/actions/runs?per_page=12',{headers:{Accept:'application/vnd.github+json'}});
      if(!response.ok)throw new Error('GitHub API HTTP '+response.status);
      const data=await response.json();
      for(const run of data.workflow_runs||[]){
        const article=document.createElement('article');
        article.className='feature-card';
        const title=document.createElement('h3');
        title.textContent=run.name||'Workflow';
        const details=document.createElement('p');
        details.textContent='Status: '+(run.status||'unknown')+' · Outcome: '+(run.conclusion||'not completed')+' · Started: '+(run.created_at||'unknown');
        const anchor=document.createElement('a');
        anchor.href=run.html_url;
        anchor.textContent='GitHub run evidence';
        article.append(title,details,anchor);
        list.append(article);
      }
      state.textContent='Latest public workflow history fetched '+new Date().toLocaleString()+'.';
    }catch(error){state.textContent='Workflow history unavailable: '+error.message}
    finally{btn.disabled=false}
  });
}
