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



# scenario1 4:00
    def test_bot_run_scenario1(self):
        """
        I should have BET or check raised for sure!

        I have nut straight closed one flop, other one nut flush draw, overpair and inside straight draw to the nuts.

        ADDING: should consider adding 'overpair_that_completes_no_straight';
        have not added this attribute.
        """
        my_position = 1
        num_list = [14, 12, 12, 10, 9, 5]
        suit_list = ['H', 'S', 'C', 'H', 'C', 'S']
        big_blind = 0.4

        flop1, flop2 = [[8, 'D'], [7, 'S'], [6, 'D']], [[8, 'C'], [6, 'H'], [2, 'H']]
        pot_size = 2.0
        total_pot_incl_bets = 4.4
        biggest_bet = 1.2000000000000002
        chips_detection = {1: False, 2: False, 3: False, 4: False, 5: True, 6: True}
        guy_to_right_bet_size = True
        has_it_been_three_bet = False
        fold_tracker = {2: False, 3: True, 4: True, 5: False, 6: False, 1: False}
        no_players_to_act_ahead_of_me = 1
        no_players_in_pot = 4
        my_SPR_before_any_betting = 23.75
        SPR_of_table_not_including_me = {2: 13.71, 3: 0.0, 4: 0.0, 5: 21.86, 6: 23.81}
        am_i_in_position_to_bettor = False
        extra_information = {'my_on_flop_action': 'CALL', 'i_bet_on_flop': False, 'opp_bet_on_flop': True,
                             'checked_on_flop': False, 'pos_of_bettor_on_flop': 6, 'i_bet_on_turn': False,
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


# scenario2 15:18
    def test_bot_run_scenario2(self):
        """
        Just to note that nut AKQJ10 straight and top two pair on the flop can be good.

        Crucially, my SPR is around 5-6, at this SPR I should be willing to get it in.

        My top two pair is Q 6 on Q 6 5 ; this look familiar; I've come across this where there is a
        high top num and the other two are small. This makes my top two quite a bit stronger, and less prone to getting
        outdrawn by straights with high cards...

        It's just calling, which I don't hate, and then get it in on the turn when the flush on my AKQJ10 straight misses.

        N.B in this particular scenario I like a raise because someone bet half pot (sign of weakness).

        I don't hate a call, it's probably better in the long term.

        Let's add a turn scenario to check that I do get it in on the turn.
        """
        my_position = 2
        num_list = [14, 12, 7, 7, 6, 3]
        suit_list = ['S', 'C', 'H', 'C', 'D', 'S']
        big_blind = 0.4

        flop1, flop2 = [[13, 'D'], [11, 'C'], [10, 'D']], [[12, 'H'], [6, 'H'], [5, 'S']]
        pot_size = 7.2
        total_pot_incl_bets = 7.2
        biggest_bet = 0
        chips_detection = {2: False, 3: True, 4: False, 5: False, 6: True, 1: False}
        guy_to_right_bet_size = True
        has_it_been_three_bet = False
        fold_tracker = {3: False, 4: True, 5: True, 6: False, 1: False, 2: False}
        no_players_to_act_ahead_of_me = 0
        no_players_in_pot = 3
        my_SPR_before_any_betting = 6.42
        SPR_of_table_not_including_me = {3: 4.16, 4: 0.0, 5: 0.0, 6: 7.81, 1: 4.65}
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


# scenario3 17:29
    def test_bot_run_scenario3(self):
        """
        I would definitely CALL this bet in position.
        The important thing is having two pair with top pair on the other flop.
        With inside straight draw. As this comes in.

        Then let's check on the turn that I would have gotten it in.
        """
        my_position = 6
        num_list = [14, 10, 8, 6, 3, 2]
        suit_list = ['H', 'D', 'D', 'S', 'S', 'S']
        big_blind = 0.4

        flop1, flop2 = [[7, 'C'], [5, 'C'], [4, 'D']], [[8, 'C'], [4, 'H'], [3, 'C']]
        pot_size = 8.0
        total_pot_incl_bets = 14.4
        biggest_bet = 3.2
        chips_detection = {6: False, 1: False, 2: False, 3: False, 4: True, 5: True}
        guy_to_right_bet_size = True
        has_it_been_three_bet = False
        fold_tracker = {1: False, 2: False, 3: True, 4: False, 5: False, 6: False}
        no_players_to_act_ahead_of_me = 2
        no_players_in_pot = 5
        my_SPR_before_any_betting = 10.12
        SPR_of_table_not_including_me = {1: 2.85, 2: 2.35, 3: 0.0, 4: 6.23, 5: 3.83}
        am_i_in_position_to_bettor = True
        extra_information = {'my_on_flop_action': 'FOLD', 'i_bet_on_flop': False, 'opp_bet_on_flop': False,
                             'checked_on_flop': False, 'pos_of_bettor_on_flop': 5}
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


# scenario4 25:14
    def test_bot_run_scenario4(self):
        """
        I should be raising and getting it in.

        CODEWISE:
        - Should code this scenario up specifically where i have A K J on Q 10 9 rainbow; this is very powerful.
        (i.e. straight with higher straight redraw)
        - Other board nut wrap, overpair, backdoor nut flush draw. (either overpair or backdoor flush say)
        Then get it in.
        """
        my_position = 1
        num_list = [14, 14, 13, 11, 10, 8]
        suit_list = ['C', 'D', 'D', 'C', 'S', 'D']
        big_blind = 0.4

        flop1, flop2 = [[12, 'S'], [10, 'H'], [9, 'D']], [[12, 'H'], [11, 'H'], [5, 'D']]
        pot_size = 3.0
        total_pot_incl_bets = 6.0
        biggest_bet = 3.0
        chips_detection = {1: False, 2: False, 3: False, 4: False, 5: True, 6: False}
        guy_to_right_bet_size = True
        has_it_been_three_bet = False
        fold_tracker = {2: False, 3: True, 4: True, 5: False, 6: True, 1: False}
        no_players_to_act_ahead_of_me = 1
        no_players_in_pot = 3
        my_SPR_before_any_betting = 24.79
        SPR_of_table_not_including_me = {2: 7.7, 3: 0.0, 4: 0.0, 5: 26.82, 6: 0.0}
        am_i_in_position_to_bettor = False
        extra_information = {'my_on_flop_action': 'CALL', 'i_bet_on_flop': False, 'opp_bet_on_flop': True,
                             'checked_on_flop': False, 'pos_of_bettor_on_flop': 5, 'i_bet_on_turn': False,
                             'opp_bet_on_turn': True, 'checked_on_turn': False, 'pos_of_bettor_on_turn': 4,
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



# scenario4 34:27
    def test_bot_run_scenario5(self):
        """
        Should 100% be calling, open-ended straight draw with nut flush draw (it's actually second nut wrap).

        Other board I have a set on a straight completed board (also backdoor nut flush draw), but just code set.
        """
        my_position = 5
        num_list = [14, 12, 7, 7, 6, 3]
        suit_list = ['D', 'S', 'S', 'D', 'D', 'C']
        big_blind = 0.4

        flop1, flop2 = [[10, 'S'], [5, 'D'], [4, 'D']], [[10, 'C'], [8, 'D'], [7, 'C']]
        pot_size = 1.8
        total_pot_incl_bets = 3.0
        biggest_bet = 1.2
        chips_detection = {5: False, 6: False, 1: False, 2: False, 3: True, 4: False}
        guy_to_right_bet_size = True
        has_it_been_three_bet = False
        fold_tracker = {6: False, 1: True, 2: True, 3: False, 4: True, 5: False}
        no_players_to_act_ahead_of_me = 1
        no_players_in_pot = 3
        my_SPR_before_any_betting = 49.52
        SPR_of_table_not_including_me = {6: 7.58, 1: 0.0, 2: 0.0, 3: 38.22, 4: 0.0}
        am_i_in_position_to_bettor = True
        extra_information = {'my_on_flop_action': 'FOLD', 'i_bet_on_flop': False, 'opp_bet_on_flop': False,
                             'checked_on_flop': False, 'pos_of_bettor_on_flop': 3, 'i_bet_on_turn': True,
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


# scenario6 37:00
    def test_bot_run_scenario6(self):
        """
        TODO: COME BACK - see last sentence of this docstring. Really don't think it's worth the call

        I don't hate the fold, but in real life I would get this in given the extremely low SPR of opp.
        Or why is it not SEMI-=bluffing?

        I'll leave it to fold; if you think about it I've only put in 2 and I gain to win 3 at best, and risk to lose 10,
        is it worth it? NO.
        """
        my_position = 4
        num_list = [14, 14, 6, 4, 3, 2]
        suit_list = ['S', 'D', 'D', 'S', 'S', 'S']
        big_blind = 0.4

        flop1, flop2 = [[9, 'C'], [6, 'H'], [4, 'C']], [[14, 'H'], [12, 'C'], [8, 'D']]
        pot_size = 7.2
        chips_detection = {3: True, 5: False, 6: False, 1: False, 2: False}
        guy_to_right_bet_size = True
        has_it_been_three_bet = False
        no_players_to_act_ahead_of_me = 3
        no_players_in_pot = 5
        my_SPR_before_any_betting = 12
        SPR_of_table_not_including_me = {3: 8, 5: 16.15, 6: 21.37, 1: 0.0, 2: 20.81}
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


# scenario7 49:35
    def test_bot_run_scenario7(self):
        """
        Should be BETTING this;  as SEMI-BLUFF

        Codewise, if everyone SPR >= 2.5; and I have nut flush blocker and other board not completed -> BET if not bet before me.
        And say I am IP. Don't love doing this OOP.
        (Because if SPR higher I can apply more pressure on the turn)

        Actually just check my_spr_before_any_betting >= 6

        There was already code, but it checked whether lowest_SPR_of_others_in_pot >= 6,
        I've removed it and only checked my_SPR_before_any_betting >= 6;
        if you think about it, it makes sense to bluff this.

        I also changed it so that I am doing this only when IP.
        """
        my_position = 5
        num_list = [14, 13, 9, 5, 4, 3]
        suit_list = ['S', 'D', 'D', 'C', 'D', 'H']
        big_blind = 0.4

        flop1, flop2 = [[10, 'S'], [9, 'S'], [5, 'S']], [[10, 'C'], [7, 'H'], [4, 'H']]
        pot_size = 3.0
        total_pot_incl_bets = 3.4
        biggest_bet = 0.3999999999999999
        chips_detection = {5: False, 6: False, 1: False, 2: False, 3: False, 4: True}
        guy_to_right_bet_size = False
        has_it_been_three_bet = False
        fold_tracker = {6: False, 1: True, 2: True, 3: True, 4: False, 5: False}
        no_players_to_act_ahead_of_me = 1
        no_players_in_pot = 3
        my_SPR_before_any_betting = 24.44
        SPR_of_table_not_including_me = {6: 2.91, 1: 0.0, 2: 0.0, 3: 0.0, 4: 7.38}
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