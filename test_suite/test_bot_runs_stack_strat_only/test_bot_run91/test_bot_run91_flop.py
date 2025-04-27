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

    # bot_run91 02:35
    def test_bot_run_scenario1(self):
        """
        I have nut wrap on both boards, one is rainbow and other has a flush draw, and I have
        a baby flush draw.
        I am OOP with full ring -> I should BET I believe.

        I would in real life.

        Why BET?
        Because good change on the turn I will have nut straight with something drawing on other turn!
        """
        my_position = 1
        num_list = [13, 9, 8, 6, 5, 3]
        suit_list = ['C', 'C', 'S', 'D', 'D', 'S']
        big_blind = 0.1

        flop1, flop2 = [[13, 'S'], [4, 'S'], [2, 'D']], [[11, 'H'], [4, 'C'], [2, 'S']]
        pot_size = 0.72
        total_pot_including_bets = 0.72
        guy_to_right_bet_size = 0
        has_it_been_three_bet = False
        player_plaques = {1: 'grey', 2: 'grey', 3: 'grey', 4: 'grey', 5: 'grey', 6: 'grey'}
        fold_tracker = {2: False, 3: False, 4: False, 5: False, 6: False, 1: False}
        chips_detection = {1: False, 2: False, 3: False, 4: False, 5: False, 6: False}
        no_players_to_act_ahead_of_me = 5
        no_players_in_pot = 6
        my_SPR = 27.63888888888889
        my_SPR_before_any_betting = 27.63888888888889
        stack_tracker = {1: 19.9, 2: 13.34, 3: 4.86, 4: 15.4, 5: 9.88, 6: 14.17}
        SPR_of_table_not_including_me = {1: 0, 2: 18.52777777777778, 3: 6.750000000000001, 4: 21.38888888888889,
                                         5: 13.722222222222223, 6: 19.680555555555557}
        am_i_in_position_to_bettor = False
        extra_information = {'my_on_flop_action': 'CALL', 'i_bet_on_flop': False, 'opp_bet_on_flop': False,
                             'checked_on_flop': True, 'i_bet_on_turn': False, 'opp_bet_on_turn': True,
                             'checked_on_turn': False}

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

