from poker_bot_final.analyse_my_hand_on_flop_turn_river.fill_my_hand_on_flop import FillHandOnFlop
from poker_bot_final.analyse_my_hand_on_flop_turn_river.analyse_my_hand_on_flop import AnalyseFlopDecision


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
                     my_SPR_before_any_betting, has_it_been_three_bet, player_plaques, SPR_of_table,
                     no_players_in_pot, total_pot_including_bets, am_i_in_position_to_bettor):
        AFD = AnalyseFlopDecision(guy_to_right_bet_size, pot_size, my_position, num_list, suit_list, big_blind)
        action_on_flop, check_raise_hand_condition = AFD.analyse_action_on_flop(hand_ratings_board1_summary, hand_ratings_board2_summary,
                                                                                AMHOF, guy_to_right_bet_size, no_players_to_act_ahead_of_me,
                                                                                my_SPR, my_SPR_before_any_betting, extra_information,
                                                                                has_it_been_three_bet, SPR_of_table, my_position, player_plaques,
                                                                                no_players_in_pot, pot_size, total_pot_including_bets, am_i_in_position_to_bettor)

        return action_on_flop, check_raise_hand_condition


class TestScenarios(TestFlopScenarios):

    # 01:50
    # bot_run25 - scenario1
    def test_bot_run_scenario1(self):
        """
        It's folding but should at least call.

        Flop1:Top two pair with flush draw should be made_hand_but_pot_dom.
        Flop2: Top two pair above 10 with straight draw should be made_hand_but_pot_dom.

        I am adding the above ratings.
        """
        guy_to_right_bet_size = 3.6
        pot_size = 3.6
        total_pot_including_bets = 10.8
        my_position = 4
        num_list = [13, 12, 12, 11, 10, 7]
        suit_list = ['D', 'C', 'D', 'H', 'H', 'C']
        big_blind = 0.6

        flop1, flop2 = [[13,'C'], [7,'H'], [5,'C']], [[11,'S'], [10,'S'], [5,'H']]
        extra_information = {}
        no_players_to_act_ahead_of_me = 0
        my_SPR = 5.5
        my_SPR_before_any_betting = 17
        has_it_been_three_bet = False
        player_plaques = {1:'green', 2: 'grey', 3: 'grey', 4:'blue', 5:'orange', 6: 'grey'}
        SPR_of_table = {1:20, 2: 0, 3: 0, 4: 17, 5:20, 6: 0}
        no_players_in_pot = 3
        am_i_in_position_to_bettor = False

        hand_ratings_board1_summary, hand_ratings_board2_summary, AMHOF = self.set_up_fill_flop_ratings(num_list, suit_list, flop1, flop2, my_position, extra_information)

        action_on_flop, check_raise_hand_condition = self.analyse_flop(guy_to_right_bet_size, pot_size, my_position, num_list, suit_list, big_blind,
                                                                       hand_ratings_board1_summary, hand_ratings_board2_summary, AMHOF,
                                                                       extra_information, no_players_to_act_ahead_of_me, my_SPR,
                                                                       my_SPR_before_any_betting, has_it_been_three_bet, player_plaques,SPR_of_table,
                                                                       no_players_in_pot, total_pot_including_bets, am_i_in_position_to_bettor)
        breakpoint()
        assert action_on_flop == 'CALL'
        assert not check_raise_hand_condition

    # 05:36
    # bot_run25 - scenario2
    def test_bot_run_scenario2(self):
        """
        Bot folds, which is correct. I have monster draw one flop but literally nothing on other.
        I am getting rolled most likely.
        """
        guy_to_right_bet_size = 3.6
        pot_size = 3.6
        total_pot_including_bets = 10.8
        my_position = 1
        num_list = [14, 11, 10, 9, 8, 7]
        suit_list = ['H', 'D', 'D', 'C', 'C', 'C']
        big_blind = 0.6

        flop1, flop2 = [[13, 'S'], [5, 'H'], [3, 'S']], [[14, 'C'], [6, 'D'], [5, 'S']]
        extra_information = {}
        no_players_to_act_ahead_of_me = 0
        my_SPR = 5.2
        my_SPR_before_any_betting = 17
        has_it_been_three_bet = False
        player_plaques = {1: 'blue', 2: 'orange', 3: 'grey', 4: 'green', 5: 'grey', 6: 'grey'}
        SPR_of_table = {1: 20, 2: 20, 3: 0, 4: 17, 5: 0, 6: 0}
        no_players_in_pot = 3
        am_i_in_position_to_bettor = False

        hand_ratings_board1_summary, hand_ratings_board2_summary, AMHOF = self.set_up_fill_flop_ratings(num_list,
                                                                                                        suit_list,
                                                                                                        flop1,
                                                                                                        flop2,
                                                                                                        my_position,
                                                                                                        extra_information)

        action_on_flop, check_raise_hand_condition = self.analyse_flop(guy_to_right_bet_size, pot_size, my_position,
                                                                       num_list, suit_list, big_blind,
                                                                       hand_ratings_board1_summary,
                                                                       hand_ratings_board2_summary, AMHOF,
                                                                       extra_information,
                                                                       no_players_to_act_ahead_of_me, my_SPR,
                                                                       my_SPR_before_any_betting,
                                                                       has_it_been_three_bet, player_plaques,
                                                                       SPR_of_table,
                                                                       no_players_in_pot, total_pot_including_bets,
                                                                       am_i_in_position_to_bettor)
        breakpoint()
        assert action_on_flop == 'CALL'
        assert not check_raise_hand_condition

    # 11:44
    # bot_run25 - scenario3
    def test_bot_run_scenario3(self):
        """
        I am OOP with multiple players, I have lower straight draw one flop,
        other flop nut straight draw with weak flush draw.

        (R)!!!
        Should be folding.. the bot called at the time of running.
        I need high chances to hit nuts on the turn to continue with a hand.
        This does not fit that.
        """
        guy_to_right_bet_size = 3
        pot_size = 3
        total_pot_including_bets = 9
        my_position = 3
        num_list = [11, 10, 8, 7, 3, 2]
        suit_list = ['C', 'H', 'H', 'D', 'D', 'D']
        big_blind = 0.6

        flop1, flop2 = [[14, 'D'], [11, 'H'], [9, 'S']], [[11, 'D'], [6, 'D'], [5, 'C']]
        extra_information = {}
        no_players_to_act_ahead_of_me = 1
        my_SPR = 6
        my_SPR_before_any_betting = 17
        has_it_been_three_bet = False
        player_plaques = {1: 'grey', 2: 'green', 3: 'blue', 4: 'blue', 5: 'orange', 6: 'grey'}
        SPR_of_table = {1: 0, 2: 12, 3: 17, 4: 25, 5: 13, 6: 0}
        no_players_in_pot = 4
        am_i_in_position_to_bettor = False

        hand_ratings_board1_summary, hand_ratings_board2_summary, AMHOF = self.set_up_fill_flop_ratings(num_list,
                                                                                                        suit_list,
                                                                                                        flop1,
                                                                                                        flop2,
                                                                                                        my_position,
                                                                                                        extra_information)

        action_on_flop, check_raise_hand_condition = self.analyse_flop(guy_to_right_bet_size, pot_size, my_position,
                                                                       num_list, suit_list, big_blind,
                                                                       hand_ratings_board1_summary,
                                                                       hand_ratings_board2_summary, AMHOF,
                                                                       extra_information,
                                                                       no_players_to_act_ahead_of_me, my_SPR,
                                                                       my_SPR_before_any_betting,
                                                                       has_it_been_three_bet, player_plaques,
                                                                       SPR_of_table,
                                                                       no_players_in_pot, total_pot_including_bets,
                                                                       am_i_in_position_to_bettor)
        breakpoint()
        assert action_on_flop == 'CALL'
        assert not check_raise_hand_condition


   # 17:52
    # bot_run25 - scenario4
    def test_bot_run_scenario4(self):
        """
        Not sure about this one, I would like one call though on the flop.

        Adding - dry flop, two pair with top pair above 10 -> made_hand_pot_dom.

        Nah let's leave it - stick with stronger hands.
        Unless I am in position.

        Come back later maybe.
        """
        guy_to_right_bet_size = 3.6
        pot_size = 3.6
        total_pot_including_bets = 7.2
        my_position = 1
        num_list = [14, 14, 13, 12, 3, 2]
        suit_list = ['S', 'H', 'D', 'D', 'H', 'S']
        big_blind = 0.6

        flop1, flop2 = [[13, 'H'], [7, 'S'], [2, 'D']], [[6, 'H'], [3, 'D'], [2, 'H']]
        extra_information = {}
        no_players_to_act_ahead_of_me = 4
        my_SPR = 7.3
        my_SPR_before_any_betting = 14
        has_it_been_three_bet = False
        player_plaques = {1: 'blue', 2: 'blue', 3: 'blue', 4: 'blue', 5: 'blue', 6: 'orange'}
        SPR_of_table = {1: 20, 2: 12, 3: 17, 4: 25, 5: 13, 6: 20}
        no_players_in_pot = 6
        am_i_in_position_to_bettor = False

        hand_ratings_board1_summary, hand_ratings_board2_summary, AMHOF = self.set_up_fill_flop_ratings(num_list,
                                                                                                        suit_list,
                                                                                                        flop1,
                                                                                                        flop2,
                                                                                                        my_position,
                                                                                                        extra_information)

        action_on_flop, check_raise_hand_condition = self.analyse_flop(guy_to_right_bet_size, pot_size, my_position,
                                                                       num_list, suit_list, big_blind,
                                                                       hand_ratings_board1_summary,
                                                                       hand_ratings_board2_summary, AMHOF,
                                                                       extra_information,
                                                                       no_players_to_act_ahead_of_me, my_SPR,
                                                                       my_SPR_before_any_betting,
                                                                       has_it_been_three_bet, player_plaques,
                                                                       SPR_of_table,
                                                                       no_players_in_pot, total_pot_including_bets,
                                                                       am_i_in_position_to_bettor)
        breakpoint()
        assert action_on_flop == 'CALL'
        assert not check_raise_hand_condition