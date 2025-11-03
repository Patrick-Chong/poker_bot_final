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
                     hand_ratings_board1_summary, hand_ratings_board2_summary, AMHOF,
                     extra_information, no_players_to_act_ahead_of_me, my_SPR,
                     my_SPR_before_any_betting, has_it_been_three_bet, player_plaques,
                     no_players_in_pot, total_pot_including_bets, SPR_of_table_not_including_me, am_i_in_position_to_bettor):
        AFD = AnalyseFlopDecision(guy_to_right_bet_size, pot_size, my_position, num_list, suit_list, big_blind)
        action_on_flop, check_raise_hand_condition = AFD.analyse_action_on_flop(hand_ratings_board1_summary, hand_ratings_board2_summary,
                                                                                AMHOF, guy_to_right_bet_size, no_players_to_act_ahead_of_me,
                                                                                my_SPR, my_SPR_before_any_betting, extra_information, has_it_been_three_bet,
                                                                                SPR_of_table_not_including_me, my_position, player_plaques, no_players_in_pot,
                                                                                pot_size, total_pot_including_bets, am_i_in_position_to_bettor)

        return action_on_flop, check_raise_hand_condition


class TestScenarios(TestFlopScenarios):

    # bot_run81 04:36
    def test_bot_run_scenario1(self):
        """
        I didn't check for second nut flush that I have two of the suits, fixed now.
        """
        my_position = 6
        num_list = [13, 12, 10, 8, 3, 2]
        suit_list = ['S', 'D', 'D', 'H', 'C', 'D']
        big_blind = 0.1

        flop1, flop2 = [[11, 'S'], [5, 'S'], [4, 'S']], [[10, 'S'], [9, 'D'], [5, 'D']]
        pot_size = 1.8
        total_pot_including_bets = 1.8
        guy_to_right_bet_size = 0
        has_it_been_three_bet = False
        player_plaques = {6: 'grey', 1: 'grey', 2: 'grey', 3: 'blue', 4: 'grey', 5: 'grey'}
        fold_tracker = {1: True, 2: True, 3: False, 4: False, 5: False, 6: False}
        chips_detection = {6: False, 1: False, 2: False, 3: False, 4: False, 5: False}
        no_players_to_act_ahead_of_me = 0
        no_players_in_pot = 4
        my_SPR = 11.477777777777778
        my_SPR_before_any_betting = 11.477777777777778
        stack_tracker = {6: 20.66, 1: 0, 2: 0, 3: 15.24, 4: 29.86, 5: 18.16}
        SPR_of_table_not_including_me ={6: 0, 1: 0.0, 2: 0.0, 3: 8.466666666666667, 4: 16.58888888888889, 5: 10.088888888888889}
        am_i_in_position_to_bettor =True
        extra_information = {'my_on_flop_action': 'BET', 'i_bet_on_flop': True, 'opp_bet_on_flop': False, 'checked_on_flop': False, 'i_bet_on_turn': False, 'opp_bet_on_turn': True, 'checked_on_turn': False, 'my_on_river_action': 'FOLD'}
        hand_ratings_board1_summary, hand_ratings_board2_summary, AMHOF = self.set_up_fill_flop_ratings(num_list, suit_list, flop1, flop2, my_position, extra_information)

        action_on_flop, check_raise_hand_condition = self.analyse_flop(guy_to_right_bet_size, pot_size, my_position, num_list, suit_list, big_blind,
                                                                       hand_ratings_board1_summary, hand_ratings_board2_summary, AMHOF,
                                                                       extra_information, no_players_to_act_ahead_of_me, my_SPR,
                                                                       my_SPR_before_any_betting, has_it_been_three_bet, player_plaques,
                                                                       no_players_in_pot, total_pot_including_bets, SPR_of_table_not_including_me,
                                                                       am_i_in_position_to_bettor)
        breakpoint()
        assert action_on_flop == 'BET'
        assert check_raise_hand_condition

    # bot_run81 05:59
    def test_bot_run_scenario2(self):
        """
        Flush draw on straight completed flop one flop, other one is not completed -> BET.
        I am in position and checked to me, and <= 3 players in pot.
        Let's add that I am last to act**
        """
        my_position = 6
        num_list = [14, 14, 14, 14, 5, 4]
        suit_list = ['S', 'H', 'C', 'D', 'D', 'S']
        big_blind = 0.1

        flop1, flop2 = [[11, 'C'], [10, 'H'], [5, 'S']], [[8, 'S'], [6, 'S'], [5, 'H']]
        pot_size = 0.36
        total_pot_including_bets = 0.36
        guy_to_right_bet_size = 0
        has_it_been_three_bet = False
        player_plaques = {6: 'grey', 1: 'grey', 2: 'grey', 3: 'grey', 4: 'grey', 5: 'grey'}
        fold_tracker = {1: True, 2: True, 3: True, 4: False, 5: False, 6: False}
        chips_detection = {6: False, 1: False, 2: False, 3: False, 4: False, 5: False}
        no_players_to_act_ahead_of_me = 0
        no_players_in_pot = 3
        my_SPR = 55.22222222222222
        my_SPR_before_any_betting = 55.22222222222222
        stack_tracker = {6: 19.88, 1: 0, 2: 0, 3: 0, 4: 32.19, 5: 20.47}
        SPR_of_table_not_including_me ={6: 0, 1: 0.0, 2: 0.0, 3: 0.0, 4: 89.41666666666666, 5: 56.86111111111111}
        am_i_in_position_to_bettor =True
        extra_information = {'my_on_flop_action': 'CALL', 'i_bet_on_flop': False, 'opp_bet_on_flop': False, 'checked_on_flop': True, 'i_bet_on_turn': False, 'opp_bet_on_turn': True, 'checked_on_turn': False, 'my_on_river_action': 'FOLD'}

        hand_ratings_board1_summary, hand_ratings_board2_summary, AMHOF = self.set_up_fill_flop_ratings(num_list, suit_list, flop1, flop2, my_position, extra_information)

        action_on_flop, check_raise_hand_condition = self.analyse_flop(guy_to_right_bet_size, pot_size, my_position, num_list, suit_list, big_blind,
                                                                       hand_ratings_board1_summary, hand_ratings_board2_summary, AMHOF,
                                                                       extra_information, no_players_to_act_ahead_of_me, my_SPR,
                                                                       my_SPR_before_any_betting, has_it_been_three_bet, player_plaques,
                                                                       no_players_in_pot, total_pot_including_bets, SPR_of_table_not_including_me,
                                                                       am_i_in_position_to_bettor)
        breakpoint()
        assert action_on_flop == 'BET'
        assert check_raise_hand_condition

    # bot_run81 08:58
    def test_bot_run_scenario3(self):
        """
        I have nut house with overhouse avail one flop.
        Other flop second nut flush draw with inside straight draw.
        """
        my_position = 1
        num_list = [14, 13, 8, 8, 5, 3]
        suit_list = ['H', 'D', 'C', 'D', 'D', 'S']
        big_blind = 0.1

        flop1, flop2 = [[5, 'S'], [3, 'C'], [3, 'D']], [[12, 'H'], [10, 'D'], [2, 'D']]
        pot_size = 0.45
        total_pot_including_bets = 0.45
        guy_to_right_bet_size = 0
        has_it_been_three_bet = False
        player_plaques = {1: 'grey', 2: 'grey', 3: 'grey', 4: 'grey', 5: 'grey', 6: 'grey'}
        fold_tracker = {2: True, 3: True, 4: True, 5: False, 6: False, 1: False}
        chips_detection = {1: False, 2: False, 3: False, 4: False, 5: False, 6: False}
        no_players_to_act_ahead_of_me = 2
        no_players_in_pot = 3
        my_SPR = 44.111111111111114
        my_SPR_before_any_betting = 44.111111111111114
        stack_tracker = {1: 19.85, 2: 0, 3: 0, 4: 0, 5: 33.03, 6: 19.96}
        SPR_of_table_not_including_me ={1: 0, 2: 0.0, 3: 0.0, 4: 0.0, 5: 73.4, 6: 44.355555555555554}
        am_i_in_position_to_bettor =False
        extra_information = {'my_on_flop_action': 'CALL', 'i_bet_on_flop': False, 'opp_bet_on_flop': False, 'checked_on_flop': True, 'i_bet_on_turn': False, 'opp_bet_on_turn': False, 'checked_on_turn': True, 'my_on_river_action': 'CALL'}
        hand_ratings_board1_summary, hand_ratings_board2_summary, AMHOF = self.set_up_fill_flop_ratings(num_list, suit_list, flop1, flop2, my_position, extra_information)

        action_on_flop, check_raise_hand_condition = self.analyse_flop(guy_to_right_bet_size, pot_size, my_position, num_list, suit_list, big_blind,
                                                                       hand_ratings_board1_summary, hand_ratings_board2_summary, AMHOF,
                                                                       extra_information, no_players_to_act_ahead_of_me, my_SPR,
                                                                       my_SPR_before_any_betting, has_it_been_three_bet, player_plaques,
                                                                       no_players_in_pot, total_pot_including_bets, SPR_of_table_not_including_me,
                                                                       am_i_in_position_to_bettor)
        breakpoint()
        assert action_on_flop == 'BET'
        assert check_raise_hand_condition
