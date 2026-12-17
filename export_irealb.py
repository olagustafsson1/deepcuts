#!/usr/bin/env python3
"""Export deepcuts chord charts to iReal Pro (irealb://) format.

Reads charts from linted/, converts each song to an iRealPro playlist
HTML file in irealb/. Nashville-number charts are resolved to letter
chords in the key given in KEYS below; letter charts pass through.

Per-song warnings are written to irealb/review.txt for human review.
"""

import re
import sys
import html as htmllib
from pathlib import Path
from urllib.parse import quote

sys.path.insert(0, str(Path(__file__).parent))
from lint_chart import extract_bars  # noqa: E402

OUT_DIR = Path(__file__).parent / 'irealb'
PLAYLIST_NAME = 'Deep Cuts'

# ---------------------------------------------------------------------------
# Per-song key/mode.  Mode: 'maj' (ionian), 'min' (aeolian), 'dor', 'mix'.
# Keys marked REVIEW are uncertain; see irealb/review.txt.
# ---------------------------------------------------------------------------
KEYS = {
    '1999-118-numbers':                    ('F', 'maj', 'REVIEW: key guessed'),
    'a-long-walk-73-numbers':              ('Am', None, ''),
    'all-night-long-109-numbers':         ('Ab', 'maj', 'REVIEW: Ab assumed'),
    'apparently-nothing-bnh-102-numbers': ('Am', None, ''),
    'ascension-96':                        ('Dm', None, ''),
    'brother-sister-75-numbers':           ('Fm', None, ''),
    'cant-help-it-100':                    ('C', 'maj', 'REVIEW: key unknown'),
    'day-dreaming-73-numbers':             ('Bb', 'maj', ''),
    'did-I-hear-you-say-you-love-me-122':  ('E', 'maj', ''),
    'do-like-you-120':                     ('Ab', 'maj', ''),
    'dream-come-true-116':                 ('Cm', None, ''),
    'dream-come-true-116-1990':            ('Cm', None, ''),
    'everyday-82-numbers':                 ('Bbm', None, ''),
    'gotta-get-up-75':                     ('Bb', 'maj', ''),
    'how-deep-is-your-love-90-numbers':    ('A', 'maj', ''),
    'hurry-up-this-way-again-75-numbers':  ('G', 'maj', ''),
    'i-cant-go-for-that-109':              ('Eb', 'maj', 'REVIEW: Eb/Cm'),
    'i-feel-for-you-121-numbers':          ('E', 'maj', ''),
    'im-every-woman-119-numbers':          ('Em', None, ''),
    'jammin-in-the-basement-139':          ('Bb', 'dor', ''),
    'lost-in-music-115':                   ('C', 'maj', ''),
    'love-never-felt-so-good-117-numbers': ('E', 'maj', ''),
    'min-man-79':                          ('C', 'maj', 'REVIEW: key unknown'),
    'my-cherie-amour-92-numbers':          ('Db', 'maj', ''),
    'old-songs-91':                        ('Ab', 'maj', 'REVIEW: Ab major vs Bb dorian'),
    'on-and-on-80':                        ('Em', None, ''),
    'rich-girl-85':                        ('E', 'maj', ''),
    'shake-100':                           ('D', 'maj', ''),
    'sing-a-song-122-numbers':             ('G', 'maj', ''),
    'sledgehammer-115':                    ('Eb', 'maj', 'REVIEW: "Eb dominant"'),
    'something-got-me-started-112':        ('Dm', None, ''),
    'space-cowboy-111':                    ('Db', 'maj', ''),
    'stay-this-way-120':                   ('Cm', None, ''),
    'stayin-alive-90':                     ('E', 'maj', ''),
    'still-a-friend-of-mine-87-numbers':   ('F#m', None, ''),
    'street-life-108-numbers':             ('Gb', 'maj', ''),
    'sweet-thing-80-numbers':              ('G', 'maj', ''),
    'talkin-loud-117':                     ('G', 'mix', ''),
    'theres-nothing-like-this-72-numbers': ('G', 'maj', ''),
    'thinking-of-you-100':                 ('Ab', 'maj', 'REVIEW: key guessed'),
    'too-soon-youre-old-71-numbers':       ('Am', None, ''),
    'vad-du-ser-ar-vad-du-far-101-numbers': ('B', 'maj', ''),
    'walk-on-by-100-numbers':              ('Am', None, ''),
    'you-are-the-universe-115':            ('F', 'maj', ''),
    'young-hearts-run-free-115':           ('F', 'maj', ''),
    'your-precious-love-68':               ('Ab', 'maj', ''),
}

SCALES = {
    'maj': [0, 2, 4, 5, 7, 9, 11],
    'min': [0, 2, 3, 5, 7, 8, 10],
    'dor': [0, 2, 3, 5, 7, 9, 10],
    'mix': [0, 2, 4, 5, 7, 9, 10],
}

PC = {'C': 0, 'D': 2, 'E': 4, 'F': 5, 'G': 7, 'A': 9, 'B': 11}
SHARPS = ['C', 'C#', 'D', 'D#', 'E', 'F', 'F#', 'G', 'G#', 'A', 'A#', 'B']
FLATS = ['C', 'Db', 'D', 'Eb', 'E', 'F', 'Gb', 'G', 'Ab', 'A', 'Bb', 'B']

# Nashville/letter quality -> iRealPro chord suffix (official token set).
QMAP = {
    '': '', 'm': '-', 'm6': '-6', 'm7': '-7', 'm9': '-9', 'm11': '-11',
    'm13': '*-13*', 'm69': '-69', 'mb5': 'h', 'm7b5': '-7b5',
    'ø': 'h', '7ø': 'h7', 'dim': 'o', 'dim7': 'o7',
    'D': '7', 'D9': '9', 'D11': '11', 'D13': '13', 'Dsus': '7sus',
    'Db9': '7b9', 'D#9': '7#9', 'D#11': '7#11', 'Db13': '7b13',
    '7': '7', '7b9': '7b9', '7#9': '7#9', '7#11': '7#11',
    '7b13': '7b13', 'b9': '7b9', '#9': '7#9', '#11': '7#11', 'b13': '7b13',
    'M': '^7', 'M7': '^7', 'M9': '^9', 'maj': '^7', 'maj7': '^7',
    'maj9': '^9', '^': '', '^7': '^7', '^9': '^9',
    'sus': 'sus', '2sus': '2', 'sus4': 'sus',
    'add9': 'add9', 'add11': '*add11*', 'add13': '*add13*',
    '6': '6', '69': '69', '9': '9', '11': '11', '13': '13',
    '9sus': '9sus', '7sus': '7sus',
}
DEGREE_RE = re.compile(r'^([b#]?)([1-7])$')


class Conv:
    def __init__(self, key_spec, mode, notes):
        m = re.match(r'^([A-G])([b#]?)(m?)$', key_spec)
        self.tonic = PC[m.group(1)] + (-1 if m.group(2) == 'b' else
                                       1 if m.group(2) == '#' else 0)
        if m.group(3) == 'm' and mode is None:
            mode = 'min'
        self.mode = mode or 'maj'
        self.minor = self.mode in ('min', 'dor')
        self.notes = notes  # 'flats' or 'sharps'

    def deg_letter(self, deg_str):
        m = DEGREE_RE.match(deg_str)
        acc, d = m.group(1), int(m.group(2))
        # plain degrees use the song mode scale; b/# modifiers are
        # semitone offsets relative to the parallel MAJOR scale
        # (e.g. b7 in C minor = Bb, not A).
        off = (SCALES['maj'] if acc else SCALES[self.mode])[d - 1]
        pc = (self.tonic + off + (-1 if acc == 'b' else 1 if acc == '#' else 0)) % 12
        names = SHARPS if self.notes == 'sharps' else FLATS
        return names[pc]


nashville_chord = re.compile(
    r'([b#]?[1-7])('
    r'm7b5|mb5|maj7|maj9|maj|M7|M9|M|m(?:6|7|9|11|13|69)?|'
    r'D(?:(?:[b#](?:5|9|11|13))+|sus|[b#]?(?:9|11|13))?|'
    r'\^7|\^9|\^|'
    r'7(?:ø|m?b5|sus|b9|#9|#11|b13)?|'
    r'ø|dim7?|add(?:9|11|13)|sus4?|'
    r'[b#]?(?:9|11|13)|6|69|'
    r')((?:/[b#]?[1-7])*)')

letter_chord = re.compile(
    r'([A-G][b#]?)('
    r'maj7|maj9|maj|M7|M9|M|m7b5|m(?:6|7|9|11|13|69)?|'
    r'\^7|\^9|\^|ø|dim7?|sus|add(?:9|11|13)?|'
    r'[b#]?(?:9|11|13)|6|69|7(?:sus|b9|#9|#11|b13)?|'
    r')((?:/[A-G][b#]?)*)')

rhythm_run = re.compile(r'([.\-]+)')
dot_run = re.compile(r'([.]+)')


def nashville_quality(q, warn):
    if q in QMAP:
        return QMAP[q]
    m = re.match(r'^D((?:[b#](?:5|9|11|13))+)$', q)
    if m:  # e.g. D#5#9 -> 7#5#9
        return '7' + m.group(1)
    warn.append(f'quality "{q}"')
    return '*' + q + '*'


def translate_chord(tok, conv, warn, last_chord):
    """Walk one whitespace token; return list of (kind, chord, beats).

    Handles compound tokens like 'F/D..G' (two chords), '%..1'
    (repeat + chord), and '4/2 5-4/2' style mixes of chords, rests.
    """
    events = []
    pos = 0
    is_letter_chart = bool(re.match(r'^[%.\-+]*[A-G]', tok))
    while pos < len(tok):
        ch = tok[pos]
        if ch == '%':
            m = dot_run.match(tok, pos + 1)
            dots = len(m.group(1)) if m else 0
            events.append(('repeat', last_chord, 1 + dots))
            pos += 1 + dots
            continue
        if ch == '-':
            m = re.match(r'^(-+)([.\-]*)', tok[pos:])
            dashes = len(m.group(1))
            dots = m.group(2).count('.') - m.group(2).count('-')
            events.append(('rest', None, dashes + max(dots, 0)))
            pos += m.end()
            continue
        if ch == '+':
            pos += 1
            continue

        if is_letter_chart:
            cm = letter_chord.match(tok, pos)
            kind = 'chord'
        else:
            cm = nashville_chord.match(tok, pos)
            kind = 'chord'
        if cm and cm.group(1):
            if is_letter_chart:
                root, q, bass = cm.group(1), cm.group(2), cm.group(3)
                chord = root + (nashville_quality(q, warn) if q else '')
                for b in bass.split('/')[1:]:
                    chord += '/' + b
            else:
                deg, q, bass = cm.group(1), cm.group(2), cm.group(3)
                chord = conv.deg_letter(deg) + nashville_quality(q or '', warn)
                for b in bass.split('/')[1:]:
                    chord += '/' + conv.deg_letter(b)
            nm = dot_run.match(tok, cm.end())
            dots = len(nm.group(1)) if nm else 0
            events.append((kind, chord, 1 + dots))
            pos = (nm.end() if nm else cm.end())
            continue
        # unrecognised fragment
        frag = tok[pos:]
        if re.match(r"^[A-Za-z#b0-9]", frag) and re.search(r"[A-G#1-7]", frag) \
                and not re.match(r"^[a-z\]]+$", frag):
            # chord-looking but unparsable -> warn, skip
            warn.append(f'unparsable "{frag}"')
        return events
    return events


def bar_lines(path):
    txt = Path(path).read_text(encoding='utf-8')
    m = re.search(r'```(?:text)?\n(.*?)(?:```|\Z)', txt, re.S)
    if not m:
        return []
    lines, out = m.group(1).splitlines(), []
    for ln in lines:
        if '[' in ln:
            out.append(ln)
    return out


def convert_chart(path, conv):
    """Return (data_string, warnings)."""
    warns = []
    bar_strs = []
    last_chord = ''
    counter = 1
    all_bars = []
    flines = bar_lines(path)
    nc_flags = []
    for ln in flines:
        n = ln.count('[')
        nc = bool(re.search(r'\((?:riff|fill|drum|hits?|break|solo)', ln))
        nc_flags.extend([nc] * n)
    for ln in flines:
        all_bars.extend(extract_bars(ln, 0, counter))
        counter = len(all_bars) + 1

    prefix = ''
    for bi, bar in enumerate(all_bars):
        if bar.is_free_text or not bar.tokens:
            continue
        if nc_flags[bi] if bi < len(nc_flags) else False:
            bar_strs.append(prefix + 'n   '); prefix = '|'
            continue
        # First token starting with digits before '[' already excluded.
        # A bar made only of dots/dashes continues the previous chord.
        if all(re.match(r'^[.\-]+$', t) for t in bar.tokens):
            if last_chord:
                cells = [last_chord, '', '', '']
                bar_strs.append(prefix + ' '.join(cells)); prefix = '|'
            continue
        # ignore pure free-text noise tokens
        toks = [t for t in bar.tokens
                if not re.match(r'^[a-zA-Z][a-zA-Z.,!\d]*$', t)
                or re.match(r'^([A-G][b#]?|[b#]?[1-7])', t)]
        nc_bar = any(re.match(r'^[+.\-]+$', t) for t in bar.tokens)
        cells = [''] * 4  # chord symbol at beat position
        beat = 0
        nrest = 0
        for tok in toks:
            for kind, chord, beats in translate_chord(tok, conv, warns, last_chord):
                if kind == 'repeat':
                    if not chord:
                        warns.append('repeat with no previous chord')
                        continue
                    if beat + beats > 4:
                        beats = 4 - beat
                    cells[beat] = chord
                    beat += beats
                    continue
                if kind == 'rest':
                    beat += beats
                    nrest += beats
                    continue
                # plain chord
                if beat >= 4:
                    warns.append(f'extra chord "{chord}" beyond 4 beats')
                    continue
                if beat + beats > 4:
                    warns.append(f'chord "{chord}" truncated at beat {beat}+{beats}')
                    beats = 4 - beat
                cells[beat] = chord
                beat += beats
                last_chord = chord
        if beat < 4 and last_chord and beat > 0 and not nrest:
            pass  # chord naturally sustains; nothing to do
        if beat < 4 and not any(cells) and not nrest:
            # bar that produced nothing
            continue
        if all(c == '' for c in cells):
            cells = ['n'] + [''] * 3
        bar_strs.append(prefix + ' '.join(cells)); prefix = '|'
    data = '[T44' + ''.join(bar_strs) + 'Z'
    return data, warns


# ---------------------------------------------------------------------------
# iRealPro URL assembly
# ---------------------------------------------------------------------------
def hussle(s):
    res = []
    while len(s) > 50:
        seg, s = s[:50], s[50:]
        if len(s) < 2:
            res.append(seg)
            continue
        res.append(seg[45:50][::-1] + seg[5:10] + seg[26:40][::-1]
                   + seg[24:26] + seg[10:24][::-1] + seg[40:45]
                   + seg[0:5][::-1])
    return ''.join(res) + s


def obfuscate(data):
    return '1r34LbKcu7' + hussle(
        data.replace('   ', 'XyQ').replace(' |', 'LZ').replace('| x', 'Kcl'))


def esc(s):
    # keep the same char set as Data::iRealPro
    return re.sub(r"([^-_.A-Za-z0-9*/'])",
                  lambda m: ''.join('%%%02X' % b
                                     for b in m.group(1).encode('utf-8')), s)


def song_uri(title, composer, style, key, tempo, data, notes_note=''):
    inner = '='.join([title, composer, '', style, key, '',
                      obfuscate(data), style, str(tempo), '0'])
    return inner


def key_field(pc_name, minor):
    return pc_name + ('-' if minor else '')


def main():
    OUT_DIR.mkdir(exist_ok=True)
    review = []
    uris = []
    chart_files = sorted(Path('linted').glob('*.md'))
    for f in chart_files:
        stem = f.stem
        if 'hellsten' in stem:
            continue
        head = f.read_text(encoding='utf-8')[:2000]

        def hget(label):
            m = re.search(label + r'\s*:\s*(.*)', head)
            return m.group(1).strip() if m else ''
        title = hget('Song title')
        composer = hget('Original artist') or hget('Performing artist')
        bpm = hget('New tempo')
        if 'no change' in bpm or not bpm:
            bpm = hget('Original tempo')
        m = re.search(r'(\d{2,3})', bpm or '')
        tempo = int(m.group(1)) if m else 100
        notes_pref = FLATS
        key_rec = KEYS.get(stem)
        if not key_rec:
            review.append(f'{stem}: SKIP - no KEYS entry')
            continue
        key_spec, mode, note = key_rec
        conv = Conv(key_spec, mode, 'flats')
        kn = conv.deg_letter('1' if not conv.minor else '1')
        # display name of tonic:
        kc = re.match(r'^([A-G][b#]?)', key_spec).group(1)
        kf = key_field(kc, conv.minor)
        data, warns = convert_chart(f, conv)
        style = ('Rock Ballad' if tempo < 85 else
                 'R&B' if tempo < 105 else 'Funk')

        uri = song_uri(title, composer, style, kf, tempo, data)
        uris.append(uri)
        review.append(f'--- {title} ({stem})')
        review.append(f'    key={kf} mode={conv.mode} style={style} tempo={tempo}')
        if note:
            review.append(f'    {note}')
        for w in warns:
            review.append(f'    WARN {w}')
        prev = ' | '.join(b.strip() or 'n' for b in data[4:].split('|'))[:110]
        review.append('    bars: ' + prev)
        if not warns and not note:
            review.append('    ok')

    # playlist: songs joined with ===, then ===name
    playlist_inner = '==='.join(uris) + '===' + PLAYLIST_NAME
    parts = []
    parts.append('<!DOCTYPE html>\n<html>\n<head>')
    parts.append('<meta http-equiv="Content-Type" content="text/html; charset=utf-8">')
    parts.append(f'<title>{htmllib.escape(PLAYLIST_NAME)}</title></head>\n<body>')
    parts.append(f'<h1>{htmllib.escape(PLAYLIST_NAME)}</h1>')
    parts.append('<p><a href="irealb://' + esc(playlist_inner) + '">(All songs)</a></p>')
    parts.append('<ol>')
    for f, u in zip([p for p in sorted(Path("linted").glob("*.md"))
                     if 'hellsten' not in p.stem and p.stem in KEYS], uris):
        parts.append('<li><a href="irealb://' + esc(u) + '">'
                     + htmllib.escape(f.stem) + '</a></li>')
    parts.append('</ol>\n</body>\n</html>')
    out = OUT_DIR / 'deepcuts.html'
    out.write_text('\n'.join(parts), encoding='utf-8')
    (OUT_DIR / 'review.txt').write_text('\n'.join(review), encoding='utf-8')
    print(f'{len(uris)} songs exported to {out}')
    flagged = sum(1 for r in review if r.startswith('---')
                  and any(x.startswith(('    WARN', '    REVIEW'))
                          for x in []))
    print('see irealb/review.txt for warnings')


if __name__ == '__main__':
    main()
