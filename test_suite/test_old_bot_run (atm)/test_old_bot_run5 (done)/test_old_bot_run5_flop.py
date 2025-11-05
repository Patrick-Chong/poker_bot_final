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


    # scenario1 1:42
    def test_bot_run_scenario1(self):
        """
        Like the bet but check it is for the right reasons.

        No, it wasn't.

        ADDED: trips with 4 or more overs; I've removed the duplicated cards in my hand so they do not count as an over.

        But I do like this BET, because I am blocking 3 of the nut straight cards;
        And inside straight draw to nuts.

        CODEWISE:
        - Trips TCP (closed- A A J; I DON'T have J)
        - Other flop I have 3 of the nut straight cards accounted for

        if not bet before me -> BET.

        Note to self: it doesn't matter how many players in pot actually, because it just requires the Q
        to not be in a hand with the K, then you are good on that flop.

        Note that it is very hard for someone to have it, and if they do I'll hear from them.
        """
        my_position = 1
        num_list = [14, 12, 12, 12, 9, 5]
        suit_list = ['S', 'S', 'C', 'D', 'S', 'D']
        big_blind = 0.4

        flop1, flop2 = [[11, 'D'], [10, 'S'], [9, 'H']], [[14, 'D'], [14, 'H'], [11, 'H']]
        pot_size = 6.4
        total_pot_incl_bets = 6.4
        biggest_bet = 0
        chips_detection = {1: False, 2: False, 3: False, 4: False, 5: False, 6: False}
        guy_to_right_bet_size = False
        has_it_been_three_bet = False
        fold_tracker = {2: True, 3: False, 4: False, 5: True, 6: False, 1: False}
        no_players_to_act_ahead_of_me = 3
        no_players_in_pot = 4
        my_SPR_before_any_betting = 6.62
        SPR_of_table_not_including_me = {2: 0.0, 3: 3.97, 4: 6.0, 5: 0.0, 6: 9.3}
        am_i_in_position_to_bettor = False
        extra_information = {'my_on_flop_action': 'BET', 'i_bet_on_flop': True, 'opp_bet_on_flop': False,
                             'checked_on_flop': False, 'pos_of_bettor_on_flop': None, 'i_bet_on_turn': False,
                             'opp_bet_on_turn': True, 'checked_on_turn': False, 'pos_of_bettor_on_turn': 6}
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


# scenario2 24:45
    def test_bot_run_scenario2(self):
        """
        I raised manually in this case I think, check that both is just calling? Or do we want to raise in fact?

        Yes it is calling, which I like. Don't hate a raise but prefer a call for sure.
        """
        my_position = 4
        num_list = [13, 11, 5, 4, 3, 2]
        suit_list = ['H', 'D', 'H', 'S', 'C', 'H']
        big_blind = 0.4

        flop1, flop2 = [[13, 'D'], [11, 'H'], [8, 'C']], [[14, 'H'], [7, 'S'], [6, 'H']]
        pot_size = 3
        total_pot_incl_bets = 9
        biggest_bet = 0
        chips_detection = {6: False, 1: True, 2: True, 3: False, 4: False, 5: False}
        guy_to_right_bet_size = True
        has_it_been_three_bet = False
        no_players_to_act_ahead_of_me = 2
        no_players_in_pot = 5
        my_SPR_before_any_betting = 20
        SPR_of_table_not_including_me = {1: 25.32, 2: 8.83, 3: 17.62, 4: 8.17, 5: 11.68}
        am_i_in_position_to_bettor = True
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


# scenario3 36:03
    def test_bot_run_scenario3(self):
        """
        The timestamp isn't right because my stuff was blocking the screen but look at flop.

        Your bot should be calling this against a shorty.
        (In this case opp has an SPR of like 1.05 roughly on the flop).

        CODEWISE:
        - Top set nut flush draw, if short stack (guy with <= 1.5 SPR) BET,
        CALL it, but fold to a raise behind me.
        - Other board is bcp paired I don't have anything

        Should we not make this easy and JUST CALL A BET?? regardless of opp's SPR.
        I think so.
        """
        my_position = 1
        num_list = [14, 13, 13, 9, 7, 2]
        suit_list = ['S', 'H', 'C', 'H', 'S', 'C']
        big_blind = 0.4

        flop1, flop2 = [[13, 'S'], [12, 'C'], [2, 'S']], [[11, 'S'], [6, 'C'], [6, 'H']]
        pot_size = 10.8
        chips_detection = {6: False, 1: False, 2: False, 3: False, 4: False, 5: True}
        guy_to_right_bet_size = True
        has_it_been_three_bet = False
        no_players_to_act_ahead_of_me = 3
        no_players_in_pot = 5
        my_SPR_before_any_betting = 9
        SPR_of_table_not_including_me = {1: 25.32, 2: 8.83, 3: 17.62, 4: 8.17, 5: 1.02}
        am_i_in_position_to_bettor = False
        extra_information = {'my_on_flop_action': 'CALL', 'i_bet_on_flop': False, 'opp_bet_on_flop': False,
                             'checked_on_flop': True, 'pos_of_bettor_on_flop': 5}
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


# scenario4 41:09
    def test_bot_run_scenario4(self):
        """
        I had to intervene and fold, why is bot calling?

        Ahh quite a big bug; it's because someone min bet from position 1 (0.4 bet into 9),
        then there were 3 callers including me, then guy last to act raises to 11.40.

        But in my calculation as you can see below, the biggest_bet detected is 2.6;
        So I will need to use stack_on_my_turn to calculate things.

        But as you can see below, it is NOT reliable?
        Or position is still out*** way out. It's out for stack_tracker_my_turn, but correct for stack_tracker_start_of_street


        NOTE IMPORTANTLY: that I changed how stack_tracker_my_turn is detected; using same as start of street,
        because it is the same thing essentially but start of street doesn't have this position issue.

        So I'll work as though stacks are detected correctly.


        TODO: NOTHING TODO; JUST A NOTE THAT I MADE A CHANGE TO biggest_bet_calculation() function in app_old.py
            to calculate whether it has been 3-bet based on difference in stack at start of street and at my turn
        """
        # Below stack_tracker_my_turn has positional issue, which should have been resolved now, see note above,
        # stack_tracker_start_of_street is: {2: 105.34, 3: 26.85, 4: 54.31, 5: 32.33, 6: 0, 1: 207.69}
        # stack_tracker_my_turn is:         {2: 105.34, 3: 105.34, 4: 26.85, 5: 54.31, 6: 0, 1: 0.0}

        my_position = 2
        num_list = [11, 9, 7, 6, 4, 2]
        suit_list = ['C', 'S', 'S', 'S', 'S', 'C']
        big_blind = 0.4

        flop1, flop2 = [[12, 'C'], [11, 'D'], [10, 'S']], [[14, 'C'], [8, 'D'], [7, 'D']]
        pot_size = 9.0
        total_pot_incl_bets = 22.0
        biggest_bet = 2.6
        chips_detection = {2: True, 3: True, 4: True, 5: True, 6: False, 1: True}
        guy_to_right_bet_size = False
        has_it_been_three_bet = False
        fold_tracker = {3: False, 4: False, 5: False, 6: True, 1: True, 2: False}
        no_players_to_act_ahead_of_me = 3
        no_players_in_pot = 4
        my_SPR_before_any_betting = 11.66
        SPR_of_table_not_including_me = {3: 2.94, 4: 5.99, 5: 2.33, 6: 0.0, 1: 0.0}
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
        assert action_on_flop == 'BET'
        assert not check_raise_hand_condition


# scenario5 41:52
    def test_bot_run_scenario5(self):
        """
        I would call once in real life.

        CODEWISE:
        - trips tcp with 4 or more overs, and other board paired too and I have overpair to the board.
        - Let's say the overpair is >= Queens

        Note that I'm quite sure I am calling if IP, because I am OOP here it is folding.
        """
        my_position = 1
        num_list = [14, 14, 12, 7, 6, 5]
        suit_list = ['S', 'H', 'C', 'C', 'H', 'H']
        big_blind = 0.4

        flop1, flop2 = [[13, 'D'], [13, 'H'], [10, 'C']], [[7, 'D'], [7, 'H'], [2, 'D']]
        pot_size = 5.0
        total_pot_incl_bets = 10.0
        biggest_bet = 5.0
        chips_detection = {1: False, 2: False, 3: False, 4: True, 5: False, 6: False}
        guy_to_right_bet_size = True
        has_it_been_three_bet = False
        fold_tracker = {2: False, 3: False, 4: False, 5: True, 6: True, 1: False}
        no_players_to_act_ahead_of_me = 2
        no_players_in_pot = 4
        my_SPR_before_any_betting = 20.79
        SPR_of_table_not_including_me = {2: 5.09, 3: 10.58, 4: 7.25, 5: 0.0, 6: 41.26}
        am_i_in_position_to_bettor = False
        extra_information = {'my_on_flop_action': 'FOLD', 'i_bet_on_flop': False, 'opp_bet_on_flop': False,
                             'checked_on_flop': False, 'pos_of_bettor_on_flop': 4, 'i_bet_on_turn': False,
                             'opp_bet_on_turn': True, 'checked_on_turn': False, 'pos_of_bettor_on_turn': 2}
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


# scenario6 44:32
    def test_bot_run_scenario6(self):
        """
        I would call once in real life.

        CODEWISE:
        - Top pair of aces on both flops, either flop I have top two pair and either flop I have nut flush draw.
        In this particular scenario I have two pair and top pair on other flop and top two pair;
        Actually yes just code this.
        """
        my_position = 4
        num_list = [14, 13, 12, 8, 6, 4]
        suit_list = ['D', 'S', 'S', 'S', 'S', 'C']
        big_blind = 0.4

        flop1, flop2 = [[14, 'S'], [10, 'S'], [8, 'D']], [[14, 'C'], [13, 'H'], [10, 'D']]
        pot_size = 4.0
        total_pot_incl_bets = 6.66
        biggest_bet = 2.66
        chips_detection = {4: False, 5: False, 6: False, 1: False, 2: False, 3: True}
        guy_to_right_bet_size = True
        has_it_been_three_bet = False
        fold_tracker = {5: False, 6: False, 1: False, 2: True, 3: False, 4: False}
        no_players_to_act_ahead_of_me = 3
        no_players_in_pot = 5
        my_SPR_before_any_betting = 25.43
        SPR_of_table_not_including_me = {5: 5.59, 6: 14.33, 1: 9.77, 2: 0.0, 3: 51.62}
        am_i_in_position_to_bettor = True
        extra_information = {'my_on_flop_action': 'FOLD', 'i_bet_on_flop': False, 'opp_bet_on_flop': False,
                             'checked_on_flop': False, 'pos_of_bettor_on_flop': 3, 'i_bet_on_turn': False,
                             'opp_bet_on_turn': True, 'checked_on_turn': False, 'pos_of_bettor_on_turn': 5}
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


# scenario7 45:13
    def test_bot_run_scenario7(self):
        """
        I would bet in real life.

        CODEWISE:
        - Top two pair both flops above 10, and ace in one of them at least.
        - Both Flop rainbow, checked to me.
        - Importantly, the top pair of one flop is second pair of another which is in my hand, so not top trips**

        I actually have three pairs on both flops, not sure whether to code that.

        What makes my hand strong is that they are all high cards;
        and by the above I have at least one inside straight draw to the nut straight.
        """
        my_position = 3
        num_list = [14, 12, 11, 10, 5, 4]
        suit_list = ['H', 'H', 'C', 'D', 'C', 'S']
        big_blind = 0.4

        flop1, flop2 = [[14, 'S'], [12, 'D'], [5, 'H']], [[12, 'C'], [11, 'H'], [4, 'D']]
        pot_size = 7.0
        total_pot_incl_bets = 7.0
        biggest_bet = 0
        chips_detection = {3: False, 4: False, 5: False, 6: False, 1: False, 2: False}
        guy_to_right_bet_size = False
        has_it_been_three_bet = False
        fold_tracker = {4: False, 5: False, 6: False, 1: True, 2: False, 3: False}
        no_players_to_act_ahead_of_me = 3
        no_players_in_pot = 5
        my_SPR_before_any_betting = 14.33
        SPR_of_table_not_including_me = {4: 3.55, 5: 7.99, 6: 5.38, 1: 0.0, 2: 29.23}
        am_i_in_position_to_bettor = False
        extra_information = {'my_on_flop_action': 'CALL', 'i_bet_on_flop': False, 'opp_bet_on_flop': False,
                             'checked_on_flop': True, 'pos_of_bettor_on_flop': None, 'i_bet_on_turn': False,
                             'opp_bet_on_turn': True, 'checked_on_turn': False, 'pos_of_bettor_on_turn': 5}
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


# scenario8 1:01:06
    def test_bot_run_scenario8(self):
        """
        TODO: changed below already, but I've left it to bet, I'm in two minds about betting. I think should just bet.
        I would SAND BAG in real life, check.

        CODEWISE:
        if you are ip full-ring and checked to you, better to check and let others catch up.
        Especially if you have something strong on other non-flush flop.
        """
        my_position = 5
        num_list = [14, 14, 13, 11, 6, 3]
        suit_list = ['S', 'C', 'H', 'S', 'S', 'C']
        big_blind = 0.4

        flop1, flop2 = [[13, 'S'], [10, 'S'], [8, 'S']], [[14, 'H'], [10, 'H'], [7, 'C']]
        pot_size = 3.6
        total_pot_incl_bets = 3.6
        biggest_bet = 0
        chips_detection = {5: False, 6: False, 1: False, 2: False, 3: False, 4: False}
        guy_to_right_bet_size = False
        has_it_been_three_bet = False
        fold_tracker = {6: False, 1: False, 2: False, 3: False, 4: False, 5: False}
        no_players_to_act_ahead_of_me = 1
        no_players_in_pot = 6
        my_SPR_before_any_betting = 32.27
        SPR_of_table_not_including_me = {6: 9.38, 1: 19.11, 2: 10.17, 3: 5.39, 4: 55.47}
        am_i_in_position_to_bettor = False
        extra_information = {'my_on_flop_action': 'BET', 'i_bet_on_flop': True, 'opp_bet_on_flop': False,
                             'checked_on_flop': False, 'pos_of_bettor_on_flop': None, 'i_bet_on_turn': True,
                             'opp_bet_on_turn': False, 'checked_on_turn': False, 'pos_of_bettor_on_turn': None}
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



# scenario9 1:12:29
    def test_bot_run_scenario9(self):
        """
        TODO: below has been changed; similar to above I'm in two mind about betting, see someone did call. So worth a bet.
        Should check IMO since lots of players ahead - check why it is not check raising;
        and rather it is betting right out.
        Because the pot is big enough.

        DECISION whether to check should be based on two things:
        1) are the a few players left to act TICK
        2) Can I hit the nuts on the other board, and can other board nuts change TICKish
        3) is other board completed and shareable, in particular straight or paired; if so multiple players may come along!
        Because I have backdoor flush draw and inside straight draw; it is closed straight rainbow though.

        I don't hate a bet here; note that someone called.
        """
        my_position = 2
        num_list = [14, 11, 10, 7, 2, 2]
        suit_list = ['H', 'D', 'D', 'D', 'H', 'C']
        big_blind = 0.4

        flop1, flop2 = [[9, 'S'], [7, 'C'], [5, 'H']], [[12, 'H'], [10, 'H'], [6, 'H']]
        pot_size = 4.8
        total_pot_incl_bets = 4.8
        biggest_bet = 0
        chips_detection = {2: False, 3: False, 4: False, 5: False, 6: False, 1: False}
        guy_to_right_bet_size = False
        has_it_been_three_bet = False
        fold_tracker = {3: False, 4: False, 5: False, 6: False, 1: False, 2: False}
        no_players_to_act_ahead_of_me = 4
        no_players_in_pot = 6
        my_SPR_before_any_betting = 20.95
        SPR_of_table_not_including_me = {3: 4.68, 4: 12.95, 5: 16.33, 6: 3.95, 1: 36.88}
        am_i_in_position_to_bettor = False
        extra_information = {'my_on_flop_action': 'BET', 'i_bet_on_flop': True, 'opp_bet_on_flop': False,
                             'checked_on_flop': False, 'pos_of_bettor_on_flop': None, 'i_bet_on_turn': False,
                             'opp_bet_on_turn': True, 'checked_on_turn': False, 'pos_of_bettor_on_turn': 2}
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


# scenario10 1:21:38
    def test_bot_run_scenario10(self):
        """
        Check that I am calling.

        I think it's worth ONE call, then on the turn if board pairs or flush completes; make another decision.
        On other flop can add overpair or anything rated, including weaker draw.
        """
        my_position = 4
        num_list = [14, 14, 13, 9, 3, 3]
        suit_list = ['S', 'C', 'C', 'D', 'H', 'D']
        big_blind = 0.4

        flop1, flop2 = [[13, 'D'], [6, 'C'], [2, 'H']], [[5, 'D'], [3, 'C'], [2, 'C']]
        pot_size = 10.0
        total_pot_incl_bets = 20.0
        biggest_bet = 10.0
        chips_detection = {4: False, 5: False, 6: True, 1: False, 2: False, 3: False}
        guy_to_right_bet_size = True
        has_it_been_three_bet = False
        fold_tracker = {5: False, 6: False, 1: True, 2: True, 3: True, 4: False}
        no_players_to_act_ahead_of_me = 1
        no_players_in_pot = 3
        my_SPR_before_any_betting = 9.82
        SPR_of_table_not_including_me = {5: 1.23, 6: 5.3, 1: 0.0, 2: 3.38, 3: 18.45}
        am_i_in_position_to_bettor = False
        extra_information = {'my_on_flop_action': 'FOLD', 'i_bet_on_flop': False, 'opp_bet_on_flop': False,
                             'checked_on_flop': False, 'pos_of_bettor_on_flop': 6, 'i_bet_on_turn': False,
                             'opp_bet_on_turn': True, 'checked_on_turn': False, 'pos_of_bettor_on_turn': 3}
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



# scenario11 1:23:36
    def test_bot_run_scenario11(self):
        """
        TODO: change betting out with just top set? And nothing much on other flop; don't love it.
            Unless the flop I have set on is dry, then I don't mind betting out, but should still have something, backdoor at least on other flop.
            Not many hands i want to get in on the flop; so could even hard code it?

        TODO:
            Write out scenarios where top set you would get it in on the flop (shouldn't be too many)
            Then follow up on the turn; in particular if straight complete?
            Quite difficult to do without the actual scenario; I think best way is to cover specific scenario then expand and think of similar ones.
        Check what the bot does I think I intervened.

        Look at result, not that it matters against short stack.

        CODEWISE:
        - Top set one flop nothing completed either on rainbow or flush draw
        - Other flop anything rated or nothing completed.
        - SPR <= 3
        Get it in, or CALL it in case other behind!

        It is betting in any situation if it is checked to me (it should not be so easily).
        TODO; change it! You should have something strong on BOTH or other should be dry and you have something
        TODO: ALL GOOD NOTHING TO DO, I AM ONLY BETTING IF SHORT-HANDED. SHOULD I? In position I think yes
        I don't like the BET out, unless it is against a short stack.
        Because I have nothing strong on the other flop; and my top set is on two toned; look at his hand, I wouldn't like my hand so
        much against his, if his SPR is higher.

        It's easier to call then to code specific scenario where I raise if only me and short-stack in hand!
        """
        my_position = 1
        num_list = [10, 10, 9, 4, 3, 3]
        suit_list = ['S', 'H', 'S', 'C', 'C', 'D']
        big_blind = 0.4

        flop1, flop2 = [[10, 'C'], [9, 'C'], [3, 'S']], [[11, 'S'], [4, 'S'], [2, 'C']]
        pot_size = 3.6
        chips_detection = {6: False, 1: False, 2: True, 3: False, 4: False, 5: False}
        guy_to_right_bet_size = False
        has_it_been_three_bet = False
        no_players_to_act_ahead_of_me = 1
        no_players_in_pot = 2
        my_SPR_before_any_betting = 39.85
        SPR_of_table_not_including_me = {1: 25.32, 2: 8.83, 3: 17.62, 4: 8.17, 5: 11.68}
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



# scenario12 52:36
    def test_bot_run_scenario12(self):
        """
        I would semi-bluff in real life

        CODEWISE:
        - both boards paired, I have trips bcp, last to act <= 4 players in pot checked to me.
        Non-card paired on flop where i have trips is >= K.
        BET.

        If you look on it bets it on the turn bet I like the flop?
        """
        my_position = 5
        num_list = [14, 12, 7, 7, 6, 4]
        suit_list = ['S', 'D', 'H', 'C', 'D', 'C']
        big_blind = 0.4

        flop1, flop2 = [[9, 'C'], [9, 'H'], [8, 'H']], [[14, 'C'], [13, 'H'], [13, 'C']]
        pot_size = 4.8
        total_pot_incl_bets = 4.8
        biggest_bet = 0
        chips_detection = {6: False, 1: False, 2: False, 3: False, 4: False, 5: False}
        guy_to_right_bet_size = False
        has_it_been_three_bet = False
        fold_tracker = {1: False, 2: False, 3: True, 4: True, 5: False, 6: False}
        no_players_to_act_ahead_of_me = 0
        no_players_in_pot = 4
        my_SPR_before_any_betting = 21.54
        SPR_of_table_not_including_me = {1: 8.16, 2: 14.59, 3: 0.0, 4: 0.0, 5: 43.0}
        am_i_in_position_to_bettor = False
        extra_information = {'my_on_flop_action': 'CALL', 'i_bet_on_flop': False, 'opp_bet_on_flop': False,
                             'checked_on_flop': True, 'pos_of_bettor_on_flop': None, 'i_bet_on_turn': False,
                             'opp_bet_on_turn': True, 'checked_on_turn': False, 'pos_of_bettor_on_turn': 2,
                             'my_on_river_action': 'CALL'}
        # action_on_flop = CALL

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
                                                                       my_SPR_before_any_betting, has_it_been_three_bet,
                                                                       no_players_in_pot, SPR_of_table_not_including_me,
                                                                       am_i_in_position_to_bettor, chips_detection)
        breakpoint()
        assert action_on_flop == 'BET'
        assert not check_raise_hand_condition