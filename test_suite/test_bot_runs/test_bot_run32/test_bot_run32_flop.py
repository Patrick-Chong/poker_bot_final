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

    # 00:21
    # bot_run32- scenario1
    def test_bot_run_scenario1(self):
        """

        """
        guy_to_right_bet_size = 0
        pot_size = 3.6
        total_pot_including_bets = 3.6
        my_position = 1
        num_list = [14, 11, 10, 6, 5, 4]
        suit_list = ['C', 'C', 'D', 'C', 'H', 'C']
        big_blind = 0.6

        flop1, flop2 = [[14,'H'], [11,'H'], [11,'S']], [[14,'D'], [7,'D'], [4,'H']]
        extra_information = dict()
        no_players_to_act_ahead_of_me = 5
        my_SPR = 16
        my_SPR_before_any_betting = 16
        has_it_been_three_bet = False
        player_plaques = {1:None, 2: None, 3:None, 4:None, 5:None, 6: None}
        SPR_of_table = {1:20, 2: 20, 3: 20, 4: 20, 5:20, 6: 20}
        no_players_in_pot = 5
        am_i_in_position_to_bettor = False

        hand_ratings_board1_summary, hand_ratings_board2_summary, AMHOF = self.set_up_fill_flop_ratings(num_list, suit_list, flop1, flop2, my_position, extra_information)

        action_on_flop, check_raise_hand_condition = self.analyse_flop(guy_to_right_bet_size, pot_size, my_position, num_list, suit_list, big_blind,
                                                                       hand_ratings_board1_summary, hand_ratings_board2_summary, AMHOF,
                                                                       extra_information, no_players_to_act_ahead_of_me, my_SPR,
                                                                       my_SPR_before_any_betting, has_it_been_three_bet, player_plaques,SPR_of_table,
                                                                       no_players_in_pot, total_pot_including_bets, am_i_in_position_to_bettor)
        # breakpoint()
        assert action_on_flop == 'BET'
        assert not check_raise_hand_condition

    # bot_run32 - scenario2 trips two two overcards low card paired and top set noth complete ob.
    # 11:11
    def test_bot_run_scenario2(self):
        """
        The thing is that I am NOT in position in this case, but because second hand is so strong.
        I think worth betting out.

        N.B. Added/changed: If card is paired in my hand it counts it as 2 overcards, when it should be 1.
        """
        guy_to_right_bet_size = 0
        pot_size = 3
        total_pot_including_bets = 3
        my_position = 4
        num_list = [14, 13, 13, 8, 7, 5]
        suit_list = ['D', 'H', 'C', 'S', 'C', 'H']
        big_blind = 0.6

        flop1, flop2 = [[13,'D'], [9,'H'], [3,'S']], [[9,'D'], [8,'D'], [8,'H']]
        extra_information = dict()
        no_players_to_act_ahead_of_me = 2
        my_SPR = 12
        my_SPR_before_any_betting = 12
        has_it_been_three_bet = False
        player_plaques = {1:'blue', 2: 'blue', 3:'grey', 4:None, 5:None, 6: None}
        SPR_of_table = {1:20, 2: 20, 3: 0, 4: 20, 5:20, 6: 20}
        no_players_in_pot = 5
        am_i_in_position_to_bettor = False

        hand_ratings_board1_summary, hand_ratings_board2_summary, AMHOF = self.set_up_fill_flop_ratings(num_list, suit_list, flop1, flop2, my_position, extra_information)

        action_on_flop, check_raise_hand_condition = self.analyse_flop(guy_to_right_bet_size, pot_size, my_position, num_list, suit_list, big_blind,
                                                                       hand_ratings_board1_summary, hand_ratings_board2_summary, AMHOF,
                                                                       extra_information, no_players_to_act_ahead_of_me, my_SPR,
                                                                       my_SPR_before_any_betting, has_it_been_three_bet, player_plaques,SPR_of_table,
                                                                       no_players_in_pot, total_pot_including_bets, am_i_in_position_to_bettor)
        # breakpoint()
        assert action_on_flop == 'BET'
        assert not check_raise_hand_condition

    # bot_run32 - scenario3
    #
    def test_bot_run_scenario3(self):
        """

        """
        guy_to_right_bet_size = 3.6
        pot_size = 3.6
        total_pot_including_bets = 7.2
        my_position = 1
        num_list = [13, 8, 7, 7, 4, 4]
        suit_list = ['C', 'S', 'H', 'C', 'S', 'H']
        big_blind = 0.6

        flop1, flop2 = [[14,'C'], [7,'S'], [6,'S']], [[9,'S'], [7,'D'], [6,'C']]
        extra_information = dict()
        no_players_to_act_ahead_of_me = 1
        my_SPR = 4.5
        my_SPR_before_any_betting = 9
        has_it_been_three_bet = False
        player_plaques = {1:'blue', 2: 'blue', 3:'orange', 4:'grey', 5:'grey', 6: 'grey'}
        SPR_of_table = {1:9, 2: 9, 3: 9, 4: 0, 5:0, 6: 0}
        no_players_in_pot = 3
        am_i_in_position_to_bettor = False

        hand_ratings_board1_summary, hand_ratings_board2_summary, AMHOF = self.set_up_fill_flop_ratings(num_list, suit_list, flop1, flop2, my_position, extra_information)

        action_on_flop, check_raise_hand_condition = self.analyse_flop(guy_to_right_bet_size, pot_size, my_position, num_list, suit_list, big_blind,
                                                                       hand_ratings_board1_summary, hand_ratings_board2_summary, AMHOF,
                                                                       extra_information, no_players_to_act_ahead_of_me, my_SPR,
                                                                       my_SPR_before_any_betting, has_it_been_three_bet, player_plaques,SPR_of_table,
                                                                       no_players_in_pot, total_pot_including_bets, am_i_in_position_to_bettor)
        breakpoint()
        assert action_on_flop == 'BET'
        assert not check_raise_hand_condition