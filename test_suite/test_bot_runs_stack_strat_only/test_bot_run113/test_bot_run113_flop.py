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

    # bot_run113 00:12
    def test_bot_run_scenario1(self):
        """
        I have trips tcp with 3 or more overs.
        The issue is that other flop is not rated, where I have inside straight draw to nuts and flush draw above 10.

        ADDING:
        - rating flush draw above 10 and inside straight draw as weaker_draw
        (not just flush draw because idea is that I have some outs to the nuts).
        """
        my_position = 5
        num_list = [12, 11, 10, 9, 6, 4]
        suit_list = ['C', 'D', 'S', 'D', 'C', 'C']
        big_blind = 0.2

        flop1, flop2 = [[8, 'D'], [3, 'D'], [2, 'S']], [[12, 'H'], [12, 'D'], [7, 'S']]
        pot_size = 3.0
        total_pot_including_bets = 7.0
        guy_to_right_bet_size = 3.0
        has_it_been_three_bet = False
        player_plaques = {5: 'grey', 6: 'grey', 1: 'blue', 2: 'orange', 3: 'green', 4: 'grey'}
        fold_tracker = {6: False, 1: False, 2: False, 3: False, 4: True, 5: False}
        chips_detection = {5: False, 6: False, 1: False, 2: True, 3: True, 4: False}
        no_players_to_act_ahead_of_me = 2
        no_players_in_pot = 5
        my_SPR = 6.5
        my_SPR_before_any_betting = 6.5
        stack_tracker = {5: 19.5, 6: 28.42, 1: 14.92, 2: 18.85, 3: 37.5, 4: 0}
        SPR_of_table_not_including_me = {6: 9.473333333333334, 1: 4.973333333333334, 2: 6.616666666666667,
                                         3: 12.833333333333334, 4: 0, 5: 0}
        am_i_in_position_to_bettor = True
        extra_information = {'my_on_flop_action': 'FOLD', 'i_bet_on_flop': False, 'opp_bet_on_flop': False,
                             'checked_on_flop': False, 'i_bet_on_turn': True, 'opp_bet_on_turn': False,
                             'checked_on_turn': False}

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

# bot_run113 02:32
    def test_bot_run_scenario2(self):
        """
        I have trips tcp with 3 or more overs.
        Other flop I have top two pair.
        I am OOP.

        I don't hate the BET, but I prefer a CALL OOP.


        Ahh it's nothing to do with analysis, it's because my stack is detected as 0, so SPR is 0, so it will
        bet with almost anything.
        My stack was exactly 20.

        Nice, if I set my SPR to something reasonable it is checking.
        """
        my_position = 4
        num_list = [14, 13, 12, 11, 9, 6]
        suit_list = ['S', 'S', 'D', 'S', 'C', 'C']
        big_blind = 0.2

        flop1, flop2 = [[14, 'C'], [14, 'D'], [8, 'S']], [[9, 'D'], [6, 'D'], [4, 'C']]
        pot_size = 1.2
        total_pot_including_bets = 1.2
        guy_to_right_bet_size = 0
        has_it_been_three_bet = False
        player_plaques = {4: 'grey', 5: 'grey', 6: 'grey', 1: 'blue', 2: 'grey', 3: 'grey'}
        fold_tracker = {5: False, 6: False, 1: False, 2: False, 3: False, 4: False}
        chips_detection = {4: False, 5: False, 6: False, 1: False, 2: False, 3: False}
        no_players_to_act_ahead_of_me = 2
        no_players_in_pot = 6
        my_SPR = 10
        my_SPR_before_any_betting = 10
        stack_tracker = {4: 0.0, 5: 22.07, 6: 10.62, 1: 58.54, 2: 40.0, 3: 52.36}
        SPR_of_table_not_including_me = {4: 0, 5: 18.39166666666667, 6: 8.85, 1: 48.78333333333333,
                                         2: 33.333333333333336, 3: 43.63333333333333}
        am_i_in_position_to_bettor = False
        extra_information = {'my_on_flop_action': 'BET', 'i_bet_on_flop': True, 'opp_bet_on_flop': False,
                             'checked_on_flop': False, 'i_bet_on_turn': True, 'opp_bet_on_turn': False,
                             'checked_on_turn': False}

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

    # bot_run113 04:06
    def test_bot_run_scenario3(self):
        """
        Betting with trips only when it should not - because I forgot to add IP check in the code, added now and it checks.
        """
        my_position = 1
        num_list = [12, 8, 7, 6, 5, 2]
        suit_list = ['S', 'H', 'H', 'C', 'C', 'C']
        big_blind = 0.2

        flop1, flop2 = [[13, 'D'], [8, 'S'], [8, 'C']], [[13, 'S'], [12, 'C'], [5, 'D']]
        pot_size = 1.8
        total_pot_including_bets = 1.8
        guy_to_right_bet_size = 0
        has_it_been_three_bet = False
        player_plaques = {1: 'grey', 2: 'grey', 3: 'grey', 4: 'grey', 5: 'grey', 6: 'grey'}
        fold_tracker = {2: False, 3: False, 4: False, 5: False, 6: False, 1: False}
        chips_detection = {1: False, 2: False, 3: False, 4: False, 5: False, 6: False}
        no_players_to_act_ahead_of_me = 5
        no_players_in_pot = 6
        my_SPR = 10.944444444444445
        my_SPR_before_any_betting = 10.944444444444445
        stack_tracker = {1: 19.7, 2: 6.82, 3: 8.23, 4: 9.2, 5: 83.5, 6: 39.7}
        SPR_of_table_not_including_me = {1: 0, 2: 3.7888888888888888, 3: 4.572222222222222, 4: 5.111111111111111,
                                         5: 46.388888888888886, 6: 22.055555555555557}
        am_i_in_position_to_bettor = False
        extra_information = {'my_on_flop_action': 'BET', 'i_bet_on_flop': True, 'opp_bet_on_flop': False,
                             'checked_on_flop': False, 'i_bet_on_turn': False, 'opp_bet_on_turn': True,
                             'checked_on_turn': False}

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

# bot_run113 06:19
    def test_bot_run_scenario4(self):
        """
        I have nut flush draw with two pair on straight completed flop1
        On other flop I have bottom set on straight completed flop.

        Weirdly someone bet, and someone min raised.

        But point is that I should be calling a BET, and folding to 3-bet.
        """
        my_position = 1
        num_list = [14, 13, 11, 11, 8, 5]
        suit_list = ['S', 'S', 'S', 'D', 'D', 'S']
        big_blind = 0.2

        flop1, flop2 = [[8, 'S'], [7, 'S'], [5, 'D']], [[14, 'C'], [12, 'C'], [11, 'H']]
        pot_size = 4.8
        total_pot_including_bets = 18.5
        guy_to_right_bet_size = 4.8
        has_it_been_three_bet = False
        player_plaques = {1: 'grey', 2: 'grey', 3: 'orange', 4: 'pink', 5: 'grey', 6: 'grey'}
        fold_tracker = {2: False, 3: False, 4: False, 5: True, 6: True, 1: False}
        chips_detection = {1: False, 2: False, 3: True, 4: True, 5: False, 6: False}
        no_players_to_act_ahead_of_me = 1
        no_players_in_pot = 4
        my_SPR = 4.0
        my_SPR_before_any_betting = 4.0
        stack_tracker = {1: 19.2, 2: 4.48, 3: 0.53, 4: 0.0, 5: 0, 6: 0}
        SPR_of_table_not_including_me = {2: 0.9333333333333335, 3: 1.964583333333333, 4: 1.8541666666666665, 5: 0, 6: 0,
                                         1: 0}
        am_i_in_position_to_bettor = False
        extra_information = {'my_on_flop_action': 'FOLD', 'i_bet_on_flop': False, 'opp_bet_on_flop': False,
                             'checked_on_flop': False, 'i_bet_on_turn': False, 'opp_bet_on_turn': False,
                             'checked_on_turn': True, 'my_on_river_action': 'FOLD'}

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

    # bot_run113 08:34
    def test_bot_run_scenario5(self):
        """
        Great example of SPR == 4 for me on the flop; with my given hand should just get it in.


        TODO:
        - ADD a flag to indicate something like SPR of 4 on the flop, or something where it is low SPR.
        And use it to get certain hands in. Still got issue where I am folding to shallower SPR's.


        Actually it is detecting a bet when someone bet 0.7 into 5.4??

        Ahh it's because total_pot_incl_bets is detected as 16.4 instead of 7.5 (which is what it is).
        """
        my_position = 5
        num_list = [13, 11, 7, 5, 4, 3]
        suit_list = ['H', 'S', 'H', 'S', 'H', 'S']
        big_blind = 0.2

        flop1, flop2 = [[6, 'D'], [4, 'C'], [2, 'S']], [[13, 'D'], [11, 'D'], [3, 'C']]
        pot_size = 4.8
        total_pot_including_bets = 18.5
        guy_to_right_bet_size = 4.8
        has_it_been_three_bet = False
        player_plaques = {1: 'grey', 2: 'grey', 3: 'orange', 4: 'pink', 5: 'grey', 6: 'grey'}
        fold_tracker = {2: False, 3: False, 4: False, 5: True, 6: True, 1: False}
        chips_detection = {1: False, 2: False, 3: True, 4: True, 5: False, 6: False}
        no_players_to_act_ahead_of_me = 1
        no_players_in_pot = 4
        my_SPR = 4.0
        my_SPR_before_any_betting = 4.0
        stack_tracker = {1: 19.2, 2: 4.48, 3: 0.53, 4: 0.0, 5: 0, 6: 0}
        SPR_of_table_not_including_me = {2: 0.9333333333333335, 3: 1.964583333333333, 4: 1.8541666666666665, 5: 0, 6: 0,
                                         1: 0}
        am_i_in_position_to_bettor = False
        extra_information = {'my_on_flop_action': 'FOLD', 'i_bet_on_flop': False, 'opp_bet_on_flop': False,
                             'checked_on_flop': False, 'i_bet_on_turn': False, 'opp_bet_on_turn': False,
                             'checked_on_turn': True, 'my_on_river_action': 'FOLD'}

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

# bot_run113 10:54
    def test_bot_run_scenario6(self):
        """
        I think this is similar issue to above where I forgot to detect if I am IP before betting.
        Yepp it's fixed now.
        """
        my_position = 2
        num_list = [9, 8, 8, 7, 6, 5]
        suit_list = ['S', 'C', 'D', 'S', 'H', 'C']
        big_blind = 0.2

        flop1, flop2 = [[14, 'S'], [12, 'D'], [8, 'H']], [[14, 'H'], [6, 'S'], [6, 'C']]
        pot_size = 6.0
        total_pot_including_bets = 6.0
        guy_to_right_bet_size = 0
        has_it_been_three_bet = False
        player_plaques = {2: 'grey', 3: 'grey', 4: 'grey', 5: 'grey', 6: 'grey', 1: 'grey'}
        fold_tracker = {3: False, 4: False, 5: False, 6: False, 1: False, 2: False}
        chips_detection = {2: False, 3: False, 4: False, 5: False, 6: False, 1: False}
        no_players_to_act_ahead_of_me = 4
        no_players_in_pot = 6
        my_SPR = 3.033333333333333
        my_SPR_before_any_betting = 3.033333333333333
        stack_tracker = {2: 18.2, 3: 62.09, 4: 90.66, 5: 38.78, 6: 36.2, 1: 13.9}
        SPR_of_table_not_including_me = {2: 0, 3: 10.348333333333334, 4: 15.11, 5: 6.463333333333334,
                                         6: 6.033333333333334, 1: 2.316666666666667}
        am_i_in_position_to_bettor = False
        extra_information = {'my_on_flop_action': 'BET', 'i_bet_on_flop': True, 'opp_bet_on_flop': False,
                             'checked_on_flop': False}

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

# bot_run113 12:12
    def test_bot_run_scenario7(self):
        """
        I have house lower card paired non-shared.

        The way I want to play this is to BET out and fold to any resistance.
        Other board flush is completed.
        I beat most hands, and even nut flush should be scared they are getting out drawn.

        I am getting outdrawn by overhouse with flush, as I don't have any flush.

        Look at the remaining of this hand - BET earlier, the later you leave it the more likely you are no good!
        Others would have folded to your BET on the flop or turn.
        """
        my_position = 1
        num_list = [11, 8, 6, 5, 3, 2]
        suit_list = ['C', 'C', 'H', 'S', 'S', 'H']
        big_blind = 0.2

        flop1, flop2 = [[9, 'D'], [6, 'D'], [4, 'D']], [[8, 'S'], [6, 'C'], [6, 'S']]
        pot_size = 3.6
        total_pot_including_bets = 3.6
        guy_to_right_bet_size = 0
        has_it_been_three_bet = False
        player_plaques = {1: 'grey', 2: 'grey', 3: 'grey', 4: 'grey', 5: 'grey', 6: 'grey'}
        fold_tracker = {2: False, 3: False, 4: False, 5: False, 6: False, 1: False}
        chips_detection = {1: False, 2: False, 3: False, 4: False, 5: False, 6: False}
        no_players_to_act_ahead_of_me = 5
        no_players_in_pot = 6
        my_SPR = 5.388888888888888
        my_SPR_before_any_betting = 5.388888888888888
        stack_tracker = {1: 19.4, 2: 84.09, 3: 90.06, 4: 39.4, 5: 38.4, 6: 13.3}
        SPR_of_table_not_including_me = {1: 0, 2: 23.358333333333334, 3: 25.016666666666666, 4: 10.944444444444445,
                                         5: 10.666666666666666, 6: 3.6944444444444446}
        am_i_in_position_to_bettor = False
        extra_information = {'my_on_flop_action': 'CALL', 'i_bet_on_flop': False, 'opp_bet_on_flop': False,
                             'checked_on_flop': True, 'i_bet_on_turn': True, 'opp_bet_on_turn': False,
                             'checked_on_turn': False}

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

# bot_run113 17:16
    def test_bot_run_scenario8(self):
        """
        I top two pairs with nut wrap AKQJ10 on rainbow flop, and other flop top pair with nut flush draw.

        I am folding to bet, it is because nothing rated on flop with top pair and nut flush draw one-toned.

        ADDING:
        - If bet into and I have top two pair with AKQJ10 nut wrap on rainbow, call a BET regardless of other hand.
        IF OTHER BOARD IS NOT COMPLETED IF I HAVE NOTHING RATED ON IT.

        - Rating AKQJ10 top two pair or set on rainbow board -> monster_draw
        """
        my_position = 1
        num_list = [14, 13, 12, 11, 10, 8]
        suit_list = ['D', 'D', 'C', 'H', 'D', 'S']
        big_blind = 0.2

        flop1, flop2 = [[8, 'D'], [6, 'S'], [3, 'D']], [[13, 'S'], [12, 'H'], [3, 'C']]
        pot_size = 4.2
        total_pot_including_bets = 4.2
        guy_to_right_bet_size = 0
        has_it_been_three_bet = False
        player_plaques = {1: 'grey', 2: 'grey', 3: 'grey', 4: 'grey', 5: 'grey', 6: 'grey'}
        fold_tracker = {2: False, 3: False, 4: False, 5: False, 6: False, 1: False}
        chips_detection = {1: False, 2: False, 3: False, 4: False, 5: False, 6: False}
        no_players_to_act_ahead_of_me = 5
        no_players_in_pot = 6
        my_SPR = 2.3642857142857143
        my_SPR_before_any_betting = 2.3642857142857143
        stack_tracker = {1: 9.93, 2: 85.23, 3: 82.46, 4: 39.3, 5: 47.87, 6: 1417.0}
        SPR_of_table_not_including_me = {1: 0, 2: 20.292857142857144, 3: 19.63333333333333, 4: 9.357142857142856,
                                         5: 11.397619047619047, 6: 337.38095238095235}
        am_i_in_position_to_bettor = False
        extra_information = {'my_on_flop_action': 'CALL', 'i_bet_on_flop': False, 'opp_bet_on_flop': False,
                             'checked_on_flop': True, 'i_bet_on_turn': True, 'opp_bet_on_turn': True,
                             'checked_on_turn': False, 'my_on_river_action': 'CALL'}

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