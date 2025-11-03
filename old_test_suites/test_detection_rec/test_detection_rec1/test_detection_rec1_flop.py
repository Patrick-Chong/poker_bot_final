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

    # dr1 00:11
    def test_bot_run_scenario1(self):
        """
        I have top set noth completed one board, other board low card paired and I have two
        overpairs in my hand to the paired board.

        I am in position to bettor (quite crucial, but I think OOP ok too).

        SPR should be such that I can call a bet on flop and turn, and have at least a pot size bet
        on the river.
        SPR need to be 13 to achieve this.

        Check both flop and turn that I call, and defo FOLD to any raises.
        """
        my_position = 2
        num_list = [13, 9, 9, 5, 5, 2]
        suit_list = ['C', 'D', 'C', 'S', 'H', 'S']
        big_blind = 0.4

        flop1, flop2 =[[4, 'H'], [3, 'S'], [3, 'C']], [[9, 'H'], [2, 'D'], [6, 'C']]
        pot_size = 2.4
        guy_to_right_bet_size = 2.4
        has_it_been_three_bet = False
        fold_tracker = {4: False, 5: False, 6: False, 1: False, 2: False, 3: False}
        no_players_to_act_ahead_of_me = 2
        no_players_in_pot = 4
        my_SPR = 52
        my_SPR_before_any_betting = 52
        SPR_of_table_not_including_me = {3: 6, 4: 6, 5: 6, 6: 6, 1: 6, 2: 6}
        bet_tracker = {3: False, 4: False, 5: False, 6:False, 1: True, 2: False}
        am_i_in_position_to_bettor = False
        extra_information = {'my_on_flop_action': False, 'i_bet_on_flop': False, 'opp_bet_on_flop': False,
                             'checked_on_flop': False, 'i_bet_on_turn': False, 'opp_bet_on_turn': True,
                             'checked_on_turn': False, 'my_on_river_action': 'FOLD'}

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

    # dr1 3:23
    def test_bot_run_scenario2(self):
        """
        One flop is bottom card paired and one of these paired cards is on the other flop.

        On other flop I have nut flush draw nothing completed, with an overpair.
        (N.B. overpair is crucial as it could be good or I could hit something on the low paired board)

        Crucially, everyone's SPR is >= 3. let's add this as a condition too.

        And that I am LAST to act.

        If you look at the end of the hand, no one had the paired card!
        """
        my_position = 6
        num_list = [14, 14, 9, 8, 5, 4]
        suit_list = ['H', 'C', 'D', 'C', 'D', 'D']
        big_blind = 0.6

        flop1, flop2 = [[13, 'D'], [10, 'S'], [10, 'D']], [[10, 'C'], [9, 'C'], [3, 'S']]
        pot_size = 9
        guy_to_right_bet_size = 0
        has_it_been_three_bet = False
        no_players_to_act_ahead_of_me = 0
        no_players_in_pot = 6
        my_SPR = 12
        my_SPR_before_any_betting = 12
        SPR_of_table_not_including_me = {3: 10, 4: 7, 5: 4, 6: 10, 1: 3, 2: 16}
        bet_tracker = {3: False, 4: False, 5: False, 6: False, 1: False, 2: False}
        am_i_in_position_to_bettor = False
        extra_information = {'my_on_flop_action': False, 'i_bet_on_flop': False, 'opp_bet_on_flop': False,
                             'checked_on_flop': False, 'i_bet_on_turn': False, 'opp_bet_on_turn': True,
                             'checked_on_turn': False, 'my_on_river_action': 'FOLD'}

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
                                                                       no_players_to_act_ahead_of_me, my_SPR,
                                                                       my_SPR_before_any_betting,
                                                                       has_it_been_three_bet,
                                                                       no_players_in_pot,
                                                                       SPR_of_table_not_including_me,
                                                                       am_i_in_position_to_bettor, bet_tracker)
        breakpoint()
        assert action_on_flop == 'CALL'
        assert check_raise_hand_condition

    # dr1 6:06 scenario3
    def test_bot_run_scenario3(self):
        """
        Want to check that I BET if no one bet before me, or CALL a BET.

        low card paired one board, I have house on that one with overhouse avail.
        On other board I have top set nothing completed.

        I want to BET out if no one BET, and CALL any BET before me.

        N.B. I should also write here what the SPR is of me willing to call off, N.B. that someone with overhouse is free-rolling me.
        But I am getting it in good with someone with the same nut house as me - as is the case in this hand.

        SPR was about 4 on the flop. Think, about it, unless you are stacked super super deep, i don't think I am folding this hand.
        An overhouse is just a cooler; and I am strong on the other board, so even if overhouse I am looking decent on other board.

        Crucial thing here is to BET if no one BET and to CALL only if someone BETs.
        """
        my_position = 4
        num_list = [13, 10, 10, 7, 5, 4]
        suit_list = ['S', 'H', 'C', 'S', 'D', 'S']
        big_blind = 0.6

        flop1, flop2 = [[10, 'S'], [4, 'H'], [2, 'D']], [[7, 'H'], [5, 'H'], [5, 'S']]
        pot_size = 6.3
        guy_to_right_bet_size = 3.45
        has_it_been_three_bet = False
        no_players_to_act_ahead_of_me = 3
        no_players_in_pot = 5
        my_SPR = 20
        my_SPR_before_any_betting = 20
        SPR_of_table_not_including_me = {3: 10, 4: 17, 5: 10, 6: 10, 1: 9, 2: 4}
        bet_tracker = {3: False, 4: False, 5: False, 6: False, 1: False, 2: True}
        am_i_in_position_to_bettor = True
        extra_information = {'my_on_flop_action': False, 'i_bet_on_flop': False, 'opp_bet_on_flop': False,
                             'checked_on_flop': False, 'i_bet_on_turn': False, 'opp_bet_on_turn': True,
                             'checked_on_turn': False, 'my_on_river_action': 'FOLD'}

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
                                                                       no_players_to_act_ahead_of_me, my_SPR,
                                                                       my_SPR_before_any_betting,
                                                                       has_it_been_three_bet,
                                                                       no_players_in_pot,
                                                                       SPR_of_table_not_including_me,
                                                                       am_i_in_position_to_bettor, bet_tracker)
        breakpoint()
        assert action_on_flop == 'CALL'
        assert check_raise_hand_condition

    # dr1 6:51 scenario4
    def test_bot_run_scenario4(self):
        """
        I have house with overhouse avail, opponent has SPR of 2.3ish.

        I want to get it in if SPR <= 3 of myself or opp on the flop, if other board is not completed.
        Or if I have anything rated or weak on other board.
        """
        my_position = 3
        num_list = [12, 11, 11, 10, 9, 7]
        suit_list = ['D', 'H', 'D', 'C', 'S', 'S']
        big_blind = 0.6

        flop1, flop2 = [[12, 'C'], [7, 'S'], [7, 'H']], [[10, 'H'], [5, 'H'], [4, 'S']]
        pot_size = 14.4
        guy_to_right_bet_size = 14.4
        has_it_been_three_bet = False
        no_players_to_act_ahead_of_me = 3
        no_players_in_pot = 5
        my_SPR = 3
        my_SPR_before_any_betting = 6
        SPR_of_table_not_including_me = {3: 10, 4: 17, 5: 10, 6: 10, 1: 2.4, 2: 4}
        bet_tracker = {3: False, 4: False, 5: False, 6: False, 1: True, 2: False}
        am_i_in_position_to_bettor = True
        extra_information = {'my_on_flop_action': False, 'i_bet_on_flop': False, 'opp_bet_on_flop': False,
                             'checked_on_flop': False, 'i_bet_on_turn': False, 'opp_bet_on_turn': True,
                             'checked_on_turn': False, 'my_on_river_action': 'FOLD'}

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
                                                                       no_players_to_act_ahead_of_me, my_SPR,
                                                                       my_SPR_before_any_betting,
                                                                       has_it_been_three_bet,
                                                                       no_players_in_pot,
                                                                       SPR_of_table_not_including_me,
                                                                       am_i_in_position_to_bettor, bet_tracker)
        breakpoint()
        assert action_on_flop == 'CALL'
        assert check_raise_hand_condition

    # dr1 7:27 scenario5
    def test_bot_run_scenario5(self):
        """
        Checking that I fold in this scenario, I have middle set and nut flush draw.
        And it has been 3-bet.

        I have nothing on the other flop - in fact I am in quite bad shape.
        Nothing is completed but I have nothing, and not drawing to much except for backdoor.

        Nice, it is not betting, as I expect.

        Perfect, it is folding to a BET, indeed I think it should.
        Actually I prefer a call if it is bet, in particular if there is one other caller, and
        everyone's SPR is >= 3, OR if I have any straight or wrap draws, which I have in this case.

        And it should fold to a 3-bet, unless SPR <= 2, then get it in.

        Short-handed (3-ways can be more aggro but full ring defo need to fold if three-bet).
        """
        my_position = 2
        num_list = [14, 12, 8, 8, 7, 5]
        suit_list = ['S', 'H', 'C', 'D', 'D', 'S']
        big_blind = 0.6

        flop1, flop2 = [[11, 'H'], [10, 'H'], [4, 'S']], [[13, 'S'], [8, 'S'], [6, 'H']]
        pot_size = 14.4
        guy_to_right_bet_size = 14.4
        has_it_been_three_bet = False
        no_players_to_act_ahead_of_me = 4
        no_players_in_pot = 6
        my_SPR = 7
        my_SPR_before_any_betting = 7
        SPR_of_table_not_including_me = {3: 7, 4: 7, 5: 7, 6: 10, 1: 7, 2: 5}
        bet_tracker = {3: False, 4: False, 5: False, 6: False, 1: True, 2: False}
        am_i_in_position_to_bettor = True
        extra_information = {'my_on_flop_action': False, 'i_bet_on_flop': False, 'opp_bet_on_flop': False,
                             'checked_on_flop': False, 'i_bet_on_turn': False, 'opp_bet_on_turn': True,
                             'checked_on_turn': False, 'my_on_river_action': 'FOLD'}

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
                                                                       no_players_to_act_ahead_of_me, my_SPR,
                                                                       my_SPR_before_any_betting,
                                                                       has_it_been_three_bet,
                                                                       no_players_in_pot,
                                                                       SPR_of_table_not_including_me,
                                                                       am_i_in_position_to_bettor, bet_tracker)
        breakpoint()
        assert action_on_flop == 'CALL'
        assert check_raise_hand_condition

    # dr1 8:08 scenario6
    def test_bot_run_scenario6(self):
        """
        I have house with overhouse avail.

        Bottom board higher than 10 flush draw on one-toned flush draw board.

        There is a bettor with guy SPR <= 5 in first position, and caller with SPR <= 15 in between and myself
        in position to both.

        First position bets, and guy in middle calls.
        Checking here that I call.

        Nice, I am calling as expected, continuing scenario on the turn to check I play as expected.
        """
        my_position = 5
        num_list = [14, 11, 11, 10, 9, 5]
        suit_list = ['S', 'H', 'D', 'S', 'H', 'H']
        big_blind = 0.6

        flop1, flop2 = [[10, 'C'], [9, 'D'], [9, 'C']], [[12, 'H'], [7, 'D'], [3, 'H']]
        pot_size = 6.3
        guy_to_right_bet_size = 6.3
        has_it_been_three_bet = False
        no_players_to_act_ahead_of_me = 1
        no_players_in_pot = 4
        my_SPR = 9
        my_SPR_before_any_betting = 24
        SPR_of_table_not_including_me = {3: 0, 4: 13, 5: 24, 6: 10, 1: 5, 2: 0}
        bet_tracker = {3: False, 4: True, 5: False, 6: False, 1: True, 2: False}
        am_i_in_position_to_bettor = True
        extra_information = {'my_on_flop_action': False, 'i_bet_on_flop': False, 'opp_bet_on_flop': False,
                             'checked_on_flop': False, 'i_bet_on_turn': False, 'opp_bet_on_turn': True,
                             'checked_on_turn': False, 'my_on_river_action': 'FOLD'}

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
                                                                       no_players_to_act_ahead_of_me, my_SPR,
                                                                       my_SPR_before_any_betting,
                                                                       has_it_been_three_bet,
                                                                       no_players_in_pot,
                                                                       SPR_of_table_not_including_me,
                                                                       am_i_in_position_to_bettor, bet_tracker)
        breakpoint()
        assert action_on_flop == 'CALL'
        assert check_raise_hand_condition

    # dr1 9:20 scenario7
    def test_bot_run_scenario7(self):
        """
        Checking that I am folding this hand. I have trips one board tcp with 5 overcards, but
        other board is paired too and i have nothing on it.

        And it has been 3-bet. I should fold.
        If just BET, I don't mind a call SPR permitting

        It folds which is great to three bet.

        But fold to bet too, which is not so great, or is it?

        It is good actually - I could be dead on other flop, don't mind a FOLD so much.
        """
        my_position = 3
        num_list = [13, 11, 8, 7, 5, 3]
        suit_list = ['S', 'C', 'H', 'C', 'C', 'C']
        big_blind = 0.6

        flop1, flop2 = [[4, 'H'], [4, 'S'], [3, 'D']], [[5, 'S'], [5, 'D'], [2, 'H']]
        pot_size = 12.6
        guy_to_right_bet_size = 12.6
        has_it_been_three_bet = False
        no_players_to_act_ahead_of_me = 0
        no_players_in_pot = 3
        my_SPR = 1.4
        my_SPR_before_any_betting = 14
        SPR_of_table_not_including_me = {4: 8, 5: 1.1, 6: 10, 1: 0, 2: 0}
        bet_tracker = {3: False, 4: True, 5: True, 6: False, 1: True, 2: False}
        am_i_in_position_to_bettor = False
        extra_information = {'my_on_flop_action': False, 'i_bet_on_flop': False, 'opp_bet_on_flop': False,
                             'checked_on_flop': False, 'i_bet_on_turn': False, 'opp_bet_on_turn': True,
                             'checked_on_turn': False, 'my_on_river_action': 'FOLD'}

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
                                                                       no_players_to_act_ahead_of_me, my_SPR,
                                                                       my_SPR_before_any_betting,
                                                                       has_it_been_three_bet,
                                                                       no_players_in_pot,
                                                                       SPR_of_table_not_including_me,
                                                                       am_i_in_position_to_bettor, bet_tracker)
        breakpoint()
        assert action_on_flop == 'CALL'
        assert check_raise_hand_condition

# dr1 14:47 scenario8
    def test_bot_run_scenario8(self):
        """
        Checking what happens when I have decent equity and bettor has SPR 1 on the flop and goes all-in.
        I am last to act, and it is just me and him.
        I am expecting a CALL, especially if I am last to act!

        Very nice, there is a provision at the top of analyse_flop that if I have anything rated that is not WEAK, and
        # SPR between myself and opp <= 1 -> BET and go all in.
        """
        my_position = 1
        num_list = [13, 12, 8, 5, 5, 3]
        suit_list = ['D', 'H', 'D', 'S', 'H', 'H']
        big_blind = 0.6

        flop1, flop2 = [[14, 'H'], [10, 'S'], [5, 'D']], [[13, 'H'], [10, 'H'], [9, 'C']]
        pot_size = 16.2
        guy_to_right_bet_size = 15.92
        has_it_been_three_bet = False
        no_players_to_act_ahead_of_me = 0
        no_players_in_pot = 2
        my_SPR = 4.5
        my_SPR_before_any_betting = 9
        SPR_of_table_not_including_me = {3: 0.98, 5: 0, 6: 0, 1: 0, 2: 0, 4:0}
        bet_tracker = {3: True, 4: False, 5: False, 6: False, 1: False, 2: False}
        am_i_in_position_to_bettor = False
        extra_information = {'my_on_flop_action': False, 'i_bet_on_flop': False, 'opp_bet_on_flop': False,
                             'checked_on_flop': False, 'i_bet_on_turn': False, 'opp_bet_on_turn': True,
                             'checked_on_turn': False, 'my_on_river_action': 'FOLD'}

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
                                                                       no_players_to_act_ahead_of_me, my_SPR,
                                                                       my_SPR_before_any_betting,
                                                                       has_it_been_three_bet,
                                                                       no_players_in_pot,
                                                                       SPR_of_table_not_including_me,
                                                                       am_i_in_position_to_bettor, bet_tracker)
        breakpoint()
        assert action_on_flop == 'CALL'
        assert check_raise_hand_condition

    # dr1 16:38 scenario9
    def test_bot_run_scenario9(self):
        """
        Not sure why I am folding here, I have middle set one board and bottom set other.
        The top card of both boards is Ace.

        It is a cooler if opp has the last two aces in his hand.

        I am last to act heads up - I should definitely NOT be folding.

        It is calling in this unit test, but folding in real-time run?
        """
        my_position = 4
        num_list = [14, 13, 13, 11, 8, 3]
        suit_list = ['C', 'C', 'D', 'H', 'C', 'H']
        big_blind = 0.6

        flop1, flop2 = [[9, 'C'], [7, 'H'], [6, 'H']], [[7, 'D'], [3, 'S'], [3, 'C']]
        pot_size = 3.75
        guy_to_right_bet_size = False  # this is correct
        has_it_been_three_bet = False
        no_players_to_act_ahead_of_me = 1
        no_players_in_pot = 5
        my_SPR = 44.208
        my_SPR_before_any_betting = 44.208
        SPR_of_table_not_including_me ={4: 0, 5: 33.202666666666666, 6: 0.0, 1: 14.829333333333333, 2: 17.029333333333334, 3: 78.39733333333334}
        bet_tracker = {3: False, 4: False, 5: False, 6: False, 1: False, 2: False}
        am_i_in_position_to_bettor = False
        extra_information = {'my_on_flop_action': False, 'i_bet_on_flop': False, 'opp_bet_on_flop': False,
                             'checked_on_flop': False, 'i_bet_on_turn': False, 'opp_bet_on_turn': True,
                             'checked_on_turn': False, 'my_on_river_action': 'FOLD'}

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
                                                                       no_players_to_act_ahead_of_me, my_SPR,
                                                                       my_SPR_before_any_betting,
                                                                       has_it_been_three_bet,
                                                                       no_players_in_pot,
                                                                       SPR_of_table_not_including_me,
                                                                       am_i_in_position_to_bettor, bet_tracker)
        breakpoint()
        assert action_on_flop == 'CALL'
        assert check_raise_hand_condition

    # dr1 19:31 scenario10
    def test_bot_run_scenario10(self):
        """
        I have nut AKQJ10 straight, there is a flush draw on it which I do not have.

        Other flop I have trips tcp 9, non-paied card is 3, and I have 5 overcards (60% I will hit it by river)
        defo enough equity to go all in.

        Nice, I would BET if I was in position tbf, but I want to BET out full-ring in this case too.
        Too much equity not to.
        """
        my_position = 1
        num_list = [14, 13, 12, 11, 9, 3]
        suit_list = ['H', 'D', 'C', 'H', 'H', 'S']
        big_blind = 0.6

        flop1, flop2 = [[9, 'S'], [9, 'D'], [6, 'D']], [[12, 'S'], [11, 'D'], [10, 'S']]
        pot_size = 9
        guy_to_right_bet_size = False  # this is correct
        has_it_been_three_bet = False
        no_players_to_act_ahead_of_me = 5
        no_players_in_pot = 6
        my_SPR = 17.236666666666665
        my_SPR_before_any_betting = 17.236666666666665
        SPR_of_table_not_including_me ={1: 0, 2: 15.162222222222223, 3: 6.011111111111111, 4: 5.245555555555556, 5: 8.668888888888889, 6: 31.73222222222222}
        bet_tracker = {3: False, 4: False, 5: False, 6: False, 1: False, 2: False}
        am_i_in_position_to_bettor = False
        extra_information = {'my_on_flop_action': False, 'i_bet_on_flop': False, 'opp_bet_on_flop': False,
                             'checked_on_flop': False, 'i_bet_on_turn': False, 'opp_bet_on_turn': True,
                             'checked_on_turn': False, 'my_on_river_action': 'FOLD'}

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
                                                                       no_players_to_act_ahead_of_me, my_SPR,
                                                                       my_SPR_before_any_betting,
                                                                       has_it_been_three_bet,
                                                                       no_players_in_pot,
                                                                       SPR_of_table_not_including_me,
                                                                       am_i_in_position_to_bettor, bet_tracker)
        breakpoint()
        assert action_on_flop == 'CALL'
        assert check_raise_hand_condition

    # dr1 21:10 scenario11
    def test_bot_run_scenario11(self):
        """
        I will change it so that a 3-gapper is NOT considered a tone.
        e.g. Q 8 2 will be DRY, and NOT one-toned. I believe it is one-toned test_new_bot_run (atm). Nope it was always dry.

        JJ7 and Q82

        I have J with 4 overs and Q 8.

        N.B. Top two pair on a dry_flop is STRONG, especially if one of the pairs is above 10.
        I won't rate it though, it is better to code out the scenarios, where I want top two pair on dry flop.

        V IMP AND INTERESTING;
        - If I am OOP to bettor, and it is just us two or even more to act behind, I prefer a RAISE!
        But if I am IP to bettor I prefer a CALL.
        OOP it is hard to play, so if I know I have at least 50% to hit nuts by river, and other flop i am likely good-
        then just go with it.
        """
        my_position = 2
        num_list = [13, 12, 11, 10, 8, 4]
        suit_list = ['H', 'H', 'H', 'S', 'H', 'D']
        big_blind = 0.6

        flop1, flop2 = [[11, 'S'], [11, 'D'], [7, 'C']], [[12, 'S'], [8, 'D'], [2, 'H']]
        pot_size = 14.4
        guy_to_right_bet_size = True  # this is correct
        has_it_been_three_bet = False
        no_players_to_act_ahead_of_me = 0
        no_players_in_pot = 2
        my_SPR = 10
        my_SPR_before_any_betting = 10
        SPR_of_table_not_including_me ={1: 0, 2: 0, 3: 7, 4: 0, 5: 0, 6: 0}
        bet_tracker = {3: True, 4: False, 5: False, 6: False, 1: False, 2: False}
        am_i_in_position_to_bettor = False
        extra_information = {'my_on_flop_action': False, 'i_bet_on_flop': False, 'opp_bet_on_flop': False,
                             'checked_on_flop': False, 'i_bet_on_turn': False, 'opp_bet_on_turn': True,
                             'checked_on_turn': False, 'my_on_river_action': 'FOLD'}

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
                                                                       no_players_to_act_ahead_of_me, my_SPR,
                                                                       my_SPR_before_any_betting,
                                                                       has_it_been_three_bet,
                                                                       no_players_in_pot,
                                                                       SPR_of_table_not_including_me,
                                                                       am_i_in_position_to_bettor, bet_tracker)
        breakpoint()
        assert action_on_flop == 'CALL'
        assert check_raise_hand_condition

# dr1 22:12 scenario12
    def test_bot_run_scenario12(self):
        """
        I took over to raise a BET but should be a call, i am quite sure the BOT calls.

        Indeed it calls. My hand is actually NOT super strong - I only have overpairs on the other board.
        """
        my_position = 4
        num_list = [13, 13, 12, 11, 11, 5]
        suit_list = ['S', 'D', 'D', 'S', 'C', 'D']
        big_blind = 0.6

        flop1, flop2 = [[9, 'S'], [6, 'H'], [4, 'D']], [[13, 'H'], [10, 'S'], [8, 'D']]
        pot_size = 5.4
        guy_to_right_bet_size = True  # this is correct
        has_it_been_three_bet = False
        no_players_to_act_ahead_of_me = 4
        no_players_in_pot = 5
        my_SPR = 20
        my_SPR_before_any_betting = 10
        SPR_of_table_not_including_me ={1: 10, 2: 10, 3: 17, 4: 0, 5: 0, 6: 0}
        bet_tracker = {3: False, 4: False, 5: False, 6: False, 1: False, 2: True}
        am_i_in_position_to_bettor = +True
        extra_information = {'my_on_flop_action': False, 'i_bet_on_flop': False, 'opp_bet_on_flop': False,
                             'checked_on_flop': False, 'i_bet_on_turn': False, 'opp_bet_on_turn': True,
                             'checked_on_turn': False, 'my_on_river_action': 'FOLD'}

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
                                                                       no_players_to_act_ahead_of_me, my_SPR,
                                                                       my_SPR_before_any_betting,
                                                                       has_it_been_three_bet,
                                                                       no_players_in_pot,
                                                                       SPR_of_table_not_including_me,
                                                                       am_i_in_position_to_bettor, bet_tracker)
        breakpoint()
        assert action_on_flop == 'CALL'
        assert check_raise_hand_condition

# dr1 25:55 scenario13
    def test_bot_run_scenario13(self):
        """
        I have the world;
        - one flop trips tcp with 4 overcards.
        - Other flop I have nut wrap with second nut flush (and top pair nut not as important) - nothing completed.

        Codewise, add it to trips tcp 4 or more overs, if I have ANY flush draw higher than 10 and any wrap.
        Or nut wrap and any flush draw -> Check raise and GET IT IN.
        Or nut wrap on rainbow board with overpair / top two pair

        It is just check calling a BET.
        """
        my_position = 2
        num_list = [14, 12, 11, 10, 6, 3]
        suit_list = ['H', 'C', 'C', 'H', 'C', 'D']
        big_blind = 0.6

        flop1, flop2 = [[11, 'D'], [11, 'H'], [4, 'S']], [[14, 'C'], [13, 'D'], [8, 'C']]
        pot_size = 4.5
        guy_to_right_bet_size = True  # this is correct
        has_it_been_three_bet = False
        no_players_to_act_ahead_of_me = 0
        no_players_in_pot = 2
        my_SPR = 35
        my_SPR_before_any_betting = 20
        SPR_of_table_not_including_me ={1: 0, 3: 20, 4: 0, 5: 0, 6: 0}
        bet_tracker = {3: True, 4: False, 5: False, 6: False, 1: False, 2: True}
        am_i_in_position_to_bettor = False
        extra_information = {'my_on_flop_action': False, 'i_bet_on_flop': False, 'opp_bet_on_flop': False,
                             'checked_on_flop': False, 'i_bet_on_turn': False, 'opp_bet_on_turn': True,
                             'checked_on_turn': False, 'my_on_river_action': 'FOLD'}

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
                                                                       no_players_to_act_ahead_of_me, my_SPR,
                                                                       my_SPR_before_any_betting,
                                                                       has_it_been_three_bet,
                                                                       no_players_in_pot,
                                                                       SPR_of_table_not_including_me,
                                                                       am_i_in_position_to_bettor, bet_tracker)
        breakpoint()
        assert action_on_flop == 'CALL'
        assert check_raise_hand_condition