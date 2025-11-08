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


    # scenario1 00:00
    def test_bot_run_scenario1(self):
        """
        Worth a bet? Make sure it's super low SPR.
        Other flop where flush is completed is blocking two of the nut straight closed straight.
        And I have three pair (or say set).

        And other flop nut straight closed rainbow.

        Go on, then I can say if max 2 players ahead of me and checked to me,
        and my_SPR is >= 11 -> BET

        Why only max 2 players, and don't want to bet out? Because you still want to be a bit sure
        that no one has nut flush; probability wise. And if lots players have checked, then you
        have better chance.
        """
        my_position = 5
        num_list = [14, 12, 11, 9, 7, 5]
        suit_list = ['C', 'D', 'S', 'C', 'D', 'D']
        big_blind = 0.2

        flop1, flop2 = [[6, 'C'], [4, 'H'], [3, 'S']], [[11, 'H'], [7, 'H'], [5, 'H']]
        pot_size = 2.5
        total_pot_incl_bets = 2.5
        biggest_bet = 0
        chips_detection = {5: False, 6: False, 1: False, 2: False, 3: False, 4: False}
        guy_to_right_bet_size = False
        has_it_been_three_bet = False
        fold_tracker = {6: False, 1: False, 2: True, 3: False, 4: False, 5: False}
        no_players_to_act_ahead_of_me = 1
        no_players_in_pot = 5
        my_SPR_before_any_betting = 19
        SPR_of_table_not_including_me = {6: 3.88, 1: 18.59, 2: 0.0, 3: 32.51, 4: 15.56}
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

# scenario2 4:50
    def test_bot_run_scenario2(self):
        """
        I would call at least once in position to bettor for sure, given high SPR.

        CODEWISE:
        - top set one flop nothing completed;
        - Other flop I have trips bcp
        - IP to bettor
        - SPR >= 10
        Doesn't matter if I have overcards where I have trips, because overcards could hit on the next street or
        he could be slowing down, OR I could hit overhouse on flop where I have top set.
        """
        my_position = 5
        num_list = [12, 10, 10, 7, 5, 5]
        suit_list = ['S', 'C', 'D', 'D', 'H', 'C']
        big_blind = 0.2

        flop1, flop2 = [[10, 'H'], [6, 'D'], [3, 'C']], [[8, 'D'], [7, 'H'], [7, 'C']]
        pot_size = 1.75
        total_pot_incl_bets = 3.5
        biggest_bet = 1.75
        chips_detection = {4: False, 5: False, 6: False, 1: False, 2: True, 3: False}
        guy_to_right_bet_size = True
        has_it_been_three_bet = False
        fold_tracker = {5: False, 6: False, 1: True, 2: False, 3: True, 4: False}
        no_players_to_act_ahead_of_me = 1
        no_players_in_pot = 3
        my_SPR_before_any_betting = 14.66
        SPR_of_table_not_including_me = {5: 17.26, 6: 12.87, 1: 0.0, 2: 29.99, 3: 5.75}
        am_i_in_position_to_bettor = True
        extra_information = {'my_on_flop_action': 'FOLD', 'i_bet_on_flop': False, 'opp_bet_on_flop': False,
                             'checked_on_flop': False, 'pos_of_bettor_on_flop': 2, 'i_bet_on_turn': False,
                             'opp_bet_on_turn': True, 'checked_on_turn': False, 'pos_of_bettor_on_turn': 1}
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


# scenario3 6:24
    def test_bot_run_scenario3(self):
        """
        Given our SPR and three ways, I'd 100% call here.

        Trips tcp with 4 overs that are nutted high, I think this is what makes it worth calling.

        Other flop straight completed.

        Everyone's SPR is >= 7

        N.B. Important thing I think is to code that 3 of my overs are > 10. Otherwise not worth calling.

        TODO: come back and think I didn't add above; even if you hit your house, then what?
            Someone could have something better on other flop.
            But I think it's worth it with strong overs actually, especially 3-ways.
            I would like it a lot more of other board is not completed; because if it is 3 ways odds are someone
            has something decent on other flop.
        """
        my_position = 6
        num_list = [13, 12, 11, 9, 4, 3]
        suit_list = ['D', 'H', 'C', 'S', 'C', 'S']
        big_blind = 0.2

        flop1, flop2 = [[12, 'C'], [8, 'S'], [4, 'D']], [[13, 'C'], [9, 'D'], [8, 'H']]
        pot_size = 1.2
        total_pot_incl_bets = 1.2
        biggest_bet = 0
        chips_detection = {6: False, 1: False, 2: False, 3: False, 4: False, 5: False}
        guy_to_right_bet_size = False
        has_it_been_three_bet = False
        fold_tracker = {1: False, 2: False, 3: False, 4: False, 5: False, 6: False}
        no_players_to_act_ahead_of_me = 0
        no_players_in_pot = 6
        my_SPR_before_any_betting = 39.85
        SPR_of_table_not_including_me = {1: 25.32, 2: 8.83, 3: 17.62, 4: 8.17, 5: 11.68}
        am_i_in_position_to_bettor = False
        extra_information = {'my_on_flop_action': 'CALL', 'i_bet_on_flop': False, 'opp_bet_on_flop': False,
                             'checked_on_flop': True, 'pos_of_bettor_on_flop': None, 'i_bet_on_turn': False,
                             'opp_bet_on_turn': False, 'checked_on_turn': True, 'pos_of_bettor_on_turn': None,
                             'my_on_river_action': 'CALL'}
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


# scenario4 6:54
    def test_bot_run_scenario4(self):
        """
        Check that I am check-raising.

        YES, it is check raising.
        """
        my_position = 1
        num_list = [12, 12, 11, 10, 5, 4]
        suit_list = ['S', 'D', 'C', 'S', 'D', 'H']
        big_blind = 0.2

        flop1, flop2 = [[12, 'C'], [9, 'S'], [3, 'C']], [[13, 'D'], [11, 'H'], [6, 'D']]
        pot_size = 1.5
        total_pot_incl_bets = 1.5
        biggest_bet = 0
        chips_detection = {1: False, 2: False, 3: False, 4: False, 5: False, 6: False}
        guy_to_right_bet_size = False
        has_it_been_three_bet = False
        fold_tracker = {2: False, 3: False, 4: True, 5: False, 6: False, 1: False}
        no_players_to_act_ahead_of_me = 4
        no_players_in_pot = 5
        my_SPR_before_any_betting = 17.13
        SPR_of_table_not_including_me = {2: 28.38, 3: 12.42, 4: 0.0, 5: 29.73, 6: 6.11}
        am_i_in_position_to_bettor = False
        extra_information = {'my_on_flop_action': 'BET', 'i_bet_on_flop': True, 'opp_bet_on_flop': False,
                             'checked_on_flop': False, 'pos_of_bettor_on_flop': None, 'i_bet_on_turn': False,
                             'opp_bet_on_turn': True, 'checked_on_turn': False, 'pos_of_bettor_on_turn': 1}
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


# scenario5 8:24
    def test_bot_run_scenario5(self):
        """
        I'd bet here last to act in real life.

        Look a few seconds on, it broke, look at why.

        It is fixed.
        """
        my_position = 6
        num_list = [11, 10, 9, 9, 2, 2]
        suit_list = ['D', 'S', 'S', 'C', 'C', 'D']
        big_blind = 0.2

        flop1, flop2 = [[11, 'S'], [9, 'D'], [4, 'D']], [[12, 'D'], [6, 'S'], [5, 'D']]
        pot_size = 1.2
        total_pot_incl_bets = 1.2
        biggest_bet = 0
        chips_detection = {6: False, 1: False, 2: False, 3: False, 4: False, 5: False}
        guy_to_right_bet_size = False
        has_it_been_three_bet = False
        fold_tracker = {1: False, 2: False, 3: False, 4: False, 5: False, 6: False}
        no_players_to_act_ahead_of_me = 0
        no_players_in_pot = 6
        my_SPR_before_any_betting = 39.85
        SPR_of_table_not_including_me = {1: 25.32, 2: 8.83, 3: 17.62, 4: 8.17, 5: 11.68}
        am_i_in_position_to_bettor = False
        extra_information = {'my_on_flop_action': 'CALL', 'i_bet_on_flop': False, 'opp_bet_on_flop': False,
                             'checked_on_flop': True, 'pos_of_bettor_on_flop': None, 'i_bet_on_turn': False,
                             'opp_bet_on_turn': False, 'checked_on_turn': True, 'pos_of_bettor_on_turn': None,
                             'my_on_river_action': 'CALL'}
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



# scenario6 13:34
    def test_bot_run_scenario6(self):
        """
        SHORT-HANDED I would BET this for sure.

        CODEWISE:
        - Top two pair some straight I have, the third nut straight, i.e. the worst one
        Or adding if I have top two pair with any flush draw.
        - Top set other flop with straight completed.

        Top two pair is weak on other flop, so say either straight draw or second nut straight.
        Short-handed ip, checked to me -> BET.

        """
        my_position = 6
        num_list = [11, 10, 8, 7, 7, 2]
        suit_list = ['C', 'D', 'C', 'H', 'D', 'H']
        big_blind = 0.2

        flop1, flop2 = [[11, 'D'], [10, 'S'], [9, 'C']], [[7, 'S'], [6, 'C'], [4, 'D']]
        pot_size = 2.7
        total_pot_incl_bets = 2.7
        biggest_bet = 0
        chips_detection = {6: False, 1: False, 2: False, 3: False, 4: False, 5: False}
        guy_to_right_bet_size = False
        has_it_been_three_bet = False
        fold_tracker = {1: True, 2: True, 3: False, 4: False, 5: True, 6: False}
        no_players_to_act_ahead_of_me = 0
        no_players_in_pot = 3
        my_SPR_before_any_betting = 9.3
        SPR_of_table_not_including_me = {1: 0.0, 2: 0.0, 3: 16.95, 4: 15.54, 5: 0.0}
        am_i_in_position_to_bettor = False
        extra_information = {'my_on_flop_action': 'CALL', 'i_bet_on_flop': False, 'opp_bet_on_flop': False,
                             'checked_on_flop': True, 'pos_of_bettor_on_flop': None, 'i_bet_on_turn': False,
                             'opp_bet_on_turn': True, 'checked_on_turn': False, 'pos_of_bettor_on_turn': 6}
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


# scenario7 34:09
    def test_bot_run_scenario7(self):
        """
        SHORT-HANDED I would CALL this for sure. Even though this is full-ring.

        ON SECOND THOUGHT:
        NOTHING TO DO, after some thought, I don't like playing hands where it is bcp and the non-paired card is
        high and I have low cards. Makes no sense to play unless I have something strong on the other flop.

        If short-handed may be worth calling because I do have a set on the other flop; but it is bottom set,
        so not thrilled about it - I have added this exact scenario where I have top set and we are short handed
        in one of the above scenarios.
        """
        my_position = 3
        num_list = [10, 8, 7, 7, 6, 3]
        suit_list = ['D', 'D', 'S', 'D', 'D', 'C']
        big_blind = 0.2

        flop1, flop2 = [[13, 'H'], [10, 'S'], [7, 'H']], [[12, 'H'], [3, 'S'], [3, 'H']]
        pot_size = 1.0
        total_pot_incl_bets = 2.0
        biggest_bet = 0.5
        chips_detection = {3: False, 4: False, 5: False, 6: False, 1: True, 2: True}
        guy_to_right_bet_size = True
        has_it_been_three_bet = False
        fold_tracker = {4: True, 5: False, 6: False, 1: False, 2: False, 3: False}
        no_players_to_act_ahead_of_me = 2
        no_players_in_pot = 5
        my_SPR_before_any_betting = 38.36
        SPR_of_table_not_including_me = {4: 0.0, 5: 45.8, 6: 10.75, 1: 28.38, 2: 8.5}
        am_i_in_position_to_bettor = True
        extra_information = {'my_on_flop_action': 'FOLD', 'i_bet_on_flop': False, 'opp_bet_on_flop': False,
                             'checked_on_flop': False, 'pos_of_bettor_on_flop': 2, 'i_bet_on_turn': False,
                             'opp_bet_on_turn': False, 'checked_on_turn': True, 'pos_of_bettor_on_turn': None,
                             'my_on_river_action': 'CALL'}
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


# scenario8 36:41
    def test_bot_run_scenario8_1(self):
        """
        Check that this isn't considered a 3-bet. It is not.

        And that I am calling here nut flush draw and inside straight draw onw flop.
        Other flop open-ended straight draw.

        CODEWISE:
        - Nut flush draw with inside straight draw (I have bottom set actually too)
        - And other board open-ended straight draw on ANY type of flop
        (N.B. this is quite reminiscent of another scenario where SPR are high and it is multi-way
        and I am calling drawing to the NUTs; though it is SLIM-ish I'll hit the nuts)

        WEIRDLY IT IS BECAUSE IT'S RUNNING THROUGH SOME SET NUT FLUSH DRAW THAT IT FOLDED;
        SO GOING TO MAKE IT SO THAT IF NO SCENARIOS IN THAT FUNCTION HIT, LET IT RUN OUT THE REST,
        BECAUSE IT WOULD HAVE CALLED THIS***

        Check that if I don't have bottom set that I am still calling, as I would want to multi-way for sure
        if it's been bet but not 3-bet.
        ADDING THIS SCENARIO BELOW as a separate test function.
        """
        my_position = 1
        num_list = [14, 12, 9, 5, 4, 4]
        suit_list = ['D', 'S', 'D', 'H', 'H', 'D']
        big_blind = 0.2

        flop1, flop2 = [[10, 'D'], [8, 'D'], [4, 'S']], [[11, 'C'], [10, 'H'], [3, 'C']]
        pot_size = 1.8
        total_pot_incl_bets = 9
        biggest_bet = 5.3999999999999995
        chips_detection = {1: False, 2: True, 3: True, 4: True, 5: False, 6: False}
        guy_to_right_bet_size = True
        has_it_been_three_bet = False
        fold_tracker = {2: False, 3: False, 4: False, 5: True, 6: True, 1: False}
        no_players_to_act_ahead_of_me = 0
        no_players_in_pot = 4
        my_SPR_before_any_betting = 21.01
        SPR_of_table_not_including_me = {2: 22.82, 3: 25.22, 4: 5.67, 5: 16.37, 6: 4.05}
        am_i_in_position_to_bettor = False
        extra_information = {'my_on_flop_action': 'FOLD', 'i_bet_on_flop': False, 'opp_bet_on_flop': False,
                             'checked_on_flop': False, 'pos_of_bettor_on_flop': 4, 'i_bet_on_turn': False,
                             'opp_bet_on_turn': False, 'checked_on_turn': True, 'pos_of_bettor_on_turn': None,
                             'my_on_river_action': 'CALL'}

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

    # Continuation from above scenario8
    def test_bot_run_scenario8_2(self):
        """
        Changing it here such that I don't have bottom set, and to make sure it is still calling if we are multi-way.

        If it's been bet but not 3-bet.

        It is calling :)

        But there is a weakish scenario I added where I just have nut flush draw and multi-way
        bet but not 3-bet. But fine can leave it in for now and update later if it proves an issue
        with other scenarios.
        """
        my_position = 1
        num_list = [14, 12, 9, 5, 4, 3]
        suit_list = ['D', 'S', 'D', 'H', 'H', 'D']
        big_blind = 0.2

        flop1, flop2 = [[10, 'D'], [8, 'D'], [4, 'S']], [[11, 'C'], [10, 'H'], [3, 'C']]
        pot_size = 1.8
        total_pot_incl_bets = 9
        biggest_bet = 5.3999999999999995
        chips_detection = {1: False, 2: True, 3: True, 4: True, 5: False, 6: False}
        guy_to_right_bet_size = True
        has_it_been_three_bet = False
        fold_tracker = {2: False, 3: False, 4: False, 5: True, 6: True, 1: False}
        no_players_to_act_ahead_of_me = 0
        no_players_in_pot = 4
        my_SPR_before_any_betting = 21.01
        SPR_of_table_not_including_me = {2: 22.82, 3: 25.22, 4: 5.67, 5: 16.37, 6: 4.05}
        am_i_in_position_to_bettor = False
        extra_information = {'my_on_flop_action': 'FOLD', 'i_bet_on_flop': False, 'opp_bet_on_flop': False,
                             'checked_on_flop': False, 'pos_of_bettor_on_flop': 4, 'i_bet_on_turn': False,
                             'opp_bet_on_turn': False, 'checked_on_turn': True, 'pos_of_bettor_on_turn': None,
                             'my_on_river_action': 'CALL'}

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


# scenario9 39:33
    def test_bot_run_scenario9(self):
        """
        Last to act here I should bet with tcp and few overs and other board also tcp.
        I don't have the check but last to act I like a BET.

        CODEWISE:
        - 3 or more overcards in this case, add this too in code think it's quite important.
        - And that I am LAST TO ACT.
        """
        my_position = 5
        num_list = [14, 11, 9, 6, 3, 3]
        suit_list = ['D', 'S', 'S', 'C', 'S', 'C']
        big_blind = 0.2

        flop1, flop2 = [[10, 'S'], [10, 'D'], [5, 'C']], [[11, 'D'], [11, 'C'], [4, 'D']]
        pot_size = 3.6
        total_pot_incl_bets = 3.6
        biggest_bet = 0
        chips_detection = {5: False, 6: False, 1: False, 2: False, 3: False, 4: False}
        guy_to_right_bet_size = False
        has_it_been_three_bet = False
        fold_tracker = {6: True, 1: False, 2: False, 3: False, 4: False, 5: False}
        no_players_to_act_ahead_of_me = 0
        no_players_in_pot = 5
        my_SPR_before_any_betting = 1008.61
        SPR_of_table_not_including_me = {6: 2.16, 1: 13.64, 2: 3.86, 3: 14.74, 4: 1.61}
        am_i_in_position_to_bettor = False
        extra_information = {'my_on_flop_action': 'CALL', 'i_bet_on_flop': False, 'opp_bet_on_flop': False,
                             'checked_on_flop': True, 'pos_of_bettor_on_flop': None, 'i_bet_on_turn': False,
                             'opp_bet_on_turn': False, 'checked_on_turn': True, 'pos_of_bettor_on_turn': None,
                             'my_on_river_action': 'CALL'}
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


# scenario10 41:13
    def test_bot_run_scenario10(self):
        """
        ******* EMPHASIS ON THIS SCENARIO AS IT'S V IMP TO SAVING MONEY

        This is a problem, need to consider if it is 3-bet, I need to be sure I have TOP TOP set.

        3-bet has indeed been detected.

        I have the same set (middle and bottom) on both boards.
        ADDING: if it has been three-bet, undo top set unless it is the REAL TOP SET.

        Bit tricky to undo it, because of the ratings**

        TODO: JUST TO NOTE, I AM REMOVING THE 'TOP SET'; CHANGE IT TO ANOTHER ATTRIBUTE, MUCH EASIER TO MANAGE.
        """
        my_position = 3
        num_list = [8, 8, 5, 4, 4, 2]
        suit_list = ['H', 'C', 'S', 'C', 'D', 'C']
        big_blind = 0.2

        flop1, flop2 = [[14, 'D'], [8, 'S'], [7, 'D']], [[14, 'S'], [13, 'D'], [8, 'D']]
        pot_size = 2.5
        total_pot_incl_bets = 34.69
        biggest_bet = 27.189999999999998
        chips_detection = {3: True, 4: False, 5: True, 6: True, 1: False, 2: True}
        guy_to_right_bet_size = True
        has_it_been_three_bet = True
        fold_tracker = {4: True, 5: False, 6: False, 1: True, 2: False, 3: False}
        no_players_to_act_ahead_of_me = 0
        no_players_in_pot = 4
        my_SPR_before_any_betting = 22.36
        SPR_of_table_not_including_me = {4: 0.0, 5: 15.06, 6: 0.0, 1: 19.24, 2: 4.96}
        am_i_in_position_to_bettor = True
        extra_information = {'my_on_flop_action': 'BET', 'i_bet_on_flop': True, 'opp_bet_on_flop': False,
                             'checked_on_flop': False, 'pos_of_bettor_on_flop': 2, 'i_bet_on_turn': False,
                             'opp_bet_on_turn': True, 'checked_on_turn': False, 'pos_of_bettor_on_turn': 3,
                             'my_on_river_action': 'CALL'}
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


# scenario11 52:37
    def test_bot_run_scenario11(self):
        """
        Should for sure call this. Especially if you are IP to bettor.
        Also look if you had called and guy in position 5 raised 3-bet, but he is short-stacked, i.e.
        all in in this case with SPR of 2-3 on the flop. should NOT consider it a 3-bet.

        Try and do some calculations with others in pot whether to consider it a 3-bet or not.
        (YES, new way of reliably calculating is that is stack_tracker difference btw start of street and my turn
        is >= 2* pot_size then it is a 3-bet)

        Straight is completed on the other flop btw.

        CODEWISE:
        - if 3 or more players behind me, and I have top set OR if 2 players already in pot
        - If SRP >= 10

        N.B. V IMP I have literally nothing on the other board and WON'T WIN IT.
        So needs to be such that it is lots of players and very small bet.
        The only way to win is later down the line when I hit my overhouse to BET and for other board
        to complete.
        """
        my_position = 4
        num_list = [13, 13, 10, 9, 8, 2]
        suit_list = ['C', 'D', 'S', 'D', 'C', 'C']
        big_blind = 0.2

        flop1, flop2 = [[13, 'H'], [11, 'C'], [8, 'D']], [[5, 'S'], [4, 'H'], [2, 'S']]
        pot_size = 1.8
        total_pot_incl_bets = 3.6
        biggest_bet = 1.8
        chips_detection = {4: False, 5: False, 6: False, 1: False, 2: False, 3: True}
        guy_to_right_bet_size = True
        has_it_been_three_bet = False
        fold_tracker = {5: False, 6: False, 1: False, 2: False, 3: False, 4: False}
        no_players_to_act_ahead_of_me = 4
        no_players_in_pot = 6
        my_SPR_before_any_betting = 14.28
        SPR_of_table_not_including_me = {5: 3.18, 6: 27.57, 1: 12.92, 2: 29.87, 3: 20.74}
        am_i_in_position_to_bettor = True
        extra_information = {'my_on_flop_action': 'FOLD', 'i_bet_on_flop': False, 'opp_bet_on_flop': False,
                             'checked_on_flop': False, 'pos_of_bettor_on_flop': 3, 'i_bet_on_turn': False,
                             'opp_bet_on_turn': True, 'checked_on_turn': False, 'pos_of_bettor_on_turn': 1,
                             'my_on_river_action': 'CALL'}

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


# scenario12 58:03
    def test_bot_run_scenario12(self):
        """
        I would bet IP, second nut flush on both flops. Inside straight draws on both, but just flush draws
        in position checked to me enough to BET.
        Inside straight draw on BOTH; code this.

        N.B. same flush draw*** on both flops, this is important.

        CODEWISE:
        N.B. IMPORTANTLY or worth noting, 7 of the flush cards accounted for*
        I think this is more important in some ways; let's code this up.
        Or code both either 7 cards accounted for OR two inside straight draws; or one straight draw on one flop to the nuts.

        TODO: N.B. I am adding the same code inside the straight completed function and in the general analyse_my_hand_on_flop function,
            because I would play the same if straight completed or not.
            This is to consider whether to let it flow if nothing hit in straight completed function to let it flow through the general function after.
        """
        my_position = 5
        num_list = [14, 12, 11, 7, 5, 4]
        suit_list = ['C', 'D', 'S', 'C', 'D', 'D']
        big_blind = 0.2

        flop1, flop2 = [[9, 'D'], [8, 'D'], [5, 'S']], [[14, 'D'], [10, 'S'], [6, 'D']]
        pot_size = 2.5
        total_pot_incl_bets = 2.5
        biggest_bet = 0
        chips_detection = {5: False, 6: False, 1: False, 2: False, 3: False, 4: False}
        guy_to_right_bet_size = False
        has_it_been_three_bet = False
        fold_tracker = {6: False, 1: False, 2: True, 3: False, 4: False, 5: False}
        no_players_to_act_ahead_of_me = 1
        no_players_in_pot = 5
        my_SPR_before_any_betting = 10.2
        SPR_of_table_not_including_me = {6: 3.88, 1: 18.59, 2: 0.0, 3: 32.51, 4: 15.56}
        am_i_in_position_to_bettor = False
        extra_information = {'my_on_flop_action': 'CALL', 'i_bet_on_flop': False, 'opp_bet_on_flop': False,
                             'checked_on_flop': True, 'pos_of_bettor_on_flop': None, 'i_bet_on_turn': False,
                             'opp_bet_on_turn': True, 'checked_on_turn': False, 'pos_of_bettor_on_turn': 1,
                             'my_on_river_action': 'CALL'}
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