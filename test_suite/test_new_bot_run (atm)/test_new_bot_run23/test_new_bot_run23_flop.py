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


    # scenario1 14:48
    def test_bot_run_scenario1(self):
        """
        Should call multiple people and I have top set on one board. And SPR >= 4
        Other flop NOT completed***

        Don't want to be getting rolled.

        Should check that SPR is also >= 4]

        """
        my_position = 3
        num_list = [13, 13, 11, 8, 7, 6]
        suit_list = ['S', 'H', 'H', 'H', 'H', 'C']
        big_blind = 0.2

        flop1, flop2 = [[13, 'D'], [12, 'S'], [10, 'D']], [[11, 'C'], [9, 'D'], [6, 'D']]
        pot_size = 2.1
        chips_detection = {3: False, 4: False, 5: True, 6: False, 1: True, 2: True}
        guy_to_right_bet_size = True
        has_it_been_three_bet = False
        no_players_to_act_ahead_of_me = 1
        no_players_in_pot = 5
        my_SPR_before_any_betting = 18.88
        SPR_of_table_not_including_me = {4: 4.48, 5: 17.25, 6: 7.5, 1: 11.79, 2: 4.96}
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


# scenario1 28:19
    def test_bot_run_scenario2(self):
        """
        Both flops bcp, one is pretty closed (Q J J) and that is the one I have trips bcp,
        but I don't have house.

        I am last to act checked to me, should BET as semi bluff.

        Check SPR >= 4
        """
        my_position = 6
        num_list = [13, 11, 10, 9, 6, 2]
        suit_list = ['H', 'C', 'D', 'H', 'S', 'H']
        big_blind = 0.2

        flop1, flop2 = [[8, 'S'], [3, 'S'], [3, 'D']], [[12, 'D'], [11, 'S'], [11, 'H']]
        pot_size = 1.75
        total_pot_incl_bets = 1.75
        biggest_bet = 0
        chips_detection = {6: False, 1: False, 2: False, 3: False, 4: False, 5: False}
        guy_to_right_bet_size = False
        has_it_been_three_bet = False
        fold_tracker = {1: False, 2: True, 3: False, 4: False, 5: False, 6: False}
        no_players_to_act_ahead_of_me = 0
        no_players_in_pot = 5
        my_SPR_before_any_betting = 22.66
        SPR_of_table_not_including_me = {1: 5.89, 2: 0.0, 3: 7.31, 4: 19.38, 5: 6.08}
        am_i_in_position_to_bettor = False
        extra_information = {'my_on_flop_action': 'CALL', 'i_bet_on_flop': False, 'opp_bet_on_flop': False,
                             'checked_on_flop': True, 'pos_of_bettor_on_flop': None, 'i_bet_on_turn': False,
                             'opp_bet_on_turn': True, 'checked_on_turn': False, 'pos_of_bettor_on_turn': 5,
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


    # scenario3 35:20
    def test_bot_run_scenario3(self):
        """
        I am last to act, my middle set is blocking other flop's closed straight completed.
        Board where I have set nothing is completed; say it's flush draw flop and I have flush draw
        or rainbow.

        Checked to me, IP, BET.
        """
        my_position = 6
        num_list = [9, 8, 6, 6, 4, 2]
        suit_list = ['S', 'H', 'S', 'D', 'S', 'H']
        big_blind = 0.2

        flop1, flop2 = [[7, 'H'], [4, 'H'], [3, 'S']], [[14, 'S'], [6, 'C'], [2, 'S']]
        pot_size = 3.6
        total_pot_incl_bets = 3.6
        biggest_bet = 0
        chips_detection = {6: False, 1: False, 2: False, 3: False, 4: False, 5: False}
        guy_to_right_bet_size = False
        has_it_been_three_bet = False
        fold_tracker = {1: False, 2: False, 3: False, 4: False, 5: False, 6: False}
        no_players_to_act_ahead_of_me = 0
        no_players_in_pot = 6
        my_SPR_before_any_betting = 10.94
        SPR_of_table_not_including_me = {1: 5.12, 2: 2.24, 3: 5.95, 4: 6.42, 5: 2.36}
        am_i_in_position_to_bettor = False
        extra_information = {'my_on_flop_action': 'CALL', 'i_bet_on_flop': False, 'opp_bet_on_flop': False,
                             'checked_on_flop': True, 'pos_of_bettor_on_flop': None, 'i_bet_on_turn': False,
                             'opp_bet_on_turn': True, 'checked_on_turn': False, 'pos_of_bettor_on_turn': 5,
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


# scenario4 37:27
    def test_bot_run_scenario4(self):
        """
        I am IP (second last to act in this case) full ring.

        Trips 3 or more overs, other one I have nut flush blocker flush completed;
        checked to me -> BET.
        """
        my_position = 5
        num_list = [13, 10, 10, 9, 8, 7]
        suit_list = ['S', 'C', 'D', 'D', 'C', 'C']
        big_blind = 0.2

        flop1, flop2 = [[7, 'D'], [7, 'S'], [5, 'S']], [[14, 'S'], [12, 'S'], [8, 'S']]
        pot_size = 1.5
        total_pot_incl_bets = 1.5
        biggest_bet = 0
        chips_detection = {5: False, 6: False, 1: False, 2: False, 3: False, 4: False}
        guy_to_right_bet_size = False
        has_it_been_three_bet = False
        fold_tracker = {6: False, 1: False, 2: False, 3: False, 4: False, 5: False}
        no_players_to_act_ahead_of_me = 1
        no_players_in_pot = 6
        my_SPR_before_any_betting = 27.09
        SPR_of_table_not_including_me = {6: 13.09, 1: 5.21, 2: 14.27, 3: 15.25, 4: 5.49}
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


# scenario4 40:59
    def test_bot_run_scenario5(self):
        """
        Top set one board (it is one-toned ish?) K Q 3 with two hearts.

        Other flop I have nut straight on rainbow flop.
        Crucially the lower straight is already complete, which is what makes my hand VERY strong imo.

        Should get it in for sure.

        CODEWISE:
        - Top set nothing completed
        - Other flop open-ended_straight draw on rainbow flop.

        BET and be willing to get it in multi-way.
        Heads up if raised I think call once? But would you fold any turns? No. So get it in.

        N.B. the code flows through A2345 straight completed.
        So I am going to add the above towards the top of the overall flop analysis function.
        """
        my_position = 3
        num_list = [13, 13, 9, 7, 6, 5]
        suit_list = ['S', 'D', 'D', 'S', 'D', 'S']
        big_blind = 0.2

        flop1, flop2 = [[13, 'C'], [12, 'H'], [3, 'H']], [[14, 'S'], [5, 'C'], [4, 'H']]
        pot_size = 2.4
        total_pot_incl_bets = 2.4
        biggest_bet = 0
        chips_detection = {3: False, 4: False, 5: False, 6: False, 1: False, 2: False}
        guy_to_right_bet_size = False
        has_it_been_three_bet = False
        fold_tracker = {4: False, 5: False, 6: False, 1: False, 2: False, 3: False}
        no_players_to_act_ahead_of_me = 3
        no_players_in_pot = 6
        my_SPR_before_any_betting = 16.5
        SPR_of_table_not_including_me = {4: 8.43, 5: 3.19, 6: 8.28, 1: 10.25, 2: 3.06}
        am_i_in_position_to_bettor = False
        extra_information = {'my_on_flop_action': 'CALL', 'i_bet_on_flop': False, 'opp_bet_on_flop': False,
                             'checked_on_flop': True, 'pos_of_bettor_on_flop': None, 'i_bet_on_turn': False,
                             'opp_bet_on_turn': True, 'checked_on_turn': False, 'pos_of_bettor_on_turn': 3,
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


# scenario6 49:39
    def test_bot_run_scenario6(self):
        """

        CODEWISE:
        - A2345 straight one board (closed), with two pair with top air ace of course.
        It does have a flush draw that I do not have.

        Other flop I have nut A2345 wrap, with baby flush draw.
        I also have two pair with top pair.

        What makes this hand quite strong is that I have two-pair with top pair with Ace.
        So make sure to code this in.


        N.B I'm introducing a low cards nut wrap for this scenario as I've come across it a few times now;
            e.g. A Q 4; and I have 2 3 5 ; the nut wrap atm would be K J 10.
            But so would 2 3 5; but the latter isn't currently recognised as nut wrap, so I'll create a new attribute
        What is also missing is the nut wrap with A on flop, so added that.

        """
        my_position = 3
        num_list = [14, 9, 5, 4, 3, 2]
        suit_list = ['S', 'S', 'C', 'S', 'C', 'H']
        big_blind = 0.2

        flop1, flop2 = [[14, 'H'], [4, 'H'], [2, 'D']], [[14, 'D'], [12, 'C'], [4, 'C']]
        pot_size = 3.6
        total_pot_incl_bets = 3.6
        biggest_bet = 0
        chips_detection = {3: False, 4: False, 5: False, 6: False, 1: False, 2: False}
        guy_to_right_bet_size = False
        has_it_been_three_bet = False
        fold_tracker = {4: False, 5: False, 6: False, 1: False, 2: False, 3: False}
        no_players_to_act_ahead_of_me = 3
        no_players_in_pot = 6
        my_SPR_before_any_betting = 10.97
        SPR_of_table_not_including_me = {4: 3.36, 5: 6.2, 6: 4.54, 1: 14.16, 2: 10.94}
        am_i_in_position_to_bettor = False
        extra_information = {'my_on_flop_action': 'CALL', 'i_bet_on_flop': False, 'opp_bet_on_flop': False,
                             'checked_on_flop': True, 'pos_of_bettor_on_flop': None, 'i_bet_on_turn': True,
                             'opp_bet_on_turn': False, 'checked_on_turn': False, 'pos_of_bettor_on_turn': None,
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


# scenario7 51:23
    def test_bot_run_scenario7(self):
        """
        I have nut straight closed A2345 (123 on flop and I have 45)

        Other flop trips bcp. checked to me, OOP full ring, I should bet for sure to see
        where I am and also for equity.

        Just to note that I do have two overcards to the non-paired card.
        I would say BET regardless, this is a feeler bet but also value in some way.

        CODEWISE:
        - nut straight closed
        - tips bcp
        - checked to you in any position, SPR >= 9 -> BET
        """
        my_position = 2
        num_list = [14, 10, 8, 6, 5, 4]
        suit_list = ['D', 'C', 'H', 'S', 'S', 'D']
        big_blind = 0.2

        flop1, flop2 = [[9, 'C'], [5, 'C'], [5, 'H']], [[14, 'H'], [3, 'H'], [2, 'C']]
        pot_size = 2.4
        total_pot_incl_bets = 2.4
        biggest_bet = 0
        chips_detection = {2: False, 3: False, 4: False, 5: False, 6: False, 1: False}
        guy_to_right_bet_size = False
        has_it_been_three_bet = False
        fold_tracker = {3: False, 4: False, 5: False, 6: False, 1: False, 2: False}
        no_players_to_act_ahead_of_me = 4
        no_players_in_pot = 6
        my_SPR_before_any_betting = 16.88
        SPR_of_table_not_including_me = {3: 4.88, 4: 9.13, 5: 6.65, 6: 21.5, 1: 16.67}
        am_i_in_position_to_bettor = False
        extra_information = {'my_on_flop_action': 'CALL', 'i_bet_on_flop': False, 'opp_bet_on_flop': False,
                             'checked_on_flop': True, 'pos_of_bettor_on_flop': None, 'i_bet_on_turn': True,
                             'opp_bet_on_turn': False, 'checked_on_turn': False, 'pos_of_bettor_on_turn': None,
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


# scenario8 1:12:48
    def test_bot_run_scenario8(self):
        """
        Second nut flush draw with bottom set nothing completed flop.

        Other flop I have trips bcp, with literally one overcard, K K K in my hadn and K is the overcard.
        BET to see where I am; I would check my SPR >= 3
        """
        my_position = 2
        num_list = [13, 13, 13, 4, 2, 2]
        suit_list = ['S', 'H', 'D', 'H', 'C', 'D']
        big_blind = 0.2

        flop1, flop2 = [[6, 'H'], [4, 'D'], [4, 'S']], [[9, 'D'], [3, 'D'], [2, 'H']]
        pot_size = 1.2
        total_pot_incl_bets = 1.2
        biggest_bet = 0
        chips_detection = {2: False, 3: False, 4: False, 5: False, 6: False, 1: False}
        guy_to_right_bet_size = False
        has_it_been_three_bet = False
        fold_tracker = {3: False, 4: True, 5: False, 6: True, 1: False, 2: False}
        no_players_to_act_ahead_of_me = 2
        no_players_in_pot = 4
        my_SPR_before_any_betting = 38.45
        SPR_of_table_not_including_me = {3: 31.9, 4: 0.0, 5: 8.74, 6: 0.0, 1: 35.96}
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


# scenario9 1:23:40
    def test_bot_run_scenario9(self):
        """
        I have open-ended nut straight draw with nut flush draw one flop.

        Other flop I have top pair on 'one-toned'/two-toned flop.
        Where J 4 3 ; I coded this up where there are two lower cards, in this case if I
        have A K Q J 10 it is strong, because on the turn I have good chance of turning something strong.
        Worth noting there is a flush draw on the flop which I don't have.

        Anyway, BET to see where I am.

        CODEWISE:
        - open-ended nut straight draw with nut flush draw one flop
        - other flop top pair on two low cards board, I do have inside straight draw in this case;
        but more so I have overcards to the board; say at least 3 overs that DO NOT complete the straight,
        i.e. are 4 or more away.
        """
        my_position = 2
        num_list = [14, 12, 11, 10, 7, 5]
        suit_list = ['S', 'H', 'C', 'C', 'D', 'S']
        big_blind = 0.2

        flop1, flop2 = [[11, 'H'], [4, 'D'], [3, 'H']], [[11, 'S'], [9, 'S'], [5, 'H']]
        pot_size = 5.0
        total_pot_incl_bets = 5.0
        biggest_bet = 0
        chips_detection = {2: False, 3: False, 4: False, 5: False, 6: False, 1: False}
        guy_to_right_bet_size = False
        has_it_been_three_bet = False
        fold_tracker = {3: False, 4: False, 5: True, 6: False, 1: False, 2: False}
        no_players_to_act_ahead_of_me = 3
        no_players_in_pot = 5
        my_SPR_before_any_betting = 8.66
        SPR_of_table_not_including_me = {3: 3.28, 4: 24.18, 5: 0.0, 6: 6.63, 1: 8.98}
        am_i_in_position_to_bettor = False
        extra_information = {'my_on_flop_action': 'CALL', 'i_bet_on_flop': False, 'opp_bet_on_flop': False,
                             'checked_on_flop': True, 'pos_of_bettor_on_flop': None, 'i_bet_on_turn': False,
                             'opp_bet_on_turn': True, 'checked_on_turn': False, 'pos_of_bettor_on_turn': 2,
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