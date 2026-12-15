"""Offline import of legacy action logs and independent Omaha hand ranking."""
import ast
from collections import Counter
from itertools import combinations
import re

RANKS = '--23456789TJQKA'
LABELS = ['High card','Pair','Two pair','Trips','Straight','Flush','Full house','Quads','Straight flush']


def cards(s):
    if not re.fullmatch(r'(?:[2-9TJQKA][cdhs])+', s):
        raise ValueError(s)
    return sorted([[RANKS.index(s[i]), s[i+1].upper()] for i in range(0,len(s),2)], reverse=True)


def validate(hole, top, bottom):
    if len(hole) != 12 or len(top) != len(bottom) or len(top) not in (6,8,10):
        raise ValueError('Invalid street or hole card count')
    deck = cards(hole + top + bottom)
    if len(set(map(tuple, deck))) != len(deck):
        raise ValueError('Duplicate card in deal')


def rank(five):
    counts = Counter(c[0] for c in five)
    groups = sorted(((v,k) for k,v in counts.items()), reverse=True)
    freq, values = zip(*groups)
    flush = len({c[1] for c in five}) == 1
    if len(values) == 5:
        if values == (14,5,4,3,2) or values[0]-values[-1] == 4:
            return (8 if flush else 4, 5 if values[1]==5 else values[0])
        return (5 if flush else 0, *values)
    return ({(4,1):7,(3,2):6,(3,1,1):3,(2,2,1):2,(2,1,1,1):1}[freq], *values)


def best(hole, board):
    return max(rank(h+b) for h in combinations(cards(hole),2)
               for b in combinations(cards(board),3))


def actions(lines):
    """Yield action records, retaining source line numbers and raw decision inputs."""
    state = {}
    for number, line in enumerate(lines,1):
        if line.startswith('my_position ='):
            state = {'start':number}
        entry = re.match(r'^(\w+)\s*=\s*(.+)', line)
        if entry:
            key, raw = entry.groups()
            try:
                state[key] = ast.literal_eval(raw)
            except (ValueError,SyntaxError):
                continue
        match = re.search(r'# action_on_(flop|turn|river) = (\w+)', line)
        if match:
            street, action = match.groups()
            yield dict(state, line=number, street=street, action=action)


def match_deals(lines, deals):
    """Match unique six-card combinations. Unmatched logs stay out of the sample."""
    by_cards = {}
    for key, hand in deals.items():
        signature = tuple(sorted(map(tuple, cards(hand))))
        by_cards.setdefault(signature, []).append(key)
    for row in actions(lines):
        signature = tuple(sorted(zip(row.get('num_list', []), row.get('suit_list', []))))
        keys = by_cards.get(signature, [])
        if len(keys) == 1:
            yield keys[0], row
