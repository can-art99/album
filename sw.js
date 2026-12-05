const C='album-v21',IMG='album-img-v1';
const FILES=['./','./index.html','./manifest.webmanifest','./icon-192.png?v=2','./icon-512.png?v=2','./apple-touch-icon.png?v=2'];
self.addEventListener('install',e=>{e.waitUntil(caches.open(C).then(c=>c.addAll(FILES)).then(()=>self.skipWaiting()))});
self.addEventListener('activate',e=>{e.waitUntil(caches.keys().then(k=>Promise.all(k.filter(x=>x!==C&&x!==IMG).map(x=>caches.delete(x)))).then(()=>self.clients.claim()))});
const put=(name,r,res)=>{const cp=res.clone();caches.open(name).then(c=>c.put(r,cp));return res};
self.addEventListener('fetch',e=>{
  const r=e.request;if(r.method!=='GET')return;
  const u=new URL(r.url);
  if(u.host.endsWith('supabase.co')||u.pathname.endsWith('/api.php'))return;
  if(u.origin===location.origin){e.respondWith(fetch(r).then(res=>put(C,r,res)).catch(()=>caches.match(r).then(m=>m||caches.match('./index.html'))))}
  else if(r.destination==='image'||u.host.includes('fonts.g')){e.respondWith(caches.match(r).then(m=>(m&&!(r.mode==='cors'&&m.type==='opaque'))?m:fetch(r).then(res=>put(u.host.includes('fonts.g')?C:IMG,r,res))))}
});
