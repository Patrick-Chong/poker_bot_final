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
                     extra_information, no_players_to_act_ahead_of_me, my_SPR,
                     my_SPR_before_any_betting, has_it_been_three_bet,
                     no_players_in_pot, SPR_of_table_not_including_me, am_i_in_position_to_bettor, bet_tracker):
        AFD = AnalyseFlopDecision(guy_to_right_bet_size, pot_size, my_position, num_list, suit_list, big_blind)
        action_on_flop, check_raise_hand_condition = AFD.analyse_action_on_flop(hand_ratings_flop1_summary, hand_ratings_flop2_summary,
                                                                               AMHOF, guy_to_right_bet_size, no_players_to_act_ahead_of_me,
                                                                               my_SPR, my_SPR_before_any_betting, extra_information, has_it_been_three_bet,
                                                                               SPR_of_table_not_including_me, my_position, bet_tracker, no_players_in_pot,
                                                                                pot_size, am_i_in_position_to_bettor)

        return action_on_flop, check_raise_hand_condition


class TestScenarios(TestFlopScenarios):

    # dr3 scenario1 03:03
    def test_bot_run_scenario1(self):
        """
        I have second set, top pair is Ace but there are aces on both boards.
        So I have 'top' set.

        Neither board completed, on other board I have nut flush draw and backdoor wrap/flush draw.
        I am last to act, and one person BET, their SPR is 13.

        When coding this; conditions to GET IT IN:
        On the flop where I have top set, also needs to be a rainbow board or I need or ANY straight or flush draw.
        And on other flop where I have nut flush draw, should have backdoor flush or wrap draw.

        I should raise and get it in, which is what I do in the scenario, well they called and I went all in on the turn regardless
        of what hit, because SPR <= 1 on the turn.

        N.B. I didn't rate this hand as top set, but I do now.
        After some thinking, worth rating it top set, because if someone has top set on both flops, then it's just a cooler.
        It is more likely they have top pair on both flops!
        """
        my_position = 6
        num_list = [13, 11, 10, 10, 9, 6]
        suit_list = ['H', 'C', 'H', 'C', 'D', 'D']
        big_blind = 0.4

        flop1, flop2 =[[14, 'H'], [7, 'D'], [3, 'H']], [[14, 'D'], [10, 'S'], [8, 'D']]
        biggest_bet = 2.0
        pot_size = 2.0
        is_pot_size_same_as_total_pot_size = False
        guy_to_right_bet_size = True
        has_it_been_three_bet = False
        fold_tracker = {1: False, 2: False, 3: True, 4: True, 5: True, 6: False}
        no_players_to_act_ahead_of_me = 4
        no_players_in_pot = 3
        my_SPR = 33.8
        my_SPR_before_any_betting = 33.8
        stack_tracker_start_of_street = {6: 67.6, 1: 14.0, 2: 26.2, 3: 0, 4: 76.8, 5: 44.1}
        stack_tracker_my_turn_on_flop = {6: 67.6, 1: 14.0, 2: 24.2, 3: 0, 4: 0, 5: 0}
        SPR_of_table_not_including_me = {6: 0, 1: 7.0, 2: 13.1, 3: 0.0, 4: 38.4, 5: 22.05}
        am_i_in_position_to_bettor = True
        extra_information = {'my_on_flop_action': 'CALL', 'i_bet_on_flop': False, 'opp_bet_on_flop': True,
                             'checked_on_flop': False, 'pos_of_bettor_on_flop': 5}
        bet_tracker = {1: False, 2: True, 3: True, 4: False, 5: False}

        hand_ratings_board1_summary, hand_ratings_board2_summary, AMHOF = self.set_up_fill_flop_ratings(num_list, suit_list, flop1, flop2, my_position, extra_information)

        action_on_flop, check_raise_hand_condition = self.analyse_flop(guy_to_right_bet_size, pot_size, my_position, num_list, suit_list, big_blind,
                                                                       hand_ratings_board1_summary, hand_ratings_board2_summary, AMHOF,
                                                                       extra_information, no_players_to_act_ahead_of_me, my_SPR,
                                                                       my_SPR_before_any_betting, has_it_been_three_bet,
                                                                       no_players_in_pot, SPR_of_table_not_including_me,
                                                                       am_i_in_position_to_bettor, bet_tracker)
        breakpoint()
        assert action_on_flop == 'CALL'
        assert check_raise_hand_condition

# dr3 scenario2 04:23
    def test_bot_run_scenario2(self):
        """
        I have trips tcp with 3/4 overs, and other board nut straight closed rainbow.
        Should be raising and getting it in for sure.

        Someone FAKE bet in the scenario, and I am only calling/checking.

        Actually no, guy_to_right_bet_size is True for some reason but 2 was bet into pot of 8.
        I believe I had the but where True and False were not the right way round; corrected now.
        """
        my_position = 5
        num_list = [13, 12, 12, 5, 4, 3]
        suit_list = ['S', 'H', 'C', 'S', 'S', 'H']
        big_blind = 0.4

        flop1, flop2 =[[4, 'H'], [4, 'C'], [6, 'D']], [[14, 'C'], [3, 'D'], [2, 'H']]
        biggest_bet = 2.0
        pot_size = 8.0
        is_pot_size_same_as_total_pot_size = False
        guy_to_right_bet_size = True
        has_it_been_three_bet = False
        fold_tracker = {6: False, 1: True, 2: False, 3: False, 4: True, 5: False}
        no_players_to_act_ahead_of_me = 4
        no_players_in_pot = 4
        my_SPR = 45.5
        my_SPR_before_any_betting = 11.375
        stack_tracker_start_of_street = {5: 91.0, 6: 12.4, 1: 0, 2: 22.4, 3: 78.4, 4: 42.5}
        stack_tracker_my_turn_on_flop = {5: 91.0, 6: 12.4, 1: 0, 2: 22.4, 3: 76.4, 4: 0}
        SPR_of_table_not_including_me = {5: 0, 6: 6.2, 1: 0.0, 2: 11.2, 3: 39.2, 4: 21.25}
        am_i_in_position_to_bettor = True
        extra_information = {'my_on_flop_action': 'CALL', 'i_bet_on_flop': False, 'opp_bet_on_flop': True,
                             'checked_on_flop': False, 'pos_of_bettor_on_flop': 4}
        bet_tracker = {1: False, 2: False, 3: True, 4: False, 5: False}

        hand_ratings_board1_summary, hand_ratings_board2_summary, AMHOF = self.set_up_fill_flop_ratings(num_list, suit_list, flop1, flop2, my_position, extra_information)

        action_on_flop, check_raise_hand_condition = self.analyse_flop(guy_to_right_bet_size, pot_size, my_position, num_list, suit_list, big_blind,
                                                                       hand_ratings_board1_summary, hand_ratings_board2_summary, AMHOF,
                                                                       extra_information, no_players_to_act_ahead_of_me, my_SPR,
                                                                       my_SPR_before_any_betting, has_it_been_three_bet,
                                                                       no_players_in_pot, SPR_of_table_not_including_me,
                                                                       am_i_in_position_to_bettor, bet_tracker)
        breakpoint()
        assert action_on_flop == 'CALL'
        assert check_raise_hand_condition

# dr3 scenario3 7:21
    def test_bot_run_scenario3(self):
        """
        I have top two pair on one flop with Ace, dry flop.
        Other flop is very wet but I have top two pair, (in this case with backdoor nut flush draw);
        if I have backdoor nut flush or wrap, I should defo continue.
        If SPR let's say is >= 13, because I want to have a full pot-size on each street to make
        it worth it.

        Top two pair dry flop with ace is important, and so is have backdoor draw on other board with
        current top two pair.
        """
        my_position = 1
        num_list = [14, 13, 13, 10, 9, 8]
        suit_list = ['S', 'C', 'D', 'S', 'D', 'C']
        big_blind = 0.4

        flop1, flop2 = [[14, 'H'], [8, 'S'], [3, 'D']], [[10, 'H'], [9, 'H'], [3, 'S']]
        biggest_bet = 2.3999999999999915
        pot_size = 2.4
        is_pot_size_same_as_total_pot_size = False
        guy_to_right_bet_size = True
        has_it_been_three_bet = False
        fold_tracker = {2: False, 3: False, 4: False, 5: False, 6: True, 1: False}
        no_players_to_act_ahead_of_me = 4
        no_players_in_pot = 5
        my_SPR = 40.33333333333348
        my_SPR_before_any_betting = 40.333333333333336
        stack_tracker_start_of_street = {1: 96.8, 2: 29.6, 3: 79.6, 4: 28.6, 5: 68.6, 6: 36.5}
        stack_tracker_my_turn_on_flop = {1: 96.8, 2: 29.6, 3: 79.6, 4: 28.6, 5: 66.2, 6: 0}
        SPR_of_table_not_including_me = {1: 0, 2: 12.333333333333378, 3: 33.166666666666785, 4: 11.91666666666671,
                                         5: 28.58333333333343, 6: 15.208333333333387}
        am_i_in_position_to_bettor = False
        extra_information = {'my_on_flop_action': 'FOLD', 'i_bet_on_flop': False, 'opp_bet_on_flop': False,
                             'checked_on_flop': False, 'pos_of_bettor_on_flop': 6, 'i_bet_on_turn': True,
                             'opp_bet_on_turn': False, 'checked_on_turn': False, 'pos_of_bettor_on_turn': None}
        bet_tracker = {6: False, 2: False, 3: False, 4: False, 5: True}

        hand_ratings_board1_summary, hand_ratings_board2_summary, AMHOF = self.set_up_fill_flop_ratings(num_list, suit_list, flop1, flop2, my_position, extra_information)

        action_on_flop, check_raise_hand_condition = self.analyse_flop(guy_to_right_bet_size, pot_size, my_position, num_list, suit_list, big_blind,
                                                                       hand_ratings_board1_summary, hand_ratings_board2_summary, AMHOF,
                                                                       extra_information, no_players_to_act_ahead_of_me, my_SPR,
                                                                       my_SPR_before_any_betting, has_it_been_three_bet,
                                                                       no_players_in_pot, SPR_of_table_not_including_me,
                                                                       am_i_in_position_to_bettor, bet_tracker)
        breakpoint()
        assert action_on_flop == 'CALL'
        assert check_raise_hand_condition

# dr3 scenario4 9:29
    def test_bot_run_scenario4(self):
        """
        I have trips tcp with 5 overcards.
        Other board I have nut wrap on rainbow board (two backdoor flush draws, but this doesnt matter as much in code).

        4 overs nut wrap on rainbow, or nut wrap with 10 or higher flush draw, enough to get it in.
        """
        my_position = 3
        num_list = [14, 13, 10, 9, 8, 7]
        suit_list = ['H', 'D', 'H', 'D', 'C', 'H']
        big_blind = 0.4

        flop1, flop2 = [[8, 'H'], [8, 'S'], [5, 'D']], [[9, 'C'], [6, 'D'], [4, 'H']]
        biggest_bet = 7.2
        pot_size = 10.8
        guy_to_right_bet_size = True
        has_it_been_three_bet = False
        no_players_to_act_ahead_of_me = 3
        no_players_in_pot = 5
        my_SPR = 4.5
        my_SPR_before_any_betting = 9
        SPR_of_table_not_including_me = {1: 0, 2: 12.333333333333378, 3: 33.166666666666785, 4: 11.91666666666671,
                                         5: 28.58333333333343, 6: 15.208333333333387}
        am_i_in_position_to_bettor = False
        extra_information = {'my_on_flop_action': 'FOLD', 'i_bet_on_flop': False, 'opp_bet_on_flop': False,
                             'checked_on_flop': False, 'pos_of_bettor_on_flop': 6, 'i_bet_on_turn': True,
                             'opp_bet_on_turn': False, 'checked_on_turn': False, 'pos_of_bettor_on_turn': None}
        bet_tracker = {6: False, 2: False, 4: False, 1: True}

        hand_ratings_board1_summary, hand_ratings_board2_summary, AMHOF = self.set_up_fill_flop_ratings(num_list, suit_list, flop1, flop2, my_position, extra_information)

        action_on_flop, check_raise_hand_condition = self.analyse_flop(guy_to_right_bet_size, pot_size, my_position, num_list, suit_list, big_blind,
                                                                       hand_ratings_board1_summary, hand_ratings_board2_summary, AMHOF,
                                                                       extra_information, no_players_to_act_ahead_of_me, my_SPR,
                                                                       my_SPR_before_any_betting, has_it_been_three_bet,
                                                                       no_players_in_pot, SPR_of_table_not_including_me,
                                                                       am_i_in_position_to_bettor, bet_tracker)
        breakpoint()
        assert action_on_flop == 'CALL'
        assert check_raise_hand_condition

# dr3 scenario5 11:42
    def test_bot_run_scenario5(self):
        """
        I have top set on dry flop.

        Other flop I have higher than 10 flush draw (Q high) and inside straight to non-nutted straight)

        Checking that I do get this in. I don't even bet...
        it's not terrible, it's because I don't have anything rated on other board, which is fail.

        You know what, for now if no one bet I should bet if OTHER FLOP IS NOT COMPLETED.
        And I have TOP SET higher than 10; don't need to code this actually because if board is dry an I have top set
        it will be a high card.
        """
        my_position = 5
        num_list = [12, 12, 9, 9, 5, 2]
        suit_list = ['H', 'C', 'H', 'D', 'H', 'S']
        big_blind = 0.4

        flop1, flop2 = [[12, 'S'], [7, 'H'], [2, 'D']], [[13, 'D'], [6, 'H'], [4, 'H']]
        pot_size = 10
        guy_to_right_bet_size = False
        has_it_been_three_bet = False
        no_players_to_act_ahead_of_me = 1
        no_players_in_pot = 5
        my_SPR = 12
        my_SPR_before_any_betting = 12
        SPR_of_table_not_including_me = {1: 0, 2: 12.333333333333378, 3: 33.166666666666785, 4: 11.91666666666671,
                                         5: 28.58333333333343, 6: 15.208333333333387}
        am_i_in_position_to_bettor = False
        extra_information = {'my_on_flop_action': 'FOLD', 'i_bet_on_flop': False, 'opp_bet_on_flop': False,
                             'checked_on_flop': False, 'pos_of_bettor_on_flop': 6, 'i_bet_on_turn': True,
                             'opp_bet_on_turn': False, 'checked_on_turn': False, 'pos_of_bettor_on_turn': None}
        bet_tracker = {6: False, 2: False, 4: False, 1: False, 3:False}

        hand_ratings_board1_summary, hand_ratings_board2_summary, AMHOF = self.set_up_fill_flop_ratings(num_list, suit_list, flop1, flop2, my_position, extra_information)

        action_on_flop, check_raise_hand_condition = self.analyse_flop(guy_to_right_bet_size, pot_size, my_position, num_list, suit_list, big_blind,
                                                                       hand_ratings_board1_summary, hand_ratings_board2_summary, AMHOF,
                                                                       extra_information, no_players_to_act_ahead_of_me, my_SPR,
                                                                       my_SPR_before_any_betting, has_it_been_three_bet,
                                                                       no_players_in_pot, SPR_of_table_not_including_me,
                                                                       am_i_in_position_to_bettor, bet_tracker)
        breakpoint()
        assert action_on_flop == 'CALL'
        assert check_raise_hand_condition

# dr3 scenario6 12:23
    def test_bot_run_scenario6(self):
        """
        I have trips tcp with 5 overcards.

        And other flop I have nut straight with top set -> someone BET before me, should defo be raising.
        Checking if I am raising.
        Should be raising with ANY set on a non-completed flop.

        Currently only calling BET, also calling 3-bet. I want to raise

        Okay, two things:
        1) Noticed that it was running through a weaker trips tcp with 3 or more overcards;
        so I moved the weaker less overcards stuff
        further down adn the 4-5 overcards code higher up.

        2) There was existing code with trips 4 more overs like in this hand with nut straight but it was getting it in
        only if straight wait rainbow or I had the flush draw with the nut straight. But adding SET to that too, to
        get it in.
        """
        my_position = 5
        num_list = [14, 13, 13, 12, 11, 9]
        suit_list = ['C', 'C', 'D', 'C', 'D', 'C']
        big_blind = 0.4

        flop1, flop2 = [[13, 'H'], [10, 'H'], [9, 'S']], [[11, 'H'], [11, 'C'], [6, 'D']]
        pot_size = 8
        guy_to_right_bet_size = True
        has_it_been_three_bet = False
        no_players_to_act_ahead_of_me = 2
        no_players_in_pot = 4
        my_SPR = 9
        my_SPR_before_any_betting = 14
        SPR_of_table_not_including_me = {1: 0, 2: 12.333333333333378, 3: 33.166666666666785, 4: 11.91666666666671,
                                         5: 28.58333333333343, 6: 15.208333333333387}
        am_i_in_position_to_bettor = True
        extra_information = {'my_on_flop_action': None, 'i_bet_on_flop': False, 'opp_bet_on_flop': False,
                             'checked_on_flop': False, 'pos_of_bettor_on_flop': 6, 'i_bet_on_turn': True,
                             'opp_bet_on_turn': False, 'checked_on_turn': False, 'pos_of_bettor_on_turn': None}
        bet_tracker = {6: False, 2: True, 4: False, 1: False, 3:False}

        hand_ratings_board1_summary, hand_ratings_board2_summary, AMHOF = self.set_up_fill_flop_ratings(num_list, suit_list, flop1, flop2, my_position, extra_information)

        action_on_flop, check_raise_hand_condition = self.analyse_flop(guy_to_right_bet_size, pot_size, my_position, num_list, suit_list, big_blind,
                                                                       hand_ratings_board1_summary, hand_ratings_board2_summary, AMHOF,
                                                                       extra_information, no_players_to_act_ahead_of_me, my_SPR,
                                                                       my_SPR_before_any_betting, has_it_been_three_bet,
                                                                       no_players_in_pot, SPR_of_table_not_including_me,
                                                                       am_i_in_position_to_bettor, bet_tracker)
        breakpoint()
        assert action_on_flop == 'CALL'
        assert check_raise_hand_condition

# dr3 scenario7 13:14
    def test_bot_run_scenario7(self):
        """
        I have top set one flop, there is the same flush draw on both boards which I DO NOT have.

        Other board I don't have much; inside straight draw and backdoor flush and wrap I have.
        The latter two sounds good but the flush draw takes away from that quite a bit.

        We are full ring, I am OOP and someone BET, out SPR's are quite high- 10ish.

        There are 3 ppl behind to act, I should defo call at least with top set, and some weaker stuff on other board.
        I can be free rolling if I hit my house on turn - which I incidentally do in this scenario.

        Important thing I reckon is that SPR is high - let's say 8 or higher; between myself and person betting.

        Nice, it is calling.
        """
        my_position = 3
        num_list = [13, 12, 9, 9, 8, 7]
        suit_list = ['H', 'H', 'H', 'C', 'H', 'C']
        big_blind = 0.4

        flop1, flop2 = [[14, 'S'], [10, 'S'], [3, 'C']], [[9, 'S'], [7, 'S'], [4, 'D']]
        pot_size = 8
        guy_to_right_bet_size = True
        has_it_been_three_bet = False
        no_players_to_act_ahead_of_me = 3
        no_players_in_pot = 5
        my_SPR = 17
        my_SPR_before_any_betting = 9
        SPR_of_table_not_including_me = {1: 10, 2: 12.333333333333378, 3: 33.166666666666785, 4: 11.91666666666671,
                                         5: 28.58333333333343, 6: 15.208333333333387}
        am_i_in_position_to_bettor = True
        extra_information = {'my_on_flop_action': None, 'i_bet_on_flop': False, 'opp_bet_on_flop': False,
                             'checked_on_flop': False, 'pos_of_bettor_on_flop': 6, 'i_bet_on_turn': True,
                             'opp_bet_on_turn': False, 'checked_on_turn': False, 'pos_of_bettor_on_turn': None}
        bet_tracker = {6: False, 2: False, 4: False, 1: True, 3:False}

        hand_ratings_board1_summary, hand_ratings_board2_summary, AMHOF = self.set_up_fill_flop_ratings(num_list, suit_list, flop1, flop2, my_position, extra_information)

        action_on_flop, check_raise_hand_condition = self.analyse_flop(guy_to_right_bet_size, pot_size, my_position, num_list, suit_list, big_blind,
                                                                       hand_ratings_board1_summary, hand_ratings_board2_summary, AMHOF,
                                                                       extra_information, no_players_to_act_ahead_of_me, my_SPR,
                                                                       my_SPR_before_any_betting, has_it_been_three_bet,
                                                                       no_players_in_pot, SPR_of_table_not_including_me,
                                                                       am_i_in_position_to_bettor, bet_tracker)
        breakpoint()
        assert action_on_flop == 'CALL'
        assert check_raise_hand_condition

# dr3 scenario8 15:08
    def test_bot_run_scenario8(self):
        """
        I have boat with overhouse avail, it is pretty locked; 7 7 K and I have K 7.
        Other board is paired as well Q Q 2, with two hearts and i have second nut flush draw but board is paired.

        Second last to act BETs, our SPR's are massive, like 20+

        I should defo continue, and see what action is on later streets.
        """
        my_position = 2
        num_list = [14, 13, 8, 7, 6, 4]
        suit_list = ['D', 'H', 'S', 'C', 'H', 'D']
        big_blind = 0.4

        flop1, flop2 = [[13, 'D'], [7, 'S'], [7, 'H']], [[12, 'H'], [12, 'S'], [2, 'H']]
        pot_size = 4
        guy_to_right_bet_size = True
        has_it_been_three_bet = False
        no_players_to_act_ahead_of_me = 2
        no_players_in_pot = 4
        my_SPR = 18
        my_SPR_before_any_betting = 35
        SPR_of_table_not_including_me = {1: 10, 3: 33.166666666666785, 4: 11.91666666666671,
                                         5: 28.58333333333343, 6: 15.208333333333387}
        am_i_in_position_to_bettor = False
        extra_information = {'my_on_flop_action': None, 'i_bet_on_flop': False, 'opp_bet_on_flop': False,
                             'checked_on_flop': False, 'pos_of_bettor_on_flop': 6, 'i_bet_on_turn': True,
                             'opp_bet_on_turn': False, 'checked_on_turn': False, 'pos_of_bettor_on_turn': None}
        bet_tracker = {6: False, 5: True, 4: False, 1: False, 3:False}

        hand_ratings_board1_summary, hand_ratings_board2_summary, AMHOF = self.set_up_fill_flop_ratings(num_list, suit_list, flop1, flop2, my_position, extra_information)

        action_on_flop, check_raise_hand_condition = self.analyse_flop(guy_to_right_bet_size, pot_size, my_position, num_list, suit_list, big_blind,
                                                                       hand_ratings_board1_summary, hand_ratings_board2_summary, AMHOF,
                                                                       extra_information, no_players_to_act_ahead_of_me, my_SPR,
                                                                       my_SPR_before_any_betting, has_it_been_three_bet,
                                                                       no_players_in_pot, SPR_of_table_not_including_me,
                                                                       am_i_in_position_to_bettor, bet_tracker)
        breakpoint()
        assert action_on_flop == 'CALL'
        assert check_raise_hand_condition