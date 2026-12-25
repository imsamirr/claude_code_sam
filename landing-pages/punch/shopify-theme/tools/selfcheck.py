#!/usr/bin/env python3
"""Static checks for the Punch Artist Shop theme. Run from anywhere: python3 tools/selfcheck.py

1. every {% schema %} is valid JSON, name <= 25 characters, at most one product setting, unique setting ids
2. Liquid block tags are balanced (also inside {% liquid %} blocks)
3. every {% section %} / {% render %} target exists
4. templates/*.json: section types exist, setting ids and block types exist in that section's schema, layout exists
5. node --check assets/punch.js
6. no leftovers of the previous build (old palette, fonts, removed features)
"""
import glob, json, os, re, subprocess, sys

THEME = os.path.dirname(os.path.dirname(os.path.abspath(__file__)))
errors = []
BLOCKS = {'if': 'endif', 'unless': 'endunless', 'for': 'endfor', 'case': 'endcase', 'capture': 'endcapture',
          'form': 'endform', 'paginate': 'endpaginate', 'comment': 'endcomment', 'style': 'endstyle',
          'schema': 'endschema', 'javascript': 'endjavascript', 'stylesheet': 'endstylesheet', 'raw': 'endraw'}
ENDS = {v: k for k, v in BLOCKS.items()}


def err(msg):
    errors.append(msg)


def rel(path):
    return os.path.relpath(path, THEME)


def tags(src):
    """Yield (tag name, line number) for every Liquid tag, expanding {% liquid %} blocks line by line."""
    src = re.sub(r'{%-?\s*schema\s*-?%}.*?{%-?\s*endschema\s*-?%}', lambda m: '\n' * m.group(0).count('\n'), src, flags=re.S)
    src = re.sub(r'{%-?\s*comment\s*-?%}.*?{%-?\s*endcomment\s*-?%}', lambda m: '\n' * m.group(0).count('\n'), src, flags=re.S)
    for m in re.finditer(r'{%-?\s*(.*?)\s*-?%}', src, re.S):
        line = src.count('\n', 0, m.start()) + 1
        body = m.group(1)
        name = body.split(None, 1)[0] if body else ''
        if name == 'liquid':
            for i, l in enumerate(body.split('\n')[1:], 1):
                l = l.strip()
                if l:
                    yield l.split(None, 1)[0], line + i
        else:
            yield name, line


def check_balance(path, src):
    stack = []
    for name, line in tags(src):
        if name in BLOCKS:
            stack.append((name, line))
        elif name in ENDS:
            if not stack or stack[-1][0] != ENDS[name]:
                err(f'{rel(path)}:{line}: {name} without matching {ENDS[name]}' + (f' (open: {stack[-1][0]} from line {stack[-1][1]})' if stack else ''))
                return
            stack.pop()
    for name, line in stack:
        err(f'{rel(path)}:{line}: {name} is never closed')
    if src.count('{{') != src.count('}}'):
        err(f'{rel(path)}: unbalanced {{{{ }}}} ({src.count("{{")} vs {src.count("}}")})')


def load_schemas():
    schemas = {}
    for path in sorted(glob.glob(os.path.join(THEME, 'sections', '*.liquid'))):
        src = open(path, encoding='utf-8').read()
        name = os.path.basename(path)[:-7]
        found = re.findall(r'{%-?\s*schema\s*-?%}(.*?){%-?\s*endschema\s*-?%}', src, re.S)
        if len(found) != 1:
            err(f'{rel(path)}: expected exactly one schema, found {len(found)}')
            continue
        try:
            schema = json.loads(found[0])
        except json.JSONDecodeError as e:
            err(f'{rel(path)}: schema is not valid JSON: {e}')
            continue
        schemas[name] = schema
        if len(schema.get('name', '')) > 25 or not schema.get('name'):
            err(f'{rel(path)}: schema name must be 1-25 characters: {schema.get("name")!r}')
        ids = [s['id'] for s in schema.get('settings', []) if 'id' in s]
        for dup in {i for i in ids if ids.count(i) > 1}:
            err(f'{rel(path)}: duplicate setting id {dup}')
        if sum(1 for s in schema.get('settings', []) if s.get('type') == 'product') > 1:
            err(f'{rel(path)}: more than one product setting')
        for s in schema.get('settings', []) + [x for b in schema.get('blocks', []) for x in b.get('settings', [])]:
            if 'default' in s and s['default'] == '':
                err(f'{rel(path)}: setting {s.get("id")} has an empty default')
            if s.get('type') in ('image_picker', 'video', 'collection', 'product') and 'default' in s:
                err(f'{rel(path)}: setting {s.get("id")} ({s["type"]}) cannot have a default')
            if s.get('type') == 'richtext' and 'default' in s and not s['default'].startswith('<'):
                err(f'{rel(path)}: richtext default of {s.get("id")} must be wrapped in a tag')
        # every setting referenced in the markup exists
        body = src[:src.find('{% schema %}')]
        for sid in set(re.findall(r'section\.settings\.([a-z0-9_]+)', body)):
            if sid not in ids:
                err(f'{rel(path)}: uses section.settings.{sid}, which is not in the schema')
        block_ids = {x['id'] for b in schema.get('blocks', []) for x in b.get('settings', []) if 'id' in x}
        for sid in set(re.findall(r'block\.settings\.([a-z0-9_]+)', body)):
            if sid not in block_ids:
                err(f'{rel(path)}: uses block.settings.{sid}, which is not in any block schema')
    return schemas


def check_targets():
    for path in glob.glob(os.path.join(THEME, '*', '*.liquid')):
        src = open(path, encoding='utf-8').read()
        check_balance(path, src)
        for name in re.findall(r"{%-?\s*section\s+'([^']+)'", src):
            if not os.path.exists(os.path.join(THEME, 'sections', name + '.liquid')):
                err(f'{rel(path)}: section {name} does not exist')
        for name in re.findall(r"{%-?\s*(?:render|include)\s+'([^']+)'", src):
            if not os.path.exists(os.path.join(THEME, 'snippets', name + '.liquid')):
                err(f'{rel(path)}: snippet {name} does not exist')
        for name in re.findall(r"'([^']+)'\s*\|\s*asset_url", src):
            if not os.path.exists(os.path.join(THEME, 'assets', name)):
                print(f'note: {rel(path)} references asset {name}, which is not in assets/ yet')


def check_templates(schemas):
    for path in sorted(glob.glob(os.path.join(THEME, 'templates', '*.json'))):
        try:
            tpl = json.load(open(path, encoding='utf-8'))
        except json.JSONDecodeError as e:
            err(f'{rel(path)}: not valid JSON: {e}')
            continue
        layout = tpl.get('layout')
        if layout != 'punch':
            err(f'{rel(path)}: layout is {layout!r}, expected "punch"')
        elif not os.path.exists(os.path.join(THEME, 'layout', layout + '.liquid')):
            err(f'{rel(path)}: layout file {layout}.liquid does not exist')
        if sorted(tpl.get('order', [])) != sorted(tpl.get('sections', {})):
            err(f'{rel(path)}: order does not list exactly the sections')
        for key, sec in tpl.get('sections', {}).items():
            schema = schemas.get(sec.get('type'))
            if schema is None:
                err(f'{rel(path)}: section {key} has unknown type {sec.get("type")}')
                continue
            settings = {s['id']: s for s in schema.get('settings', []) if 'id' in s}
            for sid, val in sec.get('settings', {}).items():
                if sid not in settings:
                    err(f'{rel(path)}: {key}.{sid} is not a setting of {sec["type"]}')
                elif settings[sid]['type'] == 'select' and val not in [o['value'] for o in settings[sid]['options']]:
                    err(f'{rel(path)}: {key}.{sid} = {val!r} is not an option')
                elif settings[sid]['type'] == 'richtext' and val and not val.startswith('<'):
                    err(f'{rel(path)}: {key}.{sid} is richtext but not wrapped in a tag')
            btypes = {b['type']: b for b in schema.get('blocks', [])}
            if sorted(sec.get('block_order', [])) != sorted(sec.get('blocks', {})):
                err(f'{rel(path)}: {key}.block_order does not list exactly the blocks')
            counts = {}
            for bkey, blk in sec.get('blocks', {}).items():
                b = btypes.get(blk.get('type'))
                if b is None:
                    err(f'{rel(path)}: {key}.{bkey} has unknown block type {blk.get("type")}')
                    continue
                counts[blk['type']] = counts.get(blk['type'], 0) + 1
                bset = {s['id']: s for s in b.get('settings', []) if 'id' in s}
                for sid, val in blk.get('settings', {}).items():
                    if sid not in bset:
                        err(f'{rel(path)}: {key}.{bkey}.{sid} is not a setting of block {blk["type"]}')
                    elif bset[sid]['type'] == 'select' and val not in [o['value'] for o in bset[sid]['options']]:
                        err(f'{rel(path)}: {key}.{bkey}.{sid} = {val!r} is not an option')
                    elif bset[sid]['type'] == 'richtext' and val and not val.startswith('<'):
                        err(f'{rel(path)}: {key}.{bkey}.{sid} is richtext but not wrapped in a tag')
            for btype, n in counts.items():
                if btypes[btype].get('limit') and n > btypes[btype]['limit']:
                    err(f'{rel(path)}: {key} has {n} {btype} blocks (limit {btypes[btype]["limit"]})')


def check_js():
    r = subprocess.run(['node', '--check', os.path.join(THEME, 'assets', 'punch.js')], capture_output=True, text=True)
    if r.returncode:
        err('assets/punch.js: ' + r.stderr.strip())


def check_leftovers():
    old = r'#022B49|#FCFBF9|#0b1622|Tinos|Shantell|Inter:wght|linear-gradient|radial-gradient|box-shadow|#000\b|#000000|\bblack\b|camera|retra|kaching|strap|bundle|syncRewards|_reward|data-rewards|is-gift|c-gift|swatch'
    for path in glob.glob(os.path.join(THEME, '*', '*')):
        if os.path.basename(path) in ('selfcheck.py',) or not os.path.isfile(path) or path.endswith(('.png', '.jpg', '.html')):
            continue
        for n, line in enumerate(open(path, encoding='utf-8', errors='replace'), 1):
            m = re.search(old, line, re.I)
            if m:
                err(f'{rel(path)}:{n}: leftover {m.group(0)!r}')


if __name__ == '__main__':
    schemas = load_schemas()
    check_targets()
    check_templates(schemas)
    check_js()
    check_leftovers()
    for e in errors:
        print('ERROR', e)
    print(f'{len(schemas)} sections, {len(glob.glob(os.path.join(THEME, "templates", "*.json")))} templates checked: ' + ('OK' if not errors else f'{len(errors)} error(s)'))
    sys.exit(1 if errors else 0)
