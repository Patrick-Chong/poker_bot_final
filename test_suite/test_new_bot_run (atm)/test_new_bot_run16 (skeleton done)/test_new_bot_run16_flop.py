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
        In real life I would call this one time. Look at turn and river too.

        If guy who bet on flop, checks on turn and I am IP to him, and board paired
        and I have house as I do in game, check that I am betting* or betting on the river at
        least if checked to me.

        CODEWISE:
        - I am in position to bettor and SPR is >= 15 (both these points are crucial to the call)
        - I have three pair one flop, flush draw on it (because someone should be drawing to something);
        and importantly two card are > 10; this makes it quite a bit stronger, or actually say you have top two
        pair where top pair is ace or king.

        Other board I have open-ended straight draw on rainbow flop and say backdoor wrap.
        """
        my_position = 3
        num_list = [13, 11, 10, 8, 5, 2]
        suit_list = ['C', 'H', 'D', 'C', 'S', 'C']
        big_blind = 0.6

        flop1, flop2 = [[9, 'S'], [4, 'H'], [3, 'D']], [[13, 'S'], [10, 'H'], [2, 'H']]
        pot_size = 3.6
        total_pot_incl_bets = 7.2
        biggest_bet = 3.6
        chips_detection = {3: False, 4: False, 5: False, 6: False, 1: False, 2: True}
        guy_to_right_bet_size = True
        has_it_been_three_bet = False
        fold_tracker = {4: False, 5: True, 6: False, 1: True, 2: False, 3: False}
        no_players_to_act_ahead_of_me = 2
        no_players_in_pot = 4
        my_SPR_before_any_betting = 20.15
        SPR_of_table_not_including_me = {4: 7.03, 5: 0.0, 6: 26.32, 1: 0.0, 2: 54.71}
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


# scenario3 9:16
    def test_bot_run_scenario3(self):
        """
        I would call this one time in real life.

        Top two pair nut flush draw on straight completed flop, other flop is NOT completed.
        I am IP to bettor, bet but no 3-bet and out SPR is >= 5
        """
        my_position = 6
        num_list = [14, 13, 7, 4, 2, 2]
        suit_list = ['D', 'H', 'C', 'S', 'S', 'D']
        big_blind = 0.6

        flop1, flop2 = [[11, 'H'], [10, 'C'], [4, 'C']], [[7, 'H'], [4, 'D'], [3, 'D']]
        pot_size = 4.5
        total_pot_incl_bets = 9.0
        biggest_bet = 4.5
        chips_detection = {6: False, 1: False, 2: True, 3: False, 4: False, 5: False}
        guy_to_right_bet_size = True
        has_it_been_three_bet = False
        fold_tracker = {1: False, 2: False, 3: True, 4: True, 5: True, 6: False}
        no_players_to_act_ahead_of_me = 1
        no_players_in_pot = 3
        my_SPR_before_any_betting = 16.38
        SPR_of_table_not_including_me = {1: 7.46, 2: 7.58, 3: 19.89, 4: 0.0, 5: 42.6}
        am_i_in_position_to_bettor = True
        extra_information = {'my_on_flop_action': 'FOLD', 'i_bet_on_flop': False, 'opp_bet_on_flop': False,
                             'checked_on_flop': False, 'pos_of_bettor_on_flop': 2, 'i_bet_on_turn': True,
                             'opp_bet_on_turn': False, 'checked_on_turn': False, 'pos_of_bettor_on_turn': None,
                             'my_on_river_action': 'FOLD'}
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
        Check that we are check raising.

        Watch till the river.
        Benefits of not betting out on the flop. And to check raise instead.

        If you think about it, it is better because then you can tell someone has something if they BET, which is why you'd want to
        check raise.
        It also has the benefit of disguising your hand strenght in later streets, exactly
        """
        my_position = 2
        num_list = [12, 12, 11, 11, 6, 5]
        suit_list = ['C', 'D', 'S', 'D', 'D', 'C']
        big_blind = 0.4

        flop1, flop2 = [[10, 'S'], [9, 'S'], [8, 'D']], [[12, 'H'], [11, 'H'], [5, 'D']]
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
        I would BET in real life.
        In particular if I have ANYTHING on the other non-completed flop
        I mean anything; can list it -> top two pair, second nut straight, nut flush draw, open-ended straight draw on any flop,
        two pair with top pair.
        And I would say other flop is NOT completed*

        I think SPR is important too, say my_SPR is >= 5

        I recently added another one just like this but for SPR >= 6, so let's keep it to 6.
        """
        my_position = 6
        num_list = [14, 11, 10, 4, 4, 3]
        suit_list = ['S', 'D', 'H', 'C', 'D', 'H']
        big_blind = 0.4

        flop1, flop2 = [[11, 'C'], [10, 'C'], [6, 'S']], [[12, 'S'], [8, 'S'], [2, 'S']]
        pot_size = 4.2
        total_pot_incl_bets = 4.2
        biggest_bet = 0
        chips_detection = {6: False, 1: False, 2: False, 3: False, 4: False, 5: False}
        guy_to_right_bet_size = False
        has_it_been_three_bet = False
        fold_tracker = {1: False, 2: False, 3: False, 4: False, 5: False, 6: False}
        no_players_to_act_ahead_of_me = 0
        no_players_in_pot = 6
        my_SPR_before_any_betting = 20.64
        SPR_of_table_not_including_me = {1: 14.04, 2: 2.32, 3: 54.99, 4: 2.98, 5: 16.64}
        am_i_in_position_to_bettor = False
        extra_information = {'my_on_flop_action': 'CALL', 'i_bet_on_flop': False, 'opp_bet_on_flop': False,
                             'checked_on_flop': True, 'pos_of_bettor_on_flop': None, 'i_bet_on_turn': False,
                             'opp_bet_on_turn': False, 'checked_on_turn': True, 'pos_of_bettor_on_turn': None,
                             'my_on_river_action': 'BET'}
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


# scenario6 34:16
    def test_bot_run_scenario6(self):
        """
        Not sure if I should call, but just to show what can happen look at outcome of hand.
        In particular set on straight completed board.

        The scary thing is that vipamaha has a high SPR and he is betting and IP to me. Don't particularly like that.
        """



# scenario7 37:20
    def test_bot_run_scenario7(self):
        """
        Should definitely be betting in position

        I have nuit wrap AKQJ10 (on straight completed flop) with nut flush draw, other board I have second nut flush draw, bottom pair high cards and an inside
        straight draw to the nuts.
        Enough to have nut wrap draw with nut flush draw and second nut flush draw on other flop that is not completed.

        It is full-ring and I am IP (second last to act) and it is checked to me.
        """
        my_position = 5
        num_list = [14, 13, 12, 6, 4, 2]
        suit_list = ['S', 'D', 'S', 'C', 'H', 'D']
        big_blind = 0.4

        flop1, flop2 = [[11, 'D'], [5, 'D'], [2, 'C']], [[11, 'S'], [10, 'H'], [8, 'S']]
        pot_size = 7.2
        total_pot_incl_bets = 7.2
        biggest_bet = 0
        chips_detection = {5: False, 6: False, 1: False, 2: False, 3: False, 4: False}
        guy_to_right_bet_size = False
        has_it_been_three_bet = False
        fold_tracker = {6: False, 1: False, 2: False, 3: False, 4: False, 5: False}
        no_players_to_act_ahead_of_me = 1
        no_players_in_pot = 6
        my_SPR_before_any_betting = 9.51
        SPR_of_table_not_including_me = {6: 10.48, 1: 5.1, 2: 32.89, 3: 3.45, 4: 4.43}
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


# scenario8 39:46
    def test_bot_run_scenario8(self):
        """
        Check if it is check raising - it should be betting.
        It should not be check raising if it is, betting is defo optimal as I have not much on other flop, except overpair and
        nut flush blocker as there is a nut flush draw on flop.

        Perfect there was another scenario in new_bot_run13 added recently, that this would have run through,
        and it is calling a BET and BETTING out if it has not been bet, not check-raising, which is great
        and exactly how it should be played :)
        """
        my_position = 3
        num_list = [14, 14, 13, 12, 8, 2]
        suit_list = ['S', 'D', 'S', 'H', 'C', 'C']
        big_blind = 0.4

        flop1, flop2 = [[14, 'C'], [12, 'S'], [7, 'H']], [[10, 'D'], [5, 'D'], [3, 'C']]
        pot_size = 3.6
        total_pot_incl_bets = 3.6
        biggest_bet = 0
        chips_detection = {3: False, 4: False, 5: False, 6: False, 1: False, 2: False}
        guy_to_right_bet_size = False
        has_it_been_three_bet = False
        fold_tracker = {4: False, 5: False, 6: False, 1: False, 2: False, 3: False}
        no_players_to_act_ahead_of_me = 3
        no_players_in_pot = 6
        my_SPR_before_any_betting = 24.15
        SPR_of_table_not_including_me = {4: 0.0, 5: 9.81, 6: 63.61, 1: 6.67, 2: 9.19}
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


# scenario9 45:46
    def test_bot_run_scenario9(self):
        """
        I should call once.

        Why though? Because I don't have anything on A K Q except for the 10 blockers;
        TODO: think about it more maybe. I don't hate a fold, especially OOP.

        It is multi-way, that's one big argument; can code that. And if board pairs I know 100% I am good.
        """
        my_position = 3
        num_list = [10, 10, 8, 4, 3, 2]
        suit_list = ['S', 'C', 'D', 'S', 'H', 'H']
        big_blind = 0.2

        flop1, flop2 = [[10, 'D'], [9, 'H'], [7, 'S']], [[14, 'C'], [13, 'H'], [12, 'C']]
        pot_size = 4.0
        total_pot_incl_bets = 12.0
        biggest_bet = 4.0
        chips_detection = {3: False, 4: False, 5: True, 6: True, 1: False, 2: False}
        guy_to_right_bet_size = True
        has_it_been_three_bet = False
        fold_tracker = {4: True, 5: False, 6: False, 1: True, 2: True, 3: False}
        no_players_to_act_ahead_of_me = 0
        no_players_in_pot = 3
        my_SPR_before_any_betting = 9.75
        SPR_of_table_not_including_me = {4: 0.0, 5: 2.19, 6: 10.46, 1: 0.0, 2: 28.39}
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


# scenario10 47:16
    def test_bot_run_scenario10(self):
        """
        I should BET for sure in position

        CODEWISE:
        - I am IP and checked to me
        - any flush draw with top set on straight completed flop
        - Other flop I have nut flush draw.
        """
        my_position = 6
        num_list = [14, 9, 9, 3, 3, 2]
        suit_list = ['S', 'S', 'D', 'S', 'H', 'D']
        big_blind = 0.2

        flop1, flop2 = [[9, 'H'], [8, 'D'], [7, 'D']], [[8, 'S'], [7, 'H'], [2, 'S']]
        pot_size = 4.0
        total_pot_incl_bets = 4.0
        biggest_bet = 0
        chips_detection = {6: False, 1: False, 2: False, 3: False, 4: False, 5: False}
        guy_to_right_bet_size = False
        has_it_been_three_bet = False
        fold_tracker = {1: True, 2: False, 3: False, 4: True, 5: False, 6: False}
        no_players_to_act_ahead_of_me = 0
        no_players_in_pot = 4
        my_SPR_before_any_betting = 10.3
        SPR_of_table_not_including_me = {1: 0.0, 2: 0.69, 3: 11.87, 4: 0.0, 5: 27.95}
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


# scenario11 52:05
    def test_bot_run_scenario11(self):
        """
        TODO: COME BACK MAYBE; I think a fold is completely fine.
            even the bettor has short stack, but you've only invested 0.3 or something and you don't have massive equity

        Interesting spot, it has been 3-bet but by short-stack.
        I would call this in real life, if it is multi-way as it is in this situation.
        """



# scenario12 53:58
    def test_bot_run_scenario12(self):
        """
        TODO: haven't changed below; come back maybe I don't hate the check OOP. I bet it on the turn when nothing changed, so I like that.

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
        Should BET in position for sure.

        Full-ring I am IP, there is a straight completed flop closed, and I have top set (two backdoor flush draw as well), on rainbow flop.
        Other flop I have two pair with top pair and open-ended straight draw on rainbow flop.
        """
        my_position = 4
        num_list = [14, 11, 8, 8, 6, 5]
        suit_list = ['H', 'H', 'H', 'C', 'C', 'C']
        big_blind = 0.2

        flop1, flop2 = [[8, 'S'], [6, 'H'], [4, 'C']], [[11, 'C'], [7, 'S'], [6, 'D']]
        pot_size = 1.4
        total_pot_incl_bets = 1.4
        biggest_bet = 0
        chips_detection = {4: False, 5: False, 6: False, 1: False, 2: False, 3: False}
        guy_to_right_bet_size = False
        has_it_been_three_bet = False
        fold_tracker = {5: True, 6: False, 1: False, 2: False, 3: True, 4: False}
        no_players_to_act_ahead_of_me = 1
        no_players_in_pot = 4
        my_SPR_before_any_betting = 31.16
        SPR_of_table_not_including_me = {5: 0.0, 6: 8.0, 1: 38.79, 2: 0.0, 3: 0.0}
        am_i_in_position_to_bettor = False
        extra_information = {'my_on_flop_action': 'CALL', 'i_bet_on_flop': False, 'opp_bet_on_flop': False,
                             'checked_on_flop': True, 'pos_of_bettor_on_flop': None, 'i_bet_on_turn': False,
                             'opp_bet_on_turn': False, 'checked_on_turn': True, 'pos_of_bettor_on_turn': None,
                             'my_on_river_action': 'FOLD'}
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


# scenario14 1:09:48
    def test_bot_run_scenario14(self):
        """
        In real life I would call once.

        Trips BCP (last to act bets, our SPR between myself and bettor is 20+) can say 15 in code.
        I have top set on other board that is not completed.

        The thing is that he could slow down on turn and I get a free card on river.
        Because bcp is hard to have the nuts on, and you are always scared of overhouse.
        """
        my_position = 3
        num_list = [14, 14, 8, 8, 5, 4]
        suit_list = ['S', 'C', 'S', 'H', 'D', 'S']
        big_blind = 0.4

        flop1, flop2 = [[13, 'H'], [11, 'H'], [11, 'S']], [[14, 'D'], [12, 'C'], [5, 'S']]
        pot_size = 4.2
        total_pot_incl_bets = 8.4
        biggest_bet = 4.2
        chips_detection = {3: False, 4: False, 5: False, 6: True, 1: False, 2: False}
        guy_to_right_bet_size = True
        has_it_been_three_bet = False
        fold_tracker = {4: False, 5: False, 6: False, 1: True, 2: True, 3: False}
        no_players_to_act_ahead_of_me = 2
        no_players_in_pot = 4
        my_SPR_before_any_betting = 20.25
        SPR_of_table_not_including_me = {4: 36.75, 5: 10.7, 6: 52.17, 1: 11.02, 2: 6.82}
        am_i_in_position_to_bettor = False
        extra_information = {'my_on_flop_action': 'FOLD', 'i_bet_on_flop': False, 'opp_bet_on_flop': False,
                             'checked_on_flop': False, 'pos_of_bettor_on_flop': 6}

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
        I should defo call. Or even have led out.

        I have second set one flop (but I block the top card with one in my hand); I also have flush draw on it, small one.
        Other flop I have top set on straight completed board, and I have a straight draw to the second nut straight (7 6 5 and I have 7 7 8 in my hand).

        In any position I should call.

        Ahh nice it is calling now.

        If I had flush draw too on the straight completed board or two backdoor flush draws, I should raise for sure.
        """
        my_position = 2
        num_list = [14, 12, 8, 7, 7, 2]
        suit_list = ['S', 'C', 'H', 'H', 'D', 'D']
        big_blind = 0.4

        flop1, flop2 = [[14, 'H'], [7, 'S'], [3, 'H']], [[7, 'C'], [6, 'S'], [5, 'D']]
        pot_size = 4.8
        total_pot_incl_bets = 9.6
        biggest_bet = 4.8
        chips_detection = {2: False, 3: False, 4: False, 5: True, 6: False, 1: False}
        guy_to_right_bet_size = True
        has_it_been_three_bet = False
        fold_tracker = {3: False, 4: False, 5: False, 6: True, 1: True, 2: False}
        no_players_to_act_ahead_of_me = 2
        no_players_in_pot = 4
        my_SPR_before_any_betting = 17.71
        SPR_of_table_not_including_me ={3: 31.99, 4: 9.2, 5: 462.76, 6: 9.48, 1: 5.8}
        am_i_in_position_to_bettor =False
        extra_information = {'my_on_flop_action': 'FOLD', 'i_bet_on_flop': False, 'opp_bet_on_flop': False, 'checked_on_flop': False, 'pos_of_bettor_on_flop': 5}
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
        TODO: see logs and then add scenario too
        Quite sure I should check raise this.
        With the higher straight draw in my hand.

        And top two pair on one-toned flush board with flush draw above 10.

        Can say if SPR is <= 7.5; then raise, because then you can comfortably get it in on the turn.

        CODEWISE:
        - I have closed straight with higher straight re-draw (there is a flush draw that I don't have).
        Other flop is one toned flush, where I have flush draw above 10, and top two pair; I have inside straight draw too but no need to code this.

        Look at logs still detected total_pot_incl_bets as
        """
        my_position = 3
        num_list = [12, 10, 9, 9, 8, 6]
        suit_list = ['D', 'S', 'C', 'D', 'S', 'C']
        big_blind = 0.4

        flop1, flop2 = [[10, 'C'], [6, 'D'], [3, 'D']], [[11, 'H'], [8, 'H'], [7, 'D']]
        pot_size = 10.8
        total_pot_incl_bets = 10.8
        biggest_bet = 0
        chips_detection = {3: False, 4: False, 5: False, 6: False, 1: False, 2: False}
        guy_to_right_bet_size = False
        has_it_been_three_bet = False
        fold_tracker = {4: False, 5: False, 6: False, 1: False, 2: False, 3: False}
        no_players_to_act_ahead_of_me = 3
        no_players_in_pot = 6
        my_SPR_before_any_betting = 6.81
        SPR_of_table_not_including_me = {4: 10.98, 5: 4.35, 6: 0.0, 1: 3.63, 2: 2.44}
        am_i_in_position_to_bettor = False
        extra_information = {'my_on_flop_action': 'CALL', 'i_bet_on_flop': False, 'opp_bet_on_flop': False,
                             'checked_on_flop': True, 'pos_of_bettor_on_flop': None, 'i_bet_on_turn': True,
                             'opp_bet_on_turn': False, 'checked_on_turn': False, 'pos_of_bettor_on_turn': None,
                             'my_on_river_action': 'FOLD'}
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