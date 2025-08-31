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

    # bot_run6 13:36
    def test_bot_run_scenario1(self):
        """
        I have nut flush draw one flop, top two pair other flop nothing completed.

        One player bet and another called, I should call at least once, SPR's are a lot more than 4 for everyone.
        In game it folds.

        I have nut flush draw (straight completed flop).
        Other board I have top two pair above 10; any top two pair should be ok actually though, as long as nothing
        is completed.
        """
        my_position = 3
        num_list = [14, 14, 13, 12, 10, 5]
        suit_list = ['H', 'D', 'D', 'D', 'H', 'C']
        big_blind = 0.4

        flop1, flop2 = [[6, 'S'], [4, 'D'], [3, 'D']], [[13, 'H'], [12, 'S'], [2, 'S']]
        biggest_bet = 2.3999999999999986
        pot_size = 2.4
        is_pot_size_same_as_total_pot_size = False
        guy_to_right_bet_size = True
        has_it_been_three_bet = False
        fold_tracker = {4: True, 5: False, 6: True, 1: False, 2:False}
        no_players_to_act_ahead_of_me = 4
        no_players_in_pot = 3
        my_SPR = 23.17
        my_SPR_before_any_betting = 23.17
        SPR_of_table_not_including_me = {3: 23.17, 4: 18.29, 5: 4.88, 6: 26.88, 1: 52.33, 2: 24.83}
        am_i_in_position_to_bettor = True
        extra_information = {'my_on_flop_action': 'FOLD', 'i_bet_on_flop': False, 'opp_bet_on_flop': False,
                             'checked_on_flop': False, 'pos_of_bettor_on_flop': 2}
        # action_on_flop = FOLD
        bet_tracker = {5: False, 2: False, 1: False, 4: True, 6: True}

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

# bot_run6 16:46
    def test_bot_run_scenario2(self):
        """
        I have house with overhouse avail, K 10 10.
        Other flop is paired too and I have flush draw above 10, but board paired so it won't detect it as it stands.
        """
        my_position = 1
        num_list = [14, 13, 11, 10, 7, 5]
        suit_list = ['H', 'D', 'S', 'C', 'C', 'H']
        big_blind = 0.4

        flop1, flop2 = [[13, 'S'], [10, 'H'], [10, 'D']], [[9, 'C'], [2, 'S'], [2, 'C']]
        biggest_bet = 3.0
        pot_size = 6.0
        is_pot_size_same_as_total_pot_size = False
        guy_to_right_bet_size = True
        has_it_been_three_bet = False
        fold_tracker = {2: False, 3: True, 4: True, 5: True, 6: True, 1: False}
        no_players_to_act_ahead_of_me = 1
        no_players_in_pot = 2
        my_SPR = 18.33
        my_SPR_before_any_betting = 9.17
        SPR_of_table_not_including_me = {1: 9.17, 2: 7.53, 3: 1.45, 4: 10.97, 5: 21.53, 6: 9.43}
        am_i_in_position_to_bettor = False
        extra_information = {'my_on_flop_action': 'FOLD', 'i_bet_on_flop': False, 'opp_bet_on_flop': False,
                             'checked_on_flop': False, 'pos_of_bettor_on_flop': 6, 'i_bet_on_turn': False,
                             'opp_bet_on_turn': False, 'checked_on_turn': True, 'pos_of_bettor_on_turn': None}
        # action_on_flop = FOLD
        bet_tracker = {5: False, 2: True, 3: False, 4: False, 6: False}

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

# bot_run6 24:23
    def test_bot_run_scenario3(self):
        """
        SPR's are very high, BET but not three bet, two people interested in pot, I have nut flush draw on one flop,
        nothing is completed on either.

        I also have inside straight draw to the nuts on the flop I have the flush draw on.
        Should defo call at least once.

        It is calling all the while, I just stopped bot because it hit an error which is now fixed.
        """
        my_position = 1
        num_list = [14, 14, 8, 7, 6, 4]
        suit_list = ['C', 'D', 'D', 'D', 'C', 'S']
        big_blind = 0.4

        flop1, flop2 = [[11, 'S'], [9, 'C'], [2, 'S']], [[11, 'C'], [5, 'S'], [2, 'C']]
        biggest_bet = 3.6
        pot_size = 3.6
        is_pot_size_same_as_total_pot_size = False
        guy_to_right_bet_size = True
        has_it_been_three_bet = False
        no_players_to_act_ahead_of_me = 1
        no_players_in_pot = 4
        my_SPR = 5.5
        my_SPR_before_any_betting = 15
        SPR_of_table_not_including_me = {2: 15, 3: 2, 4: 0, 5: 21.53, 6: 0}
        am_i_in_position_to_bettor = False
        extra_information = {'my_on_flop_action': 'FOLD', 'i_bet_on_flop': False, 'opp_bet_on_flop': False,
                             'checked_on_flop': False, 'pos_of_bettor_on_flop': 6, 'i_bet_on_turn': False,
                             'opp_bet_on_turn': False, 'checked_on_turn': True, 'pos_of_bettor_on_turn': None}
        # action_on_flop = FOLD
        bet_tracker = {5: False, 2: False, 3: True, 4: True, 6: False}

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

# bot_run8 10:56
    def test_bot_run_scenario4(self):
        """
        Small disaster happened, where it is getting it all in with nothing, because the stacks were misdetected,
        which caused biggest_bet to be inflated, which caused pot_size to be inflated
        and it goes all in blind, because it sees my stack as < 20% of the pot.

        MAKING THE CHANGE WHERE RATHER THAN MULTIPLYING UPWARDS, CHECK IF OTHER STACKS ARE MUCH CLOSER
        TO THE SMALLER AMOUNT OR LARGER AMOUNT! - BECAUSE WE ARE GOING THE WRONG WAY IN THESE CASE,
        AND IT SHOULD DIVIDE BY 100 RATHER THAN MULTIPLY BY 100.

        And the above should fix everything!
        """
        my_position = 3
        num_list = [13, 11, 10, 8, 8, 2]
        suit_list = ['C', 'S', 'H', 'H', 'D', 'D']
        big_blind = 0.6

        flop1, flop2 = [[9, 'C'], [9, 'D'], [3, 'H']], [[14, 'S'], [13, 'S'], [6, 'C']]
        biggest_bet = 1800.0
        pot_size = 900.0
        is_pot_size_same_as_total_pot_size = False
        guy_to_right_bet_size = False
        has_it_been_three_bet = False
        fold_tracker = {4: False, 5: False, 6: True, 1: True, 2: True, 3: False}
        no_players_to_act_ahead_of_me = 4
        no_players_in_pot = 3
        my_SPR = 0.04
        my_SPR_before_any_betting = 0.09
        stack_tracker_start_of_street = {3: 80.6, 4: 118.5, 5: 38710.0, 6: 73.8, 1: 135.6, 2: 160.5}
        stack_tracker_my_turn_on_flop = {3: 80.6, 4: 115.5, 5: 36910.0, 6: 0, 1: 0, 2: 0}
        SPR_of_table_not_including_me = {3: 0.09, 4: 0.13, 5: 43.01, 6: 0.08, 1: 0.15, 2: 0.18}
        am_i_in_position_to_bettor = False
        extra_information = {'my_on_flop_action': 'CALL', 'i_bet_on_flop': False, 'opp_bet_on_flop': False,
                             'checked_on_flop': True, 'pos_of_bettor_on_flop': None, 'i_bet_on_turn': False,
                             'opp_bet_on_turn': True, 'checked_on_turn': False, 'pos_of_bettor_on_turn': 4}
        # action_on_flop = CALL

        bet_tracker = {2: False, 1: False, 4: True, 5: True, 6:False}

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