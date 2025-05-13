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

    # bot_run103 00:00
    def test_bot_run_scenario1(self):
        """
        ..... not a scenario below remove
        """
        my_position = 6
        num_list = [14, 13, 12, 8, 7, 2]
        suit_list = ['C', 'H', 'S', 'C', 'C', 'H']
        big_blind = 0.2

        flop1, flop2 = [[13, 'S'], [5, 'D'], [3, 'C']], [[6, 'S'], [5, 'H'], [4, 'H']]
        pot_size = 3.75
        total_pot_including_bets = 11.25
        guy_to_right_bet_size = 3.75
        has_it_been_three_bet = False
        player_plaques = {6: 'blue', 1: 'blue', 2: 'grey', 3: 'orange', 4: 'green', 5: None}
        fold_tracker = {1: False, 2: False, 3: True, 4: False, 5: False, 6: False}
        chips_detection = {6: False, 1: False, 2: False, 3: False, 4: True, 5: True}
        no_players_to_act_ahead_of_me = 2
        no_players_in_pot = 5
        my_SPR = 19
        my_SPR_before_any_betting = 19
        stack_tracker = {6: 15.35, 1: 11.08, 2: 42.23, 3: 25.79, 4: 3112.0, 5: 31.65}
        SPR_of_table_not_including_me = {6: 0, 1: 5.276190476190476, 2: 20.109523809523807, 3: 12.28095238095238,
                                         4: 1481.904761904762, 5: 15.07142857142857}
        am_i_in_position_to_bettor = False
        extra_information = {'my_on_flop_action': 'CALL', 'i_bet_on_flop': False, 'opp_bet_on_flop': False,
                             'checked_on_flop': True, 'i_bet_on_turn': False, 'opp_bet_on_turn': False,
                             'checked_on_turn': True, 'my_on_river_action': 'FOLD'}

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

    # bot_run103 04:35
    def test_bot_run_scenario2(self):
        """
        I am expecting semi bluff, last to act with trips.

        It's worth a semi-bluff because even though I don't have house,
        if non-paired card is high, the other person who has trips is likely to fold to a bet
        since they checked before me.

        Adding:
        - blanket BET if I am in position with trips, and checked to me.
        """
        my_position = 6
        num_list = [14, 13, 9, 5, 4, 4]
        suit_list = ['S', 'S', 'H', 'H', 'H', 'C']
        big_blind = 0.4

        flop1, flop2 = [[10, 'S'], [8, 'D'], [6, 'H']], [[12, 'S'], [9, 'D'], [9, 'C']]
        pot_size = 4.2
        total_pot_including_bets = 4.2
        guy_to_right_bet_size = 0
        has_it_been_three_bet = False
        player_plaques = {6: 'grey', 1: 'grey', 2: 'blue', 3: 'blue', 4: 'grey', 5: 'grey'}
        fold_tracker = {1: False, 2: False, 3: False, 4: False, 5: False, 6: False}
        chips_detection = {6: False, 1: False, 2: False, 3: False, 4: False, 5: False}
        no_players_to_act_ahead_of_me = 0
        no_players_in_pot = 6
        my_SPR = 14.65
        my_SPR_before_any_betting = 14.65
        stack_tracker = {6: 61.53, 1: 60.17, 2: 18.7, 3: 52.29, 4: 78.58, 5: 120.77}
        SPR_of_table_not_including_me = {6: 0, 1: 14.326190476190476, 2: 4.452380952380952, 3: 12.45,
                                         4: 18.70952380952381, 5: 28.754761904761903}
        am_i_in_position_to_bettor = False
        extra_information = {'my_on_flop_action': 'CALL', 'i_bet_on_flop': False, 'opp_bet_on_flop': False,
                             'checked_on_flop': True, 'i_bet_on_turn': False, 'opp_bet_on_turn': False,
                             'checked_on_turn': True, 'my_on_river_action': 'FOLD'}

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

    # bot_run103 07:15
    def test_bot_run_scenario3(self):
        """
        Checking that I call the BET.

        Yes, it calls, I am happy, check on the turn that it calls too because I have just top pair on other turn.

        """
        my_position = 5
        num_list = [14, 14, 13, 12, 11, 4]
        suit_list = ['H', 'D', 'H', 'S', 'C', 'D']
        big_blind = 0.4

        flop1, flop2 = [[9, 'C'], [5, 'S'], [2, 'H']], [[11, 'S'], [10, 'H'], [7, 'H']]
        pot_size = 4.2
        total_pot_including_bets = 8.4
        guy_to_right_bet_size = 4.2
        has_it_been_three_bet = False
        player_plaques = {6: 'blue', 1: 'blue', 2: 'orange', 3: 'grey', 4: None, 5: None}
        no_players_to_act_ahead_of_me = 3
        no_players_in_pot = 5
        my_SPR = 10
        my_SPR_before_any_betting = 10
        stack_tracker = {6: 61.53, 1: 60.17, 2: 18.7, 3: 52.29, 4: 78.58, 5: 120.77}
        SPR_of_table_not_including_me = {6: 0, 1: 14.326190476190476, 2: 4.452380952380952, 3: 12.45,
                                         4: 18.70952380952381, 5: 28.754761904761903}
        am_i_in_position_to_bettor = False
        extra_information = {'my_on_flop_action': 'CALL', 'i_bet_on_flop': False, 'opp_bet_on_flop': False,
                             'checked_on_flop': True, 'i_bet_on_turn': False, 'opp_bet_on_turn': False,
                             'checked_on_turn': True, 'my_on_river_action': 'FOLD'}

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