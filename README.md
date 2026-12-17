# Deep Cuts

Songs for Deep Cuts the band

Chord charts, lyrics, tempo and other notes

## Notation System

Charts use Nashville Number System notation with scale degrees. See [LEGEND.md](LEGEND.md) for complete notation reference.

## iReal Pro export

`python3 export_irealb.py` converts `linted/` charts to an iReal Pro
playlist: `irealb/deepcuts.html` (46 songs). Open the file in a browser
on a device with iReal Pro and click "(All songs)" or any song link.

- Nashville-number charts are resolved to letter chords via the
  per-song `KEYS` map at the top of `export_irealb.py` — keys marked
  `REVIEW` there still need confirming.
- `irealb/review.txt` lists every song's key/style/tempo, converted
  opening bars, and warnings (e.g. 5-beat pickup bars, unknown tokens).
- Lyrics and performance annotations are not representable in iReal
  Pro and are dropped; riff/fill bars export as N.C.

## Chart file header

**Source charts** live under [`raw/`](raw/); **autofixed** copies from `python3 lint_chart.py --output-dir linted` go under [`linted/`](linted/) — tooling must not write into `raw/`. Each chart should open with a structured block right after the opening fenced code marker: `Song title:`, `Performing artist:`, `Original artist:`, `Original key:`, `Original tempo:`, `New key:`, `New tempo:` — see [raw/sledgehammer_115.md](raw/sledgehammer_115.md). Run `python3 lint_chart.py` from the repo root to validate (use `--no-metadata` while migrating older files).

## Song List

- _A long walk_, Jill Scott (https://open.spotify.com/track/3jCb9JZx9J3N8sRgKRLRY0), original key: Bm, new key: Am, bpm: 73
- _All night long_, Lionel Richie (https://open.spotify.com/track/4czNORk5MjW5WOn98bki32), original key: Ab, bpm: 108
- _Apparently nothing_, Brand New Heavies (https://open.spotify.com/track/1qE9pFuGhWYzqwJvVFlK0J), original key: Em, new key: Am, bpm: 102
- _Ascension_, Maxwell (https://open.spotify.com/track/6l4TNbfPtNAOOlGIfceSaO), original key: Dm, bpm: 96
- _Brother sister_, Brand New Heavies (https://open.spotify.com/track/4ojq4D9iuG6egCv8yIX1N0), original key: Gm, new key: Fm, bpm: 75
- _Can't help it_, Michael Jackson, bpm: 100
- _Day dreaming_, Aretha Franklin (https://open.spotify.com/track/7L4G39PVgMfaeHRyi1ML7y), original key: Bb, bpm: 73
- _Did I hear you say you love me_, Stevie Wonder, original key: E major, bpm: 121
- _Do like you_, Stevie Wonder, original key: Ab, bpm: 120
- _Dream come true_, Brand New Heavies, bpm: 116
- _Everyday_, Lucy Pearl (https://open.spotify.com/track/3EoW3WFVterpG1cTPUvoQC), original key: Cm, new key: Bbm, bpm: 82
- _Gotta get up_, Jill Scott (https://open.spotify.com/track/08VLZM1IZKbA5qGjEwVqEf), original key: Bb, bpm: 75
- _How deep is your love_, PJ Morton & Yebba (https://open.spotify.com/track/3SjAiqAQ6sMmsJBeVw0nMf), original key: F#, new key: A, bpm: 90
- _Hurry up this way again_, cover by Raquel Rodriguez (https://open.spotify.com/track/3po9jxELhr8cKk7hPKGzLo), original key: A, new key: G, bpm: 75
- _I can't go for that_, Hall & Oates (https://youtu.be/1fPqBs7CNwU), original key: Eb/Cm, bpm: 109
- _I feel for you_, Prince, original key: F#, new key: E, bpm: 121
- _I'm every woman_, Chaka Khan/Whitney Houston (https://open.spotify.com/track/1oFiPGBafH9Woo9AMwgBSl), original key: Fm/Ab, new key: Em/Gb (-2 semitones), bpm: 119
- _Jammin' in the basement_, Judith Hill, original key: Bb dorian/Ab major, bpm: 139
- _Lost in music_, Sister Sledge, original key: C, bpm: 115
- _Love never felt so good_, Michael Jackson/Justin Timberlake (https://open.spotify.com/track/48td6xvpokdYwvbl3JIiXP), original key: F major, new key: E major (-1 semitone), bpm: 117
- _Ma cherie amour_, cover by Raquel Rodriguez (https://youtu.be/k5TByRaJSgA), original key: Db, bpm: 92
- _Min man_, Lisa Nilsson, bpm: 79
- _Old songs_, Betty Wright, original key: Bb dorian/Ab major, bpm: 91
- _On & on_, Erykah Badu (https://open.spotify.com/track/0tNuJpBgtE65diL6Q8Q7fI), original key: Em, bpm: 80
- _Rich Girl_, Hall & Oates, as done by Lake Street Dive (https://open.spotify.com/track/0RKKLIOnAPImtlLlYEjbYF), original key: E major, bpm: 85
- _Shake_, The Gap Band, original key: D major, bpm: 100
- _Sing a song_, Earth, Wind & Fire (https://open.spotify.com/track/5W5FVsgGCe3T9nIMkiXqNo), original key: A, new key: G (-2 semitones), bpm: 122
- _Sledgehammer_, Brand New Heavies, original key: Eb dominant, bpm: 115
- _Something got me started_, Simply Red (https://open.spotify.com/track/1J7gY69tfzHLCe5eP9BRZM), original key: Dm, bpm: 112
- _Space cowboy_, Jamiroquai (https://open.spotify.com/track/6K53GM9W6Vle5KBwGFVnZM), original key: Db, bpm: 111
- _Stay this way_, Opolopo & Angela Johnson, original key: Cm, bpm: 120
- _Stayin' alive_, Scary Pockets, original key: E major, bpm: 90
- _Still a friend of mine_, Incognito (https://open.spotify.com/track/6gqkHMI3iB36C0c8IjTQW4), original key: F#m, bpm: 87
- _Street life_, Randy Crawford (https://open.spotify.com/track/4CWUGKyUi4aJOq7tF6HAIF), original key: Ab/Fm, new key: Gb (-2 semitones), bpm: 108
- _Sweet thing_, Chaka Khan (https://open.spotify.com/track/0bqZnsPz4klg5TuWGcKb34), original key: A, new key: G, bpm: 80
- _Sweetest taboo_, Sade (https://open.spotify.com/track/5SRvh35HZmN5bNe8iT4ST5), original key: Dm, bpm: 91
- _Talkin' loud_, Incognito, original key: G mixolydian, bpm: 117
- _There's nothing like this_, Omar (https://open.spotify.com/track/3Mbcuf19xIPVwec1RFeg44), original key: Eb, new key: G, bpm: 72
- _Thinking of you_, Sister Sledge, bpm: 100
- _Too soon you're old_, Penny Goodwin (https://open.spotify.com/track/5DT1dW3RlOhAgdJFCAFjqS), original key: Am, bpm: 71
- _Vad du ser är vad du får_, Lisa Nilsson (https://open.spotify.com/track/16WuyHxPWaWFwVg4lb3LMk), original key: B, bpm: 101
- _Walk on by_, Dionne Warwick (https://open.spotify.com/track/3xsOtNxtBW0oTI1OWKAzTm), original key: Am, bpm: 100
- _You are the universe_, Brand New Heavies (https://open.spotify.com/track/7coOBdN6UnOZHMQyoKvssx), original key: F, bpm: 115
- _Young hearts run free_, Candi Staton, original key: F major, bpm: 115
- _Your precious love_, Marvin Gaye & Tammi Terrell (also D'Angelo & Erykah Badu), original key: Ab, bpm: 68
