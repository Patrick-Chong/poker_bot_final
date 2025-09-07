from analyse_my_hand_on_flop_turn_river.fill_my_hand_on_flop import FillHandOnFlop
from analyse_my_hand_on_flop_turn_river.analyse_my_hand_on_flop import AnalyseFlopDecision


class TestFlopScenarios:

    def set_up_fill_flop_ratings(self, num_list, suit_list, flop1, flop2, my_position, extra_information):
        AMHOF = FillHandOnFlop(num_list, suit_list, flop1, flop2, my_position, extra_information)
        my_hand_rating_made_on_board1, my_hand_rating_made_on_board2, \
        my_hand_rating_draw_on_board1, my_hand_rating_draw_on_board2,\
        hand_ratings_board1_summary, hand_ratings_board2_summary = AMHOF.my_hand_ratings_on_both_flops(extra_information)
        return hand_ratings_board1_summary, hand_ratings_board2_summary, AMHOF

    def analyse_flop(self, guy_to_right_bet_size, pot_size, my_position, num_list, suit_list, big_blind,
                     hand_ratings_flop1_summary, hand_ratings_flop2_summary, AMHOF,
                     extra_information, no_players_to_act_ahead_of_me, my_SPR,
                     my_SPR_before_any_betting, has_it_been_three_bet,
                     no_players_in_pot, SPR_of_table_not_including_me, am_i_in_position_to_bettor, bet_tracker):
        AFD = AnalyseFlopDecision(guy_to_right_bet_size, pot_size, my_position, num_list, suit_list, big_blind)
        action_on_flop, check_raise_hand_condition = AFD.analyse_action_on_flop(hand_ratings_flop1_summary, hand_ratings_flop2_summary,
                                                                               AMHOF, guy_to_right_bet_size, no_players_to_act_ahead_of_me,
                                                                               my_SPR, my_SPR_before_any_betting, extra_information, has_it_been_three_bet,
                                                                               SPR_of_table_not_including_me, my_position, bet_tracker, no_players_in_pot,
                                                                                pot_size, am_i_in_position_to_bettor)

        return action_on_flop, check_raise_hand_condition


class TestScenarios(TestFlopScenarios):

    # bot_run12 5:18
    def test_bot_run_scenario1(self):
        """
        I have top set with nut flush draw one flop, nothing completed.

        Full-ring and I am OOP.

        Other baord I have nut straight draw, but there is a flush draw, and I have nut flush blocker.
        I DO NOT have the flush draw on this flop though.
        """
        my_position = 2
        num_list = [14, 14, 7, 7, 5, 3]
        suit_list = ['H', 'D', 'H', 'C', 'H', 'C']
        big_blind = 0.6

        flop1, flop2 = [[14, 'C'], [13, 'H'], [8, 'H']], [[10, 'S'], [6, 'D'], [4, 'D']]
        biggest_bet = 0.0
        pot_size = 7.2
        is_pot_size_same_as_total_pot_size = True
        guy_to_right_bet_size = False
        has_it_been_three_bet = False
        fold_tracker = {3: True, 4: False, 5: True, 6: False, 1: False, 2: False}
        no_players_to_act_ahead_of_me = 2
        no_players_in_pot = 4
        my_SPR = 12.58
        my_SPR_before_any_betting = 12.58
        stack_tracker_start_of_street = {2: 90.6, 3: 0, 4: 18.6, 5: 0, 6: 203.9, 1: 41.1}
        stack_tracker_my_turn_on_flop = {2: 90.6, 3: 0, 4: 18.6, 5: 0, 6: 203.9, 1: 41.1}
        SPR_of_table_not_including_me = {2: 12.58, 3: 0.0, 4: 2.58, 5: 0.0, 6: 28.32, 1: 5.71}
        am_i_in_position_to_bettor = False
        extra_information = {'my_on_flop_action': 'CALL', 'i_bet_on_flop': False, 'opp_bet_on_flop': False,
                             'checked_on_flop': True, 'pos_of_bettor_on_flop': None}
        # action_on_flop = CALL
        bet_tracker = {5: False, 3: False, 1: False, 4: False, 6: False}

        hand_ratings_board1_summary, hand_ratings_board2_summary, AMHOF = self.set_up_fill_flop_ratings(num_list, suit_list, flop1, flop2, my_position, extra_information)

        action_on_flop, check_raise_hand_condition = self.analyse_flop(guy_to_right_bet_size, pot_size, my_position, num_list, suit_list, big_blind,
                                                                       hand_ratings_board1_summary, hand_ratings_board2_summary, AMHOF,
                                                                       extra_information, no_players_to_act_ahead_of_me, my_SPR,
                                                                       my_SPR_before_any_betting, has_it_been_three_bet,
                                                                       no_players_in_pot, SPR_of_table_not_including_me,
                                                                       am_i_in_position_to_bettor, bet_tracker)
        breakpoint()
        assert action_on_flop == 'CALL'
        assert check_raise_hand_condition

# bot_run12 7:22
    def test_bot_run_scenario2(self):
        """
        Nothing too crazy
        """
        my_position = 2
        num_list = [14, 14, 7, 7, 5, 3]
        suit_list = ['H', 'D', 'H', 'C', 'H', 'C']
        big_blind = 0.6

        flop1, flop2 = [[14, 'C'], [13, 'H'], [8, 'H']], [[10, 'S'], [6, 'D'], [4, 'D']]
        biggest_bet = 0.0
        pot_size = 7.2
        is_pot_size_same_as_total_pot_size = True
        guy_to_right_bet_size = False
        has_it_been_three_bet = False
        fold_tracker = {3: True, 4: False, 5: True, 6: False, 1: False, 2: False}
        no_players_to_act_ahead_of_me = 2
        no_players_in_pot = 4
        my_SPR = 12.58
        my_SPR_before_any_betting = 12.58
        stack_tracker_start_of_street = {2: 90.6, 3: 0, 4: 18.6, 5: 0, 6: 203.9, 1: 41.1}
        stack_tracker_my_turn_on_flop = {2: 90.6, 3: 0, 4: 18.6, 5: 0, 6: 203.9, 1: 41.1}
        SPR_of_table_not_including_me = {2: 12.58, 3: 0.0, 4: 2.58, 5: 0.0, 6: 28.32, 1: 5.71}
        am_i_in_position_to_bettor = False
        extra_information = {'my_on_flop_action': 'CALL', 'i_bet_on_flop': False, 'opp_bet_on_flop': False,
                             'checked_on_flop': True, 'pos_of_bettor_on_flop': None}
        # action_on_flop = CALL
        bet_tracker = {5: False, 3: False, 1: False, 4: False, 6: False}

        hand_ratings_board1_summary, hand_ratings_board2_summary, AMHOF = self.set_up_fill_flop_ratings(num_list, suit_list, flop1, flop2, my_position, extra_information)

        action_on_flop, check_raise_hand_condition = self.analyse_flop(guy_to_right_bet_size, pot_size, my_position, num_list, suit_list, big_blind,
                                                                       hand_ratings_board1_summary, hand_ratings_board2_summary, AMHOF,
                                                                       extra_information, no_players_to_act_ahead_of_me, my_SPR,
                                                                       my_SPR_before_any_betting, has_it_been_three_bet,
                                                                       no_players_in_pot, SPR_of_table_not_including_me,
                                                                       am_i_in_position_to_bettor, bet_tracker)
        breakpoint()
        assert action_on_flop == 'CALL'
        assert check_raise_hand_condition