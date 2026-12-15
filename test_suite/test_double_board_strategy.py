import inspect
import unittest
from types import SimpleNamespace

from analyse_my_hand_on_flop_turn_river.analyse_my_hand_on_turn import AnalyseTurnDecision
from analyse_my_hand_on_flop_turn_river.analyse_my_hand_on_river import AnalyseRiverDecision
from analyse_my_hand_on_flop_turn_river.fill_my_hand_on_turn import FillMyHandOnTurn
from test_suite.test_analyse_my_hand_on_turn_scenarios import generate_scenarios


class Ratings(SimpleNamespace):
    def __getattr__(self, name):
        return False


def decide(rule, **state):
    # Neutral defaults for unrelated rules in the same decision tree.
    args = {name: 0 for name in inspect.signature(rule).parameters}
    for name in args:
        if name.endswith('_summary'):
            args[name] = {}
    args.update(self=Ratings(), AMHOF=Ratings(), AMHOT=Ratings(), AMHOR=Ratings(),
                extra_information={}, SPR_of_table_not_including_me={2: 1},
                chips_detection={2: False}, no_players_in_pot=2, my_position=1)
    args.update(state)
    return rule(**{k: args[k] for k in inspect.signature(rule).parameters})


class DoubleBoardTests(unittest.TestCase):
    def test_deal(self):
        for s in generate_scenarios(1000):
            cards = list(zip(s['num_list'], s['suit_list']))
            for i in ('1', '2'):
                turn = s['turn' + i]
                self.assertTrue(all(c in turn for c in s['flop' + i]))
                cards.extend(map(tuple, turn))
            self.assertEqual(len(set(cards)), 14)

    def test_same_ranks_different_suits(self):
        state = Ratings(turn1_nums=[8, 7, 6, 2], turn2_nums=[8, 7, 6, 2],
                        did_straight_complete_on_turn1=True, did_straight_complete_on_turn2=True)
        self.assertEqual(FillMyHandOnTurn.any_wrap_draw_on_turn(state),
                         (True, [[11, 10, 9]], True, [[11, 10, 9]]))
        state.did_flush_completed_on_turn1 = True
        self.assertEqual(FillMyHandOnTurn.any_wrap_draw_on_turn(state),
                         (False, [], True, [[11, 10, 9]]))

    def test_turn_bet_either_board(self):
        for i, j in ((1, 2), (2, 1)):
            flop = Ratings(**{f'is_board_paired_on_flop{i}': True, f'nothing_completed_flop{j}': True})
            turn = Ratings(**{f'turned_nut_straight_turn{j}': True, f'turn{j}_rainbow': True})
            turn.turn1_nums, turn.turn2_nums = ([13, 13, 7, 3], [12, 11, 9, 2])[::1 if i == 1 else -1]
            result = decide(AnalyseTurnDecision.board_paired_on_turn, AMHOF=flop, AMHOT=turn,
                            extra_information={'checked_on_flop': True}, my_SPR_before_any_betting=6)
            self.assertEqual(result, ('BET', False))

    def test_river_trips_either_board(self):
        for i, j in ((1, 2), (2, 1)):
            for trips in ('trips_tcp', 'trips_bcp'):
                for bet, action in ((False, 'BET'), (True, 'CALL')):
                    turn = Ratings(**{f'turned_nut_straight_turn{i}': True})
                    river = Ratings(river1_suit='CDHSC', river2_suit='HDSCH',
                                    **{f'did_board_pair_on_river{i}': True,
                                       f'did_i_river_quads_or_house_on_river{j}': trips})
                    result = decide(AnalyseRiverDecision.board_paired_on_river_play,
                                    self=river, AMHOT=turn, AMHOR=river,
                                    guy_to_right_bet_size=bet, my_SPR_before_any_betting=1)
                    self.assertEqual(result, (action, False))
