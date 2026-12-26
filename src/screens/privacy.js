// Privacy in plain words: three promises first, then where things are and who sees what.
import { h, fmtDate } from '../util.js';
import { t, lang } from '../i18n.js';
import { topbar, btn } from '../ui.js';
import { go } from '../nav.js';
import { BRAND } from '../brand.js';

const UPDATED = Date.UTC(2026, 11, 26, 12);

export default function privacy() {
  const emoji = (e) => h('span.pv-ic', { 'aria-hidden': 'true' }, e);
  const promise = (e, k) => h('li', emoji(e), h('div', h('b', t(k)), h('span', t(k + 'd'))));
  const part = (e, title, ...text) => h('div.pv-part', emoji(e), h('div', h('h3', t(title)), ...text.map((k) => h('p', t(k)))));
  return {
    node: h('div.screen.privacy', topbar(t('priv.t'), { back: () => (history.length > 1 ? history.back() : go('#/')) }),
      h('p.pv-lead', t('priv.lead')),
      h('section.paper', h('ul.pv-promise', promise('🤝', 'priv.1'), promise('🧠', 'priv.2'), promise('🤫', 'priv.3'))),
      h('section.paper.pv-parts',
        part('☁️', 'priv.h.where', 'priv.where'),
        part('🔑', 'priv.h.login', 'safe.1'),
        part('🔗', 'priv.h.who', 'safe.4', 'priv.link'),
        part('✨', 'priv.h.ai', 'priv.ai'),
        part('🗑️', 'priv.h.del', 'safe.6')),
      h('p.sub.small.center', t('priv.date', { d: fmtDate(UPDATED, lang()) }), ' · ', h('a', { href: BRAND.repo, target: '_blank', rel: 'noopener' }, 'GitHub')),
      btn(t('home'), () => go('#/'), 'link')),
    title: t('priv.t'),
  };
}
