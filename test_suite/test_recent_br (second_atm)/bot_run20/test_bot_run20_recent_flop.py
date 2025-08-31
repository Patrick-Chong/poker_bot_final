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

    # bot_run20 07:28
    def test_bot_run_scenario1(self):
        """
        I have top set one flop, other straight completed
        """
        my_position = 1
        num_list = [14, 12, 12, 10, 9, 6]
        suit_list = ['C', 'S', 'C', 'S', 'S', 'S']
        big_blind = 0.2

        flop1, flop2 =[[13, 'C'], [10, 'H'], [9, 'C']], [[14, 'D'], [12, 'H'], [2, 'S']]
        pot_size = 2
        guy_to_right_bet_size = False
        has_it_been_three_bet = False
        no_players_to_act_ahead_of_me = 4
        no_players_in_pot = 5
        my_SPR = 20
        my_SPR_before_any_betting = 20
        SPR_of_table_not_including_me = {6: 14.72, 1: 0.0, 2: 12.0, 3: 8.88, 4: 13.6}
        am_i_in_position_to_bettor = False
        extra_information = {'my_on_flop_action': 'CALL', 'i_bet_on_flop': False, 'opp_bet_on_flop': False,
                             'checked_on_flop': True, 'pos_of_bettor_on_flop': None}
        # action_on_flop = CALL
        bet_tracker = { 3: False, 5: False, 4: False, 6: False, 2: False}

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

# bot_run20 09:40
    def test_bot_run_scenario2(self):
        """
        We are full-ring, someone behind me bet. Our SPR's are quite high (around 11 between us).

        Both flops rainbow, I have top two pair one flop, other flop top pair.
        One flop I have nut straight draw.

        I have backdoor flush draw on both flops.

        CODING:
        - rainbow both flops
        - open ended straight draw on one, and top two pair on the other
        - Two backdoor flush draws in total across both boards.
        - I am in position to BETTOR.
        - SPR >= 7 (7 kind of made up but some logic in that I want to be able to call one more bet on the turn and leave an SPR on 1 on the river)
        """
        my_position = 5
        num_list = [14, 12, 11, 10, 5, 4]
        suit_list = ['C', 'S', 'S', 'S', 'S', 'C']
        big_blind = 0.2

        flop1, flop2 =[[10, 'C'], [4, 'S'], [3, 'H']], [[11, 'C'], [9, 'S'], [6, 'D']]
        biggest_bet = 2.4999999999999964
        pot_size = 2.5
        is_pot_size_same_as_total_pot_size = False
        guy_to_right_bet_size = True
        has_it_been_three_bet = False
        fold_tracker = {6: False, 1: True, 2: False, 3: False, 4: False, 5: False}
        no_players_to_act_ahead_of_me = 4
        no_players_in_pot = 5
        my_SPR = 15.8
        my_SPR_before_any_betting = 15.8
        stack_tracker_start_of_street = {5: 39.5, 6: 31.4, 1: 0, 2: 14.2, 3: 41.2, 4: 33.3}
        stack_tracker_my_turn_on_flop = {5: 39.5, 6: 31.4, 1: 0, 2: 14.2, 3: 41.2, 4: 30.8}
        SPR_of_table_not_including_me = {6: 12.56, 1: 0.0, 2: 5.68, 3: 16.48, 4: 13.32}
        am_i_in_position_to_bettor = True
        extra_information = {'my_on_flop_action': 'FOLD', 'i_bet_on_flop': False, 'opp_bet_on_flop': False,
                             'checked_on_flop': False, 'pos_of_bettor_on_flop': 4, 'i_bet_on_turn': False,
                             'opp_bet_on_turn': False, 'checked_on_turn': True, 'pos_of_bettor_on_turn': None,
                             'my_on_river_action': 'FOLD'}
        # action_on_flop = FOLD
        bet_tracker = { 3: False, 5: False, 4: True, 6: False, 2: False}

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

# bot_run20 13:33
    def test_bot_run_scenario3(self):
        """
        I have top two pair A K one flop nothing completed.

        Other flop I have bottom set and nut flush draw. Someone bets (I don't detect this but they bet 1 into 2.4)

        I am IP (second last to act in full-ring game).

        Checking that I do CALL it.
        """
        my_position = 5
        num_list = [14, 13, 7, 7, 3, 2]
        suit_list = ['H', 'D', 'C', 'D', 'H', 'D']
        big_blind = 0.2

        flop1, flop2 =[[12, 'D'], [8, 'H'], [7, 'H']], [[14, 'S'], [13, 'S'], [5, 'D']]
        biggest_bet = 1.0
        pot_size = 2.4
        is_pot_size_same_as_total_pot_size = False
        guy_to_right_bet_size = True
        has_it_been_three_bet = False
        fold_tracker = {6: False, 1: False, 2: False, 3: False, 4: True, 5: False}
        no_players_to_act_ahead_of_me = 4
        no_players_in_pot = 5
        my_SPR = 39.6
        my_SPR_before_any_betting = 16.5
        SPR_of_table_not_including_me = {6: 12.17, 1: 3.75, 2: 6.96, 3: 15.21, 4: 16.67}
        am_i_in_position_to_bettor = True
        extra_information = {'my_on_flop_action': 'FOLD', 'i_bet_on_flop': False, 'opp_bet_on_flop': False,
                             'checked_on_flop': False, 'pos_of_bettor_on_flop': 4, 'i_bet_on_turn': False,
                             'opp_bet_on_turn': False, 'checked_on_turn': True, 'pos_of_bettor_on_turn': None,
                             'my_on_river_action': 'FOLD'}
        # action_on_flop = FOLD
        bet_tracker = { 3: False, 5: False, 4: False, 6: False, 2: True}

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