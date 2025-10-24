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



# scenario1 00:19
    def test_bot_run_scenario1(self):
        """
        TODO: haven't changed below

        I like the idea of a bet here IP;
        blocking one of the 4's and drawing to inside straight with the nut flush draw.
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


# scenario2 6:46
    def test_bot_run_scenario2(self):
        """
        TODO: haven't changed below

        In real life I would call this one time. Look at turn and river too.

        If guy who bet on flop, checks on turn and I am IP to him, and board paired
        and I have house as I do in game, check that I am betting* or betting on the river at
        least if checked to me.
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


# scenario3 9:16
    def test_bot_run_scenario3(self):
        """
        TODO: haven't changed below

        I would call this one time in real life.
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


# scenario4 25:04
    def test_bot_run_scenario4(self):
        """
        TODO: haven't changed below

        Check that we are check raising.

        Watch till the river.
        Benefits of not betting out on the flop.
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


# scenario4 28:18
    def test_bot_run_scenario5(self):
        """
        TODO: haven't changed below

        I would BET in real life.
        In particular if I have ANYTHING on the other non-completed flop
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


# scenario6 34:16
    def test_bot_run_scenario6(self):
        """
        TODO: haven't changed below

        Not sure if I should call, but just to show what can happen look at outcome of hand.
        In particular set on striaght completed board.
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


# scenario7 37:20
    def test_bot_run_scenario7(self):
        """
        TODO: haven't changed below

        Should definitely be betting in position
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


# scenario8 39:46
    def test_bot_run_scenario8(self):
        """
        TODO: haven't changed below

        Check if it is check raising - it should be betting.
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


# scenario9 45:46
    def test_bot_run_scenario9(self):
        """
        TODO: haven't changed below

        I should call once.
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


# scenario10 47:16
    def test_bot_run_scenario10(self):
        """
        TODO: haven't changed below

        I should BET for sure in position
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


# scenario11 52:05
    def test_bot_run_scenario11(self):
        """
        TODO: haven't changed below

        Interesting spot, it has been 3-bet but by short-stack.
        I would call this in real life, if it is multi-way as it is in this situation.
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


# scenario12 53:58
    def test_bot_run_scenario12(self):
        """
        TODO: haven't changed below

        I would bet this in real life.
        Can calculate pot odds if someone raises, I would still call.
        What makes it better is I have 10 J Q but also the 8 gives me nut straight.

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


# scenario13 57:42
    def test_bot_run_scenario13(self):
        """
        TODO: haven't changed below

        Should BET in position for sure.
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


# scenario14 1:09:48
    def test_bot_run_scenario14(self):
        """
        TODO: haven't changed below

        In real life I would call once.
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


# scenario15 1:10:38
    def test_bot_run_scenario15(self):
        """
        TODO: haven't changed below

        I should defo call. Or even have led out.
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


# scenario16 1:17:19
    def test_bot_run_scenario16(self):
        """
        TODO: haven't changed below

        Quite sure I should check raise this.
        With the higher straight draw in my hand.

        And top two pair on one-toned flush board with flush draw above 10.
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