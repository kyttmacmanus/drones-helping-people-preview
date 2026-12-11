"""Public analytics contract shared by the build and deployment checks.

The site token is a public Cloudflare Web Analytics identifier. Account API
credentials are never accepted or needed by this module.
"""
import json
import re
from urllib.parse import urlsplit

SCRIPT_URL = 'https://static.cloudflareinsights.com/beacon.min.js'
COLLECT_URL = 'https://cloudflareinsights.com/cdn-cgi/rum'
ASSET = 'assets/analytics.js'
PAGES = {'index.html', 'teaching.html', 'communities.html', 'explore.html', 'learning.html', 'evidence.html'}
HOST = 'kyttmacmanus.github.io'
PREFIX = '/drones-helping-people-preview/'
FIELDS = {'provider', 'enabled', 'site_token', 'hostname', 'path_prefix'}
DEFAULT = dict(provider='cloudflare', enabled=False, site_token=None, hostname=HOST, path_prefix=PREFIX)


def config(policy):
    value = policy.get('analytics', DEFAULT)
    if set(value) != FIELDS or value['provider'] != 'cloudflare' or type(value['enabled']) is not bool:
        raise ValueError('Invalid analytics configuration')
    if value['hostname'] != HOST or value['path_prefix'] != PREFIX:
        raise ValueError('Analytics must stay scoped to the current published project')
    token = value['site_token']
    if token is not None and not (isinstance(token, str) and re.fullmatch(r'[a-f0-9]{32}', token)):
        raise ValueError('Expected a public Web Analytics site token, not an account credential')
    if value['enabled'] and not token:
        raise ValueError('Enabled analytics requires the actual public site token')
    return dict(value)


def render(value):
    value = config({'analytics': value})
    if not value['enabled']:
        return '// Cloudflare Web Analytics is disabled until a site token is configured.\n'
    public = {'hostname': value['hostname'], 'prefix': value['path_prefix'], 'tag': value['site_token'], 'pages': sorted(PAGES)}
    return '''// Generated project-scoped analytics loader; the site tag is public.
(() => {
  'use strict';
  const settings = __CONFIG__;
  const query = new URLSearchParams(location.search);
  const relative = location.pathname.startsWith(settings.prefix) ? location.pathname.slice(settings.prefix.length) : null;
  if (location.protocol !== 'https:' || location.hostname !== settings.hostname || relative === null) return;
  if (!settings.pages.includes(relative || 'index.html')) return;
  if (navigator.webdriver || navigator.doNotTrack === '1' || window.doNotTrack === '1' || navigator.globalPrivacyControl === true || query.get('analytics') === 'off') return;
  if (document.getElementById('dhp-cloudflare-beacon')) return;
  const beacon = document.createElement('script');
  beacon.id = 'dhp-cloudflare-beacon';
  beacon.type = 'module';
  beacon.src = '__SCRIPT__';
  beacon.referrerPolicy = 'origin';
  beacon.setAttribute('data-cf-beacon', JSON.stringify({token: settings.tag, spa: false}));
  document.head.append(beacon);
})();
'''.replace('__CONFIG__', json.dumps(public, ensure_ascii=True, separators=(',', ':'))).replace('__SCRIPT__', SCRIPT_URL)


def runtime_urls(relative, policy):
    value = config(policy)
    return {SCRIPT_URL} if relative == ASSET and value['enabled'] else set()


def analytics_request(url):
    return url in {SCRIPT_URL, COLLECT_URL}
