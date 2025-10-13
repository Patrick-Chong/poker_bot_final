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



# scenario1 13:45
    def test_bot_run_scenario1(self):
        """
        It is folding, because the issue of 3-bet detected which has been resolved.


        With SPR of >= 3 on the flop, I should definitely call at least once.
        I 100% would in real life.

        Let's check that it does this if no 3-bet was detected and just a BET.

        I have nut AKQJ10 wrap draw on rainbow, and other board I have set on a straight complete flop rainbow too.

        My SPR is just above 3, and bettor's is higher.

        Check that it is calling a normal BET, even three bet I'd consider if it was multi-way, as good
        change they have nut straight on flop I have set, and I am strong on AKQJ10 nut wrap rainbow.

        Nope it is still folding to just a BET.
        """
        my_position = 5
        num_list = [14, 11, 10, 10, 4, 4]
        suit_list = ['D', 'C', 'S', 'C', 'S', 'D']
        big_blind = 1.0

        flop1, flop2 = [[13, 'D'], [12, 'S'], [3, 'C']], [[11, 'S'], [10, 'H'], [8, 'D']]
        pot_size = 21.0
        total_pot_incl_bets = 42.0
        biggest_bet = 42.0
        chips_detection = {5: False, 6: False, 1: False, 2: True, 3: False, 4: False}
        guy_to_right_bet_size = True
        has_it_been_three_bet = False
        fold_tracker = {6: False, 1: False, 2: False, 3: True, 4: True, 5: False}
        no_players_to_act_ahead_of_me = 2
        no_players_in_pot = 4
        my_SPR_before_any_betting = 3.64
        SPR_of_table_not_including_me = {6: 1.66, 1: 7.83, 2: 10.68, 3: 9.75, 4: 4.9}
        am_i_in_position_to_bettor = True
        extra_information = {'my_on_flop_action': 'FOLD', 'i_bet_on_flop': False, 'opp_bet_on_flop': False,
                             'checked_on_flop': False, 'pos_of_bettor_on_flop': 2, 'i_bet_on_turn': False,
                             'opp_bet_on_turn': True, 'checked_on_turn': False, 'pos_of_bettor_on_turn': 6}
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


# scenario2 18:52
    def test_bot_run_scenario2(self):
        """

        Why is it folding to a FAKE bet? Is fake bet being detected?

        Three-bet detected again... same issue pot_size being detected as 0.27 instead of 27.
        But this has been resolved now like in all the recent cases.
        """
        my_position = 1
        num_list = [14, 11, 10, 8, 6, 3]
        suit_list = ['H', 'D', 'H', 'D', 'H', 'D']
        big_blind = 1.0

        flop1, flop2 = [[14, 'D'], [9, 'H'], [5, 'D']], [[13, 'S'], [9, 'D'], [4, 'H']]
        pot_size = 27.0
        total_pot_incl_bets = 38.0
        biggest_bet = 37.730000000000004
        chips_detection = {1: False, 2: False, 3: False, 4: True, 5: False, 6: True}
        guy_to_right_bet_size = True
        has_it_been_three_bet = True
        fold_tracker = {2: False, 3: False, 4: False, 5: True, 6: False, 1: False}
        no_players_to_act_ahead_of_me = 2
        no_players_in_pot = 5
        my_SPR_before_any_betting = 3.73
        SPR_of_table_not_including_me = {2: 1.27, 3: 7.53, 4: 0.07, 5: 0.11, 6: 1.69}
        am_i_in_position_to_bettor = False
        extra_information = {'my_on_flop_action': 'FOLD', 'i_bet_on_flop': False, 'opp_bet_on_flop': False,
                             'checked_on_flop': False, 'pos_of_bettor_on_flop': 6}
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


# scenario3 42:36
    def test_bot_run_scenario3(self):
        """
        I checked manually but make sure that I am betting or going for check raise.

        Check that I am betting/check raising.

        Yes it is check-raise betting! Nothing to do.
        """
        my_position = 1
        num_list = [12, 10, 10, 8, 7, 4]
        suit_list = ['H', 'S', 'D', 'D', 'S', 'C']
        big_blind = 1

        flop1, flop2 = [[11, 'S'], [9, 'D'], [8, 'S']], [[12, 'C'], [10, 'C'], [4, 'S']]
        pot_size = 12.5
        chips_detection = {1: False, 2: False, 3: False, 4: False, 5: False, 6: False}
        guy_to_right_bet_size = False
        has_it_been_three_bet = False
        no_players_to_act_ahead_of_me = 4
        no_players_in_pot = 5
        my_SPR_before_any_betting = 13
        SPR_of_table_not_including_me = {2: 10, 3: 20, 4: 53.81, 5: 133.29, 6: 14.02}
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



# scenario4 1:30:40
    def test_bot_run_scenario4(self):
        """
        Folding, it should be calling at the very least. I clicked CALL manually.

        I have nut flush draw with inside AKQJ10 straight draw.
        Other flop is rainbow and quite dry, I have one overpair (KK) and another pair (10 10) in my hand,
        both of which would likely be good if I hit a set.

        CODEWISE:
        When coding other flop, say it is rainbow and I have overpair or any two pair.
        I am continuing more for the other flop.

        SPR's are very high, codewise I would say >= 6 I would call.


        TODO: ONE THING worth considering, would I want to do this heads up and I am OOP? I think so but I don't hate a fold
            but multi-way I like this play a lot more because of the nuttiness of my hand.

        N.B. see turn scenario5 where I continue to the turn to make sure that I am playing it correctly.
        """
        my_position = 1
        num_list = [13, 13, 10, 10, 7, 6]
        suit_list = ['S', 'C', 'C', 'D', 'H', 'C']
        big_blind = 1.0

        flop1, flop2 = [[14, 'C'], [12, 'C'], [5, 'S']], [[11, 'S'], [4, 'H'], [2, 'D']]
        pot_size = 5.0
        total_pot_incl_bets = 10.0
        biggest_bet = 5.0
        chips_detection = {1: False, 2: False, 3: False, 4: False, 5: False, 6: True}
        guy_to_right_bet_size = True
        has_it_been_three_bet = False
        fold_tracker = {2: True, 3: True, 4: False, 5: False, 6: False, 1: False}
        no_players_to_act_ahead_of_me = 2
        no_players_in_pot = 4
        my_SPR_before_any_betting = 96.9
        SPR_of_table_not_including_me = {2: 0.0, 3: 0.0, 4: 53.81, 5: 133.29, 6: 14.02}
        am_i_in_position_to_bettor = False
        extra_information = {'my_on_flop_action': 'FOLD', 'i_bet_on_flop': False, 'opp_bet_on_flop': False,
                             'checked_on_flop': False, 'pos_of_bettor_on_flop': 6, 'i_bet_on_turn': True,
                             'opp_bet_on_turn': False, 'checked_on_turn': False, 'pos_of_bettor_on_turn': None}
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


# scenario5 1:31:39
    def test_bot_run_scenario5(self):
        """
        Checking when it should be betting IP.

        Yepp there was a small bug, fixed now.
        """
        my_position = 6
        num_list = [14, 13, 12, 9, 5, 2]
        suit_list = ['H', 'D', 'C', 'H', 'C', 'D']
        big_blind = 1.0

        flop1, flop2 = [[14, 'C'], [11, 'S'], [4, 'S']], [[13, 'S'], [13, 'H'], [2, 'H']]
        pot_size = 4.0
        total_pot_incl_bets = 4.0
        biggest_bet = 0
        chips_detection = {6: False, 1: False, 2: False, 3: False, 4: False, 5: False}
        guy_to_right_bet_size = False
        has_it_been_three_bet = False
        fold_tracker = {1: True, 2: True, 3: False, 4: False, 5: False, 6: False}
        no_players_to_act_ahead_of_me = 0
        no_players_in_pot = 4
        my_SPR_before_any_betting = 121.28
        SPR_of_table_not_including_me = {1: 0.0, 2: 0.0, 3: 67.01, 4: 166.36, 5: 17.68}
        am_i_in_position_to_bettor = False
        extra_information = {'my_on_flop_action': 'CALL', 'i_bet_on_flop': False, 'opp_bet_on_flop': False,
                             'checked_on_flop': True, 'pos_of_bettor_on_flop': None}
        # action_on_flop = CALL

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


# scenario6 1:33:24
    def test_bot_run_scenario6(self):
        """
        It's checking which is fine, but make sure it is calling a bet.
        I manually bet.
        So below adjust it to check it is calling a bet.

        I have 10 or higher made flush one flop.
        Other flop I have trips tcp with 4 or more overs.

        Our SPR's are high. should call any sort of bet, if 3-bet I'm quite sure I want to FOLD.
        There are better spots.

        It is folding, so going to add something to get it to call a singular BET.
        Put something in so I call a singular bet but nothing for 3-bet so it will fold by default.
        """
        my_position = 2
        num_list = [14, 14, 10, 8, 7, 4]
        suit_list = ['S', 'C', 'D', 'S', 'D', 'D']
        big_blind = 1.0

        flop1, flop2 = [[8, 'D'], [5, 'D'], [2, 'D']], [[8, 'H'], [8, 'C'], [2, 'C']]
        pot_size = 14.0
        total_pot_incl_bets = 14.0
        biggest_bet = 0
        chips_detection = {2: False, 3: False, 4: False, 5: True, 6: False, 1: False}
        guy_to_right_bet_size = True
        has_it_been_three_bet = False
        fold_tracker = {3: True, 4: True, 5: False, 6: False, 1: False, 2: False}
        no_players_to_act_ahead_of_me = 2
        no_players_in_pot = 4
        my_SPR_before_any_betting = 34.62
        SPR_of_table_not_including_me = {3: 0.0, 4: 0.0, 5: 18.82, 6: 47.21, 1: 5.01}
        am_i_in_position_to_bettor = False
        extra_information = {'my_on_flop_action': 'CALL', 'i_bet_on_flop': False, 'opp_bet_on_flop': False,
                             'checked_on_flop': True, 'pos_of_bettor_on_flop': None, 'i_bet_on_turn': False,
                             'opp_bet_on_turn': True, 'checked_on_turn': False, 'pos_of_bettor_on_turn': 2}
        # action_on_flop = CALL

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
        assert action_on_flop == 'CALL'
        assert not check_raise_hand_condition


# scenario7 1:41:27
    def test_bot_run_scenario7(self):
        """
        Issue with 3-bet detection, but resolved.

        Don't worry about the scenario, just making sure I call a fake-bet which I would be.
        """
        my_position = 2
        num_list = [13, 11, 10, 7, 6, 2]
        suit_list = ['D', 'S', 'S', 'D', 'C', 'C']
        big_blind = 1.0

        flop1, flop2 = [[12, 'S'], [7, 'S'], [5, 'H']], [[11, 'D'], [9, 'D'], [8, 'H']]
        pot_size = 14.000000000000002
        total_pot_incl_bets = 15.0
        biggest_bet = 15.0
        chips_detection = {2: False, 3: False, 4: False, 5: False, 6: False, 1: True}
        guy_to_right_bet_size = True
        has_it_been_three_bet = False
        fold_tracker = {3: True, 4: True, 5: False, 6: False, 1: False, 2: False}
        no_players_to_act_ahead_of_me = 2
        no_players_in_pot = 4
        my_SPR_before_any_betting = 36.21
        SPR_of_table_not_including_me = {3: 0.0, 4: 0.0, 5: 11.09, 6: 0.52, 1: 4.67}
        am_i_in_position_to_bettor = True
        extra_information = {'my_on_flop_action': 'FOLD', 'i_bet_on_flop': False, 'opp_bet_on_flop': False,
                             'checked_on_flop': False, 'pos_of_bettor_on_flop': 1}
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