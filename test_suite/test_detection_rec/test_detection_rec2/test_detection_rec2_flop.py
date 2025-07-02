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

    # dr2 scenario1 00:00
    def test_bot_run_scenario1(self):
        """
        I have trips tcp 4 overcards, other flop nothing completed.

        Someone before me BET, they have SPR >= 4 (IMPORTANT).
        Worth a call. 99% they are playing the trips board, and if I hit house, I have a good chance of stacking them if I hit house.
        And given fact I am IP is big, and should DEFO call.

        Importantly 4 or more overs if I dont have something strong on other flop, and other flop nothing completed,
        and SPR of me and opponent betting needs to be >= 4

        N.B. If I am OOP, there are better spots I believe, FOLD it.
        This is in line with betting and raising with made strong hands or huge draws, folding rest.
        """
        my_position = 2
        num_list = [13, 8, 7, 6, 6, 5]
        suit_list = ['D', 'H', 'C', 'S', 'C', 'H']
        big_blind = 0.2

        flop1, flop2 =[[8, 'D'], [8, 'S'], [4, 'D']], [[12, 'S'], [7, 'D'], [3, 'D']]
        pot_size = 4.2
        guy_to_right_bet_size = 4.2
        has_it_been_three_bet = False
        no_players_to_act_ahead_of_me = 2
        no_players_in_pot = 4
        my_SPR = 10
        my_SPR_before_any_betting = 10
        SPR_of_table_not_including_me = {3: 10, 4: 6, 5: 6, 6: 6, 1: 9}
        bet_tracker = {3: False, 4: False, 5: False, 6:False, 1: True}
        am_i_in_position_to_bettor = True
        extra_information = {'my_on_flop_action': False, 'i_bet_on_flop': False, 'opp_bet_on_flop': False,
                             'checked_on_flop': False, 'i_bet_on_turn': False, 'opp_bet_on_turn': True,
                             'checked_on_turn': False, 'my_on_river_action': 'FOLD'}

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

    # dr2 scenario2 2:42
    def test_bot_run_scenario2(self):
        """
        I have top set nut wrap draw on one flop (small straight completed)

        Other flop I have nut wrap with some flush draw (baby in this scenario)

        I have enough equity to get it in.
        Defo enough to even get it in.
        """
        my_position = 2
        num_list = [9, 8, 8, 7, 6, 6]
        suit_list = ['H', 'H', 'D', 'D', 'S', 'D']
        big_blind = 0.2

        flop1, flop2 = [[14, 'D'], [7, 'H'], [5, 'D']], [[6, 'C'], [5, 'H'], [2, 'C']]
        pot_size = 1.5
        guy_to_right_bet_size = False
        has_it_been_three_bet = False
        no_players_to_act_ahead_of_me = 3
        no_players_in_pot = 5
        my_SPR = 34.86666666666667
        my_SPR_before_any_betting = 34.86666666666667
        bet_tracker = {1:False, 3:False, 4:False, 5:False, 6:False}
        SPR_of_table_not_including_me = {2: 0, 3: 37.06666666666667, 4: 32.53333333333333, 5: 18.866666666666667,
                                         6: 0.0, 1: 26.2}
        am_i_in_position_to_bettor = False
        extra_information = {'my_on_flop_action': 'CALL', 'i_bet_on_flop': False, 'opp_bet_on_flop': False,
                             'checked_on_flop': True, 'pos_of_bettor_on_flop': None}

        hand_ratings_board1_summary, hand_ratings_board2_summary, AMHOF = self.set_up_fill_flop_ratings(num_list,
                                                                                                        suit_list,
                                                                                                        flop1, flop2,
                                                                                                        my_position,
                                                                                                        extra_information)

        action_on_flop, check_raise_hand_condition = self.analyse_flop(guy_to_right_bet_size, pot_size, my_position,
                                                                       num_list, suit_list, big_blind,
                                                                       hand_ratings_board1_summary,
                                                                       hand_ratings_board2_summary, AMHOF,
                                                                       extra_information, no_players_to_act_ahead_of_me,
                                                                       my_SPR,
                                                                       my_SPR_before_any_betting, has_it_been_three_bet,
                                                                       no_players_in_pot, SPR_of_table_not_including_me,
                                                                       am_i_in_position_to_bettor, bet_tracker)
        breakpoint()
        assert action_on_flop == 'BET'
        assert check_raise_hand_condition

# dr2 scenario3 15:52
    def test_bot_run_scenario3(self):
        """
        I top two pair with nut flush draw one flop, other flop nothing completed
        I have two pair with top pair.
        Both flops are draw heavy, which is fine.

        I am last to act, there is a BET and a CALL, so two people interested in pot.
        Everyone's SPR is high. Should defo call, writing this unit test to check
        that it does call.

        It is calling. It hit a different error which is now fixed in the code.
        """
        my_position = 5
        num_list = [14, 13, 10, 9, 7, 3]
        suit_list = ['S', 'H', 'H', 'C', 'C', 'S']
        big_blind = 0.2

        flop1, flop2 = [[9, 'D'], [4, 'D'], [3, 'H']], [[10, 'S'], [9, 'H'], [5, 'S']]
        pot_size = 3.6
        guy_to_right_bet_size = True
        has_it_been_three_bet = False
        no_players_to_act_ahead_of_me = 0
        no_players_in_pot = 3
        my_SPR = 5
        my_SPR_before_any_betting = 14
        bet_tracker = {1: False, 2:False, 3: True, 4: False, 6: True}
        SPR_of_table_not_including_me = {6: 10, 1: 0, 2: 0, 3: 12, 4: 0}
        am_i_in_position_to_bettor = False
        extra_information = {'my_on_flop_action': 'CALL', 'i_bet_on_flop': False, 'opp_bet_on_flop': False,
                             'checked_on_flop': True, 'pos_of_bettor_on_flop': None}

        hand_ratings_board1_summary, hand_ratings_board2_summary, AMHOF = self.set_up_fill_flop_ratings(num_list,
                                                                                                        suit_list,
                                                                                                        flop1, flop2,
                                                                                                        my_position,
                                                                                                        extra_information)

        action_on_flop, check_raise_hand_condition = self.analyse_flop(guy_to_right_bet_size, pot_size, my_position,
                                                                       num_list, suit_list, big_blind,
                                                                       hand_ratings_board1_summary,
                                                                       hand_ratings_board2_summary, AMHOF,
                                                                       extra_information, no_players_to_act_ahead_of_me,
                                                                       my_SPR,
                                                                       my_SPR_before_any_betting, has_it_been_three_bet,
                                                                       no_players_in_pot, SPR_of_table_not_including_me,
                                                                       am_i_in_position_to_bettor, bet_tracker)
        breakpoint()
        assert action_on_flop == 'BET'
        assert check_raise_hand_condition
