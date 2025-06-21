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
                     my_SPR_before_any_betting, has_it_been_three_bet, player_plaques,
                     no_players_in_pot, total_pot_including_bets, SPR_of_table_not_including_me, am_i_in_position_to_bettor, bet_tracker):
        AFD = AnalyseFlopDecision(guy_to_right_bet_size, pot_size, my_position, num_list, suit_list, big_blind)
        action_on_flop, check_raise_hand_condition = AFD.analyse_action_on_flop(hand_ratings_flop1_summary, hand_ratings_flop2_summary,
                                                                               AMHOF, guy_to_right_bet_size, no_players_to_act_ahead_of_me,
                                                                               my_SPR, my_SPR_before_any_betting, extra_information, has_it_been_three_bet,
                                                                               SPR_of_table_not_including_me, my_position, bet_tracker, no_players_in_pot,
                                                                                pot_size, am_i_in_position_to_bettor)

        return action_on_flop, check_raise_hand_condition


class TestScenarios(TestFlopScenarios):

    # rr1 00:18
    def test_bot_run_scenario1(self):
        """
        Both flops are either one-toned or rainbow, I have top set noth completed one board, other board top two pair
        Full ring table checked to me -> BET
        """
        my_position = 3
        num_list = [14, 14, 13, 12, 9, 8]
        suit_list = ['S', 'D', 'C', 'S', 'H', 'S']
        big_blind = 0.4

        flop1, flop2 =[[14, 'H'], [10, 'C'], [6, 'D']], [[12, 'H'], [9, 'S'], [4, 'C']]
        pot_size = 54
        total_pot_including_bets = 54
        guy_to_right_bet_size = 0
        has_it_been_three_bet = False
        player_plaques = {3: 'blue', 4: 'blue', 5: None, 6: None, 1: None, 2: None}
        fold_tracker = {4: False, 5: False, 6: False, 1: False, 2: False, 3: False}
        no_players_to_act_ahead_of_me = 3
        no_players_in_pot = 6
        my_SPR = 6
        my_SPR_before_any_betting = 6
        stack_tracker = {3: 300, 4: 225, 5: 34, 6: 192, 1: 308, 2: 147}
        SPR_of_table_not_including_me = {3: 6, 4: 6, 5: 6, 6: 6, 1: 6, 2: 6}
        bet_tracker = {3: False, 4: False, 5: False, 6:False, 1: False, 2: False}
        am_i_in_position_to_bettor = False
        extra_information = {'my_on_flop_action': 'BET', 'i_bet_on_flop': False, 'opp_bet_on_flop': False,
                             'checked_on_flop': False, 'i_bet_on_turn': False, 'opp_bet_on_turn': True,
                             'checked_on_turn': False, 'my_on_river_action': 'FOLD'}

        hand_ratings_board1_summary, hand_ratings_board2_summary, AMHOF = self.set_up_fill_flop_ratings(num_list, suit_list, flop1, flop2, my_position, extra_information)

        action_on_flop, check_raise_hand_condition = self.analyse_flop(guy_to_right_bet_size, pot_size, my_position, num_list, suit_list, big_blind,
                                                                       hand_ratings_board1_summary, hand_ratings_board2_summary, AMHOF,
                                                                       extra_information, no_players_to_act_ahead_of_me, my_SPR,
                                                                       my_SPR_before_any_betting, has_it_been_three_bet, player_plaques,
                                                                       no_players_in_pot, total_pot_including_bets, SPR_of_table_not_including_me,
                                                                       am_i_in_position_to_bettor, bet_tracker)
        breakpoint()
        assert action_on_flop == 'BET'
        assert check_raise_hand_condition

    # rr1 -----
    def test_bot_run_scenario2(self):
        """
        Writing this from above scenario, checking that if I had nut wrap or any wrap on rainbow other board,
        if it bets, I expect it to bet and get it in!

        It does bet in the 'general' section.
        """
        my_position = 3
        num_list = [14, 14, 13, 11, 10, 3]
        suit_list = ['S', 'D', 'C', 'S', 'H', 'S']
        big_blind = 0.4

        flop1, flop2 =[[14, 'H'], [10, 'C'], [6, 'D']], [[12, 'H'], [9, 'S'], [4, 'C']]
        pot_size = 54
        total_pot_including_bets = 54
        guy_to_right_bet_size = 0
        has_it_been_three_bet = False
        player_plaques = {3: 'blue', 4: 'blue', 5: None, 6: None, 1: None, 2: None}
        fold_tracker = {4: False, 5: False, 6: False, 1: False, 2: False, 3: False}
        no_players_to_act_ahead_of_me = 3
        no_players_in_pot = 6
        my_SPR = 6
        my_SPR_before_any_betting = 6
        stack_tracker = {3: 300, 4: 225, 5: 34, 6: 192, 1: 308, 2: 147}
        SPR_of_table_not_including_me = {3: 6, 4: 6, 5: 6, 6: 6, 1: 6, 2: 6}
        bet_tracker = {3: False, 4: False, 5: False, 6:False, 1: False, 2: False}
        am_i_in_position_to_bettor = False
        extra_information = {'my_on_flop_action': 'BET', 'i_bet_on_flop': False, 'opp_bet_on_flop': False,
                             'checked_on_flop': False, 'i_bet_on_turn': False, 'opp_bet_on_turn': True,
                             'checked_on_turn': False, 'my_on_river_action': 'FOLD'}

        hand_ratings_board1_summary, hand_ratings_board2_summary, AMHOF = self.set_up_fill_flop_ratings(num_list, suit_list, flop1, flop2, my_position, extra_information)

        action_on_flop, check_raise_hand_condition = self.analyse_flop(guy_to_right_bet_size, pot_size, my_position, num_list, suit_list, big_blind,
                                                                       hand_ratings_board1_summary, hand_ratings_board2_summary, AMHOF,
                                                                       extra_information, no_players_to_act_ahead_of_me, my_SPR,
                                                                       my_SPR_before_any_betting, has_it_been_three_bet, player_plaques,
                                                                       no_players_in_pot, total_pot_including_bets, SPR_of_table_not_including_me,
                                                                       am_i_in_position_to_bettor, bet_tracker)
        breakpoint()
        assert action_on_flop == 'BET'
        assert check_raise_hand_condition

    # rr1 00:12
    def test_bot_run_scenario3(self):
        """
        Checking that I fold to a 3-bet, I didn't in real scenario and I lost, as deserved.

        It is folding as expected to 3-bet

        Hmm but it folds to a bet too, don't link that so much, if SPR >= 4 between me and opp
        and I am IP definitely like a call at least.

        I have inside straight draw to nut straight AKQJ10 and nut flush draw,
        other flop I have top two pair AK, one-toned flop (N.B. should change two high cards above 10 and flush draw to one-toned?)
        Given the lesser combi of wraps?
        """
        my_position = 6
        num_list = [14, 13, 10, 7, 3, 3]
        suit_list = ['S', 'C', 'D', 'C', 'S', 'C']
        big_blind = 2

        flop1, flop2 =[[11, 'S'], [10, 'S'], [8, 'C']], [[14, 'H'], [13, 'D'], [9, 'D']]
        pot_size = 24
        total_pot_including_bets = 300
        guy_to_right_bet_size = 24
        has_it_been_three_bet = True
        player_plaques = {3: 'blue', 4: 'Orange', 5: None, 6: None, 1: 'blue', 2: 'blue'}
        fold_tracker = {4: True, 5: False, 6: False, 1: False, 2: False, 3: False}
        no_players_to_act_ahead_of_me = 3
        no_players_in_pot = 5
        my_SPR = 9
        my_SPR_before_any_betting = 17.92
        stack_tracker = {3: 200, 4: 200, 5: 130, 6: 300, 1: 10, 2: 10}
        SPR_of_table_not_including_me = {3: 10, 4: 10, 5: 10, 6: 10, 1: 10, 2: 10}
        bet_tracker = {3: False, 4: True, 5: False, 6:False, 1: False, 2: False}
        am_i_in_position_to_bettor = True
        extra_information = {'my_on_flop_action': 'BET', 'i_bet_on_flop': False, 'opp_bet_on_flop': False,
                             'checked_on_flop': False, 'i_bet_on_turn': False, 'opp_bet_on_turn': True,
                             'checked_on_turn': False, 'my_on_river_action': 'FOLD'}

        hand_ratings_board1_summary, hand_ratings_board2_summary, AMHOF = self.set_up_fill_flop_ratings(num_list, suit_list, flop1, flop2, my_position, extra_information)

        action_on_flop, check_raise_hand_condition = self.analyse_flop(guy_to_right_bet_size, pot_size, my_position, num_list, suit_list, big_blind,
                                                                       hand_ratings_board1_summary, hand_ratings_board2_summary, AMHOF,
                                                                       extra_information, no_players_to_act_ahead_of_me, my_SPR,
                                                                       my_SPR_before_any_betting, has_it_been_three_bet, player_plaques,
                                                                       no_players_in_pot, total_pot_including_bets, SPR_of_table_not_including_me,
                                                                       am_i_in_position_to_bettor, bet_tracker)
        breakpoint()
        assert action_on_flop == 'BET'
        assert check_raise_hand_condition