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


    # scenario1 45:42
    def test_bot_run_scenario1(self):
        """
        There was a big bug in the flop analysis code with one of the scenarios coded up, logic with AND and OR
        statements, but fixed now.
        """
        my_position = 4
        num_list = [12, 12, 11, 7, 4, 2]
        suit_list = ['H', 'D', 'C', 'C', 'D', 'C']
        big_blind = 0.1

        flop1, flop2 = [[11, 'H'], [8, 'D'], [3, 'H']], [[13, 'D'], [11, 'D'], [2, 'H']]
        pot_size = 3.0
        total_pot_incl_bets = 3.0
        biggest_bet = 0
        stack_tracker_start_of_street = {4: 26.57, 5: 6.33, 6: 23.0, 1: 2417.0, 2: 29.34, 3: 7.55}
        stack_tracker_my_turn_on_flop = {4: 26.57, 5: 6.33, 6: 23.0, 1: 2417.0, 2: 29.34, 3: 7.55}
        chips_detection = {4: False, 5: False, 6: False, 1: False, 2: False, 3: False}
        guy_to_right_bet_size = False
        has_it_been_three_bet = False
        fold_tracker = {5: False, 6: False, 1: False, 2: False, 3: False, 4: False}
        no_players_to_act_ahead_of_me = 2
        no_players_in_pot = 6
        my_SPR_before_any_betting = 8.86
        SPR_of_table_not_including_me = {5: 2.11, 6: 7.67, 1: 805.67, 2: 9.78, 3: 2.52}
        am_i_in_position_to_bettor = False
        extra_information = {'my_on_flop_action': 'BET', 'i_bet_on_flop': True, 'opp_bet_on_flop': False,
                             'checked_on_flop': False, 'pos_of_bettor_on_flop': None, 'pot_size_on_flop': 3.0,
                             'total_pot_incl_bets_on_flop': 3.0, 'i_bet_on_turn': False, 'opp_bet_on_turn': True,
                             'checked_on_turn': False, 'pos_of_bettor_on_turn': 4, 'pot_size_on_turn': 1.42,
                             'total_pot_incl_bets_on_turn': 2.84}
        # action_on_flop = BET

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



# scenario1 6:37
    def test_bot_run_scenario2(self):
        """
        TODO: change below; to just a call
        When you are not the aggressor (i.e. first one to bet),
        if someone bets on a top paired board, it is safe to assume they have the house.

        Even if they don't it is better to assume they do.
        Like in this case.

        So you are drawing on both hands basically, so a call is much better than
        a raise here.
        After some thought it is for sure.
        If I had the house, raise all day.
        if I had something like top set on other board raise all day.
        But I want to have something made, if I had two pair with top pair
        on other board with the wrap, raise all day.

        Even OOP I prefer a call.
        If board pairs on other turn for example I can get away if I dont hit house.
        """
        my_position = 4
        num_list = [12, 12, 11, 7, 4, 2]
        suit_list = ['H', 'D', 'C', 'C', 'D', 'C']
        big_blind = 0.1

        flop1, flop2 = [[11, 'H'], [8, 'D'], [3, 'H']], [[13, 'D'], [11, 'D'], [2, 'H']]
        pot_size = 3.0
        total_pot_incl_bets = 3.0
        biggest_bet = 0
        stack_tracker_start_of_street = {4: 26.57, 5: 6.33, 6: 23.0, 1: 2417.0, 2: 29.34, 3: 7.55}
        stack_tracker_my_turn_on_flop = {4: 26.57, 5: 6.33, 6: 23.0, 1: 2417.0, 2: 29.34, 3: 7.55}
        chips_detection = {4: False, 5: False, 6: False, 1: False, 2: False, 3: False}
        guy_to_right_bet_size = False
        has_it_been_three_bet = False
        fold_tracker = {5: False, 6: False, 1: False, 2: False, 3: False, 4: False}
        no_players_to_act_ahead_of_me = 2
        no_players_in_pot = 6
        my_SPR_before_any_betting = 8.86
        SPR_of_table_not_including_me = {5: 2.11, 6: 7.67, 1: 805.67, 2: 9.78, 3: 2.52}
        am_i_in_position_to_bettor = False
        extra_information = {'my_on_flop_action': 'BET', 'i_bet_on_flop': True, 'opp_bet_on_flop': False,
                             'checked_on_flop': False, 'pos_of_bettor_on_flop': None, 'pot_size_on_flop': 3.0,
                             'total_pot_incl_bets_on_flop': 3.0, 'i_bet_on_turn': False, 'opp_bet_on_turn': True,
                             'checked_on_turn': False, 'pos_of_bettor_on_turn': 4, 'pot_size_on_turn': 1.42,
                             'total_pot_incl_bets_on_turn': 2.84}
        # action_on_flop = BET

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


# scenario1 8:40
    def test_bot_run_scenario3(self):
        """
        TODO: change below

        I like a bet here, in real life I would bet for sure;

        CODEWISE:
        - trips tcp 4 overs
        - other board AKQJ10 inside straight draw with nut flush draw.

        If someone bet I love a call, but since no one has bet I like taking the initiative.

        I manually check raised, I much prefer a bet out and a call to a raise.

        If you look on the turn, it is not a good situation; if you called a raise SPR
        is too shallow to fold.
        HOWEVER it highlights a lesson that tips is still a draw!
        """
        my_position = 4
        num_list = [12, 12, 11, 7, 4, 2]
        suit_list = ['H', 'D', 'C', 'C', 'D', 'C']
        big_blind = 0.1

        flop1, flop2 = [[11, 'H'], [8, 'D'], [3, 'H']], [[13, 'D'], [11, 'D'], [2, 'H']]
        pot_size = 3.0
        total_pot_incl_bets = 3.0
        biggest_bet = 0
        stack_tracker_start_of_street = {4: 26.57, 5: 6.33, 6: 23.0, 1: 2417.0, 2: 29.34, 3: 7.55}
        stack_tracker_my_turn_on_flop = {4: 26.57, 5: 6.33, 6: 23.0, 1: 2417.0, 2: 29.34, 3: 7.55}
        chips_detection = {4: False, 5: False, 6: False, 1: False, 2: False, 3: False}
        guy_to_right_bet_size = False
        has_it_been_three_bet = False
        fold_tracker = {5: False, 6: False, 1: False, 2: False, 3: False, 4: False}
        no_players_to_act_ahead_of_me = 2
        no_players_in_pot = 6
        my_SPR_before_any_betting = 8.86
        SPR_of_table_not_including_me = {5: 2.11, 6: 7.67, 1: 805.67, 2: 9.78, 3: 2.52}
        am_i_in_position_to_bettor = False
        extra_information = {'my_on_flop_action': 'BET', 'i_bet_on_flop': True, 'opp_bet_on_flop': False,
                             'checked_on_flop': False, 'pos_of_bettor_on_flop': None, 'pot_size_on_flop': 3.0,
                             'total_pot_incl_bets_on_flop': 3.0, 'i_bet_on_turn': False, 'opp_bet_on_turn': True,
                             'checked_on_turn': False, 'pos_of_bettor_on_turn': 4, 'pot_size_on_turn': 1.42,
                             'total_pot_incl_bets_on_turn': 2.84}
        # action_on_flop = BET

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


# scenario4 11:17
    def test_bot_run_scenario4(self):
        """
        TODO: change below

        I bet manually, check that I am betting here.
        Last to act I should bet second set for sure after it is checked to me.
        """
        my_position = 4
        num_list = [12, 12, 11, 7, 4, 2]
        suit_list = ['H', 'D', 'C', 'C', 'D', 'C']
        big_blind = 0.1

        flop1, flop2 = [[11, 'H'], [8, 'D'], [3, 'H']], [[13, 'D'], [11, 'D'], [2, 'H']]
        pot_size = 3.0
        total_pot_incl_bets = 3.0
        biggest_bet = 0
        stack_tracker_start_of_street = {4: 26.57, 5: 6.33, 6: 23.0, 1: 2417.0, 2: 29.34, 3: 7.55}
        stack_tracker_my_turn_on_flop = {4: 26.57, 5: 6.33, 6: 23.0, 1: 2417.0, 2: 29.34, 3: 7.55}
        chips_detection = {4: False, 5: False, 6: False, 1: False, 2: False, 3: False}
        guy_to_right_bet_size = False
        has_it_been_three_bet = False
        fold_tracker = {5: False, 6: False, 1: False, 2: False, 3: False, 4: False}
        no_players_to_act_ahead_of_me = 2
        no_players_in_pot = 6
        my_SPR_before_any_betting = 8.86
        SPR_of_table_not_including_me = {5: 2.11, 6: 7.67, 1: 805.67, 2: 9.78, 3: 2.52}
        am_i_in_position_to_bettor = False
        extra_information = {'my_on_flop_action': 'BET', 'i_bet_on_flop': True, 'opp_bet_on_flop': False,
                             'checked_on_flop': False, 'pos_of_bettor_on_flop': None, 'pot_size_on_flop': 3.0,
                             'total_pot_incl_bets_on_flop': 3.0, 'i_bet_on_turn': False, 'opp_bet_on_turn': True,
                             'checked_on_turn': False, 'pos_of_bettor_on_turn': 4, 'pot_size_on_turn': 1.42,
                             'total_pot_incl_bets_on_turn': 2.84}
        # action_on_flop = BET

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


# scenario5 18:23
    def test_bot_run_scenario5(self):
        """
        TODO: change below

        Special condition.

        CODEWISE:
        - I prefer a check here given I have flush draw on other board,
        and that the board pair is low, so I want others to hit overhouse if possible.

        See what happens on the turn. I am milking value.
        """
        my_position = 4
        num_list = [12, 12, 11, 7, 4, 2]
        suit_list = ['H', 'D', 'C', 'C', 'D', 'C']
        big_blind = 0.1

        flop1, flop2 = [[11, 'H'], [8, 'D'], [3, 'H']], [[13, 'D'], [11, 'D'], [2, 'H']]
        pot_size = 3.0
        total_pot_incl_bets = 3.0
        biggest_bet = 0
        stack_tracker_start_of_street = {4: 26.57, 5: 6.33, 6: 23.0, 1: 2417.0, 2: 29.34, 3: 7.55}
        stack_tracker_my_turn_on_flop = {4: 26.57, 5: 6.33, 6: 23.0, 1: 2417.0, 2: 29.34, 3: 7.55}
        chips_detection = {4: False, 5: False, 6: False, 1: False, 2: False, 3: False}
        guy_to_right_bet_size = False
        has_it_been_three_bet = False
        fold_tracker = {5: False, 6: False, 1: False, 2: False, 3: False, 4: False}
        no_players_to_act_ahead_of_me = 2
        no_players_in_pot = 6
        my_SPR_before_any_betting = 8.86
        SPR_of_table_not_including_me = {5: 2.11, 6: 7.67, 1: 805.67, 2: 9.78, 3: 2.52}
        am_i_in_position_to_bettor = False
        extra_information = {'my_on_flop_action': 'BET', 'i_bet_on_flop': True, 'opp_bet_on_flop': False,
                             'checked_on_flop': False, 'pos_of_bettor_on_flop': None, 'pot_size_on_flop': 3.0,
                             'total_pot_incl_bets_on_flop': 3.0, 'i_bet_on_turn': False, 'opp_bet_on_turn': True,
                             'checked_on_turn': False, 'pos_of_bettor_on_turn': 4, 'pot_size_on_turn': 1.42,
                             'total_pot_incl_bets_on_turn': 2.84}
        # action_on_flop = BET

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


# scenario6 27:39
    def test_bot_run_scenario6(self):
        """
        TODO: change below

        I like a call here being in position to bettor and give high SPR.
        """
        my_position = 4
        num_list = [12, 12, 11, 7, 4, 2]
        suit_list = ['H', 'D', 'C', 'C', 'D', 'C']
        big_blind = 0.1

        flop1, flop2 = [[11, 'H'], [8, 'D'], [3, 'H']], [[13, 'D'], [11, 'D'], [2, 'H']]
        pot_size = 3.0
        total_pot_incl_bets = 3.0
        biggest_bet = 0
        stack_tracker_start_of_street = {4: 26.57, 5: 6.33, 6: 23.0, 1: 2417.0, 2: 29.34, 3: 7.55}
        stack_tracker_my_turn_on_flop = {4: 26.57, 5: 6.33, 6: 23.0, 1: 2417.0, 2: 29.34, 3: 7.55}
        chips_detection = {4: False, 5: False, 6: False, 1: False, 2: False, 3: False}
        guy_to_right_bet_size = False
        has_it_been_three_bet = False
        fold_tracker = {5: False, 6: False, 1: False, 2: False, 3: False, 4: False}
        no_players_to_act_ahead_of_me = 2
        no_players_in_pot = 6
        my_SPR_before_any_betting = 8.86
        SPR_of_table_not_including_me = {5: 2.11, 6: 7.67, 1: 805.67, 2: 9.78, 3: 2.52}
        am_i_in_position_to_bettor = False
        extra_information = {'my_on_flop_action': 'BET', 'i_bet_on_flop': True, 'opp_bet_on_flop': False,
                             'checked_on_flop': False, 'pos_of_bettor_on_flop': None, 'pot_size_on_flop': 3.0,
                             'total_pot_incl_bets_on_flop': 3.0, 'i_bet_on_turn': False, 'opp_bet_on_turn': True,
                             'checked_on_turn': False, 'pos_of_bettor_on_turn': 4, 'pot_size_on_turn': 1.42,
                             'total_pot_incl_bets_on_turn': 2.84}
        # action_on_flop = BET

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


# scenario7 44:22
    def test_bot_run_scenario7(self):
        """
        TODO: change below

        How come it's calling when both boards are complete?
        """
        my_position = 4
        num_list = [12, 12, 11, 7, 4, 2]
        suit_list = ['H', 'D', 'C', 'C', 'D', 'C']
        big_blind = 0.1

        flop1, flop2 = [[11, 'H'], [8, 'D'], [3, 'H']], [[13, 'D'], [11, 'D'], [2, 'H']]
        pot_size = 3.0
        total_pot_incl_bets = 3.0
        biggest_bet = 0
        stack_tracker_start_of_street = {4: 26.57, 5: 6.33, 6: 23.0, 1: 2417.0, 2: 29.34, 3: 7.55}
        stack_tracker_my_turn_on_flop = {4: 26.57, 5: 6.33, 6: 23.0, 1: 2417.0, 2: 29.34, 3: 7.55}
        chips_detection = {4: False, 5: False, 6: False, 1: False, 2: False, 3: False}
        guy_to_right_bet_size = False
        has_it_been_three_bet = False
        fold_tracker = {5: False, 6: False, 1: False, 2: False, 3: False, 4: False}
        no_players_to_act_ahead_of_me = 2
        no_players_in_pot = 6
        my_SPR_before_any_betting = 8.86
        SPR_of_table_not_including_me = {5: 2.11, 6: 7.67, 1: 805.67, 2: 9.78, 3: 2.52}
        am_i_in_position_to_bettor = False
        extra_information = {'my_on_flop_action': 'BET', 'i_bet_on_flop': True, 'opp_bet_on_flop': False,
                             'checked_on_flop': False, 'pos_of_bettor_on_flop': None, 'pot_size_on_flop': 3.0,
                             'total_pot_incl_bets_on_flop': 3.0, 'i_bet_on_turn': False, 'opp_bet_on_turn': True,
                             'checked_on_turn': False, 'pos_of_bettor_on_turn': 4, 'pot_size_on_turn': 1.42,
                             'total_pot_incl_bets_on_turn': 2.84}
        # action_on_flop = BET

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