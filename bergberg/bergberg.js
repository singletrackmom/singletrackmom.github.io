/* Berg Berg Photography Marketing Plan: This Week card, message pop-outs, copy buttons, remembered checkboxes. */
(function(){
  /* Job text: the tab reference itself becomes the link, named for where it goes */
  var TABNAME={'index.html':'Start','venues.html':'Venues','planners.html':'Planners','seo.html':'SEO','blog.html':'Blog','instagram.html':'Instagram','calendar.html':'Calendar','pricing.html':'Pricing','competitors.html':'Competitors','clients.html':'Clients'};
  function jobText(text,fallback){
    var t=esc(text),re=/(Start|Venues|Planners|SEO|Blog|Instagram|Calendar|Pricing|Competitors|Clients) tab(?:, “?([^”),]+)”?)?/;
    var m=String(text).match(re);
    if(m){var mt=esc(m[0]);return t.replace(mt,'<a href="'+helpLink(text,fallback)+'">'+mt+'</a>');}
    return t;
  }
  /* Help links go straight to the section a job names, like (Blog tab, Venue Guides) */
  function slug(t){return String(t).replace(/&/g,'and').toLowerCase().replace(/[’'“”"]/g,'').replace(/[^a-z0-9]+/g,'-').replace(/^-|-$/g,'');}
  function helpLink(text,fallback){
    var F={start:'index.html',venues:'venues.html',planners:'planners.html',seo:'seo.html',blog:'blog.html',instagram:'instagram.html',calendar:'calendar.html',pricing:'pricing.html',competitors:'competitors.html',clients:'clients.html'};
    var m=String(text).match(/(Start|Venues|Planners|SEO|Blog|Instagram|Calendar|Pricing|Competitors|Clients) tab(?:, “?([^”),]+)”?)?/);
    if(!m)return fallback; var f=F[m[1].toLowerCase()];
    var A=window.BB_ANCHORS||{}; if(m[2]&&A[f]&&A[f].indexOf(slug(m[2]))>-1)return f+'#'+slug(m[2]);
    return f;
  }

  var S=window.BB_SCRIPTS||{}, W=window.BB_WEEKS||[];
  var esc=function(t){var s=document.createElement('span');s.textContent=t;return s.innerHTML;};
  var uid=0;
  var GM='https://mail.google.com/mail/u/0/#drafts';
  var DR={'Headwaters Center':'1a2232cb5bbded75','Evergreen Lake House':'1a22333e56d0456f','Flora Moon Events':'1a2231a5ca25f7f1','Harper Bond Events':'1a2231c3d313cd6b','Mag Events':'1a2231af611174b3','Exquisite Events & Productions':'1a2231b3aad7739d','Paige Lane Designs':'1a2231b866c567a9','Blackstone Country Club':'1a2230fbaa300f41','Quality Mobile Sound':'1a22301f0f9682a6','Denver Botanic Gardens':'1a22302523ff3564'};
  function popHTML(key,venue,planner){
    if(key==='drafts'){var id=DR[venue]||DR[planner];return ' <a class="draftlink" href="'+GM+(id?'/'+id:'')+'">'+(id?'Open the draft':'Open your Drafts')+'</a>';}
    var m=S[key]; if(!m)return '';
    var f=function(t){return t.replace(/\{venue\}/g,venue||'[venue]').replace(/\{planner\}/g,planner||'[planner]');};
    var id='msg'+(uid++);
    var copy=key==='drafts'?'':'<button class="copy" type="button" data-copy="'+id+'">Copy</button>';
    return '<details class="msg"><summary>See the message</summary><p class="msg-title">'+esc(f(m.title))+'</p><div class="script" id="'+id+'">'+esc(f(m.text))+'</div>'+copy+'</details>';
  }
  /* Current week */
  var today=new Date(); today.setHours(0,0,0,0);
  var idx=0, after=false;
  if(W.length){
    for(var i=0;i<W.length;i++){if(new Date(W[i].start+'T00:00:00')<=today)idx=i;}
    var last=new Date(W[W.length-1].start+'T00:00:00');
    after=today>new Date(last.getTime()+6*864e5);
  }
  var w=W[idx];
  var box=document.getElementById('thisweek');
  if(box&&w){
    var before=today<new Date(W[0].start+'T00:00:00');
    var items=[
      ['Monday','Venue',w.venue,'venues.html',w.venueKey,w.venueName,''],
      ['Tuesday','Instagram',w.ig,'instagram.html','','',''],
      ['Wednesday','Planner',w.planner,'planners.html',w.plannerKey,'',w.plannerKey==='planner_new'?'':w.planner]
    ];
    var C=(window.BB_CARRY&&window.BB_CARRY.items)||[];
    for(var c=C.length-1;c>=0;c--){items.unshift(['First','Carried over',C[c].text,C[c].help||'index.html',C[c].key||'',C[c].fill||'','']);}
    var WD=['Monday','Tuesday','Wednesday','Thursday','Friday'],WB=w.web||[];
    for(var x=WB.length-1;x>=0;x--){items.splice(C.length,0,[WB.length>1?WD[x]:'This week','Website hour',WB[x],'seo.html','','','']);}
    if(w.blog)items.push(['Thursday','Blog post',w.blog,'blog.html','','','']);
    if(!WB.length)items.push(['Friday','Fix old posts','Three old blog posts: alt text, SEO title, SEO description.','seo.html','','','']);
    var top=0;(w.also||[]).forEach(function(a){var dm=a.text.match(/^(Monday|Tuesday|Wednesday|Thursday|Friday): Catch-up/);if(dm){items.push([dm[1],'Blog and Instagram',a.text.replace(/^\w+:\s*/,''),'blog.html',a.key||'',a.fill||'','']);}else if(/^Monday:/.test(a.text)){items.splice(C.length+top,0,['Monday','First',a.text.replace(/^Monday:\s*/,''),'calendar.html',a.key||'',a.fill||'','']);top++;}else{items.push(['This week','Also',a.text,'calendar.html',a.key||'',a.fill||'','']);}});
    var html=after?'<p>The six-month calendar is finished. Start again from the top of the <a href="calendar.html">Calendar tab</a>.</p>':
      '<p class="small">'+(before?'Starting Monday ':'Week of ')+esc(w.label)+'.</p>';
    var order=['First','Monday','Tuesday','Wednesday','Thursday','Friday','This week'],groups={};
    items.forEach(function(it,n){
      var g=it[0];(groups[g]=groups[g]||[]).push('<li><label><input type="checkbox" id="'+(it[1]==='Carried over'?'c-'+(window.BB_CARRY.updated||'')+'-'+n:'w'+w.start+'-'+n)+'"><span><strong>'+it[1]+':</strong> '+jobText(it[2],it[3])+'</span></label>'+(it[4]?popHTML(it[4],it[5],it[6]):'')+'</li>');
    });
    var dn=['Sunday','Monday','Tuesday','Wednesday','Thursday','Friday','Saturday'][today.getDay()],realDn=before?'':dn;
    if(before||dn==='Saturday'||dn==='Sunday')dn='Monday';
    order.forEach(function(g){
      if(!groups[g])return;
      var label=g==='First'?'Carried over from last week':(g==='This week'?'Any day this week':g);
      var open=(g==='First'||g===dn)?' open':'';
      html+='<details class="week day"'+open+'><summary>'+label+(g===realDn?' <span class="nowtag">Today</span>':'')+' <span class="small">· '+groups[g].length+(groups[g].length>1?' jobs':' job')+'</span></summary><div class="wbody"><ul class="todo">'+groups[g].join('')+'</ul></div></details>';
    });
    box.innerHTML=html;
  }
  /* Message pop-outs anywhere on a page */
  document.querySelectorAll('[data-script]').forEach(function(el){
    el.outerHTML=popHTML(el.getAttribute('data-script'),el.getAttribute('data-fill-venue')||'',el.getAttribute('data-fill-planner')||'');
  });
  /* Shade this week's calendar row */
  if(w){var row=document.querySelector('tr[data-week="'+w.start+'"]');
    if(row){row.classList.add('now');row.cells[0].innerHTML+='<br><span class="nowtag">This week</span>';}
    var wk=document.querySelector('details.week[data-week="'+w.start+'"]');
    if(wk){wk.open=true;wk.classList.add('now');wk.querySelector('summary').innerHTML+=' <span class="nowtag">This week</span>';var wb=wk.querySelector('.wbody');if(wb)wb.innerHTML='<p>This week’s jobs, with checkboxes, are on the <a href="index.html">Start page</a>.</p>';}}
  /* Copy buttons, including ones added above */
  document.addEventListener('click',function(e){
    var btn=e.target.closest&&e.target.closest('button.copy'); if(!btn)return;
    var src=document.getElementById(btn.getAttribute('data-copy')); if(!src)return;
    var done=function(){var old=btn.textContent;btn.textContent='Copied';setTimeout(function(){btn.textContent=old;},1600);};
    if(navigator.clipboard&&navigator.clipboard.writeText){navigator.clipboard.writeText(src.innerText.trim()).then(done,function(){});}
  });
  /* Remember checkboxes on this device */
  var store=null; try{store=window.localStorage;store.getItem('bb');}catch(e){store=null;}
  document.querySelectorAll('.todo input[type=checkbox]').forEach(function(b){
    var key='bb-'+b.id;
    try{if(store&&store.getItem(key)==='1')b.checked=true;}catch(e){}
    b.addEventListener('change',function(){try{if(store){b.checked?store.setItem(key,'1'):store.removeItem(key);}}catch(e){}});
  });
  /* Open the section a link points to */
  function openHash(){var id=decodeURIComponent(location.hash.slice(1));if(!id)return;var el=document.getElementById(id);if(!el)return;
    for(var n=el;n;n=n.parentElement){if(n.tagName==='DETAILS')n.open=true;}
    setTimeout(function(){el.scrollIntoView({block:'start'});},0);}
  openHash(); window.addEventListener('hashchange',openHash);
  /* Catch-Up List: mark the one job to do next */
  function markNext(){var done=false;document.querySelectorAll('.catchup > li').forEach(function(li){
    var b=li.querySelector('input[type=checkbox]');li.classList.remove('next');
    if(!done&&b&&!b.checked){li.classList.add('next');done=true;}});}
  markNext(); document.addEventListener('change',function(e){if(e.target.closest&&e.target.closest('.catchup'))markNext();});
})();
