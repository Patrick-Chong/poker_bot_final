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

    # bot_run23 15:31
    def test_bot_run_scenario1(self):
        """
        I have bottom set on a one-toned straight flop.

        Other flop is DRY and I have top pair that is above 10 (it's a K in this case).
        Can say A or K.

        Full-ring, I am second last to act (IP).

        CODING the above to BET.

        Checked to me, my_spr is very high (which means others is high too- code 10+ SPR), I should BET. (fold to any raise).

        Why am I betting?:
        - I am IP.
        - I have set, which is likely good, and top pair on dry board, which is likely good too.
        - Call it a semi-bluff
        """
        my_position = 5
        num_list = [14, 13, 6, 4, 4, 3]
        suit_list = ['C', 'H', 'C', 'H', 'C', 'S']
        big_blind = 0.1

        flop1, flop2 =[[13, 'C'], [9, 'S'], [5, 'H']], [[11, 'D'], [5, 'C'], [4, 'S']]
        biggest_bet = 0.0
        pot_size = 1.25
        is_pot_size_same_as_total_pot_size = True
        guy_to_right_bet_size = False
        has_it_been_three_bet = False
        fold_tracker = {6: False, 1: True, 2: False, 3: False, 4: False, 5: False}
        no_players_to_act_ahead_of_me = 1
        no_players_in_pot = 5
        my_SPR = 15.76
        my_SPR_before_any_betting = 15.76
        stack_tracker_start_of_street = {5: 19.7, 6: 18.4, 1: 0, 2: 15.0, 3: 11.1, 4: 17.0}
        stack_tracker_my_turn_on_flop = {5: 19.7, 6: 18.4, 1: 0, 2: 15.0, 3: 11.1, 4: 17.0}
        SPR_of_table_not_including_me = {6: 14.72, 1: 0.0, 2: 12.0, 3: 8.88, 4: 13.6}
        am_i_in_position_to_bettor = False
        extra_information = {'my_on_flop_action': 'CALL', 'i_bet_on_flop': False, 'opp_bet_on_flop': False,
                             'checked_on_flop': True, 'pos_of_bettor_on_flop': None}
        # action_on_flop = CALL
        bet_tracker = { 3: False, 1: False, 4: False, 6: False, 2: False}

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

# bot_run23 19:04
    def test_bot_run_scenario2(self):
        """
        I have nut straight closed on rainbow flop, other flop I have open-ended nut straight draw with overpair
        on rainbow flop.
        I am OOP, I should BET regardless, and call any BET also.

        It's checking at the moment - should defo BET.


        """
        my_position = 3
        num_list = [13, 13, 8, 6, 5, 3]
        suit_list = ['H', 'C', 'C', 'D', 'S', 'C']
        big_blind = 0.1

        flop1, flop2 =[[7, 'H'], [5, 'D'], [2, 'C']], [[4, 'D'], [3, 'S'], [2, 'H']]
        biggest_bet = 0.0
        pot_size = 1.8
        guy_to_right_bet_size = True
        has_it_been_three_bet = True
        no_players_to_act_ahead_of_me = 3
        no_players_in_pot = 6
        my_SPR = 12
        my_SPR_before_any_betting = 12
        am_i_in_position_to_bettor = False
        extra_information = {'my_on_flop_action': 'CALL', 'i_bet_on_flop': False, 'opp_bet_on_flop': False,
                             'checked_on_flop': True, 'pos_of_bettor_on_flop': None}
        SPR_of_table_not_including_me = {1: 0.0, 2: 12.0, 4: 8.88, 5: 13.6, 6: 14.72}
        # action_on_flop = CALL
        bet_tracker = { 3: False, 1: True, 4: False, 6: False, 2: False}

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

# bot_run23 24:48
    def test_bot_run_scenario3(self):
        """
        I am betting in this case because of the issue where pot_size was X100 because it is < 1, but in bb 0.1 game it
        is usually < 0.1 the pot, so I have corrected this in app_old.py.

        But I should be calling a bet even if SPR's were higher, because I would in real play.

        CODE:
        - I am IP to bettor.
        - It has not been three bet.
        - I have top two pair (three pairs actually) above 10, one of them is A or K, on RAINBOW flop.
        - Other board I have second nut flush draw with overpair and inside straight draw to nut straight.
        - Let's say SPR is > 12
        """
        my_position = 5
        num_list = [13, 12, 12, 10, 9, 8]
        suit_list = ['D', 'C', 'D', 'H', 'S', 'H']
        big_blind = 0.1

        flop1, flop2 = [[13, 'H'], [10, 'D'], [8, 'S']], [[9, 'D'], [6, 'H'], [4, 'D']]
        biggest_bet = 0.6
        pot_size = 0.6
        is_pot_size_same_as_total_pot_size = False
        guy_to_right_bet_size = True
        has_it_been_three_bet = False
        fold_tracker = {6: False, 1: False, 2: False, 3: False, 4: False, 5: False}
        no_players_to_act_ahead_of_me = 4
        no_players_in_pot = 6
        my_SPR = 33.17
        my_SPR_before_any_betting = 20
        stack_tracker_start_of_street = {5: 19.9, 6: 29.5, 1: 3.0, 2: 4.4, 3: 5.7, 4: 20.3}
        stack_tracker_my_turn_on_flop = {5: 19.9, 6: 29.5, 1: 3.0, 2: 4.4, 3: 5.7, 4: 19.7}
        SPR_of_table_not_including_me = {6: 49, 1: 5, 2: 7, 3: 1, 4: 34}
        am_i_in_position_to_bettor = True
        extra_information = {'my_on_flop_action': 'BET', 'i_bet_on_flop': True, 'opp_bet_on_flop': False,
                             'checked_on_flop': False, 'pos_of_bettor_on_flop': None, 'i_bet_on_turn': False,
                             'opp_bet_on_turn': True, 'checked_on_turn': False, 'pos_of_bettor_on_turn': 4,
                             'my_on_river_action': 'FOLD'}
        # action_on_flop = BET
        bet_tracker = {3: False, 1: True, 4: False, 6: False, 2: False}

        hand_ratings_board1_summary, hand_ratings_board2_summary, AMHOF = self.set_up_fill_flop_ratings(num_list,
                                                                                                        suit_list,
                                                                                                        flop1, flop2,
                                                                                                        my_position,
                                                                                                        extra_information)

        action_on_flop, check_raise_hand_condition = self.analyse_flop(guy_to_right_bet_size, pot_size, my_position,
                                                                       num_list, suit_list, big_blind,
                                                                       hand_ratings_board1_summary,
                                                                       hand_ratings_board2_summary, AMHOF,
                                                                       extra_information, no_players_to_act_ahead_of_me,
                                                                       my_SPR,
                                                                       my_SPR_before_any_betting, has_it_been_three_bet,
                                                                       no_players_in_pot, SPR_of_table_not_including_me,
                                                                       am_i_in_position_to_bettor, bet_tracker)
        breakpoint()
        assert action_on_flop == 'CALL'
        assert check_raise_hand_condition


# bot_run23 31:13
    def test_bot_run_scenario4(self):
        """
        It is full ring and I am last to act.

        One flop I have second nut straight on closed straight flop.
        Other flop I have AKQJ10 wrap draw on flush draw flop, I DO NOT have the flush draw.

        It is checked to me -> I should BET as semi_bluff.
        """
        my_position = 6
        num_list = [14, 12, 11, 10, 8, 4]
        suit_list = ['D', 'H', 'D', 'C', 'S', 'D']
        big_blind = 0.1

        flop1, flop2 = [[13, 'S'], [10, 'D'], [5, 'S']], [[12, 'C'], [11, 'S'], [9, 'H']]
        biggest_bet = 0.0
        pot_size = 5
        is_pot_size_same_as_total_pot_size = True
        guy_to_right_bet_size = False
        has_it_been_three_bet = False
        fold_tracker = {1: False, 2: False, 3: False, 4: False, 5: True, 6: False}
        no_players_to_act_ahead_of_me = 0
        no_players_in_pot = 5
        my_SPR = 46
        my_SPR_before_any_betting = 46
        stack_tracker_start_of_street = {6: 22.8, 1: 36.2, 2: 19.6, 3: 6.8, 4: 3.7, 5: 0}
        stack_tracker_my_turn_on_flop = {6: 22.8, 1: 36.2, 2: 19.6, 3: 6.8, 4: 3.7, 5: 0}
        SPR_of_table_not_including_me = {1: 72, 2: 39, 3: 14, 4: 0.07, 5: 0.0}
        am_i_in_position_to_bettor = False
        extra_information = {'my_on_flop_action': 'BET', 'i_bet_on_flop': True, 'opp_bet_on_flop': False,
                             'checked_on_flop': False, 'pos_of_bettor_on_flop': None, 'i_bet_on_turn': False,
                             'opp_bet_on_turn': True, 'checked_on_turn': False, 'pos_of_bettor_on_turn': 6}
        # action_on_flop = BET
        bet_tracker = {3: False, 1: False, 4: False, 6: False, 2: False}

        hand_ratings_board1_summary, hand_ratings_board2_summary, AMHOF = self.set_up_fill_flop_ratings(num_list,
                                                                                                        suit_list,
                                                                                                        flop1, flop2,
                                                                                                        my_position,
                                                                                                        extra_information)

        action_on_flop, check_raise_hand_condition = self.analyse_flop(guy_to_right_bet_size, pot_size, my_position,
                                                                       num_list, suit_list, big_blind,
                                                                       hand_ratings_board1_summary,
                                                                       hand_ratings_board2_summary, AMHOF,
                                                                       extra_information, no_players_to_act_ahead_of_me,
                                                                       my_SPR,
                                                                       my_SPR_before_any_betting, has_it_been_three_bet,
                                                                       no_players_in_pot, SPR_of_table_not_including_me,
                                                                       am_i_in_position_to_bettor, bet_tracker)
        breakpoint()
        assert action_on_flop == 'CALL'
        assert check_raise_hand_condition

# bot_run23 36:16
    def test_bot_run_scenario5(self):
        """
        It is full-ring and I am OOP.

        Checked to me, and I have nut flush draw with two inside straight draws to the nuts one flop.
        If you think about it, it is like nut wrap nut flush draw in a sense! But maybe slightly weaker.

        Other flop is dryish- one-toned straight, and I have top pair; with lots of overpairs to the cards on the flop.
        (I have two backdoor flushes too! Which is quite crucial)

        I Should bet to raise amount in pot.

        Code around the nut flush draw and two inside straight draws to the nuts.
        (Or rate it monster_draw- ahh yes it is already rated monster).

        May need to create a new attribute for it. No need, it's rated monster already.

        So what's missing is the other flop;
        Code up: top pair, one-toned straight draw; where straight draw is with lower cards, i.e. space between first two flop cards is let's say 5.
        Then code up either:
        - I have at least 4 overcards to the smaller cards, which DO NOT complete the straight
        OR
        - two backdoor flush draws
        """
        my_position = 2
        num_list = [14, 12, 9, 8, 7, 6]
        suit_list = ['H', 'S', 'H', 'S', 'D', 'C']
        big_blind = 0.1

        flop1, flop2 = [[12, 'H'], [3, 'C'], [2, 'S']], [[11, 'H'], [10, 'D'], [2, 'H']]
        biggest_bet = 0.0
        pot_size = 1.8
        guy_to_right_bet_size = False
        has_it_been_three_bet = False
        fold_tracker = {3: False, 4: False, 5: False, 6: False, 1: False, 2: False}
        no_players_to_act_ahead_of_me = 4
        no_players_in_pot = 6
        my_SPR = 12.5
        my_SPR_before_any_betting = 12.5
        stack_tracker_start_of_street = {2: 22.5, 3: 30.8, 4: 12.3, 5: 12.6, 6: 8.1, 1: 4.2}
        stack_tracker_my_turn_on_flop = {2: 22.5, 3: 30.8, 4: 12.3, 5: 12.6, 6: 8.1, 1: 4.2}
        SPR_of_table_not_including_me = {3: 17.11, 4: 6.83, 5: 7.0, 6: 4.5, 1: 2.33}
        am_i_in_position_to_bettor = False
        extra_information = {'my_on_flop_action': 'CALL', 'i_bet_on_flop': False, 'opp_bet_on_flop': False,
                             'checked_on_flop': True, 'pos_of_bettor_on_flop': None, 'i_bet_on_turn': False,
                             'opp_bet_on_turn': True, 'checked_on_turn': False, 'pos_of_bettor_on_turn': 6}
        # action_on_flop = CALL
        bet_tracker = {5: False, 1: False, 4: False, 6: False, 2: False}

        hand_ratings_board1_summary, hand_ratings_board2_summary, AMHOF = self.set_up_fill_flop_ratings(num_list,
                                                                                                        suit_list,
                                                                                                        flop1, flop2,
                                                                                                        my_position,
                                                                                                        extra_information)

        action_on_flop, check_raise_hand_condition = self.analyse_flop(guy_to_right_bet_size, pot_size, my_position,
                                                                       num_list, suit_list, big_blind,
                                                                       hand_ratings_board1_summary,
                                                                       hand_ratings_board2_summary, AMHOF,
                                                                       extra_information, no_players_to_act_ahead_of_me,
                                                                       my_SPR,
                                                                       my_SPR_before_any_betting, has_it_been_three_bet,
                                                                       no_players_in_pot, SPR_of_table_not_including_me,
                                                                       am_i_in_position_to_bettor, bet_tracker)
        breakpoint()
        assert action_on_flop == 'CALL'
        assert check_raise_hand_condition


# bot_run23 46:56
    def test_bot_run_scenario6(self):
        """
        Flow issue! I think this is a very good example of how it can get into that weird state where it just lags out.

        TODO:  VERY VERY VERY IMPORTANT;
        TODO:  LOOK AT THIS SCENARIO AND THE ONE AFTER THIS (SCENARIO7) SAME FLOW ISSUE!!
        TODO:  NOTICED THE SIMILARITY!!!!

        TODO: both of them get stuck right after it prints 'Real bet detected'

        TODO: found the issue... it is stuck in the while lop in am_i_in_position_to_bettor_calculator

        TODO: it's because when someone min bets 0.1 for example, I think because I am round it, it doesn't come up in
        # bet_tracker!  which is causes the infinite loop!

        TODO: Solution is to round stack_tackers to 2 dp, rather than 1 dp.


        TODO: MAKE CHANGES IN screenshot_to_float, which is where the stacks are being set
        DONE - corrected it, it is right at the end of the function; I've tested it too :)
        """
        my_position = 3
        num_list = [10, 9, 8, 7, 6, 2]
        suit_list = ['C', 'D', 'S', 'H', 'S', 'D']
        big_blind = 0.1

        flop1, flop2 = [[10, 'S'], [7, 'C'], [5, 'H']], [[12, 'D'], [8, 'D'], [8, 'C']]
        biggest_bet = 4.5
        pot_size = 90.0
        guy_to_right_bet_size = True
        has_it_been_three_bet = False
        fold_tracker = {4: False, 5: True, 6: True, 1: False, 2: True, 3: False}
        no_players_to_act_ahead_of_me = 4
        no_players_in_pot = 3
        my_SPR = 4.96
        my_SPR_before_any_betting = 5
        SPR_of_table_not_including_me = {4: 36, 5: 14, 6: 14, 1: 9, 2: 0.05}
        am_i_in_position_to_bettor = False
        extra_information = {'my_on_flop_action': 'BET', 'i_bet_on_flop': True, 'opp_bet_on_flop': False,
                             'checked_on_flop': False, 'pos_of_bettor_on_flop': None, 'i_bet_on_turn': False,
                             'opp_bet_on_turn': True, 'checked_on_turn': False, 'pos_of_bettor_on_turn': 6}
        # action_on_flop = BET
        bet_tracker = {5: False, 1: True, 4: True, 6: False, 2: False}

        hand_ratings_board1_summary, hand_ratings_board2_summary, AMHOF = self.set_up_fill_flop_ratings(num_list,
                                                                                                        suit_list,
                                                                                                        flop1, flop2,
                                                                                                        my_position,
                                                                                                        extra_information)

        action_on_flop, check_raise_hand_condition = self.analyse_flop(guy_to_right_bet_size, pot_size, my_position,
                                                                       num_list, suit_list, big_blind,
                                                                       hand_ratings_board1_summary,
                                                                       hand_ratings_board2_summary, AMHOF,
                                                                       extra_information, no_players_to_act_ahead_of_me,
                                                                       my_SPR,
                                                                       my_SPR_before_any_betting, has_it_been_three_bet,
                                                                       no_players_in_pot, SPR_of_table_not_including_me,
                                                                       am_i_in_position_to_bettor, bet_tracker)
        breakpoint()
        assert action_on_flop == 'CALL'
        assert check_raise_hand_condition

# bot_run23 48:18
    def test_bot_run_scenario7(self):
        """
        ANOTHER FLOW ISSUE

        """
        my_position = 3
        num_list = [10, 9, 8, 7, 6, 2]
        suit_list = ['C', 'D', 'S', 'H', 'S', 'D']
        big_blind = 0.1

        flop1, flop2 = [[10, 'S'], [7, 'C'], [5, 'H']], [[12, 'D'], [8, 'D'], [8, 'C']]
        biggest_bet = 4.5
        pot_size = 90.0
        guy_to_right_bet_size = True
        has_it_been_three_bet = False
        fold_tracker = {4: False, 5: True, 6: True, 1: False, 2: True, 3: False}
        no_players_to_act_ahead_of_me = 4
        no_players_in_pot = 3
        my_SPR = 4.96
        my_SPR_before_any_betting = 5
        SPR_of_table_not_including_me = {4: 36, 5: 14, 6: 14, 1: 9, 2: 0.05}
        am_i_in_position_to_bettor = False
        extra_information = {'my_on_flop_action': 'BET', 'i_bet_on_flop': True, 'opp_bet_on_flop': False,
                             'checked_on_flop': False, 'pos_of_bettor_on_flop': None, 'i_bet_on_turn': False,
                             'opp_bet_on_turn': True, 'checked_on_turn': False, 'pos_of_bettor_on_turn': 6}
        # action_on_flop = BET
        bet_tracker = {5: False, 1: True, 4: True, 6: False, 2: False}

        hand_ratings_board1_summary, hand_ratings_board2_summary, AMHOF = self.set_up_fill_flop_ratings(num_list,
                                                                                                        suit_list,
                                                                                                        flop1, flop2,
                                                                                                        my_position,
                                                                                                        extra_information)

        action_on_flop, check_raise_hand_condition = self.analyse_flop(guy_to_right_bet_size, pot_size, my_position,
                                                                       num_list, suit_list, big_blind,
                                                                       hand_ratings_board1_summary,
                                                                       hand_ratings_board2_summary, AMHOF,
                                                                       extra_information, no_players_to_act_ahead_of_me,
                                                                       my_SPR,
                                                                       my_SPR_before_any_betting, has_it_been_three_bet,
                                                                       no_players_in_pot, SPR_of_table_not_including_me,
                                                                       am_i_in_position_to_bettor, bet_tracker)
        breakpoint()
        assert action_on_flop == 'CALL'
        assert check_raise_hand_condition
