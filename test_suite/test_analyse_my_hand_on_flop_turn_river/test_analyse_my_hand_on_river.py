import pytest
import mock
from poker_bot_final.analyse_my_hand_on_flop_turn_river.analyse_my_hand_on_river import AnalyseRiverDecision

# DEFAULT values when their values doesn't matter in the function but need to be passed as an argument
stack_tracker = {1:500, 2:600, 3:100, 4:100, 5:300, 6:200}
SPR_tracker = {1:5, 2:6, 3:1, 4:1, 5:3, 6:2}
guy_to_right_bet_size = 100
has_it_been_three_bet = False
positions_of_players_to_act_ahead_of_me = []
pot_size = 100
my_position = 5
num_list = [10, 7, 3, 3, 2, 2]
suit_list = ['S', 'S', 'S', 'S', 'S', 'S']
big_blind = 0.4
river1 = [[10, 'S'], [10, 'C'], [7, 'S'], [2, 'C'], [2, 'D']]
river2 = [[10, 'S'], [10, 'C'], [7, 'S'], [2, 'C'], [2, 'D']]
AMHOF = mock.Mock()
my_SPR = 3
my_SPR_before_any_betting = 10
no_players_to_act_ahead_of_me = 3
AMHOT = mock.Mock()
no_players_in_pot = 5
hit_anything_hand_ratings_turn1 = False
hit_anything_hand_ratings_turn2 = False
fold_tracker = {1:True, 2: False, 3: True, 4: False, 5:True, 6: False}
AMHOR = None

class TestAnalyseTurnDecision:
    @pytest.mark.parametrize('turned_second_nut_flush_turn1,turned_second_nut_flush_turn2,'
                             'turned_some_straight_turn1,turned_some_straight_turn2,'
                             'hand_ratings_river1,hand_ratings_river2,'
                             'hand_ratings_river1_summary,hand_ratings_river2_summary,'
                             'no_players_to_act_ahead_of_me,'
                             'guy_to_right_bet_size,'
                             'my_SPR,my_SPR_before_any_betting,'
                             'no_players_in_pot,'
                             'extra_information,has_it_been_three_bet,'
                             'expected', [
            # # I have non-shared nuts river1
            # (False, False, False, False, {}, {}, {'non_shared_nuts': True}, {},
            #  0, 0, 4, 10, 3, {}, False, ('BET', True)),
            # # I have non-shared nuts river2
            # (False, False, False, False, {}, {}, {}, {'non_shared_nuts': True},
            #  0, 0, 4, 10, 3, {}, False, ('BET', True)),
            # # I have shared nuts on both rivers
            # (False, False, False, False, {}, {}, {'shared_nuts': True}, {'shared_nuts': True},
            #  0, 0, 4, 10, 3, {}, False, ('BET', True)),

            # shared nuts on one river and something strong that is not the nuts on other river
            # N.B. ''sth_strong_non_nuts'' is set by AMHOT.turned_second_nut_flush_turn in the function
            (False, True, False, False, {}, {}, {'shared_nuts': True}, {},
             0, 0, 4, 10, 3, {}, False, ('BET', False)),
            # Same as above but it was three-bet
            (False, True, False, False, {}, {}, {'shared_nuts': True}, {},
             0, 11, 4, 10, 3, {}, True, ('FOLD', False)),
            # Same as above but it was just bet
            (False, True, False, False, {}, {}, {'shared_nuts': True}, {},
             0, 3, 4, 10, 3, {}, False, ('CALL', False)),

            # sth_strong_non_nuts on both rivers

            ])
    def test_analyse_my_hand_against_river(self, turned_second_nut_flush_turn1,turned_second_nut_flush_turn2,
                                           turned_some_straight_turn1,turned_some_straight_turn2,
                                           hand_ratings_river1,hand_ratings_river2,
                                           hand_ratings_river1_summary,hand_ratings_river2_summary,
                                           no_players_to_act_ahead_of_me,
                                           guy_to_right_bet_size,
                                           my_SPR,my_SPR_before_any_betting,
                                           no_players_in_pot,
                                           extra_information,has_it_been_three_bet,
                                           expected):
            with mock.patch('poker_bot_final.all_steps_with_coordinates_laptop_only.step_8_flop_turn_river_cards.flop_turn_river_cards.TheFlop.detect_flop_nums_and_suit', return_value=([[10, 'H'], [8, 'C'], [14, 'D']], [[10, 'H'], [8, 'C'], [12, 'D']])):
                ard = AnalyseRiverDecision(guy_to_right_bet_size, pot_size, num_list, suit_list, river1, river2)

                AMHOT.turned_second_nut_flush_turn1 = turned_second_nut_flush_turn1
                AMHOT.turned_second_nut_flush_turn2 = turned_second_nut_flush_turn2
                AMHOT.turned_some_straight_turn1 = turned_some_straight_turn1
                AMHOT.turned_some_straight_turn2 = turned_some_straight_turn2
                AMHOT.no_players_to_act_ahead_of_me = no_players_to_act_ahead_of_me
                AMHOT.guy_to_right_bet_size = guy_to_right_bet_size
                AMHOT.my_SPR = my_SPR
                AMHOT.my_SPR_before_any_betting = my_SPR_before_any_betting
                AMHOT.no_players_in_pot = no_players_in_pot
                actual = ard.analyse_my_hand_against_river(fold_tracker, my_position, guy_to_right_bet_size, extra_information,
                                                          AMHOF, AMHOT, AMHOR, no_players_to_act_ahead_of_me,
                                                          hand_ratings_river1, hand_ratings_river2,
                                                          hand_ratings_river1_summary, hand_ratings_river2_summary,
                                                          has_it_been_three_bet, no_players_in_pot)
                assert actual == expected
