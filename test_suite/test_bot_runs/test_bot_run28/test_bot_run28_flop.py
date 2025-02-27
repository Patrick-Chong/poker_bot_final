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

    # 23:07
    # bot_run28- scenario1
    def test_bot_run_scenario1(self):
        """
        If someone three-bets and I have nut house and nothign on ohter board,
        I think folding is best. Especially if SPR is not shallow, because odds
        are someone has sam nut house.
        """
        guy_to_right_bet_size = 0
        pot_size = 3
        total_pot_including_bets = 3
        my_position = 2
        num_list = [8, 5, 4, 3, 2, 2]
        suit_list = ['D', 'D', 'D', 'H', 'S', 'H']
        big_blind = 0.6

        flop1, flop2 = [[13,'D'], [8,'S'], [6,'D']], [[8,'C'], [4,'C'], [4,'H']]
        extra_information = dict()
        no_players_to_act_ahead_of_me = 4
        my_SPR = 20
        my_SPR_before_any_betting = 20
        has_it_been_three_bet = False
        player_plaques = {1:'blue', 2: None, 3:None, 4:None, 5:None, 6: None}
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

    # 37:55
    # bot_run28 - scenario2
    def test_bot_run_scenario2(self):
        """
        top two pair on straight completed flop with nut flush draw.
        Nothing much on ob but nothing completed on ob.

        Need to add this specifically to strong draw;
        - Top two pair with nut flush draw on a straight completed draw.
        """
        guy_to_right_bet_size = 3.6
        pot_size = 3.6
        total_pot_including_bets = 10
        my_position = 6
        num_list = [14, 13, 9, 8, 7, 2]
        suit_list = ['C', 'S', 'D', 'D', 'H', 'C']
        big_blind = 0.6

        flop1, flop2 = [[10,'D'], [3,'H'], [2,'S']], [[8,'C'], [7,'C'], [6,'H']]
        extra_information = dict()
        no_players_to_act_ahead_of_me = 4
        my_SPR = 26
        my_SPR_before_any_betting = 8
        has_it_been_three_bet = False
        player_plaques = {1:'blue', 2: 'orange', 3:'pink', 4:'grey', 5:'grey', 6: None}
        SPR_of_table = {1:20, 2: 20, 3: 0, 4: 0, 5:0, 6: 8}
        no_players_in_pot = 4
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

    # 50:00
    # bot_run28 - scenario3
    def test_bot_run_scenario3(self):
        """
        trips top card paired non shared was misdetected forgot to check it was on the other flop AND
        in my hand. Fixed now.

        I changed my hand so I have trips with 3 overcards, but it still folds, I think it is worth one call at least.
        Especially since I have top two pair, inside straight draw and some flush draw on other flop!

        Didn't end up adding, come back. Consider adding something like flop likely to change if completed straight flop
        I have flush draw and two pair/set.
        """
        guy_to_right_bet_size = 3.6
        pot_size = 3.6
        total_pot_including_bets = 7.2
        my_position = 4
        num_list = [14, 13, 12, 6, 4, 2]
        suit_list = ['S', 'C', 'C', 'D', 'S', 'D']
        big_blind = 0.6

        flop1, flop2 = [[13, 'H'], [12, 'D'], [11, 'D']], [[14, 'C'], [14, 'D'], [7, 'S']]
        extra_information = dict()
        no_players_to_act_ahead_of_me = 0
        my_SPR = 14
        my_SPR_before_any_betting = 27
        has_it_been_three_bet = False
        player_plaques = {1: 'grey', 2: 'grey', 3: 'grey', 4: None, 5: 'orange', 6: 'grey'}
        SPR_of_table = {1: 0, 2: 0, 3: 0, 4: 14, 5: 3, 6:0}
        no_players_in_pot = 2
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
        assert action_on_flop == 'BET'
        assert not check_raise_hand_condition

    # 50:29
    # bot_run28 - scenario4
    def test_bot_run_scenario4(self):
        """
        """
        guy_to_right_bet_size = 0
        pot_size = 3
        total_pot_including_bets = 3
        my_position = 4
        num_list = [14, 13, 8, 7, 3, 2]
        suit_list = ['D', 'H', 'C', 'C', 'C', 'D']
        big_blind = 0.6

        flop1, flop2 = [[14, 'H'], [5, 'H'], [4, 'S']], [[12, 'C'], [11, 'D'], [8, 'D']]
        extra_information = dict()
        no_players_to_act_ahead_of_me = 1
        my_SPR = 30
        my_SPR_before_any_betting = 30
        has_it_been_three_bet = False
        player_plaques = {1: 'blue', 2: 'blue', 3: 'blue', 4: None, 5: None, 6: None,}
        SPR_of_table = {1: 20, 2: 20, 3: 20, 4: 30, 5: 0, 6: 20}
        no_players_in_pot = 5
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
        assert action_on_flop == 'BET'
        assert not check_raise_hand_condition

    # 1:00:39
    # bot_run28 - scenario5
    def test_bot_run_scenario5(self):
        """
        """
        guy_to_right_bet_size = 0
        pot_size = 3
        total_pot_including_bets = 3
        my_position = 1
        num_list = [13, 8, 7, 5, 3, 2]
        suit_list = ['H', 'D', 'S', 'H', 'D', 'S']
        big_blind = 0.6

        flop1, flop2 = [[6, 'C'], [5, 'C'], [5, 'D']], [[14, 'H'], [13, 'S'], [9, 'S']]
        extra_information = dict()
        no_players_to_act_ahead_of_me = 4
        my_SPR = 24
        my_SPR_before_any_betting = 24
        has_it_been_three_bet = False
        player_plaques = {1: None, 2: None, 3: None, 4: None, 5: None, 6: None, }
        SPR_of_table = {1: 20, 2: 0, 3: 20, 4: 30, 5: 0, 6: 20}
        no_players_in_pot = 5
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
        assert action_on_flop == 'BET'
        assert not check_raise_hand_condition


    # 1:02:17
    # bot_run28 - scenario6
    def test_bot_run_scenario6(self):
        """
        In the scenario I didn't exactly have this but somethign similar.
        But I want to check this.

        If I have house with overhouse avail + second nut flush -> FOLD ??
        """
        guy_to_right_bet_size = 2.4
        pot_size = 2.4
        total_pot_including_bets = 2.4
        my_position = 6
        num_list = [14, 13, 8, 4, 3, 2]
        suit_list = ['S', 'C', 'D', 'H', 'S', 'C']
        big_blind = 0.6

        flop1, flop2 = [[12, 'C'], [9, 'C'], [8, 'C']], [[4, 'D'], [2, 'H'], [2, 'S']]
        extra_information = dict()
        no_players_to_act_ahead_of_me = 0
        my_SPR = 30
        my_SPR_before_any_betting = 30
        has_it_been_three_bet = False
        player_plaques = {1: None, 2: None, 3: 'orange', 4: None, 5: None, 6: None, }
        SPR_of_table = {1: 2, 2: 0, 3: 13, 4: 0, 5: 0, 6: 30}
        no_players_in_pot = 2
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