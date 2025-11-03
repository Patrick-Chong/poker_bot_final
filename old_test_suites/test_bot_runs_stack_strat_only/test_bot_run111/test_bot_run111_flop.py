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

    # bot_run111 9:07
    def test_bot_run_scenario1(self):
        """
        I have closed nut straight one flop, and other one top pair with flush draw above 10.

        # TODO: worth adding if I have overcards/top pair to the board, this makes a difference, especially when one board is completed!

        """
        my_position = 6
        num_list = [14, 12, 11, 10, 9, 7]
        suit_list = ['C', 'S', 'H', 'H', 'D', 'S']
        big_blind = 0.2

        flop1, flop2 = [[12, 'H'], [3, 'S'], [2, 'S']], [[11, 'C'], [9, 'H'], [8, 'C']]
        pot_size = 2.1
        total_pot_including_bets = 2.1
        guy_to_right_bet_size = 0
        has_it_been_three_bet = False
        player_plaques = {6: 'grey', 1: 'grey', 2: 'blue', 3: 'blue', 4: 'grey', 5: 'grey'}
        fold_tracker = {1: False, 2: False, 3: False, 4: False, 5: False, 6: False}
        chips_detection = {6: False, 1: False, 2: False, 3: False, 4: False, 5: False}
        no_players_to_act_ahead_of_me = 0
        no_players_in_pot = 6
        my_SPR = 7.309523809523809
        my_SPR_before_any_betting = 7.309523809523809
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

    # bot_run111 12:26
    def test_bot_run_scenario2(self):
        """
        Someone min bet 0.2 and pot is 4.8 and I fold because nothing rated.

        I have second nut flush draw with two pair with top pair.
        ADDING this as weaker draw.

        Another thought came to mind is that if not real bet and NEITHER FLOPS COMPLETED, I should call.
        """
        my_position = 5
        num_list = [13, 11, 9, 7, 7, 3]
        suit_list = ['D', 'C', 'D', 'S', 'D', 'H']
        big_blind = 0.2

        flop1, flop2 = [[12, 'C'], [9, 'S'], [4, 'D']], [[11, 'D'], [6, 'S'], [3, 'D']]
        pot_size = 4.8
        total_pot_including_bets = 5.2
        guy_to_right_bet_size = 4.8
        has_it_been_three_bet = False
        player_plaques = {5: 'grey', 6: 'grey', 1: 'blue', 2: 'blue', 3: 'orange', 4: 'green'}
        fold_tracker = {6: False, 1: False, 2: False, 3: False, 4: False, 5: False}
        chips_detection = {5: False, 6: False, 1: False, 2: False, 3: True, 4: True}
        no_players_to_act_ahead_of_me = 3
        no_players_in_pot = 6
        my_SPR = 2.6708333333333334
        my_SPR_before_any_betting = 2.6708333333333334
        stack_tracker = {5: 12.82, 6: 8.46, 1: 13.62, 2: 26.25, 3: 58.59, 4: 31.28}
        SPR_of_table_not_including_me = {6: 1.7625000000000002, 1: 2.8375, 2: 5.46875, 3: 11.289583333333335,
                                         4: 5.6000000000000005, 5: 0}
        am_i_in_position_to_bettor = True
        extra_information = {'my_on_flop_action': 'FOLD', 'i_bet_on_flop': False, 'opp_bet_on_flop': False,
                             'checked_on_flop': False, 'i_bet_on_turn': False, 'opp_bet_on_turn': True,
                             'checked_on_turn': False, 'my_on_river_action': 'FOLD'}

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
