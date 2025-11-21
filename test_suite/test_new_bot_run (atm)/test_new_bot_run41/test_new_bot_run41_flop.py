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
                     extra_information, no_players_to_act_ahead_of_me,
                     my_SPR_before_any_betting, has_it_been_three_bet,
                     no_players_in_pot, SPR_of_table_not_including_me, am_i_in_position_to_bettor,
                     chips_detection):
        AFD = AnalyseFlopDecision(guy_to_right_bet_size, pot_size, my_position, num_list, suit_list, big_blind)
        action_on_flop, check_raise_hand_condition = AFD.analyse_action_on_flop(hand_ratings_flop1_summary, hand_ratings_flop2_summary,
                                                                               AMHOF, guy_to_right_bet_size, no_players_to_act_ahead_of_me,
                                                                               my_SPR_before_any_betting, extra_information, has_it_been_three_bet,
                                                                               SPR_of_table_not_including_me, my_position, chips_detection, no_players_in_pot,
                                                                               pot_size, am_i_in_position_to_bettor)

        return action_on_flop, check_raise_hand_condition


class TestScenarios(TestFlopScenarios):


    # scenario1 00:27
    def test_bot_run_scenario1(self):
        """
        TODO: code up the below in analysis.
        I like a bet here OOP full ring, as long as it's been checked to me.
        I would call a 3-bet.

        It is checking.

        CODEWISE:
        - AKQJ10 nut wrap with two pair on rainbow flop
        - Other flop AKQJ10 nut wrap, non rainbow flop; code two pair or overpair
        """
        my_position = 3
        num_list = [14, 13, 13, 11, 10, 8]
        suit_list = ['S', 'S', 'H', 'C', 'S', 'H']
        big_blind = 0.2

        flop1, flop2 = [[12, 'S'], [11, 'H'], [8, 'C']], [[12, 'D'], [10, 'D'], [7, 'C']]
        pot_size = 4.2
        total_pot_incl_bets = 5.1
        biggest_bet = 0
        chips_detection = {1: False, 2: False, 3: False, 4: False, 5: False, 6: False}
        guy_to_right_bet_size = False
        has_it_been_three_bet = False
        no_players_to_act_ahead_of_me = 3
        no_players_in_pot = 5
        my_SPR_before_any_betting = 6.3
        SPR_of_table_not_including_me = {2: 0.0, 3: 0.0, 4: 23.15, 5: 30.01, 6: 40.88}
        am_i_in_position_to_bettor = False
        extra_information = {}

        hand_ratings_board1_summary, hand_ratings_board2_summary, AMHOF = self.set_up_fill_flop_ratings(num_list, suit_list,
                                                                                                        flop1, flop2,
                                                                                                        my_position,
                                                                                                        extra_information)

        action_on_flop, check_raise_hand_condition = self.analyse_flop(guy_to_right_bet_size, pot_size, my_position,
                                                                       num_list, suit_list, big_blind,
                                                                       hand_ratings_board1_summary,
                                                                       hand_ratings_board2_summary, AMHOF,
                                                                       extra_information, no_players_to_act_ahead_of_me,
                                                                       my_SPR_before_any_betting, has_it_been_three_bet,
                                                                       no_players_in_pot, SPR_of_table_not_including_me,
                                                                       am_i_in_position_to_bettor, chips_detection)
        breakpoint()
        assert action_on_flop == 'BET'
        assert not check_raise_hand_condition

    # scenario2 16:49
    def test_bot_run_scenario2(self):
        """
        TODO: change below

        Two things:
        1) check that I am betting - I like it here, but if raised then reconsider.
        2) It broke in the code if you fast forward a few seconds, or rather it hit that breakpoint,
        see if you can decipher it from this scenario.
        """
        my_position = 3
        num_list = [14, 13, 13, 11, 10, 8]
        suit_list = ['S', 'S', 'H', 'C', 'S', 'H']
        big_blind = 0.2

        flop1, flop2 = [[12, 'S'], [11, 'H'], [8, 'C']], [[12, 'D'], [10, 'D'], [7, 'C']]
        pot_size = 4.2
        total_pot_incl_bets = 5.1
        biggest_bet = 0
        chips_detection = {1: False, 2: False, 3: False, 4: False, 5: False, 6: False}
        guy_to_right_bet_size = False
        has_it_been_three_bet = False
        no_players_to_act_ahead_of_me = 3
        no_players_in_pot = 5
        my_SPR_before_any_betting = 6.3
        SPR_of_table_not_including_me = {2: 0.0, 3: 0.0, 4: 23.15, 5: 30.01, 6: 40.88}
        am_i_in_position_to_bettor = False
        extra_information = {}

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
                                                                       no_players_to_act_ahead_of_me,
                                                                       my_SPR_before_any_betting,
                                                                       has_it_been_three_bet,
                                                                       no_players_in_pot,
                                                                       SPR_of_table_not_including_me,
                                                                       am_i_in_position_to_bettor, chips_detection)
        breakpoint()
        assert action_on_flop == 'BET'
        assert not check_raise_hand_condition



# scenario3 24:27
    def test_bot_run_scenario3(self):
        """
        TODO: change below
        TWO THINGS:
        1)
        Pointless calling if both flops are completed and I have nothing on either flops

        2)
        Why is 3-bet being detected???
        """
        my_position = 3
        num_list = [14, 13, 13, 11, 10, 8]
        suit_list = ['S', 'S', 'H', 'C', 'S', 'H']
        big_blind = 0.2

        flop1, flop2 = [[12, 'S'], [11, 'H'], [8, 'C']], [[12, 'D'], [10, 'D'], [7, 'C']]
        pot_size = 4.2
        total_pot_incl_bets = 5.1
        biggest_bet = 0
        chips_detection = {1: False, 2: False, 3: False, 4: False, 5: False, 6: False}
        guy_to_right_bet_size = False
        has_it_been_three_bet = False
        no_players_to_act_ahead_of_me = 3
        no_players_in_pot = 5
        my_SPR_before_any_betting = 6.3
        SPR_of_table_not_including_me = {2: 0.0, 3: 0.0, 4: 23.15, 5: 30.01, 6: 40.88}
        am_i_in_position_to_bettor = False
        extra_information = {}

        hand_ratings_board1_summary, hand_ratings_board2_summary, AMHOF = self.set_up_fill_flop_ratings(num_list, suit_list,
                                                                                                        flop1, flop2,
                                                                                                        my_position,
                                                                                                        extra_information)

        action_on_flop, check_raise_hand_condition = self.analyse_flop(guy_to_right_bet_size, pot_size, my_position,
                                                                       num_list, suit_list, big_blind,
                                                                       hand_ratings_board1_summary,
                                                                       hand_ratings_board2_summary, AMHOF,
                                                                       extra_information, no_players_to_act_ahead_of_me,
                                                                       my_SPR_before_any_betting, has_it_been_three_bet,
                                                                       no_players_in_pot, SPR_of_table_not_including_me,
                                                                       am_i_in_position_to_bettor, chips_detection)
        breakpoint()
        assert action_on_flop == 'BET'
        assert not check_raise_hand_condition

    # scenario4 39:53
    def test_bot_run_scenario4(self):
        """
        TODO: change below

        Add to special scenario.

        N.B.
        CODEWISE:
        - if lots of people ahead of my or behind me, and I have something strong on BOTH boards;
        You want to go for the check raise on this street or the next one.

        Look at how turn and river developed, given on the turn you were in a bit of trouble, but
        it's just a cooler, on the flop look how good you were, if the act did not hit on the turn, the guy
        would for sure continue too.
        """
        my_position = 3
        num_list = [14, 13, 13, 11, 10, 8]
        suit_list = ['S', 'S', 'H', 'C', 'S', 'H']
        big_blind = 0.2

        flop1, flop2 = [[12, 'S'], [11, 'H'], [8, 'C']], [[12, 'D'], [10, 'D'], [7, 'C']]
        pot_size = 4.2
        total_pot_incl_bets = 5.1
        biggest_bet = 0
        chips_detection = {1: False, 2: False, 3: False, 4: False, 5: False, 6: False}
        guy_to_right_bet_size = False
        has_it_been_three_bet = False
        no_players_to_act_ahead_of_me = 3
        no_players_in_pot = 5
        my_SPR_before_any_betting = 6.3
        SPR_of_table_not_including_me = {2: 0.0, 3: 0.0, 4: 23.15, 5: 30.01, 6: 40.88}
        am_i_in_position_to_bettor = False
        extra_information = {}

        hand_ratings_board1_summary, hand_ratings_board2_summary, AMHOF = self.set_up_fill_flop_ratings(num_list,
                                                                                                        suit_list,
                                                                                                        flop1, flop2,
                                                                                                        my_position,
                                                                                                        extra_information)

        action_on_flop, check_raise_hand_condition = self.analyse_flop(guy_to_right_bet_size, pot_size, my_position,
                                                                       num_list, suit_list, big_blind,
                                                                       hand_ratings_board1_summary,
                                                                       hand_ratings_board2_summary, AMHOF,
                                                                       extra_information, no_players_to_act_ahead_of_me,
                                                                       my_SPR_before_any_betting, has_it_been_three_bet,
                                                                       no_players_in_pot, SPR_of_table_not_including_me,
                                                                       am_i_in_position_to_bettor, chips_detection)
        breakpoint()
        assert action_on_flop == 'BET'
        assert not check_raise_hand_condition

    # scenario5 47:01
    def test_bot_run_scenario5(self):
        """
        TODO: change below

        Interesting 3-bet call, I don't hate it, I don't love it.
        I would call in real life tbf.

        Though I would prefer the nut wrap.
        """
        my_position = 3
        num_list = [14, 13, 13, 11, 10, 8]
        suit_list = ['S', 'S', 'H', 'C', 'S', 'H']
        big_blind = 0.2

        flop1, flop2 = [[12, 'S'], [11, 'H'], [8, 'C']], [[12, 'D'], [10, 'D'], [7, 'C']]
        pot_size = 4.2
        total_pot_incl_bets = 5.1
        biggest_bet = 0
        chips_detection = {1: False, 2: False, 3: False, 4: False, 5: False, 6: False}
        guy_to_right_bet_size = False
        has_it_been_three_bet = False
        no_players_to_act_ahead_of_me = 3
        no_players_in_pot = 5
        my_SPR_before_any_betting = 6.3
        SPR_of_table_not_including_me = {2: 0.0, 3: 0.0, 4: 23.15, 5: 30.01, 6: 40.88}
        am_i_in_position_to_bettor = False
        extra_information = {}

        hand_ratings_board1_summary, hand_ratings_board2_summary, AMHOF = self.set_up_fill_flop_ratings(num_list,
                                                                                                        suit_list,
                                                                                                        flop1, flop2,
                                                                                                        my_position,
                                                                                                        extra_information)

        action_on_flop, check_raise_hand_condition = self.analyse_flop(guy_to_right_bet_size, pot_size, my_position,
                                                                       num_list, suit_list, big_blind,
                                                                       hand_ratings_board1_summary,
                                                                       hand_ratings_board2_summary, AMHOF,
                                                                       extra_information, no_players_to_act_ahead_of_me,
                                                                       my_SPR_before_any_betting, has_it_been_three_bet,
                                                                       no_players_in_pot, SPR_of_table_not_including_me,
                                                                       am_i_in_position_to_bettor, chips_detection)
        breakpoint()
        assert action_on_flop == 'BET'
        assert not check_raise_hand_condition