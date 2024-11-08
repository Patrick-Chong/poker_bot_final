import pytest
import mock
from analyse_my_hand_on_flop_turn_river.fill_my_hand_on_turn import FillMyHandOnTurn, AnalyseTurnDecision


class TestAnalyseTurnDecision:
    @pytest.mark.parametrize('hand_rating_turn1,hand_rating_turn2,guy_to_right_bet_size,pos_players_ahead_of_me,expected_action', [
        (7, 0, 0, [], 'BET'),  # 7 7 rating
        (6.75, 6.75, 0, [], 'BET'),  # 6.75 5.5 rating
        (6.5, 6, 0, [], 'BET'),  # 6.5 6 rating
        (6.5, 5.5, 0, [], 'BET'),  # 6.5 >6 rating, no one has bet
        (6.5, 5.5, 10, [], 'CALL'),  # 6.5 >6 rating, someone has bet
        (5.5, 5.5, 0, [], 'CALL'),  # hand not strong enough, no one bet
        (5.5, 5.5, 10, [], 'FOLD'),  # hand not strong enough, someone bet
    ])
    @mock.patch('analyse_my_hand_on_flop_turn_river.analyse_my_hand_on_turn.AnalyseMyHandOnTurn.combo_draw')
    @mock.patch('analyse_my_hand_on_flop_turn_river.analyse_my_hand_on_turn.AnalyseMyHandOnTurn.is_straight_completed_on_turn')
    @mock.patch('analyse_my_hand_on_flop_turn_river.analyse_my_hand_on_turn.AnalyseMyHandOnTurn.is_flush_completed_on_turn')
    @mock.patch('analyse_my_hand_on_flop_turn_river.analyse_my_hand_on_turn.AnalyseMyHandOnTurn.top_two_pair')
    @mock.patch('analyse_my_hand_on_flop_turn_river.analyse_my_hand_on_turn.AnalyseMyHandOnTurn.is_board_paired_on_turn')
    def test_analyse_action_on_turn(self, mock_board_paired_on_turn, mock_top_two_pair,
                                          mock_is_flush_completed_on_turn, mock_is_straight_completed_on_turn, mock_combo_draw, hand_rating_turn1,
                                          hand_rating_turn2, guy_to_right_bet_size, pos_players_ahead_of_me, expected_action):
        atd = AnalyseTurnDecision(stack_tracker, SPR_tracker, guy_to_right_bet_size,
                                 positions_of_players_to_act_ahead_of_me, pot_size,
                                 my_position, num_list, suit_list, big_blind)
        actual = atd.analyse_action_on_turn(hand_rating_turn1, hand_rating_turn2, {}, AMHOT)
        assert actual == expected_action
