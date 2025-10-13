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


    # scenario1 00:08
    def test_bot_run_scenario1(self):
        """
        TODO; not changed below

        I would bet in real life
        """
        my_position = 3
        num_list = [13, 13, 11, 8, 7, 6]
        suit_list = ['S', 'H', 'H', 'H', 'H', 'C']
        big_blind = 0.2

        flop1, flop2 = [[13, 'D'], [12, 'S'], [10, 'D']], [[11, 'C'], [9, 'D'], [6, 'D']]
        pot_size = 2.1
        chips_detection = {3: False, 4: False, 5: True, 6: False, 1: True, 2: True}
        guy_to_right_bet_size = True
        has_it_been_three_bet = False
        no_players_to_act_ahead_of_me = 1
        no_players_in_pot = 5
        my_SPR_before_any_betting = 18.88
        SPR_of_table_not_including_me = {4: 4.48, 5: 17.25, 6: 7.5, 1: 11.79, 2: 4.96}
        am_i_in_position_to_bettor = True
        extra_information = {'my_on_flop_action': 'FOLD', 'i_bet_on_flop': False, 'opp_bet_on_flop': False,
                             'checked_on_flop': False, 'pos_of_bettor_on_flop': 2, 'i_bet_on_turn': True,
                             'opp_bet_on_turn': False, 'checked_on_turn': False, 'pos_of_bettor_on_turn': None,
                             'my_on_river_action': 'FOLD'}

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


# scenario1 03:28
    def test_bot_run_scenario2(self):
        """
        TODO; not changed below

        If you look at river i do lose in the end had I played.
        But on the flop I for sure should call this once with the flush draw
        on non-paired board, and guy has small SPR on flop.
        """
        my_position = 3
        num_list = [13, 13, 11, 8, 7, 6]
        suit_list = ['S', 'H', 'H', 'H', 'H', 'C']
        big_blind = 0.2

        flop1, flop2 = [[13, 'D'], [12, 'S'], [10, 'D']], [[11, 'C'], [9, 'D'], [6, 'D']]
        pot_size = 2.1
        chips_detection = {3: False, 4: False, 5: True, 6: False, 1: True, 2: True}
        guy_to_right_bet_size = True
        has_it_been_three_bet = False
        no_players_to_act_ahead_of_me = 1
        no_players_in_pot = 5
        my_SPR_before_any_betting = 18.88
        SPR_of_table_not_including_me = {4: 4.48, 5: 17.25, 6: 7.5, 1: 11.79, 2: 4.96}
        am_i_in_position_to_bettor = True
        extra_information = {'my_on_flop_action': 'FOLD', 'i_bet_on_flop': False, 'opp_bet_on_flop': False,
                             'checked_on_flop': False, 'pos_of_bettor_on_flop': 2, 'i_bet_on_turn': True,
                             'opp_bet_on_turn': False, 'checked_on_turn': False, 'pos_of_bettor_on_turn': None,
                             'my_on_river_action': 'FOLD'}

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


# scenario3 08:18
    def test_bot_run_scenario3(self):
        """
        TODO; not changed below

        Code up some scenarios where guy's SPR on flop is 3 like in this case.
        And BCP; If I had the 2 in this case, code up some cases where I would
        put it on.
        IN PARTICULAR, if this guy was last to act or second last**
        """
        my_position = 3
        num_list = [13, 13, 11, 8, 7, 6]
        suit_list = ['S', 'H', 'H', 'H', 'H', 'C']
        big_blind = 0.2

        flop1, flop2 = [[13, 'D'], [12, 'S'], [10, 'D']], [[11, 'C'], [9, 'D'], [6, 'D']]
        pot_size = 2.1
        chips_detection = {3: False, 4: False, 5: True, 6: False, 1: True, 2: True}
        guy_to_right_bet_size = True
        has_it_been_three_bet = False
        no_players_to_act_ahead_of_me = 1
        no_players_in_pot = 5
        my_SPR_before_any_betting = 18.88
        SPR_of_table_not_including_me = {4: 4.48, 5: 17.25, 6: 7.5, 1: 11.79, 2: 4.96}
        am_i_in_position_to_bettor = True
        extra_information = {'my_on_flop_action': 'FOLD', 'i_bet_on_flop': False, 'opp_bet_on_flop': False,
                             'checked_on_flop': False, 'pos_of_bettor_on_flop': 2, 'i_bet_on_turn': True,
                             'opp_bet_on_turn': False, 'checked_on_turn': False, 'pos_of_bettor_on_turn': None,
                             'my_on_river_action': 'FOLD'}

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


# scenario3 13:02
    def test_bot_run_scenario4(self):
        """
        TODO; not changed below

        I WOULD BET AND GET IT IN; rainbow board straight closed
        and you cover the higher straight, so only backdoors can beat you
        or a pair up.
        And if anyone does go all in they 99% will have nut flush, rather
        than set on board where I have straight!

        Look how it plays out, money does go in, and you would be VERY GOOD.
        ALMOST SCOOPING 3-ways!
        """
        my_position = 3
        num_list = [13, 13, 11, 8, 7, 6]
        suit_list = ['S', 'H', 'H', 'H', 'H', 'C']
        big_blind = 0.2

        flop1, flop2 = [[13, 'D'], [12, 'S'], [10, 'D']], [[11, 'C'], [9, 'D'], [6, 'D']]
        pot_size = 2.1
        chips_detection = {3: False, 4: False, 5: True, 6: False, 1: True, 2: True}
        guy_to_right_bet_size = True
        has_it_been_three_bet = False
        no_players_to_act_ahead_of_me = 1
        no_players_in_pot = 5
        my_SPR_before_any_betting = 18.88
        SPR_of_table_not_including_me = {4: 4.48, 5: 17.25, 6: 7.5, 1: 11.79, 2: 4.96}
        am_i_in_position_to_bettor = True
        extra_information = {'my_on_flop_action': 'FOLD', 'i_bet_on_flop': False, 'opp_bet_on_flop': False,
                             'checked_on_flop': False, 'pos_of_bettor_on_flop': 2, 'i_bet_on_turn': True,
                             'opp_bet_on_turn': False, 'checked_on_turn': False, 'pos_of_bettor_on_turn': None,
                             'my_on_river_action': 'FOLD'}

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


# scenario5 17:21
    def test_bot_run_scenario5(self):
        """
        TODO; not changed below

        I would defo call this.

        AHH look it is stack detection issue; something to figure out/fix?/make more resilient
        """
        my_position = 3
        num_list = [13, 13, 11, 8, 7, 6]
        suit_list = ['S', 'H', 'H', 'H', 'H', 'C']
        big_blind = 0.2

        flop1, flop2 = [[13, 'D'], [12, 'S'], [10, 'D']], [[11, 'C'], [9, 'D'], [6, 'D']]
        pot_size = 2.1
        chips_detection = {3: False, 4: False, 5: True, 6: False, 1: True, 2: True}
        guy_to_right_bet_size = True
        has_it_been_three_bet = False
        no_players_to_act_ahead_of_me = 1
        no_players_in_pot = 5
        my_SPR_before_any_betting = 18.88
        SPR_of_table_not_including_me = {4: 4.48, 5: 17.25, 6: 7.5, 1: 11.79, 2: 4.96}
        am_i_in_position_to_bettor = True
        extra_information = {'my_on_flop_action': 'FOLD', 'i_bet_on_flop': False, 'opp_bet_on_flop': False,
                             'checked_on_flop': False, 'pos_of_bettor_on_flop': 2, 'i_bet_on_turn': True,
                             'opp_bet_on_turn': False, 'checked_on_turn': False, 'pos_of_bettor_on_turn': None,
                             'my_on_river_action': 'FOLD'}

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


# scenario6 20:46
    def test_bot_run_scenario6(self):
        """
        TODO; not changed below

        I think it is worth one call? - especially if not full pot was bet.
        But don't think I should code it like this.

        Call it once if SPR is high enough, especially if non-paired card is low.

        THINK: then again, I don't hate the fold.
        """
        my_position = 3
        num_list = [13, 13, 11, 8, 7, 6]
        suit_list = ['S', 'H', 'H', 'H', 'H', 'C']
        big_blind = 0.2

        flop1, flop2 = [[13, 'D'], [12, 'S'], [10, 'D']], [[11, 'C'], [9, 'D'], [6, 'D']]
        pot_size = 2.1
        chips_detection = {3: False, 4: False, 5: True, 6: False, 1: True, 2: True}
        guy_to_right_bet_size = True
        has_it_been_three_bet = False
        no_players_to_act_ahead_of_me = 1
        no_players_in_pot = 5
        my_SPR_before_any_betting = 18.88
        SPR_of_table_not_including_me = {4: 4.48, 5: 17.25, 6: 7.5, 1: 11.79, 2: 4.96}
        am_i_in_position_to_bettor = True
        extra_information = {'my_on_flop_action': 'FOLD', 'i_bet_on_flop': False, 'opp_bet_on_flop': False,
                             'checked_on_flop': False, 'pos_of_bettor_on_flop': 2, 'i_bet_on_turn': True,
                             'opp_bet_on_turn': False, 'checked_on_turn': False, 'pos_of_bettor_on_turn': None,
                             'my_on_river_action': 'FOLD'}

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


# scenario7 24:04
    def test_bot_run_scenario7(self):
        """
        TODO; not changed below

        Very special situation, I think I raise here if a shortly bets behind me, which he did.
        Because very sure he has trips card, so prevent others from entering.
        And if they do, I have quite an easy POT on the turn if my nut house holds.
        """
        my_position = 3
        num_list = [13, 13, 11, 8, 7, 6]
        suit_list = ['S', 'H', 'H', 'H', 'H', 'C']
        big_blind = 0.2

        flop1, flop2 = [[13, 'D'], [12, 'S'], [10, 'D']], [[11, 'C'], [9, 'D'], [6, 'D']]
        pot_size = 2.1
        chips_detection = {3: False, 4: False, 5: True, 6: False, 1: True, 2: True}
        guy_to_right_bet_size = True
        has_it_been_three_bet = False
        no_players_to_act_ahead_of_me = 1
        no_players_in_pot = 5
        my_SPR_before_any_betting = 18.88
        SPR_of_table_not_including_me = {4: 4.48, 5: 17.25, 6: 7.5, 1: 11.79, 2: 4.96}
        am_i_in_position_to_bettor = True
        extra_information = {'my_on_flop_action': 'FOLD', 'i_bet_on_flop': False, 'opp_bet_on_flop': False,
                             'checked_on_flop': False, 'pos_of_bettor_on_flop': 2, 'i_bet_on_turn': True,
                             'opp_bet_on_turn': False, 'checked_on_turn': False, 'pos_of_bettor_on_turn': None,
                             'my_on_river_action': 'FOLD'}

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


# scenario7 29:06
    def test_bot_run_scenario8(self):
        """
        TODO; not changed below

        Not sure if I should call, have a think. I don't hate the fold for sure.
        After a bit og thought I'm leaning way towards folding. I think so.
        """
        my_position = 3
        num_list = [13, 13, 11, 8, 7, 6]
        suit_list = ['S', 'H', 'H', 'H', 'H', 'C']
        big_blind = 0.2

        flop1, flop2 = [[13, 'D'], [12, 'S'], [10, 'D']], [[11, 'C'], [9, 'D'], [6, 'D']]
        pot_size = 2.1
        chips_detection = {3: False, 4: False, 5: True, 6: False, 1: True, 2: True}
        guy_to_right_bet_size = True
        has_it_been_three_bet = False
        no_players_to_act_ahead_of_me = 1
        no_players_in_pot = 5
        my_SPR_before_any_betting = 18.88
        SPR_of_table_not_including_me = {4: 4.48, 5: 17.25, 6: 7.5, 1: 11.79, 2: 4.96}
        am_i_in_position_to_bettor = True
        extra_information = {'my_on_flop_action': 'FOLD', 'i_bet_on_flop': False, 'opp_bet_on_flop': False,
                             'checked_on_flop': False, 'pos_of_bettor_on_flop': 2, 'i_bet_on_turn': True,
                             'opp_bet_on_turn': False, 'checked_on_turn': False, 'pos_of_bettor_on_turn': None,
                             'my_on_river_action': 'FOLD'}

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


# scenario9 31:02
    def test_bot_run_scenario9(self):
        """
        TODO; not changed below

        In position to bettor 99% I would call this if I was playing, my hand is way too strong.

        Look at turn, I would bet and everyone would fold most likely.

        Then look at river too, but can't be so results orientated, the call on the flop
        is right and the pot on the turn would be right too!
        """
        my_position = 3
        num_list = [13, 13, 11, 8, 7, 6]
        suit_list = ['S', 'H', 'H', 'H', 'H', 'C']
        big_blind = 0.2

        flop1, flop2 = [[13, 'D'], [12, 'S'], [10, 'D']], [[11, 'C'], [9, 'D'], [6, 'D']]
        pot_size = 2.1
        chips_detection = {3: False, 4: False, 5: True, 6: False, 1: True, 2: True}
        guy_to_right_bet_size = True
        has_it_been_three_bet = False
        no_players_to_act_ahead_of_me = 1
        no_players_in_pot = 5
        my_SPR_before_any_betting = 18.88
        SPR_of_table_not_including_me = {4: 4.48, 5: 17.25, 6: 7.5, 1: 11.79, 2: 4.96}
        am_i_in_position_to_bettor = True
        extra_information = {'my_on_flop_action': 'FOLD', 'i_bet_on_flop': False, 'opp_bet_on_flop': False,
                             'checked_on_flop': False, 'pos_of_bettor_on_flop': 2, 'i_bet_on_turn': True,
                             'opp_bet_on_turn': False, 'checked_on_turn': False, 'pos_of_bettor_on_turn': None,
                             'my_on_river_action': 'FOLD'}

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


# scenario9 46:03
    def test_bot_run_scenario10(self):
        """
        TODO; not changed below

        I would defo call if playing.

        On the turn when I make my second nut flush, I would BET to see where I am at
        since SPR is around 4, it is the perfect size! 
        """
        my_position = 3
        num_list = [13, 13, 11, 8, 7, 6]
        suit_list = ['S', 'H', 'H', 'H', 'H', 'C']
        big_blind = 0.2

        flop1, flop2 = [[13, 'D'], [12, 'S'], [10, 'D']], [[11, 'C'], [9, 'D'], [6, 'D']]
        pot_size = 2.1
        chips_detection = {3: False, 4: False, 5: True, 6: False, 1: True, 2: True}
        guy_to_right_bet_size = True
        has_it_been_three_bet = False
        no_players_to_act_ahead_of_me = 1
        no_players_in_pot = 5
        my_SPR_before_any_betting = 18.88
        SPR_of_table_not_including_me = {4: 4.48, 5: 17.25, 6: 7.5, 1: 11.79, 2: 4.96}
        am_i_in_position_to_bettor = True
        extra_information = {'my_on_flop_action': 'FOLD', 'i_bet_on_flop': False, 'opp_bet_on_flop': False,
                             'checked_on_flop': False, 'pos_of_bettor_on_flop': 2, 'i_bet_on_turn': True,
                             'opp_bet_on_turn': False, 'checked_on_turn': False, 'pos_of_bettor_on_turn': None,
                             'my_on_river_action': 'FOLD'}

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