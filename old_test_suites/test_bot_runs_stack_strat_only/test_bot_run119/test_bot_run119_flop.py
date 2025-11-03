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

    # bot_run119 03:03
    def test_bot_run_scenario1(self):
        """
        I have top two pair and nut flush draw nothing completed (and overpair).

        Other board top card paired, I am last two act and there is a BET and a
        call. In real life I would defo call at least once.

        Let's say I have an overpair to the paired board - just so that I am drawing to something and
        not completely dead on that board.

        ADDING:
        - If I am last to act, one board paired and I have overpair.
        Other board I have top two pair and nut flush draw (likely have overpair because of overpair on
        other flop which is nice).
        - Note SPR should also be >= 6 lets say, since I want the other person to be able to fold later on.
        - Also, lets say the non pair card is <= 7 so odds are a higher card will come on the turn

        N.B. Doesn't need to be multiway, can be heads up, because if a higher card comes on the board
        pairing flop on the turn, opp will slow down!
        """
        my_position = 3
        num_list = [14, 14, 13, 10, 9, 7]
        suit_list = ['H', 'D', 'S', 'D', 'S', 'S']
        big_blind = 0.1

        flop1, flop2 = [[8, 'H'], [8, 'S'], [4, 'S']], [[10, 'S'], [7, 'D'], [5, 'D']]
        pot_size = 2.7
        total_pot_including_bets = 8.1
        guy_to_right_bet_size = 2.7
        has_it_been_three_bet = False
        player_plaques = {3: 'grey', 4: 'orange', 5: 'grey', 6: 'green', 1: 'grey', 2: 'grey'}
        fold_tracker = {4: False, 5: True, 6: False, 1: True, 2: True, 3: False}
        chips_detection = {3: False, 4: True, 5: False, 6: True, 1: False, 2: False}
        no_players_to_act_ahead_of_me = 0
        no_players_in_pot = 3
        my_SPR = 7.2407407407407405
        my_SPR_before_any_betting = 7.2407407407407405
        stack_tracker = {3: 19.55, 4: 26.43, 5: 0, 6: 8.7, 1: 0, 2: 0}
        SPR_of_table_not_including_me ={4: 10.788888888888888, 5: 0, 6: 4.222222222222221, 1: 0, 2: 0, 3: 0}
        am_i_in_position_to_bettor =False
        extra_information = {'my_on_flop_action': 'FOLD', 'i_bet_on_flop': False, 'opp_bet_on_flop': False, 'checked_on_flop': False, 'i_bet_on_turn': False, 'opp_bet_on_turn': True, 'checked_on_turn': False}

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

# bot_run119 05:17
    def test_bot_run_scenario2(self):
        """
        I have trips tcp with 4 overcards, that's 48% chanves of hitting house by the river.
        And other board I have top two pairs.

        I should BET out.
        """
        my_position = 1
        num_list = [13, 12, 11, 10, 8, 3]
        suit_list = ['D', 'H', 'D', 'H', 'H', 'C']
        big_blind = 0.1

        flop1, flop2 = [[12, 'C'], [8, 'S'], [6, 'C']], [[13, 'H'], [13, 'C'], [6, 'H']]
        pot_size = 2.25
        total_pot_including_bets = 2.25
        guy_to_right_bet_size = 0
        has_it_been_three_bet = False
        player_plaques = {1: 'grey', 2: 'grey', 3: 'grey', 4: 'grey', 5: 'grey', 6: 'grey'}
        fold_tracker = {2: True, 3: False, 4: False, 5: False, 6: False, 1: False}
        chips_detection = {1: False, 2: False, 3: False, 4: False, 5: False, 6: False}
        no_players_to_act_ahead_of_me = 4
        no_players_in_pot = 5
        my_SPR = 868.8888888888889
        my_SPR_before_any_betting = 868.8888888888889
        stack_tracker = {1: 1955.0, 2: 0, 3: 24.09, 4: 7.85, 5: 36.38, 6: 9.99}
        SPR_of_table_not_including_me ={1: 0, 2: 0.0, 3: 10.706666666666667, 4: 3.488888888888889, 5: 16.16888888888889, 6: 4.44}
        am_i_in_position_to_bettor =False
        extra_information = {'my_on_flop_action': 'CALL', 'i_bet_on_flop': False, 'opp_bet_on_flop': False, 'checked_on_flop': True, 'i_bet_on_turn': False, 'opp_bet_on_turn': True, 'checked_on_turn': False}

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

# bot_run119 08:33
    def test_bot_run_scenario3(self):
        """
        I am last to act, have nut wrap on rainbow flop one flop.

        Other flop A2345 straight completed.
        Checked to me -> BET

        Adding:
        - A2345 straight completing, this is different to others completing.
        Someone they are harder to hit and less redraws, especially if straight is CLOSED.

        So in this scenairo make sure that straight is closed for me to SEMI BLUFF.
        It makes a difference for sure, especially if someone has a flush draw to go with
        open straight draw, then they will continue and we dont want that.
        """
        my_position = 6
        num_list = [13, 12, 11, 11, 3, 2]
        suit_list = ['H', 'C', 'H', 'D', 'H', 'D']
        big_blind = 0.1

        flop1, flop2 = [[14, 'D'], [4, 'C'], [3, 'C']], [[14, 'H'], [10, 'D'], [2, 'S']]
        pot_size = 1.8
        total_pot_including_bets = 1.8
        guy_to_right_bet_size = 0
        has_it_been_three_bet = False
        player_plaques = {6: 'grey', 1: 'grey', 2: 'blue', 3: 'blue', 4: 'grey', 5: 'grey'}
        fold_tracker = {1: False, 2: False, 3: False, 4: False, 5: False, 6: False}
        chips_detection = {6: False, 1: False, 2: False, 3: False, 4: False, 5: False}
        no_players_to_act_ahead_of_me = 0
        no_players_in_pot = 6
        my_SPR = 10.944444444444445
        my_SPR_before_any_betting = 10.944444444444445
        stack_tracker = {6: 19.7, 1: 6.1, 2: 23.63, 3: 6.55, 4: 38.05, 5: 8.04}
        SPR_of_table_not_including_me ={6: 0, 1: 3.3888888888888884, 2: 13.127777777777776, 3: 3.638888888888889, 4: 21.138888888888886, 5: 4.466666666666666}
        am_i_in_position_to_bettor =False
        extra_information = {'my_on_flop_action': 'CALL', 'i_bet_on_flop': False, 'opp_bet_on_flop': False, 'checked_on_flop': True, 'i_bet_on_turn': False, 'opp_bet_on_turn': False, 'checked_on_turn': True, 'my_on_river_action': 'FOLD'}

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
