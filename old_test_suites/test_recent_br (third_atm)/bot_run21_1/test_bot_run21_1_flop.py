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

    # bot_run21_1 9:20
    def test_bot_run_scenario1(self):
        """
        I have K 3 on K 3 3 flop, and someone with small stack bets, and I fold.
        I am in position to them.
        Other flop nothing is completed.

        Two things to code:
        1) If not already there you should code board paired with non-paired card is high, so it is 'made'
        (Done- called it 'flopped_locked_house_bcp_above_queen_gen')
        2) Should be able to detect smaller stack.
        (See last note on this function comment)

        The decision making should be that if it's a small stack I don't mind calling and then calling it off.

        If it is a bigger stack, then consider folding down the line; I could improve on other flop, since it is not completed.

        N.B. Can differentiate smaller stack if my stack is 10X their stack. Mainly because I don't plan on running bot with massive stack.
        """
        my_position = 2
        num_list = [13, 11, 10, 9, 7, 3]
        suit_list = ['C', 'S', 'H', 'D', 'D', 'S']
        big_blind = 0.2

        flop1, flop2 = [[13, 'D'], [3, 'D'], [3, 'H']], [[8, 'H'], [4, 'S'], [2, 'C']]
        biggest_bet = 1.3000000000000007
        pot_size = 1.25
        guy_to_right_bet_size = True
        has_it_been_three_bet = False
        fold_tracker = {3: False, 4: True, 5: False, 6: False, 1: False, 2: False}
        no_players_to_act_ahead_of_me = 4
        no_players_in_pot = 5
        my_SPR = 66.31
        my_SPR_before_any_betting = 68.96
        stack_tracker_start_of_street = {2: 86.2, 3: 20.7, 4: 0, 5: 4719.0, 6: 65.5, 1: 6.9}
        stack_tracker_my_turn_on_flop = {2: 86.2, 3: 20.7, 4: 0, 5: 4719.0, 6: 65.5, 1: 5.6}
        SPR_of_table_not_including_me = {3: 16.56, 4: 0.0, 5: 3775.2, 6: 52.4, 1: 5.52}
        am_i_in_position_to_bettor = True
        extra_information = {'my_on_flop_action': 'FOLD', 'i_bet_on_flop': False, 'opp_bet_on_flop': False,
                             'checked_on_flop': False, 'pos_of_bettor_on_flop': 1}
        # action_on_flop = FOLD
        bet_tracker = {5: False, 3: False, 1: True, 4: False, 6: False}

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

    # bot_run21_1 24:38
    def test_bot_run_scenario2(self):
        """
       I have nut flush draw AKQJ10 nut wrap.
       Other flop I have flush draw above 10, and some wrap - K J 9 on Q 10 board.

       I am first to act in full ring table - I should BET, and build a pot.
       Regardless of what happens I have enough equity.
        """
        my_position = 1
        num_list = [13, 11, 10, 9, 6, 3]
        suit_list = ['C', 'S', 'D', 'C', 'D', 'S']
        big_blind = 0.2

        flop1, flop2 = [[12, 'S'], [10, 'S'], [2, 'D']], [[14, 'C'], [12, 'H'], [3, 'C']]
        biggest_bet = 0.0
        pot_size = 3.0
        is_pot_size_same_as_total_pot_size = True
        guy_to_right_bet_size = False
        has_it_been_three_bet = False
        fold_tracker = {2: False, 3: False, 4: False, 5: False, 6: False, 1: False}
        no_players_to_act_ahead_of_me = 5
        no_players_in_pot = 6
        my_SPR = 27.73
        my_SPR_before_any_betting = 27.73
        stack_tracker_start_of_street = {1: 83.2, 2: 27.2, 3: 11.5, 4: 35.1, 5: 31.6, 6: 5.4}
        stack_tracker_my_turn_on_flop = {1: 83.2, 2: 27.2, 3: 11.5, 4: 35.1, 5: 31.6, 6: 5.4}
        SPR_of_table_not_including_me = {2: 9.07, 3: 3.83, 4: 11.7, 5: 10.53, 6: 1.8}
        am_i_in_position_to_bettor = False
        extra_information = {'my_on_flop_action': 'CALL', 'i_bet_on_flop': False, 'opp_bet_on_flop': False,
                             'checked_on_flop': True, 'pos_of_bettor_on_flop': None, 'i_bet_on_turn': False,
                             'opp_bet_on_turn': True, 'checked_on_turn': False, 'pos_of_bettor_on_turn': 2}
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

    # bot_run21_1 15:19
    def test_bot_run_scenario4(self):
        """
        I have top set of aces on both flops.

        One flop rainbow I have inside straight draw to AKQJ10.

        Other flop I have inside straight draw to nut straight.

        Should code out what hands you want to get in with top sets on both flops;

        If you think about it, on the flop you have a combined equity of 50% already to hit at least one of the houses by the river.
        So tbh, you can BET and get it in with anything.

        Make it a caveat to be cautious if straights or flushes are completed, then you may be behind, but not too far.

        So let's say if one flop something is completed, then you want something extra.
        You will continue regardless, but don't just want to get it in?

        Like in this scenario, the straight is completed on one of the flops.

        It is betting!
        Make sure to check the turn.
        """
        my_position = 3
        num_list = [14, 14, 12, 12, 8, 6]
        suit_list = ['S', 'D', 'H', 'C', 'S', 'C']
        big_blind = 0.2

        flop1, flop2 = [[14, 'H'], [13, 'S'], [11, 'D']], [[14, 'C'], [9, 'D'], [5, 'D']]
        biggest_bet = 0.3000000000000007
        pot_size = 1.8
        is_pot_size_same_as_total_pot_size = True
        guy_to_right_bet_size = False
        has_it_been_three_bet = False
        fold_tracker = {4: False, 5: False, 6: False, 1: False, 2: False, 3: False}
        no_players_to_act_ahead_of_me = 3
        no_players_in_pot = 6
        my_SPR = 284.33
        my_SPR_before_any_betting = 47.39
        stack_tracker_start_of_street = {3: 85.3, 4: 30.8, 5: 17.7, 6: 39.0, 1: 58.6, 2: 8.8}
        stack_tracker_my_turn_on_flop = {3: 85.3, 4: 30.8, 5: 17.7, 6: 39.0, 1: 58.6, 2: 8.5}
        SPR_of_table_not_including_me = {4: 17.11, 5: 9.83, 6: 21.67, 1: 32.56, 2: 4.89}
        am_i_in_position_to_bettor = False
        extra_information = {'my_on_flop_action': 'BET', 'i_bet_on_flop': True, 'opp_bet_on_flop': False,
                             'checked_on_flop': False, 'pos_of_bettor_on_flop': None, 'i_bet_on_turn': True,
                             'opp_bet_on_turn': True, 'checked_on_turn': False, 'pos_of_bettor_on_turn': 1}
        # action_on_flop = BET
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