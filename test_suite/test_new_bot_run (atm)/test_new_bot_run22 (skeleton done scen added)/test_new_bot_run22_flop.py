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



# scenario1 7:31
    def test_bot_run_scenario1(self):
        """
        TODO: haven't changed the below it is from another bot run.

        I am second last to act, short-handed, I have bottom set with nut flush draw on a straight
        completed flop. Other flop nothing completed, and I have overpair and backdoor nut flush draw.

        Two players show interest in pot, out SPRs are >= 6/7

        I should call at least once.
        """
        my_position = 5
        num_list = [14, 14, 8, 8, 5, 4]
        suit_list = ['H', 'D', 'H', 'C', 'D', 'D']
        big_blind = 1.0

        flop1, flop2 = [[13, 'H'], [10, 'S'], [7, 'S']], [[12, 'H'], [9, 'H'], [8, 'S']]
        pot_size = 9.0
        total_pot_incl_bets = 27.0
        biggest_bet = 9.0
        chips_detection = {5: False, 6: True, 1: False, 2: False, 3: True, 4: False}
        guy_to_right_bet_size = True
        has_it_been_three_bet = False
        fold_tracker = {6: False, 1: True, 2: True, 3: False, 4: True, 5: False}
        no_players_to_act_ahead_of_me = 0
        no_players_in_pot = 3
        my_SPR_before_any_betting = 22.06
        SPR_of_table_not_including_me = {6: 7.76, 1: 70.83, 2: 23.75, 3: 14.72, 4: 42.7}
        am_i_in_position_to_bettor = True
        extra_information = {'my_on_flop_action': 'FOLD', 'i_bet_on_flop': False, 'opp_bet_on_flop': False,
                             'checked_on_flop': False, 'pos_of_bettor_on_flop': 3, 'i_bet_on_turn': True,
                             'opp_bet_on_turn': True, 'checked_on_turn': False, 'pos_of_bettor_on_turn': 4}
        # action_on_flop = FOLD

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


# scenario1 10:14
    def test_bot_run_scenario2(self):
        """
        TODO: haven't changed the below it is from another bot run.

        It should be betting the flop with closed made straight rainbow and blocking two of the
        straight cards 7 7 in this case.

        I manually bet after someone min bet, then everyone folded.

        Other flop rainbow I have inside straight draw to the nuts and one overpair, and another paired card in my hand
        two backdoor flush draws, one to the nuts.
        """
        my_position = 2
        num_list = [14, 14, 7, 7, 6, 4]
        suit_list = ['H', 'C', 'S', 'H', 'H', 'S']
        big_blind = 1

        flop1, flop2 = [[13, 'H'], [3, 'C'], [2, 'S']], [[5, 'D'], [4, 'H'], [3, 'S']]
        pot_size = 12
        chips_detection = {3: False, 5: False, 6: False, 1: False, 2: False}
        guy_to_right_bet_size = False
        has_it_been_three_bet = False
        no_players_to_act_ahead_of_me = 5
        no_players_in_pot = 6
        my_SPR_before_any_betting = 15
        SPR_of_table_not_including_me = {3: 8, 5: 16.15, 6: 21.37, 1: 30}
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


# scenario1 14:08
    def test_bot_run_scenario3(self):
        """
        TODO: haven't changed the below it is from another bot run.

        Check why it is folding I suspect stack and pot size again and it is detecting 3-bet as a result.

        I should bet BETTING this though IP if no bets detected; check that I do.
        Betting strong draws in position if checked to is never a bad idea.

        Yepp 3- bet being detected for some reason - check. Only one person bet. Can see in chips detection
        And they bet 2.5
        """
        my_position = 5
        num_list = [14, 13, 9, 8, 7, 5]
        suit_list = ['S', 'S', 'D', 'H', 'C', 'H']
        big_blind = 1.0

        flop1, flop2 = [[12, 'S'], [10, 'D'], [6, 'D']], [[13, 'D'], [7, 'S'], [6, 'S']]
        pot_size = 10.5
        total_pot_incl_bets = 13.0
        biggest_bet = 13.0
        chips_detection = {5: False, 6: False, 1: False, 2: False, 3: False, 4: True}
        guy_to_right_bet_size = True
        has_it_been_three_bet = True
        fold_tracker = {6: False, 1: False, 2: False, 3: False, 4: False, 5: False}
        no_players_to_act_ahead_of_me = 4
        no_players_in_pot = 6
        my_SPR_before_any_betting = 18.88
        SPR_of_table_not_including_me = {6: 5.68, 1: 58.35, 2: 27.06, 3: 11.64, 4: 35.69}
        am_i_in_position_to_bettor = True
        extra_information = {'my_on_flop_action': 'FOLD', 'i_bet_on_flop': False, 'opp_bet_on_flop': False,
                             'checked_on_flop': False, 'pos_of_bettor_on_flop': 4}
        # action_on_flop = FOLD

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


# scenario1 21:44
    def test_bot_run_scenario4(self):
        """
        TODO: haven't changed the below it is from another bot run.

        Folding to MIN bet, check stacks and pot_size in logs.

        Similar to scenario3 3-bet detected for some reason when it way min bet.
        """
        my_position = 5
        num_list = [12, 12, 11, 10, 9, 6]
        suit_list = ['C', 'D', 'H', 'D', 'C', 'S']
        big_blind = 1.0

        flop1, flop2 = [[12, 'H'], [9, 'S'], [2, 'C']], [[11, 'S'], [4, 'D'], [4, 'C']]
        pot_size = 27.0
        total_pot_incl_bets = 28.0
        biggest_bet = 28.0
        chips_detection = {5: False, 6: False, 1: False, 2: False, 3: False, 4: True}
        guy_to_right_bet_size = True
        has_it_been_three_bet = True
        fold_tracker = {6: False, 1: False, 2: False, 3: False, 4: False, 5: False}
        no_players_to_act_ahead_of_me = 4
        no_players_in_pot = 6
        my_SPR_before_any_betting = 7.45
        SPR_of_table_not_including_me = {6: 4.76, 1: 21.76, 2: 9.31, 3: 2.36, 4: 14.2}
        am_i_in_position_to_bettor = True
        extra_information = {'my_on_flop_action': 'FOLD', 'i_bet_on_flop': False, 'opp_bet_on_flop': False,
                             'checked_on_flop': False, 'pos_of_bettor_on_flop': 4}
        # action_on_flop = FOLD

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