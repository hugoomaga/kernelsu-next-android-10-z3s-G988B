import sys, re, pathlib

root = pathlib.Path(sys.argv[1])
pattern = re.compile(r'(service tz_service [^\n]*\n(?:[ \t]+[^\n]*\n)*)')

found = False
for p in root.rglob('*.rc'):
    s = p.read_text(errors='surrogateescape')
    if 'service tz_service' not in s:
        continue
    found = True

    def add_disabled(m):
        block = m.group(1)
        if re.search(r'\n[ \t]+disabled\b', block):
            return block
        lines = block.split('\n')
        lines.insert(1, '    disabled')
        return '\n'.join(lines)

    s2 = pattern.sub(add_disabled, s)
    p.write_text(s2, errors='surrogateescape')
    print('ditambal:', p)
    for l in s2.split('\n'):
        if 'tz_service' in l or l.strip() == 'disabled':
            print('  ', l)

if not found:
    print('TIDAK KETEMU definisi tz_service di file .rc manapun:')
    for p in root.rglob('*.rc'):
        print(' -', p)
    sys.exit(1)
