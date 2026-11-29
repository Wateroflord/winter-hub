"""Сайт Winter: собирает docs/index.html из site/template.html, site/icons.json и catalog.json.

Запуск из корня репозитория: python site/build.py
Новости на сайте подтягиваются сами при открытии страницы (raw catalog.json с GitHub);
вшитый при сборке каталог — запасной вариант без сети.
"""
import json, os, re

root = os.path.dirname(os.path.dirname(os.path.abspath(__file__)))
site = os.path.join(root, 'site')
t = open(os.path.join(site, 'template.html'), encoding='utf-8').read()
ic = json.load(open(os.path.join(site, 'icons.json'), encoding='utf-8'))
c = json.load(open(os.path.join(root, 'catalog.json'), encoding='utf-8'))
slim = {'hubNews': c.get('hubNews', [])[:30],
        'apps': [{'id': a['id'], 'name': a['name'], 'icon': a.get('icon', ''), 'news': a.get('news', [])[:6]} for a in c['apps']]}
t = t.replace('{{icons_json}}', json.dumps(ic))
t = t.replace('{{catalog_json}}', json.dumps(slim, ensure_ascii=False).replace('</', '<\\/'))
t = re.sub(r'\{\{icon:(\w+)\}\}', lambda m: ic[m.group(1)], t)
open(os.path.join(root, 'docs', 'index.html'), 'w', encoding='utf-8').write(t)
print('docs/index.html', len(t))
