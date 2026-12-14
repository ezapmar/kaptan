// Static check of the venue data. Usage: node tools/check_data.mjs (run after build.py, before deploy)
import {readFileSync as read, existsSync as has} from 'node:fs';
const root = new URL('..', import.meta.url), f = p => new URL(p, root), src = p => has(f('src/' + p)) ? read(f('src/' + p), 'utf8') : '';
const {D, U} = new Function(src('data.js') + '\n' + src('yeni.js') + '\n' + src('sokak.js') + '\nreturn {D, U}')();
const errors = [], bad = (d, m) => errors.push(`${d.id}: ${m}`), all = [...D, ...U];
for (const d of all) {
  // d.s drives the lamp colour. On 14 Dec 2026 the photo list was stored in d.s and every closed place looked open.
  if (d.s !== undefined && !['acik', 'yok', 'belirsiz'].includes(d.s)) bad(d, `d.s must be acik, yok or belirsiz, not ${typeof d.s}`);
  if (D.includes(d) && !d.s) bad(d, 'no status');
  if (!d.v?.length || !d.n || d.p?.length !== 2) bad(d, 'name, verse or coordinates missing');
  if (d.f && !has(f(`site/foto/${d.f[0]}.jpg`))) bad(d, `photo missing: ${d.f[0]}`);
  for (const [n, caption, credit, page] of d.sokak || []) {
    if (!has(f(`site/foto/sokak-${n}.jpg`))) bad(d, `photo missing: sokak-${n}`);
    if (!caption || !credit || !page?.startsWith('https://')) bad(d, `credit incomplete: ${n}`);
  }
}
if (new Set(all.map(d => d.id)).size !== all.length) errors.push('duplicate id');
const html = read(f('site/index.html'), 'utf8');
if ([8211, 8212].some(c => html.includes(String.fromCharCode(c)))) errors.push('en or em dash in site/index.html');
if (['DATA', 'YENI', 'SOKAK', 'GEO'].some(k => html.includes(`/*${k}*/`))) errors.push('unfilled placeholder in site/index.html');
console.log(`${D.length} Paris, ${U.length} far, closed: ${D.filter(d => d.s === 'yok').map(d => d.id).join(' ')}`);
if (errors.length) { console.error(errors.join('\n')); process.exit(1); }
console.log('ok');
