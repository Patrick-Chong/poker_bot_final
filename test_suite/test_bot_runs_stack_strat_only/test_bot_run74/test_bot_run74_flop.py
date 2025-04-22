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

    # bot_run74 03:27
    def test_bot_run_scenario1(self):
        """
        I have top set of aces on two-toned flop.

        Other flop I have second nut flush draw with overpair.
        It is a one-toned flop.

        Someone BETs, I should get it in.
        i.e. second nut flush draw with top two pair or overpair -> BET and get it in.
        """
        my_position = 4
        num_list = [14, 14, 12, 9, 8, 7]
        suit_list = ['S', 'H', 'C', 'H', 'C', 'S']
        big_blind = 0.6

        flop1, flop2 = [[13, 'C'], [5, 'S'], [2, 'C']], [[14, 'D'], [8, 'H'], [7, 'D']]
        pot_size = 2.4
        total_pot_including_bets = 4.8
        guy_to_right_bet_size = 2.4
        has_it_been_three_bet = False
        player_plaques = {4: 'grey', 5: 'grey', 6: 'grey', 1: 'blue', 2: 'grey', 3: 'orange'}
        fold_tracker = {5: True, 6: False, 1: False, 2: True, 3: False, 4: False}
        chips_detection = {4: False, 5: False, 6: False, 1: False, 2: False, 3: True}
        no_players_to_act_ahead_of_me = 2
        no_players_in_pot = 4
        my_SPR = 22.25
        my_SPR_before_any_betting = 22.25
        stack_tracker = {4: 53.4, 5: 0, 6: 188.07, 1: 53.4, 2: 0, 3: 15.0}
        SPR_of_table_not_including_me = {5: 0, 6: 78.3625, 1: 22.25, 2: 0, 3: 6.25, 4: 0}
        am_i_in_position_to_bettor = True
        extra_information = {'my_on_flop_action': 'CALL', 'i_bet_on_flop': False, 'opp_bet_on_flop': True,
                             'checked_on_flop': False, 'i_bet_on_turn': True, 'opp_bet_on_turn': True,
                             'checked_on_turn': False, 'my_on_river_action': 'BET'}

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

    # bot_run74 8:21
    def test_bot_run_scenario2(self):
        """

        """
        my_position = 4
        num_list = [12, 10, 8, 3, 2, 2]
        suit_list = ['S', 'D', 'H', 'S', 'S', 'C']
        big_blind = 0.6

        flop1, flop2 = [[13, 'C'], [5, 'S'], [2, 'C']], [[14, 'D'], [8, 'H'], [7, 'D']]
        pot_size = 2.4
        total_pot_including_bets = 4.8
        guy_to_right_bet_size = 2.4
        has_it_been_three_bet = False
        player_plaques = {4: 'grey', 5: 'grey', 6: 'grey', 1: 'blue', 2: 'grey', 3: 'orange'}
        fold_tracker = {5: True, 6: False, 1: False, 2: True, 3: False, 4: False}
        chips_detection = {4: False, 5: False, 6: False, 1: False, 2: False, 3: True}
        no_players_to_act_ahead_of_me = 2
        no_players_in_pot = 4
        my_SPR = 22.25
        my_SPR_before_any_betting = 22.25
        stack_tracker = {4: 53.4, 5: 0, 6: 188.07, 1: 53.4, 2: 0, 3: 15.0}
        SPR_of_table_not_including_me = {5: 0, 6: 78.3625, 1: 22.25, 2: 0, 3: 6.25, 4: 0}
        am_i_in_position_to_bettor = True
        extra_information = {'my_on_flop_action': 'CALL', 'i_bet_on_flop': False, 'opp_bet_on_flop': True,
                             'checked_on_flop': False, 'i_bet_on_turn': True, 'opp_bet_on_turn': True,
                             'checked_on_turn': False, 'my_on_river_action': 'BET'}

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
