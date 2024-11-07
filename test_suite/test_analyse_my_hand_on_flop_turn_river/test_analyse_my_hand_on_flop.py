import pytest
import mock
from poker_bot_final.analyse_my_hand_on_flop_turn_river.analyse_my_hand_on_flop import AnalyseFlopDecision


my_position = 6
num_list = [14, 13, 12, 10, 9, 8]
suit_list = ['S', 'S', 'D', 'D', 'H', 'H']
big_blind = 1

class TestAnalyseFlopDecision:
    @pytest.mark.parametrize('guy_to_right_bet_size,pot_size,expected', [
        (0, 5, False),
        (5, 6, False),
        (11, 3, True),
    ])
    def test_has_it_been_three_bet_or_more(self, guy_to_right_bet_size, pot_size, expected):
        with mock.patch('poker_bot_final.flop_turn_river_cards.TheFlop.detect_flop_nums_and_suit', return_value=([[10, 'H'], [8, 'C'], [14, 'D']], [[10, 'H'], [8, 'C'], [12, 'D']])):
            afd = AnalyseFlopDecision(guy_to_right_bet_size, pot_size,
                                      my_position, num_list, suit_list, big_blind)
            afd.pot_size = pot_size
            afd.guy_to_right_bet_size = guy_to_right_bet_size
            actual = afd.has_it_been_three_bet_or_more()
            assert actual == expected

    @pytest.mark.parametrize('SPR_tracker,expected', [
        ({1:10, 2:20, 3:30, 4:40, 5:50, 6:60}, True),
        ({1:1, 2:2, 3:3, 4:4, 5:5, 6:6}, False),
    ])
    def test_flopped_top_set_no_made_straight_or_flush(self, SPR_tracker, expected):
        with mock.patch('flop_turn_river_cards.TheFlop.detect_flop_nums_and_suit', return_value=([[10, 'H'], [8, 'C'], [14, 'D']], [[10, 'H'], [8, 'C'], [12, 'D']])):
            afd = AnalyseFlopDecision(stack_tracker, SPR_tracker, guy_to_right_bet_size,
                                        positions_of_players_to_act_ahead_of_me,
                                        pot_size, my_position, num_list, suit_list, big_blind)
            actual = afd.flopped_top_set_no_made_straight_or_flush()
            assert actual == expected


    @pytest.mark.parametrize('overhouse_on_flop,flopped_top_set_no_made_flush_straight_flop,top_set_on_made_flush_straight_board_flop,'
                             'expected_hand_rating', [
        (True, False, False, 7),
        (False, True, False, 6.75),
        (False, False, True, 5.5),
        (True, True, True, 7),
        (False, False, False, 0),
        ])
    @mock.patch('flop_turn_river_cards.TheFlop.detect_flop_nums_and_suit')
    def test_my_hand_ratings_on_both_flops(self, mock_detect_flop_nums_and_suit, overhouse_on_flop, flopped_top_set_no_made_flush_straight_flop,
                                           top_set_on_made_flush_straight_board_flop, expected_hand_rating):
        amhof = FillHandOnFlop(num_list, suit_list, [[10, 'H'], [8, 'C'], [14, 'D']], [[10, 'H'], [8, 'C'], [12, 'D']])
        amhof.overhouse_on_flop1 = overhouse_on_flop
        amhof.flopped_top_set_no_made_flush_straight_flop1 = flopped_top_set_no_made_flush_straight_flop
        amhof.top_set_on_made_flush_straight_board_flop1 = top_set_on_made_flush_straight_board_flop
        amhof.overhouse_on_flop2 = overhouse_on_flop
        amhof.flopped_top_set_no_made_flush_straight_flop2 = flopped_top_set_no_made_flush_straight_flop
        amhof.top_set_on_made_flush_straight_board_flop2 = top_set_on_made_flush_straight_board_flop

        actual_hand_rating_flop1, actual_hand_rating_flop2 = amhof.my_hand_ratings_on_both_flops()
        assert actual_hand_rating_flop1 == expected_hand_rating


    # @pytest.mark.parametrize('flop1,flop2,has_it_been_three_bet_or_more,my_hand_rating_made_on_board1,my_hand_rating_made_on_board2,my_hand_rating_draw_on_board1,'
    #                          'my_hand_rating_draw_on_board2,possible_exploit,guy_to_right_bet_size,expected_action', [
    #     # ([[14, 'S'], [9, 'S'], [2, 'C']], [[14, 'S'], [9, 'S'], [2, 'C']], False, 7, 0, 0, 0, False, 0, 'BET'),  # I have 7 rated hand on flop, bet regardless of anything
    #     # ([[14, 'S'], [9, 'S'], [2, 'C']], [[14, 'S'], [9, 'S'], [2, 'C']], True, 0, 7, 0, 0, False, 0, 'BET'),  # I have 6.75 5.5 rated hands on flop
    #     # ([[14, 'S'], [9, 'S'], [2, 'C']], [[14, 'S'], [9, 'S'], [2, 'C']], True, 6, 5, 5, 0, False, 10, 'FOLD'),  # I have 7 rated hand and it is three bet pre_flop and 14 on flop
    #     ([[14, 'S'], [9, 'S'], [2, 'C']], [[14, 'S'], [9, 'S'], [2, 'C']], False, 6.75, None, False, 10, {'three_bet_pre_flop': True}, ('FOLD', {'three_bet_pre_flop': True})),  # I have 6.75 None rated hand and it is three bet pre_flop and 14 on flop
    #     # ([[14, 'S'], [9, 'S'], [2, 'C']], [[14, 'S'], [9, 'S'], [2, 'C']], 5.5, 5.5, False, 10, {}, ('CALL', {})),  # I have 5.5 rated for both and last to act and bet into me
    #     # ([[14, 'S'], [9, 'S'], [2, 'C']], [[14, 'S'], [9, 'S'], [2, 'C']], 6.75, None, False, 10, {}, ('FOLD', {})),  # I have not strong enough to continue hand and it's bet into me
    #     # ([[14, 'S'], [9, 'S'], [2, 'C']], [[14, 'S'], [9, 'S'], [2, 'C']], 6.75, None, False, 0, {}, ('CALL', {})),  # I have not strong enough to continue hand and it's NOT bet into me
    # ])
    # def test_analyse_my_hand_against_flop(self, flop1, flop2, has_it_been_three_bet_or_more, my_hand_rating_made_on_board1,
    #                                       my_hand_rating_made_on_board2,my_hand_rating_draw_on_board1,my_hand_rating_draw_on_board2,
    #                                       possible_exploit, guy_to_right_bet_size, expected_action):
    #     with mock.patch('flop_turn_river_cards.TheFlop.detect_flop_nums_and_suit', return_value=(flop1, flop2)):
    #         with mock.patch('analyse_my_hand_on_flop_turn_river.analyse_my_hand_on_flop.AnalyseFlopDecision.has_it_been_three_bet_or_more', return_value=has_it_been_three_bet_or_more):
    #             afd = AnalyseFlopDecision(guy_to_right_bet_size, pot_size,
    #                                       my_position, num_list, suit_list, big_blind)
    #             afd.guy_to_right_bet_size = guy_to_right_bet_size
    #             afd.check_bet_three_bet_behind_me = 'bet'
    #             afd.SPR_tracker = {1: 10, 2: 5, 5: 10}
    #             actual_action = afd.analyse_action_on_flop(my_hand_rating_made_on_board1, my_hand_rating_made_on_board2, my_hand_rating_draw_on_board1,
    #                                                        my_hand_rating_draw_on_board2, possible_exploit)
    #             assert actual_action == expected_action
