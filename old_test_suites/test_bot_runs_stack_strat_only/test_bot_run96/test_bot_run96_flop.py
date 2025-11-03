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

    # bot_run96 00:10
    def test_bot_run_scenario1(self):
        """
        I have absolute overhouse, just want to check that I do get it in if someone raises.

        Yes it gets it on currently. Great.
        """
        my_position = 4
        num_list = [14, 10, 10, 7, 4, 2]
        suit_list = ['D', 'H', 'D', 'S', 'D', 'C']
        big_blind = 0.6

        flop1, flop2 = [[10, 'C'], [7, 'D'], [7, 'H']], [[8, 'H'], [7, 'C'], [2, 'H']]
        pot_size = 3.6
        total_pot_including_bets = 3.6
        guy_to_right_bet_size = 10
        has_it_been_three_bet = True
        player_plaques = {4: 'grey', 5: 'grey', 6: 'blue', 1: 'blue', 2: 'grey', 3: 'grey'}
        fold_tracker = {5: False, 6: False, 1: False, 2: False, 3: False, 4: False}
        chips_detection = {4: False, 5: False, 6: False, 1: False, 2: False, 3: False}
        no_players_to_act_ahead_of_me = 2
        no_players_in_pot = 6
        my_SPR = 11.5
        my_SPR_before_any_betting = 11.5
        stack_tracker = {4: 41.4, 5: 17.4, 6: 50.28, 1: 54.22, 2: 22.74, 3: 23.4}
        SPR_of_table_not_including_me = {4: 0, 5: 4.833333333333333, 6: 13.966666666666667, 1: 15.06111111111111,
                                         2: 6.316666666666666, 3: 6.499999999999999}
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

    # bot_run96 02:20
    def test_bot_run_scenario2(self):
        """
        I have wrap on rainbow flop AKQJ10.

        On other flop I have two backdoor flushes on straight completed flop.
        And I have backdoor wrap. But for coding lets say two backdoor flushes.

        If SPR >= 4 for me and opp, should call once.
        """
        my_position = 3
        num_list = [14, 13, 11, 11, 6, 5]
        suit_list = ['S', 'S', 'H', 'C', 'S', 'C']
        big_blind = 0.6

        flop1, flop2 = [[12, 'D'], [10, 'H'], [4, 'C']], [[10, 'S'], [7, 'D'], [6, 'C']]
        pot_size = 3.6
        total_pot_including_bets = 7.2
        guy_to_right_bet_size = 3.6
        has_it_been_three_bet = False
        player_plaques = {3: 'grey', 4: 'grey', 5: 'blue', 6: 'grey', 1: 'orange', 2: 'grey'}
        fold_tracker = {4: True, 5: False, 6: False, 1: False, 2: True, 3: False}
        chips_detection = {3: False, 4: False, 5: False, 6: False, 1: True, 2: False}
        no_players_to_act_ahead_of_me = 3
        no_players_in_pot = 4
        my_SPR = 11.608333333333333
        my_SPR_before_any_betting = 11.608333333333333
        stack_tracker = {3: 41.79, 4: 0, 5: 49.68, 6: 53.62, 1: 18.54, 2: 0}
        SPR_of_table_not_including_me = {4: 0, 5: 13.799999999999999, 6: 14.894444444444444, 1: 6.15, 2: 0, 3: 0}
        am_i_in_position_to_bettor = True
        extra_information = {'my_on_flop_action': 'FOLD', 'i_bet_on_flop': False, 'opp_bet_on_flop': False,
                             'checked_on_flop': False, 'i_bet_on_turn': True, 'opp_bet_on_turn': False,
                             'checked_on_turn': False, 'my_on_river_action': 'CALL'}

        hand_ratings_board1_summary, hand_ratings_board2_summary, AMHOF = self.set_up_fill_flop_ratings(num_list, suit_list, flop1, flop2, my_position, extra_information)

        action_on_flop, check_raise_hand_condition = self.analyse_flop(guy_to_right_bet_size, pot_size, my_position, num_list, suit_list, big_blind,
                                                                       hand_ratings_board1_summary, hand_ratings_board2_summary, AMHOF,
                                                                       extra_information, no_players_to_act_ahead_of_me, my_SPR,
                                                                       my_SPR_before_any_betting, has_it_been_three_bet, player_plaques,
                                                                       no_players_in_pot, total_pot_including_bets, SPR_of_table_not_including_me,
                                                                       am_i_in_position_to_bettor)
        breakpoint()
        assert action_on_flop == 'CALL'
        assert not check_raise_hand_condition

    # bot_run96 08:19
    def test_bot_run_scenario3(self):
        """
        Wasn't sure about the BET, but it is coded so that it bets if no one ahead of me BET.

        And it would fold to any BET if it was bet before me, which is fine.

        I have bottom set one flop other flop I have trips, and the non-paired card is ace.

        Don't hate the play, one and done.
        """
        my_position = 3
        num_list = [10, 8, 6, 5, 2, 2]
        suit_list = ['C', 'H', 'C', 'S', 'S', 'D']
        big_blind = 0.6

        flop1, flop2 = [[12, 'H'], [7, 'H'], [2, 'C']], [[14, 'D'], [10, 'S'], [10, 'H']]
        pot_size = 3.6
        total_pot_including_bets = 3.6
        guy_to_right_bet_size = 0
        has_it_been_three_bet = False
        player_plaques = {3: 'grey', 4: 'grey', 5: 'blue', 6: 'grey', 1: 'grey', 2: 'grey'}
        fold_tracker = {4: False, 5: False, 6: False, 1: False, 2: False, 3: False}
        chips_detection = {3: False, 4: False, 5: False, 6: False, 1: False, 2: False}
        no_players_to_act_ahead_of_me = 3
        no_players_in_pot = 6
        my_SPR = 11.991666666666667
        my_SPR_before_any_betting = 11.991666666666667
        stack_tracker = {3: 43.17, 4: 28.15, 5: 46.93, 6: 55.06, 1: 29.02, 2: 38.8}
        SPR_of_table_not_including_me = {3: 0, 4: 7.819444444444444, 5: 13.036111111111111, 6: 15.294444444444444,
                                         1: 8.06111111111111, 2: 10.777777777777777}
        am_i_in_position_to_bettor = False
        extra_information = {'my_on_flop_action': 'BET', 'i_bet_on_flop': True, 'opp_bet_on_flop': False,
                             'checked_on_flop': False, 'i_bet_on_turn': True, 'opp_bet_on_turn': False,
                             'checked_on_turn': False, 'my_on_river_action': 'BET'}

        hand_ratings_board1_summary, hand_ratings_board2_summary, AMHOF = self.set_up_fill_flop_ratings(num_list, suit_list, flop1, flop2, my_position, extra_information)

        action_on_flop, check_raise_hand_condition = self.analyse_flop(guy_to_right_bet_size, pot_size, my_position, num_list, suit_list, big_blind,
                                                                       hand_ratings_board1_summary, hand_ratings_board2_summary, AMHOF,
                                                                       extra_information, no_players_to_act_ahead_of_me, my_SPR,
                                                                       my_SPR_before_any_betting, has_it_been_three_bet, player_plaques,
                                                                       no_players_in_pot, total_pot_including_bets, SPR_of_table_not_including_me,
                                                                       am_i_in_position_to_bettor)
        breakpoint()
        assert action_on_flop == 'CALL'
        assert not check_raise_hand_condition

    # bot_run96 11:59
    def test_bot_run_scenario4(self):
        """
        Pure BLUFFING.

        If I have the Bare Ace of suit and flush is completed.

        Crucially other board is not completed on flop.
        Crucially LOWEST SPR of everyone is >= 3.

        Plan is to continue bluffing if board pairs on other board, or other board is still
        not completed on the turn.
        And flush board is not paired of course.
        """
        my_position = 3
        num_list = [10, 8, 6, 5, 2, 2]
        suit_list = ['C', 'H', 'C', 'S', 'S', 'D']
        big_blind = 0.6

        flop1, flop2 = [[12, 'H'], [7, 'H'], [2, 'C']], [[14, 'D'], [10, 'S'], [10, 'H']]
        pot_size = 3.6
        total_pot_including_bets = 3.6
        guy_to_right_bet_size = 0
        has_it_been_three_bet = False
        player_plaques = {3: 'grey', 4: 'grey', 5: 'blue', 6: 'grey', 1: 'grey', 2: 'grey'}
        fold_tracker = {4: False, 5: False, 6: False, 1: False, 2: False, 3: False}
        chips_detection = {3: False, 4: False, 5: False, 6: False, 1: False, 2: False}
        no_players_to_act_ahead_of_me = 3
        no_players_in_pot = 6
        my_SPR = 11.991666666666667
        my_SPR_before_any_betting = 11.991666666666667
        stack_tracker = {3: 43.17, 4: 28.15, 5: 46.93, 6: 55.06, 1: 29.02, 2: 38.8}
        SPR_of_table_not_including_me = {3: 0, 4: 7.819444444444444, 5: 13.036111111111111, 6: 15.294444444444444,
                                         1: 8.06111111111111, 2: 10.777777777777777}
        am_i_in_position_to_bettor = False
        extra_information = {'my_on_flop_action': 'BET', 'i_bet_on_flop': True, 'opp_bet_on_flop': False,
                             'checked_on_flop': False, 'i_bet_on_turn': True, 'opp_bet_on_turn': False,
                             'checked_on_turn': False, 'my_on_river_action': 'BET'}

        hand_ratings_board1_summary, hand_ratings_board2_summary, AMHOF = self.set_up_fill_flop_ratings(num_list, suit_list, flop1, flop2, my_position, extra_information)

        action_on_flop, check_raise_hand_condition = self.analyse_flop(guy_to_right_bet_size, pot_size, my_position, num_list, suit_list, big_blind,
                                                                       hand_ratings_board1_summary, hand_ratings_board2_summary, AMHOF,
                                                                       extra_information, no_players_to_act_ahead_of_me, my_SPR,
                                                                       my_SPR_before_any_betting, has_it_been_three_bet, player_plaques,
                                                                       no_players_in_pot, total_pot_including_bets, SPR_of_table_not_including_me,
                                                                       am_i_in_position_to_bettor)
        breakpoint()
        assert action_on_flop == 'BET'
        assert not check_raise_hand_condition

    #  bot_run96 14:29
    def test_bot_run_scenario5(self):
        """
        I have top set on flush completed flop and someone fake bets and I fold.

        Actually it detected a real bet, calculation not right, one bettor and two callers,
        the BET amount is not right - checking.
        OK I have changed logic since then so should detect it as a fake bet.

        But still check that my top set on flush completed flop is rated as at least weaker_bet
        Yes it was.

        But dry_flop didn't take into account flush completing, but it does now :)
        """
        my_position = 5
        num_list = [14, 14, 8, 8, 3, 3]
        suit_list = ['S', 'D', 'S', 'H', 'C', 'D']
        big_blind = 0.6

        flop1, flop2 = [[14, 'H'], [7, 'H'], [6, 'H']], [[13, 'H'], [11, 'D'], [9, 'D']]
        pot_size = 3.6
        total_pot_including_bets = 3.6
        guy_to_right_bet_size = 0
        has_it_been_three_bet = False
        player_plaques = {3: 'grey', 4: 'grey', 5: 'blue', 6: 'grey', 1: 'grey', 2: 'grey'}
        fold_tracker = {4: False, 5: False, 6: False, 1: False, 2: False, 3: False}
        chips_detection = {3: False, 4: False, 5: False, 6: False, 1: False, 2: False}
        no_players_to_act_ahead_of_me = 3
        no_players_in_pot = 6
        my_SPR = 11.991666666666667
        my_SPR_before_any_betting = 11.991666666666667
        stack_tracker = {3: 43.17, 4: 28.15, 5: 46.93, 6: 55.06, 1: 29.02, 2: 38.8}
        SPR_of_table_not_including_me = {3: 0, 4: 7.819444444444444, 5: 13.036111111111111, 6: 15.294444444444444,
                                         1: 8.06111111111111, 2: 10.777777777777777}
        am_i_in_position_to_bettor = False
        extra_information = {'my_on_flop_action': 'BET', 'i_bet_on_flop': True, 'opp_bet_on_flop': False,
                             'checked_on_flop': False, 'i_bet_on_turn': True, 'opp_bet_on_turn': False,
                             'checked_on_turn': False, 'my_on_river_action': 'BET'}

        hand_ratings_board1_summary, hand_ratings_board2_summary, AMHOF = self.set_up_fill_flop_ratings(num_list, suit_list, flop1, flop2, my_position, extra_information)

        action_on_flop, check_raise_hand_condition = self.analyse_flop(guy_to_right_bet_size, pot_size, my_position, num_list, suit_list, big_blind,
                                                                       hand_ratings_board1_summary, hand_ratings_board2_summary, AMHOF,
                                                                       extra_information, no_players_to_act_ahead_of_me, my_SPR,
                                                                       my_SPR_before_any_betting, has_it_been_three_bet, player_plaques,
                                                                       no_players_in_pot, total_pot_including_bets, SPR_of_table_not_including_me,
                                                                       am_i_in_position_to_bettor)
        breakpoint()
        assert action_on_flop == 'BET'
        assert not check_raise_hand_condition

    #  bot_run96 15:56
    def test_bot_run_scenario6(self):
        """
        I am last to act and I have bottom set with baby flush draw on straight completed flop2.
        And flop1 I have middle set on rainbow board one-toned.
        It is full-ring, I should definitely BET.

        If you fast forward to river actually I am beat by two people, but they would have folded had I bet on the flop
        and then turn! - even if they had nuts on one board, neither had anything on other.
        """
        my_position = 6
        num_list = [14, 13, 9, 9, 4, 4]
        suit_list = ['C', 'S', 'S', 'H', 'H', 'C']
        big_blind = 0.6

        flop1, flop2 = [[10, 'D'], [9, 'C'], [2, 'H']], [[6, 'H'], [5, 'H'], [4, 'S']]
        pot_size = 3.6
        total_pot_including_bets = 3.6
        guy_to_right_bet_size = 0
        has_it_been_three_bet = False
        player_plaques = {6: 'grey', 1: 'grey', 2: 'blue', 3: 'blue', 4: 'grey', 5: 'grey'}
        fold_tracker = {1: False, 2: False, 3: False, 4: False, 5: False, 6: False}
        chips_detection = {6: False, 1: False, 2: False, 3: False, 4: False, 5: False}
        no_players_to_act_ahead_of_me = 0
        no_players_in_pot = 6
        my_SPR = 10.725
        my_SPR_before_any_betting = 10.725
        stack_tracker = {6: 38.61, 1: 30.28, 2: 92.65, 3: 38.8, 4: 36.65, 5: 73.93}
        SPR_of_table_not_including_me = {6: 0, 1: 8.411111111111111, 2: 25.73611111111111, 3: 10.777777777777777,
                                         4: 10.180555555555555, 5: 20.53611111111111}
        am_i_in_position_to_bettor = True
        extra_information = {'my_on_flop_action': 'CALL', 'i_bet_on_flop': False, 'opp_bet_on_flop': False,
                             'checked_on_flop': True, 'i_bet_on_turn': False, 'opp_bet_on_turn': True,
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
        assert not check_raise_hand_condition

    #  bot_run96 18:16
    def test_bot_run_scenario7(self):
        """
        THis is a semi-bluff call/bet.

        I have top set and IP (both of these are a must).
        Other board is paired, SPR >= 10, it is bet but not 3-bet.

        CALL if bet into me or bet if checked to me.

        N.B. Later add that if opp BET on flop then checked the turn, if SPR >= 9 and checked to you, BET it!
        """
        my_position = 5
        num_list = [14, 13, 13, 9, 8, 8]
        suit_list = ['H', 'C', 'D', 'C', 'H', 'D']
        big_blind = 0.6

        flop1, flop2 = [[12, 'C'], [12, 'S'], [11, 'S']], [[14, 'C'], [13, 'S'], [5, 'H']]
        pot_size = 3.6
        total_pot_including_bets = 7.2
        guy_to_right_bet_size = 3.6
        has_it_been_three_bet = False
        player_plaques = {5: 'grey', 6: 'grey', 1: 'blue', 2: 'orange', 3: 'grey', 4: 'green'}
        fold_tracker = {6: False, 1: False, 2: False, 3: True, 4: False, 5: False}
        chips_detection = {5: False, 6: False, 1: False, 2: True, 3: False, 4: True}
        no_players_to_act_ahead_of_me = 2
        no_players_in_pot = 5
        my_SPR = 10.558333333333332
        my_SPR_before_any_betting = 10.558333333333332
        stack_tracker = {5: 38.01, 6: 31.21, 1: 92.05, 2: 36.4, 3: 0, 4: 71.53}
        SPR_of_table_not_including_me = {6: 8.669444444444444, 1: 25.569444444444443, 2: 10.11111111111111, 3: 0,
                                         4: 19.869444444444444, 5: 0}
        am_i_in_position_to_bettor = True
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
        assert action_on_flop == 'CALL'
        assert not check_raise_hand_condition