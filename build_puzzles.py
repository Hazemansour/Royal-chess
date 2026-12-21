#!/usr/bin/env python3
"""Build puzzles.json (~30k puzzles) from the official Lichess puzzle database (CC0).

  python build_puzzles.py lichess_db_puzzle.csv.zst  [out.json]   (.zst needs `pip install zstandard`)

Sampling: for every 100-point rating bucket and every theme we keep a random sample,
so all themes (phases, mates, tactics, endgames...) exist at every difficulty level.
Output: {"v":2,"themes":[...],"p":[[id, fen, "setup sol1 sol2...", rating, "themeIdx themeIdx"]...]}  sorted by rating
"""
import csv, io, json, random, sys, collections

THEMES = ['opening','middlegame','endgame','mate','mateIn1','mateIn2','mateIn3','mateIn4','mateIn5',
 'backRankMate','smotheredMate','anastasiaMate','arabianMate',
 'fork','pin','skewer','discoveredAttack','doubleCheck','sacrifice','deflection','attraction','xRayAttack',
 'hangingPiece','trappedPiece','quietMove','zugzwang','exposedKing','intermezzo','defensiveMove','advancedPawn',
 'promotion','kingsideAttack','queensideAttack',
 'pawnEndgame','rookEndgame','bishopEndgame','knightEndgame','queenEndgame','queenRookEndgame',
 'oneMove','short','long','veryLong','crushing','advantage','equality']
IDX = {t: i for i, t in enumerate(THEMES)}
TARGET = 30000
LO, HI, BUCKET = 400, 3100, 100
PER = 38                       # kept per (rating bucket, theme)
MIN_POP, MIN_PLAYS, MAX_RD = 80, 250, 110

def open_text(path):
    if path.endswith('.zst'):
        import zstandard
        return io.TextIOWrapper(zstandard.ZstdDecompressor().stream_reader(open(path, 'rb')), encoding='utf-8')
    return open(path, newline='', encoding='utf-8')

def main():
    if len(sys.argv) < 2: sys.exit(__doc__)
    out = sys.argv[2] if len(sys.argv) > 2 else 'puzzles.json'
    random.seed(11)
    res = collections.defaultdict(list); seen = collections.Counter()
    with open_text(sys.argv[1]) as f:
        for row in csv.DictReader(f):
            try:
                r = int(row['Rating'])
                if int(row['Popularity']) < MIN_POP or int(row['NbPlays']) < MIN_PLAYS or int(row['RatingDeviation']) > MAX_RD: continue
            except (ValueError, KeyError): continue
            if r < LO or r >= HI: continue
            ts = [IDX[t] for t in row['Themes'].split() if t in IDX]
            if not ts: continue
            b = (r - LO) // BUCKET
            item = (row['PuzzleId'], row['FEN'], row['Moves'], r, ts)
            for t in ts:
                k = (b, t); seen[k] += 1; lst = res[k]
                if len(lst) < PER: lst.append(item)
                else:
                    j = random.randrange(seen[k])
                    if j < PER: lst[j] = item
    uniq = {}
    for lst in res.values():
        for it in lst: uniq[it[0]] = it
    items = list(uniq.values())
    if len(items) > TARGET: items = random.sample(items, TARGET)
    items.sort(key=lambda x: x[3])
    data = {'v': 2, 'themes': THEMES, 'p': [[i, fen, mv, r, ' '.join(map(str, ts))] for i, fen, mv, r, ts in items]}
    with open(out, 'w', encoding='utf-8') as fh: json.dump(data, fh, separators=(',', ':'))
    print(f'{len(items)} puzzles -> {out}')

if __name__ == '__main__': main()
