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

    # 00:43
    # bot_run22 - scenario1
    def test_bot_run_scenario1(self):
        """
        It is raising in game but here it is a call - I don't mind the raise in this
        particular situation but it's not raising for the right reasons...

        """
        guy_to_right_bet_size = 3.6
        pot_size = 3.6
        total_pot_including_bets = 10.8
        my_position = 5
        num_list = [11, 10, 9, 7, 7, 4]
        suit_list = ['D', 'H', 'H', 'S', 'D', 'S']
        big_blind = 0.6

        flop1, flop2 = [[12,'S'], [10,'D'], [2,'S']], [[12,'C'], [7,'H'], [2,'H']]
        extra_information = {}
        no_players_to_act_ahead_of_me = 1
        my_SPR = 20
        my_SPR_before_any_betting = 20
        has_it_been_three_bet = False
        player_plaques = {1:'blue', 2: 'blue', 3: 'orange', 4:'green', 5:None, 6: None}
        SPR_of_table = {1:20, 2: 20, 3: 20, 4: 20, 5:20, 6: 20}
        no_players_in_pot = 1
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

    # 01:53
    # bot_run22 - scenario2
    def test_bot_run_scenario2(self):
        """
        Not sure why in game it is raising this hand, when I put it in here it just calls...
        """
        guy_to_right_bet_size = 3.6
        pot_size = 3.6
        total_pot_including_bets = 7.2
        my_position = 5
        num_list = [14, 11, 9, 7, 6, 3]
        suit_list = ['H', 'C', 'D', 'H', 'C', 'S']
        big_blind = 0.6

        flop1, flop2 = [[10,'H'], [8,'D'], [7,'D']], [[12,'S'], [8,'H'], [2,'D']]
        extra_information = {}
        no_players_to_act_ahead_of_me = 1
        my_SPR = 17
        my_SPR_before_any_betting = 17
        has_it_been_three_bet = False
        player_plaques = {1:'blue', 2: 'orange', 3: 'grey', 4:'grey', 5:None, 6: None}
        SPR_of_table = {1:17, 2: 10, 3: 0, 4: 0, 5:17, 6: 16}
        no_players_in_pot = 4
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

    # 0
    # bot_run24 - scenario3 it is bot_run24 but I want to test something quitckly when my bot raised...
    def test_bot_run_scenario3(self):
        """
        Not sure why in game it is raising this hand, when I put it in here it just calls...
        """
        guy_to_right_bet_size = 1.2
        pot_size = 1.2
        total_pot_including_bets = 2.4
        my_position = 6
        num_list = [12, 11, 9, 4, 3, 2]
        suit_list = ['S', 'H', 'D', 'S', 'H', 'C']
        big_blind = 0.6

        flop1, flop2 = [[6, 'C'], [5, 'S'], [3, 'S']], [[14, 'C'], [8, 'S'], [7, 'S']]
        extra_information = {}
        no_players_to_act_ahead_of_me = 1
        my_SPR = 40
        my_SPR_before_any_betting = 40
        has_it_been_three_bet = False
        player_plaques = {1: None, 2: 'blue', 3: 'blue', 4: None, 5: 'orange', 6:None}
        SPR_of_table = {1: 0, 2: 40, 3: 40, 4: 0, 5: 17, 6: 40}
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