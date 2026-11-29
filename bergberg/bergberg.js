/* Berg Berg Photography Marketing Plan: This Week card, message pop-outs, copy buttons, remembered checkboxes. */
(function(){
  /* Job text: the tab reference itself becomes the link, named for where it goes */
  var TABNAME={'index.html':'Start','venues.html':'Venues','planners.html':'Planners','seo.html':'SEO','blog.html':'Blog','instagram.html':'Instagram','calendar.html':'Calendar','pricing.html':'Pricing','competitors.html':'Competitors','clients.html':'Clients'};
  var F2={start:'index.html',venues:'venues.html',planners:'planners.html',seo:'seo.html',blog:'blog.html',instagram:'instagram.html',calendar:'calendar.html',pricing:'pricing.html',competitors:'competitors.html',clients:'clients.html'};
  function jobText(text,fallback){
    var t=esc(text),re=/(Start|Venues|Planners|SEO|Blog|Instagram|Calendar|Pricing|Competitors|Clients) tab(?:, “?([^”),]+)”?)?/;
    var m=String(text).match(re);
    if(m){var mt=esc(m[0]);t=t.replace(mt,'<a href="'+helpLink(text,fallback)+'">'+mt+'</a>');}
    var A=window.BB_ANCHORS||{},AL={'its-been-a-while':'venues.html#the-its-been-a-while-email'};
    t=t.replace(/“([^”<]{3,80})”/g,function(all,x){var sl=slug(x);if(AL[sl])return '“<a href="'+AL[sl]+'">'+x+'</a>”';var hit=[];for(var f in A){if(A[f].indexOf(sl)>-1)hit.push(f);}return hit.length===1?'“<a href="'+hit[0]+'#'+sl+'">'+x+'</a>”':all;});
    if(!m)t=t.replace(/(Start|Venues|Planners|SEO|Blog|Instagram|Calendar|Pricing|Competitors|Clients) (page|tab)\b/,function(all,n,w){return '<a href="'+F2[n.toLowerCase()]+'">'+all+'</a>';});
    var EXT=[['Google Business Profile','https://business.google.com/'],['Google Search Console','https://search.google.com/search-console'],['Bing Webmaster Tools','https://www.bing.com/webmasters'],['Bing Places','https://www.bingplaces.com/'],['Visit Golden','https://www.visitgolden.com/'],['The Knot','https://www.weddingpro.com/login'],['Zola','https://www.zola.com/account/login'],['WPJA','https://www.wpja.com/user/login'],['Squarespace','https://login.squarespace.com/'],['ShootProof','https://studio.shootproof.com/'],['Calendly','https://calendly.com/'],['Yelp','https://biz.yelp.com/'],['Gmail Drafts','https://mail.google.com/mail/u/0/#drafts']];
    var parts=t.split(/(<a\b[^>]*>.*?<\/a>)/);
    for(var i=0;i<parts.length;i+=2){EXT.forEach(function(e){var re=new RegExp('(^|[^\\w/>])('+e[0].replace(/[.*+?^${}()|[\]\\]/g,'\\$&')+')(?![\\w<])');parts[i]=parts[i].replace(re,'$1<a href="'+e[1]+'">$2</a>');});}
    t=parts.join('');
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
    var top=0;(w.also||[]).forEach(function(a){var lm=a.text.match(/^(Monday|Tuesday|Wednesday|Thursday|Friday): ([A-Z][A-Za-z ]{1,20}): /);var dm=a.text.match(/^(Monday|Tuesday|Wednesday|Thursday|Friday): Catch-up/);if(lm){var row=[lm[1],lm[2],a.text.slice(lm[0].length),'calendar.html',a.key||'',a.fill||'',''];if(lm[1]==='Monday'){items.splice(C.length+top,0,row);top++;}else{items.push(row);}}else if(dm){items.push([dm[1],'Blog and Instagram',a.text.replace(/^\w+:\s*/,''),'blog.html',a.key||'',a.fill||'','']);}else if(/^Monday:/.test(a.text)){items.splice(C.length+top,0,['Monday','First',a.text.replace(/^Monday:\s*/,''),'calendar.html',a.key||'',a.fill||'','']);top++;}else{items.push(['This week','Also',a.text,'calendar.html',a.key||'',a.fill||'','']);}});
    var html=after?'<p>The six-month calendar is finished. Start again from the top of the <a href="calendar.html">Calendar tab</a>.</p>':
      '<p class="small">'+(before?'Starting Monday ':'Week of ')+esc(w.label)+'.</p>';
    /* Six-hour days: every weekday is laid out as time blocks, most important first */
    var MIN={'Drafts':15,'First':15,'Carried over':30,'Planner':15,'Facebook':15,'Venue':30,'Couples':60,'Instagram':30};
    var WEBL={'Website hour':1,'Blog post':1,'Fix old posts':1,'Blog and Instagram':1};
    function row(id,label,text,href,mins,extra){return '<li><label><input type="checkbox" id="'+id+'"><span><strong>'+label+':</strong> '+text+'</span></label>'+(extra||'')+'</li>';}
    function jobRow(it,n,mins){var id=it[1]==='Carried over'?'c-'+(window.BB_CARRY.updated||'')+'-'+n:'w'+w.start+'-'+n;return row(id,it[1],jobText(it[2],it[3]),it[3],mins,it[4]?popHTML(it[4],it[5],it[6]):'');}
    function clock(m){var h=Math.floor(m/60),mm=m%60,ap=h>=12?'pm':'am',hh=h>12?h-12:h;return hh+':'+(mm<10?'0':'')+mm+' '+ap;}
    var byDay={},anyDay=[];
    items.forEach(function(it,n){var g=it[0];if(g==='First')g='Monday';if(g==='This week'){anyDay.push([it,n]);return;}(byDay[g]=byDay[g]||[]).push([it,n]);});
    var dn=['Sunday','Monday','Tuesday','Wednesday','Thursday','Friday','Saturday'][today.getDay()],realDn=before?'':dn;
    if(before||dn==='Saturday'||dn==='Sunday')dn='Monday';
    var EDIT={'2026-11-30':1,'2026-12-01':1,'2026-12-02':1};
    WD.forEach(function(day,di){
      var jobs=byDay[day]||[],t=9*60,out='',d='d'+w.start+'-'+day+'-';
      var dd=new Date(w.start+'T00:00:00');dd.setDate(dd.getDate()+di);var iso=dd.getFullYear()+'-'+('0'+(dd.getMonth()+1)).slice(-2)+'-'+('0'+dd.getDate()).slice(-2),ed=!!EDIT[iso],WM=ed?90:120;
      var email=[],web=[],ig=[],other=[];
      jobs.forEach(function(j){var L=j[0][1];if(WEBL[L])web.push(j);else if(L==='Instagram')ig.push(j);else if(L==='Venue'&&/Catch-Up List/.test(j[0][2])){}else if(L==='Couples')other.push(j);else email.push(j);});
      function block(title,mins,rows){out+='<h4 class="blk">'+clock(t)+' to '+clock(t+mins)+' · '+title+'</h4><ul class="todo">'+rows+'</ul>';t+=mins;}
      block('Start',15,row(d+'start','Start','Read today’s list. Check email for new inquiries and answer each one now (<a href="clients.html#answer-fast">Clients tab, Answer Fast</a>).','',15));
      var hasD=email.some(function(j){return j[0][1]==='Drafts';});
      var em=hasD?'':row(d+'drafts','Drafts','Open your <a href="https://mail.google.com/mail/u/0/#drafts">Gmail Drafts</a> and send any that are ready.','',15),emM=hasD?0:15;
      email.forEach(function(j){var m=MIN[j[0][1]]||30;emM+=m;em+=jobRow(j[0],j[1],m);});
      block('Email and quick jobs',45,em);
      function brk(){out+='<p class="small blk">'+clock(t)+' to '+clock(t+15)+' · Break. Stand up, get water, no phone scrolling.</p>';t+=15;}
      brk();
      if(ed)block('Editing',180,row(d+'edit','Editing','Edit the photo shoot from Saturday 28 November. Phone away, one gallery at a time, until the block ends.','',180));
      var wr='';
      if(web.length){web.sort(function(x,y){return (x[0][1]==='Website hour')-(y[0][1]==='Website hour');});web.forEach(function(j,k){wr+=jobRow(j[0],j[1],k===0?(web.length>1?WM-45:WM):45);});}
      else wr=row(d+'web','Website','Blogs first: post the next wedding on the <a href="blog.html#what-to-write-first">Blog tab</a>. Then the website prompt on this page.','',WM);
      if(!ed){block('Website and blog',WM,wr);}
      out+='<p class="small blk">'+clock(t)+' to '+clock(t+60)+' · Lunch. Step away from the screen.</p>';t+=60;
      if(ed){block('Website and blog',WM,wr);brk();}
      var ir='';if(ig.length)ig.forEach(function(j){ir+=jobRow(j[0],j[1],30);});else ir=row(d+'ig','Instagram','Post one photo or story from a recent wedding and tag the venue. Answer comments and messages.','',30);
      block('Instagram',30,ir);
      var used=(t-9*60)-60-(ed?30:15), fill=Math.max(0,390-used), orow='';
      other.forEach(function(j){orow+=jobRow(j[0],j[1],60);});
      orow+=row(d+'catch','Catch-Up List','The one-time jobs on the <a href="#catch-up-list">Catch-Up List</a> on this page. Do the one marked Next, check it off, and start the next one until 5:00.','',fill);
      if(fill>0){if(!ed&&t<15*60&&t+fill>15*60){var f1=15*60-t;block('Catch-Up List jobs',f1,orow);brk();block('Catch-Up List jobs, continued',fill-f1,'<li class="small">Keep going on the Catch-Up List until 5:00.</li>');}else block('Catch-Up List jobs',fill,orow);}
      var open=day===dn?' open':'';
      html+='<details class="week day"'+open+'><summary>'+day+(day===realDn?' <span class="nowtag">Today</span>':'')+' <span class="small">· '+(ed?'6½ hours with 3 of editing':'6½ hours')+', 9 am to '+clock(t)+'</span></summary><div class="wbody">'+out+'</div></details>';
    });
    if(anyDay.length){var ar='';anyDay.forEach(function(j){ar+=jobRow(j[0],j[1],30);});html+='<details class="week day"><summary>Any day this week <span class="small">· fit these into the Catch-Up block</span></summary><div class="wbody"><ul class="todo">'+ar+'</ul></div></details>';}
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
