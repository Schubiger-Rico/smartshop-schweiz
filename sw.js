var C='sebu-v3',F=['./','./index.html','./manifest.json','./icon-180.png','./fonts/fonts.css','./fonts/atkinson-400-latin.woff2','./fonts/atkinson-700-latin.woff2','./fonts/quicksand-latin.woff2','./fonts/baloo2-latin.woff2'];
self.addEventListener('install',function(e){e.waitUntil(caches.open(C).then(function(c){return c.addAll(F)}).then(function(){return self.skipWaiting()}))});
self.addEventListener('activate',function(e){e.waitUntil(caches.keys().then(function(k){return Promise.all(k.filter(function(x){return x!==C}).map(function(x){return caches.delete(x)}))}).then(function(){return self.clients.claim()}))});
self.addEventListener('fetch',function(e){var r=e.request,u=new URL(r.url);if(r.method!=='GET')return;
 /* Schriften ändern sich nie: zuerst aus dem Speicher */
 if(u.origin===location.origin&&/\/fonts\/[^\/]+\.woff2$/.test(u.pathname)){e.respondWith(caches.match(r).then(function(m){return m||fetch(r).then(function(x){if(x.ok){var y=x.clone();caches.open(C).then(function(c){c.put(r,y)})}return x})}));return}
 if(u.origin===location.origin){/* eigene Dateien immer frisch beim Server nachfragen (still, ohne Internet aus dem Speicher) */
  var q=u.origin===location.origin?fetch(r.url,{cache:'no-cache',credentials:'same-origin'}):fetch(r);
  e.respondWith(q.then(function(x){var y=x.clone();caches.open(C).then(function(c){c.put(r,y)});return x}).catch(function(){return caches.match(r).then(function(m){return m||caches.match('./index.html')})}))}});
