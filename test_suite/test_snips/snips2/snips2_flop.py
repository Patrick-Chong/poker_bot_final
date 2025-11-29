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


    # scenario1 00:03
    def test_bot_run_scenario1(self):
        """
        Closed straight and I am covering 3 of the same nut straight blockers and have trips (bcp, but doesn't matter)
        on the other flop.

        Checked to me in position heads up.

        Check that I am betting.

        Nope it is checking.
        """
        my_position = 6
        num_list = [5, 9, 6, 3, 12, 3]
        suit_list = ['H', 'S', 'S', 'D', 'D', 'S']
        big_blind = 2

        flop1, flop2 = [[13, 'D'], [12, 'S'], [12, 'H']], [[11, 'S'], [9, 'D'], [8, 'C']]
        pot_size = 14
        total_pot_incl_bets = 14
        chips_detection = {4: False, 5: False, 6: False, 1: False, 2: False, 3: False}
        guy_to_right_bet_size = False
        has_it_been_three_bet = False
        fold_tracker = {5: False, 6: False, 1: False, 2: False, 3: False, 4: False}
        no_players_to_act_ahead_of_me = 0
        no_players_in_pot = 2
        my_SPR_before_any_betting = 12
        SPR_of_table_not_including_me = {5: 0, 2: 8, 1: 0, 4:0, 3: 0}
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


# scenario2 00:16
    def test_bot_run_scenario2(self):
        """

        CODEWISE:
        - I have nut wrap nut flush draw one flop,
        - other flop top two pairs above ten and nut straight draw

        Should bet and get it in; especially if SPR is <= 5, but I would say any SPR.

        Hmmm not sure whether to check bet or raise, I have a lot of equity is what I know.
        I don't think I'm ever doing badly so let's go for the check raise - I did in real life.
        """
        my_position = 4
        num_list = [13, 12, 11, 10, 4, 3]
        suit_list = ['S', 'C', 'S', 'C', 'C', 'S']
        big_blind = 2

        flop1, flop2 = [[12, 'D'], [10, 'S'], [5, 'D']],  [[14, 'S'], [13, 'C'], [9, 'S']]
        pot_size = 18
        total_pot_incl_bets = 18
        chips_detection = {4: False, 5: False, 6: False, 1: False, 2: False, 3: False}
        guy_to_right_bet_size = False
        has_it_been_three_bet = False
        fold_tracker = {5: False, 6: False, 1: False, 2: False, 3: False, 4: False}
        no_players_to_act_ahead_of_me = 1
        no_players_in_pot = 2
        my_SPR_before_any_betting = 12
        SPR_of_table_not_including_me = {6: 5, 2: 8, 1: 0, 5:0, 3: 0}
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