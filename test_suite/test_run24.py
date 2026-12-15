import json
from pathlib import Path
import unittest

from hand_review.history import best, match_deals, validate
from hand_review.replay import replay


class RecordedHands(unittest.TestCase):
    def test_decision_snapshots(self):
        # Baselines capture engine behaviour, not claims of optimal play.
        cases = json.loads(Path(__file__).with_name('run24.json').read_text())
        self.assertEqual(len(cases), 7)
        for case in cases:
            with self.subTest(hand=case['hand'], state=case['state']):
                self.assertEqual(replay(**case['state']), tuple(case['baseline']))

    def test_corrupt_turn(self):
        with self.assertRaisesRegex(ValueError, 'Duplicate'):
            validate('AcJsTh8h5d3c', '3hJcQs7c', 'Qd6c2s6c')

    def test_omaha_showdown(self):
        hero, villain = 'Qd9c4s4c3s2h', 'JsTd8h8d6c4d'
        for board, classes in [('9s6sKcQh3h',(2,4)), ('TcJd8s5dJh',(4,6))]:
            ranks = best(hero,board), best(villain,board)
            self.assertEqual(tuple(r[0] for r in ranks), classes)
            self.assertLess(*ranks)
        self.assertEqual(best('JhTs7s6c5h5c','7dJdJcAc'),(6,11,7))
        self.assertEqual(best('AcJhTc8h3h2s','Td7d9d'),(4,11))

    def test_log_matching(self):
        lines = ['my_position = 4','num_list = [11, 10, 7, 6, 5, 5]',
                 "suit_list = ['H','S','S','C','H','C']", ' # action_on_flop = BET']
        hand = 'JhTs7s6c5h5c'
        [(key,row)] = match_deals(lines, {20:hand})
        self.assertEqual((key,row['action'],row['line']), (20,'BET',4))
        self.assertEqual(list(match_deals(lines, {20:hand,21:hand})), [])
