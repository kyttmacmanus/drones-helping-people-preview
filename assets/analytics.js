// Generated project-scoped analytics loader; the site tag is public.
(() => {
  'use strict';
  const settings = {"hostname":"kyttmacmanus.github.io","prefix":"/drones-helping-people-preview/","tag":"007b6c670f084ff98899a883aaeab84b","pages":["communities.html","evidence.html","explore.html","index.html","learning.html","teaching.html"]};
  const query = new URLSearchParams(location.search);
  const relative = location.pathname.startsWith(settings.prefix) ? location.pathname.slice(settings.prefix.length) : null;
  if (location.protocol !== 'https:' || location.hostname !== settings.hostname || relative === null) return;
  if (!settings.pages.includes(relative || 'index.html')) return;
  if (navigator.webdriver || navigator.doNotTrack === '1' || window.doNotTrack === '1' || navigator.globalPrivacyControl === true || query.get('analytics') === 'off') return;
  if (document.getElementById('dhp-cloudflare-beacon')) return;
  const beacon = document.createElement('script');
  beacon.id = 'dhp-cloudflare-beacon';
  beacon.type = 'module';
  beacon.src = 'https://static.cloudflareinsights.com/beacon.min.js';
  beacon.referrerPolicy = 'origin';
  beacon.setAttribute('data-cf-beacon', JSON.stringify({token: settings.tag, spa: false}));
  document.head.append(beacon);
})();
