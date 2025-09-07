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
                     no_players_in_pot, SPR_of_table_not_including_me, am_i_in_position_to_bettor,
                     chips_detection):
        AFD = AnalyseFlopDecision(guy_to_right_bet_size, pot_size, my_position, num_list, suit_list, big_blind)
        action_on_flop, check_raise_hand_condition = AFD.analyse_action_on_flop(hand_ratings_flop1_summary, hand_ratings_flop2_summary,
                                                                               AMHOF, guy_to_right_bet_size, no_players_to_act_ahead_of_me,
                                                                               my_SPR_before_any_betting, extra_information, has_it_been_three_bet,
                                                                               SPR_of_table_not_including_me, my_position, chips_detection, no_players_in_pot,
                                                                               pot_size, am_i_in_position_to_bettor)

        return action_on_flop, check_raise_hand_condition


class TestScenarios(TestFlopScenarios):

    # scenario1 3:06
    def test_bot_run_scenario1(self):
        """
        I have nut house and wrap + flush draw on other flop - GET IT IN.

        It's only calling, I'd like to get it in for sure.

        Codewise:
        - Nut house one flop and other straight/wrap draw + flush draw  OR straight/wrap draw + two pair or better
        """
        my_position = 4
        num_list = [12, 11, 9, 8, 7, 4]
        suit_list = ['S', 'C', 'S', 'D', 'H', 'H']
        big_blind = 0.1

        flop1, flop2 = [[11, 'H'], [10, 'H'], [4, 'D']], [[9, 'C'], [9, 'H'], [7, 'S']]
        pot_size = 0.72
        guy_to_right_bet_size = True
        has_it_been_three_bet = True
        no_players_to_act_ahead_of_me = 1
        no_players_in_pot = 2
        my_SPR = 20
        my_SPR_before_any_betting = 20
        SPR_of_table_not_including_me = {3: 23.17, 5: 4.88, 6: 26.88, 1: 52.33, 2: 24.83}
        chips_detection = {1: False, 2: False, 3: False, 4: False, 5: False, 6: True}
        am_i_in_position_to_bettor = False
        extra_information = {'my_on_flop_action': 'FOLD', 'i_bet_on_flop': False, 'opp_bet_on_flop': False,
                             'checked_on_flop': False, 'pos_of_bettor_on_flop': 2}


        hand_ratings_board1_summary, hand_ratings_board2_summary, AMHOF = self.set_up_fill_flop_ratings(num_list, suit_list, flop1, flop2, my_position, extra_information)

        action_on_flop, check_raise_hand_condition = self.analyse_flop(guy_to_right_bet_size, pot_size, my_position, num_list, suit_list, big_blind,
                                                                       hand_ratings_board1_summary, hand_ratings_board2_summary, AMHOF,
                                                                       extra_information, no_players_to_act_ahead_of_me, my_SPR,
                                                                       my_SPR_before_any_betting, has_it_been_three_bet,
                                                                       no_players_in_pot, SPR_of_table_not_including_me,
                                                                       am_i_in_position_to_bettor, chips_detection)
        breakpoint()
        assert action_on_flop == 'BET'
        assert not check_raise_hand_condition


    # scenario1 15:57
    def test_bot_run_scenario2(self):
        """
        I have top set one flop other flop middle set of kings; there is an ace.

        Someone has three bet.

        The both boards are dry.

        I should 100% be continuing or getting it in. If someone has aces then they have aces.
        """
        my_position = 6
        num_list = [13, 13, 11, 6, 6, 4]
        suit_list = ['S', 'D', 'D', 'S', 'D', 'H']
        big_blind = 0.1

        flop1, flop2 = [[13, 'C'], [7, 'S'], [5, 'H']], [[14, 'C'], [13, 'H'], [2, 'D']]
        pot_size = 1
        guy_to_right_bet_size = True
        has_it_been_three_bet = True
        no_players_to_act_ahead_of_me = 0
        no_players_in_pot = 3
        my_SPR = 20
        my_SPR_before_any_betting = 20
        SPR_of_table_not_including_me = {3: 23.17, 5: 4.88, 6: 26.88, 1: 52.33, 2: 24.83}
        chips_detection = {1: True, 2: False, 3: True, 4: False, 5: False, 6: True}
        am_i_in_position_to_bettor = True
        extra_information = {'my_on_flop_action': 'FOLD', 'i_bet_on_flop': False, 'opp_bet_on_flop': False,
                             'checked_on_flop': False, 'pos_of_bettor_on_flop': 2}


        hand_ratings_board1_summary, hand_ratings_board2_summary, AMHOF = self.set_up_fill_flop_ratings(num_list, suit_list, flop1, flop2, my_position, extra_information)

        action_on_flop, check_raise_hand_condition = self.analyse_flop(guy_to_right_bet_size, pot_size, my_position, num_list, suit_list, big_blind,
                                                                       hand_ratings_board1_summary, hand_ratings_board2_summary, AMHOF,
                                                                       extra_information, no_players_to_act_ahead_of_me, my_SPR,
                                                                       my_SPR_before_any_betting, has_it_been_three_bet,
                                                                       no_players_in_pot, SPR_of_table_not_including_me,
                                                                       am_i_in_position_to_bettor, chips_detection)
        breakpoint()
        assert action_on_flop == 'BET'
        assert not check_raise_hand_condition
