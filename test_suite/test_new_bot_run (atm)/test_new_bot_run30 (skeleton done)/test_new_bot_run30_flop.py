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


    # scenario1 5:42
    def test_bot_run_scenario1(self):
        """
        Add middle set with top set blocker, since I removed rating middle set
        as top set if top set is blocked somewhat.

        I like the fold in this case so playwise nothing to change.

        But adding attribute:
        flopped_middle_set_with_top_set_blockers_flop1
        """
        my_position = 1
        num_list = [13, 11, 9, 6, 6, 5]
        suit_list = ['H', 'D', 'C', 'S', 'D', 'D']
        big_blind = 0.6

        flop1, flop2 = [[11, 'S'], [6, 'C'], [4, 'C']], [[12, 'S'], [9, 'S'], [4, 'H']]
        pot_size = 2.4
        total_pot_incl_bets = 4.8
        biggest_bet = 2.3999999999999915
        chips_detection = {1: False, 2: False, 3: False, 4: False, 5: False, 6: True}
        guy_to_right_bet_size = True
        has_it_been_three_bet = False
        fold_tracker = {2: True, 3: True, 4: False, 5: False, 6: False, 1: False}
        no_players_to_act_ahead_of_me = 2
        no_players_in_pot = 4
        my_SPR_before_any_betting = 26.25
        SPR_of_table_not_including_me = {2: 0.0, 3: 0.0, 4: 23.15, 5: 30.01, 6: 40.88}
        am_i_in_position_to_bettor = False
        extra_information = {'my_on_flop_action': 'FOLD', 'i_bet_on_flop': False, 'opp_bet_on_flop': False,
                             'checked_on_flop': False, 'pos_of_bettor_on_flop': 6, 'pot_size_on_flop': 2.4,
                             'total_pot_incl_bets_on_flop': 4.8, 'i_bet_on_turn': False, 'opp_bet_on_turn': True,
                             'checked_on_turn': False, 'pos_of_bettor_on_turn': 5, 'pot_size_on_turn': 12.0,
                             'total_pot_incl_bets_on_turn': 24.0}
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


 # scenario2 7:21
    def test_bot_run_scenario2(self):
        """
        TODO: NOTHING TO DO; JUST TO NOTE WHY PLAYING HIGH CARDS IS IMPORTANT.
        And having it is better than drawing; unless the draw is MONSTER.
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


 # scenario3 15:19
    def test_bot_run_scenario3(self):
        """
        TODO: NOTHING TO DO I THINK, WHEN I LOOK AT IT AGAIN

        Not so easy to code up, but I would call in real life,
        and look on turn, and check if I am calling as I would.
        """
        my_position = 1
        num_list = [13, 12, 9, 7, 5, 5]
        suit_list = ['C', 'H', 'D', 'H', 'S', 'D']
        big_blind = 0.6

        flop1, flop2 = [[7, 'D'], [4, 'D'], [3, 'S']], [[13, 'H'], [11, 'S'], [10, 'C']]
        pot_size = 3.0
        total_pot_incl_bets = 5.0
        biggest_bet = 2.0
        chips_detection = {1: False, 2: False, 3: False, 4: False, 5: False, 6: True}
        guy_to_right_bet_size = True
        has_it_been_three_bet = False
        fold_tracker = {2: False, 3: True, 4: False, 5: True, 6: False, 1: False}
        no_players_to_act_ahead_of_me = 2
        no_players_in_pot = 4
        my_SPR_before_any_betting = 21.68
        SPR_of_table_not_including_me = {2: 11.03, 3: 0.0, 4: 22.1, 5: 0.0, 6: 20.39}
        am_i_in_position_to_bettor = False
        extra_information = {'my_on_flop_action': 'FOLD', 'i_bet_on_flop': False, 'opp_bet_on_flop': False,
                             'checked_on_flop': False, 'pos_of_bettor_on_flop': 6, 'pot_size_on_flop': 3.0,
                             'total_pot_incl_bets_on_flop': 5.0}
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


 # scenario4 19:36
    def test_bot_run_scenario4(self):
        """
        Semi-bluff for sure in real life; I interfered and did
        and semi-bluff worked.

        Could code it up short-handed? I think so.

        ACTUALLY after some thought:
        CODEWISE:
        - Short handed if bcp one flop and other I have nut flush draw, last to act -> BET
        - If full-ring, only bet if IP and I am blocking the top card, e.g. 10 10 K and I have K in my hand
        and of course nut flush draw on other board that's NOT COMPLETED.

        TODO: consider adding that non-paired card higher than 10?
        """
        my_position = 6
        num_list = [13, 12, 9, 8, 4, 2]
        suit_list = ['C', 'H', 'S', 'S', 'C', 'D']
        big_blind = 0.6

        flop1, flop2 = [[14, 'C'], [7, 'H'], [2, 'C']], [[13, 'H'], [10, 'H'], [10, 'D']]
        pot_size = 3.15
        total_pot_incl_bets = 3.15
        biggest_bet = 0
        chips_detection = {6: False, 1: False, 2: False, 3: False, 4: False, 5: False}
        guy_to_right_bet_size = False
        has_it_been_three_bet = False
        fold_tracker = {1: True, 2: True, 3: False, 4: True, 5: False, 6: False}
        no_players_to_act_ahead_of_me = 0
        no_players_in_pot = 0
        my_SPR_before_any_betting = 18.71
        SPR_of_table_not_including_me = {1: 0.0, 2: 0.0, 3: 30.43, 4: 0.0, 5: 37.0}
        am_i_in_position_to_bettor = False
        extra_information = {'my_on_flop_action': 'CALL', 'i_bet_on_flop': False, 'opp_bet_on_flop': False,
                             'checked_on_flop': True, 'pos_of_bettor_on_flop': None, 'pot_size_on_flop': 3.15,
                             'total_pot_incl_bets_on_flop': 3.15, 'i_bet_on_turn': False, 'opp_bet_on_turn': False,
                             'checked_on_turn': True, 'pos_of_bettor_on_turn': None, 'pot_size_on_turn': 2.25,
                             'total_pot_incl_bets_on_turn': 2.25, 'my_on_river_action': 'CALL'}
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


 # scenario5 21:24
    def test_bot_run_scenario5(self):
        """
        Check if I had the nut heart draw too, that I would be calling
        once - I would for sure in real life and defo think i should.
        Given we have high SPR.
        (Nope it is currently folding)

        CODEWISE:
        - nut wrap with nut flush draw one flop
        - inside straight draw and flush draw higher than 10 other flop
        - SPR >= 4 for both myself and opp (does this matter really? - no, so no need to code)

        NOTE!!!! I am changing it in the below so that I have nut flush draw; change it from 2 of D to 2 of H.

        ADDING:
            - That if no situations are hit in the straight_completed function, it continues flowing through the rest
            of the flop_analysis function
            - It wasn't recognising my having K Q J on A 10 as having nut wrap.
                THERE WAS A SMALL BUG! -FIXED NOW.

        TODO: worth considering turns where I would continue!
        """
        my_position = 1
        num_list = [13, 12, 12, 11, 3, 2]
        suit_list = ['H', 'C', 'D', 'S', 'S', 'H']
        big_blind = 0.6

        flop1, flop2 = [[14, 'H'], [10, 'C'], [5, 'H']], [[9, 'D'], [8, 'D'], [6, 'C']]
        pot_size = 9.6
        total_pot_incl_bets = 19.2
        biggest_bet = 9.600000000000009
        chips_detection = {1: False, 2: False, 3: False, 4: True, 5: False, 6: False}
        guy_to_right_bet_size = True
        has_it_been_three_bet = False
        fold_tracker = {2: True, 3: True, 4: False, 5: True, 6: True, 1: False}
        no_players_to_act_ahead_of_me = 0
        no_players_in_pot = 2
        my_SPR_before_any_betting = 6.24
        SPR_of_table_not_including_me = {2: 0.0, 3: 0.0, 4: 9.78, 5: 2.88, 6: 11.78}
        am_i_in_position_to_bettor = False
        extra_information = {'my_on_flop_action': 'FOLD', 'i_bet_on_flop': False, 'opp_bet_on_flop': False,
                             'checked_on_flop': False, 'pos_of_bettor_on_flop': 4, 'pot_size_on_flop': 9.6,
                             'total_pot_incl_bets_on_flop': 19.2, 'i_bet_on_turn': False, 'opp_bet_on_turn': False,
                             'checked_on_turn': True, 'pos_of_bettor_on_turn': None, 'pot_size_on_turn': 3.15,
                             'total_pot_incl_bets_on_turn': 3.15, 'my_on_river_action': 'CALL'}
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


 # scenario6 27:07
    def test_bot_run_scenario6(self):
        """
        TODO: FIXED (ever negative biggest_bet detected I'll set it to pot_size)
            EMERGENCY!!! - IT IS NOT DETECTING BIGGEST_BET CORRECTLY I BELIEVE
            Yes another negative bet, which has been fixed.

        Indeed it is. otherwise it 100% would not call there.
        """
        my_position = 3
        num_list = [14, 9, 7, 4, 3, 2]
        suit_list = ['S', 'C', 'C', 'H', 'H', 'H']
        big_blind = 0.6

        flop1, flop2 = [[12, 'C'], [8, 'S'], [4, 'D']], [[13, 'C'], [9, 'D'], [8, 'H']]
        pot_size = 1.2
        total_pot_incl_bets = 1.2
        biggest_bet = 0
        # stack_tracker_start_of_street is: {3: 57.3, 4: 0, 5: 0, 6: 78.74, 1: 2.0, 2: 127.92}
        # stack_tracker_my_turn is: {3: 57.3, 4: 0, 5: 0, 6: 78.74, 1: 11.32, 2: 0}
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


 # scenario7 45:30
    def test_bot_run_scenario7(self):
        """
        Why was it betting out, and now raising???
        Bug-ish, towards top of analysis on flop it checked if I had top set one flop,
        and set on other board where something is completed then BET.
        But it didn't check that on the flop where I have top set that nothign is completed.

        It did detect a 3-bet when it was my turn again.


        I do like a CALL if it has not been 3-bet.
        """
        my_position = 2
        num_list = [12, 11, 11, 9, 8, 2]
        suit_list = ['D', 'C', 'D', 'S', 'S', 'C']
        big_blind = 0.6

        flop1, flop2 = [[14, 'H'], [11, 'H'], [10, 'H']], [[11, 'S'], [5, 'S'], [3, 'S']]
        pot_size = 3.6
        total_pot_incl_bets = 28.8
        biggest_bet = 18.0
        chips_detection = {2: True, 3: True, 4: False, 5: False, 6: True, 1: False}
        guy_to_right_bet_size = True
        has_it_been_three_bet = False
        fold_tracker = {3: False, 4: True, 5: True, 6: False, 1: True, 2: False}
        no_players_to_act_ahead_of_me = 0
        no_players_in_pot = 3
        my_SPR_before_any_betting = 16.5
        SPR_of_table_not_including_me = {3: 16.28, 4: 34.62, 5: 20.98, 6: 10.76, 1: 30.99}
        am_i_in_position_to_bettor = False
        extra_information = {'my_on_flop_action': 'BET', 'i_bet_on_flop': True, 'opp_bet_on_flop': False,
                             'checked_on_flop': False, 'pos_of_bettor_on_flop': 6, 'pot_size_on_flop': 3.6,
                             'total_pot_incl_bets_on_flop': 28.8, 'i_bet_on_turn': False, 'opp_bet_on_turn': True,
                             'checked_on_turn': False, 'pos_of_bettor_on_turn': 1, 'pot_size_on_turn': 12.6,
                             'total_pot_incl_bets_on_turn': 33.3, 'my_on_river_action': 'CALL'}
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


 # scenario8 48:00
    def test_bot_run_scenario8(self):
        """
        Special condition to call rather than raise?

        Idea is that if other board flush completed, it could pair, so better to call.

        CODEWISE:
        - quads one flop
        - flush completed on other, someone has bet and I am IP to bettor, CALL only.
        - Important that I don't have ANYTHING on flush completed board, because then I would WANT TO RAISE!
        """
        my_position = 6
        num_list = [14, 10, 7, 6, 2, 2]
        suit_list = ['S', 'C', 'H', 'S', 'S', 'D']
        big_blind = 0.6

        flop1, flop2 = [[6, 'H'], [2, 'H'], [2, 'C']], [[13, 'H'], [10, 'H'], [4, 'H']]
        pot_size = 4.5
        total_pot_incl_bets = 7.5
        biggest_bet = 3.0
        chips_detection = {6: False, 1: False, 2: False, 3: False, 4: False, 5: True}
        guy_to_right_bet_size = True
        has_it_been_three_bet = False
        fold_tracker = {1: False, 2: False, 3: False, 4: False, 5: False, 6: False}
        no_players_to_act_ahead_of_me = 4
        no_players_in_pot = 6
        my_SPR_before_any_betting = 15.0
        SPR_of_table_not_including_me = {1: 14.95, 2: 26.13, 3: 15.21, 4: 7.3, 5: 24.1}
        am_i_in_position_to_bettor = True
        extra_information = {'my_on_flop_action': 'BET', 'i_bet_on_flop': True, 'opp_bet_on_flop': False,
                             'checked_on_flop': False, 'pos_of_bettor_on_flop': 5, 'pot_size_on_flop': 4.5,
                             'total_pot_incl_bets_on_flop': 7.5}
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


 # scenario9 49:17
    def test_bot_run_scenario9(self):
        """
        Special condition again?
        I want an overpair to hit on the 9.
        100% special condition, watch how it was played out.
        no way I would have gotten value had I bet the flop.

        CODEWISE:
        - quads one flop, and house with nut house other flop.

        """
        my_position = 5
        num_list = [13, 9, 9, 8, 5, 2]
        suit_list = ['C', 'C', 'D', 'H', 'D', 'H']
        big_blind = 0.6

        flop1, flop2 = [[9, 'H'], [9, 'S'], [2, 'S']], [[8, 'C'], [2, 'C'], [2, 'HD']]
        pot_size = 7.2
        total_pot_incl_bets = 7.2
        biggest_bet = 0
        chips_detection = {5: False, 6: False, 1: False, 2: False, 3: False, 4: False}
        guy_to_right_bet_size = False
        has_it_been_three_bet = False
        fold_tracker = {6: False, 1: False, 2: False, 3: False, 4: False, 5: False}
        no_players_to_act_ahead_of_me = 1
        no_players_in_pot = 0
        my_SPR_before_any_betting = 9.19
        SPR_of_table_not_including_me = {6: 9.18, 1: 16.17, 2: 9.34, 3: 4.4, 4: 14.87}
        am_i_in_position_to_bettor = False
        extra_information = {'my_on_flop_action': 'BET', 'i_bet_on_flop': True, 'opp_bet_on_flop': False,
                             'checked_on_flop': False, 'pos_of_bettor_on_flop': None, 'pot_size_on_flop': 7.2,
                             'total_pot_incl_bets_on_flop': 7.2}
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


# scenario10 50:57
    def test_bot_run_scenario10(self):
        """
        Should be raising (I think) - for sure.

        There is no/not many or any hands that has me in bad shape :)
        Even any sets, unless he has sets on both flops then fine
        it's just a cooler, but for sure I should raise I believe.

        CODEWISE:
        - nut AKQJ10 wrap on both flops, top two pair on both flops; at least one is rainbow
        - nothing completed on both.
        """
        my_position = 4
        num_list = [14, 13, 12, 11, 10, 7]
        suit_list = ['C', 'H', 'C', 'C', 'C', 'C']
        big_blind = 0.6

        flop1, flop2 = [[12, 'S'], [11, 'D'], [6, 'C']], [[14, 'D'], [10, 'H'], [5, 'H']]
        pot_size = 6.3
        total_pot_incl_bets = 12.6
        biggest_bet = 6.300000000000001
        chips_detection = {4: False, 5: False, 6: False, 1: False, 2: True, 3: False}
        guy_to_right_bet_size = True
        has_it_been_three_bet = False
        fold_tracker = {5: False, 6: False, 1: False, 2: False, 3: True, 4: False}
        no_players_to_act_ahead_of_me = 3
        no_players_in_pot = 5
        my_SPR_before_any_betting = 12.41
        SPR_of_table_not_including_me = {5: 10.32, 6: 17.17, 1: 10.51, 2: 4.86, 3: 16.83}
        am_i_in_position_to_bettor = True
        extra_information = {'my_on_flop_action': 'CALL', 'i_bet_on_flop': False, 'opp_bet_on_flop': True,
                             'checked_on_flop': False, 'pos_of_bettor_on_flop': 2, 'pot_size_on_flop': 6.3,
                             'total_pot_incl_bets_on_flop': 12.6}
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


# scenario11 52:57
    def test_bot_run_scenario11(self):
        """
        TODO: CHANGE BELOW

        Don't like this lead given we have high SPR.
        And more importantly because we don't have much
        on the other flop - nothing at all in fact and there is
        an overcard to any card in our hand - this is never a
        good scenario if we don't have any draws or anything,
        as we are in very bad shape.

        In fairness if you look at how the hand played out
        on turn I am free-rolling him to any 4 or 8.
        But I still don't love this play.
        I would love it IF I WAS IN POSITION!!!!
        BUT OOP DON'T LOVE IT.

        TODO: (R)!!! V IMP
            Should make it a rule only to LEAD OUT only strong
            hands on BOTH boards/flops.
            ONE TO THINK ABOUT, BECAUSE I DON'T ACTUALLY HATE THE BET WHEN LOOKING A SECOND TIME GIVEN SPR.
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


# scenario12 54:01
    def test_bot_run_scenario12(self):
        """
        TODO: CHANGE BELOW

        I think I like a lead here with 10 J being blocked,
        one of the 10 and one of the J.

        Also this specific scenario has been seen before where
        I have AKQJ10 wrap with nut straight at the moment
        on rainbow flop; quite hard to beat me.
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


# scenario13 56:04
    def test_bot_run_scenario13(self):
        """
        TODO: FIXED, MONITOR! but provision put in place

            CHIPS DETECTION DID NOT DETECT BET.

            ADDING, a check at the end- see the function bet_check() in app.py
            TODO: I've commented it out, because it causes issues.... as pot_size and total_pot_size are not the same at times when no one bet

        """
        my_position = 6
        num_list = [14, 12, 10, 9, 3, 2]
        suit_list = ['C', 'H', 'D', 'C', 'H', 'H']
        big_blind = 0.6

        flop1, flop2 = [[8, 'C'], [4, 'S'], [2, 'S']], [[13, 'S'], [13, 'H'], [12, 'C']]
        pot_size = 8.4
        total_pot_incl_bets = 12.6
        biggest_bet = 4.200000000000003
        chips_detection = {6: False, 1: False, 2: False, 3: False, 4: False, 5: True}
        guy_to_right_bet_size = True
        has_it_been_three_bet = False
        fold_tracker = {1: True, 2: False, 3: True, 4: False, 5: False, 6: False}
        no_players_to_act_ahead_of_me = 2
        no_players_in_pot = 4
        my_SPR_before_any_betting = 9.18
        SPR_of_table_not_including_me = {1: 0.0, 2: 9.46, 3: 0.0, 4: 4.84, 5: 12.33}
        am_i_in_position_to_bettor = True
        extra_information = {'my_on_flop_action': 'CALL', 'i_bet_on_flop': False, 'opp_bet_on_flop': True,
                             'checked_on_flop': False, 'pos_of_bettor_on_flop': 5, 'pot_size_on_flop': 8.4,
                             'total_pot_incl_bets_on_flop': 12.6, 'i_bet_on_turn': False, 'opp_bet_on_turn': False,
                             'checked_on_turn': True, 'pos_of_bettor_on_turn': None, 'pot_size_on_turn': 5.25,
                             'total_pot_incl_bets_on_turn': 5.25, 'my_on_river_action': 'FOLD'}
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


# scenario14 57:07
    def test_bot_run_scenario14(self):
        """
        TODO: CHANGE BELOW

        Watch how the whole hand is played out.

        Gives rise to an important concept; LOWER SETS
        are okay to bet IN POSITION!
        But not OOP.
        They play super well IP because you have more information.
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



# scenario15 1:06:00
    def test_bot_run_scenario15(self):
        """
        TODO: CHANGE BELOW

        FOLDING TO A FAKE BET, because something broke.
        It's because you need to add all_in detection!!!
        Add it please.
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


# scenario16 1:12:48
    def test_bot_run_scenario16(self):
        """
        Interesting semi-bluff, I stopped it manually
        but it would have worked, i actually don't hate it at all
        in position!

        Idea is that quite hard for someone to have it since it
        is bcp and can apply pressure on future streets if I hit
        my straight.

        I don't hate it, I don't love it full-ring, so for full-ring
        let's say we do it if ALL cards are above 10 and it is bottom card paired.
        Exactly like in this scenario.

        AHH HOLD ON, IT'S BECAUSE no_players_in_pot = 0 n the logs.

        NICEE IT IS NOT BETTING OUT IF FULL-RING, which is what I'd expect :)

        Nothing to do- I've adjusted no_players_in_pot
        """
        my_position = 6
        num_list = [14, 12, 6, 5, 3, 3]
        suit_list = ['S', 'D', 'C', 'S', 'H', 'D']
        big_blind = 0.6

        flop1, flop2 =  [[13, 'S'], [4, 'C'], [2, 'D']], [[11, 'C'], [10, 'D'], [10, 'S']]
        pot_size = 16.2
        total_pot_incl_bets = 16.2
        biggest_bet = 0
        chips_detection = {6: False, 1: False, 2: False, 3: False, 4: False, 5: False}
        guy_to_right_bet_size = False
        has_it_been_three_bet = False
        fold_tracker = {1: False, 2: False, 3: False, 4: False, 5: False, 6: False}
        no_players_to_act_ahead_of_me = 0
        no_players_in_pot = 5
        my_SPR_before_any_betting = 9.06
        SPR_of_table_not_including_me = {1: 7.61, 2: 1.7, 3: 2.92, 4: 6.09, 5: 4.49}
        am_i_in_position_to_bettor = False
        extra_information = {'my_on_flop_action': 'BET', 'i_bet_on_flop': True, 'opp_bet_on_flop': False,
                             'checked_on_flop': False, 'pos_of_bettor_on_flop': None, 'pot_size_on_flop': 16.2,
                             'total_pot_incl_bets_on_flop': 16.2}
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


# scenario17 1:15:44
    def test_bot_run_scenario17(self):
        """
        Why is real bet being detected??

        TODO: MONITOR; there was a time when guy_to_right_bet_size or biggest_bet set wrongly or initialised wrongs but has been corrected now.
            this could be why
        Weird it says fake bet detected in logs, but guy_to_right_bet_size = True??

        And even if it is bet, I should call?? Let's address this first.
        Yes it's even folding now when I run it.

        Okay yes I just didn't have nut flush only coded in board_paired function
        """
        my_position = 4
        num_list = [14, 10, 10, 9, 6, 5]
        suit_list = ['H', 'S', 'H', 'S', 'D', 'C']
        big_blind = 0.6

        flop1, flop2 = [[13, 'H'], [12, 'H'], [6, 'H']], [[11, 'D'], [11, 'H'], [7, 'S']]
        pot_size = 18.0
        total_pot_incl_bets = 24.6
        biggest_bet = 3.3000000000000114
        chips_detection = {4: False, 5: False, 6: False, 1: True, 2: False, 3: True}
        guy_to_right_bet_size = True
        has_it_been_three_bet = False
        fold_tracker = {5: False, 6: False, 1: False, 2: True, 3: False, 4: False}
        no_players_to_act_ahead_of_me = 2
        no_players_in_pot = 5
        my_SPR_before_any_betting = 9.48
        SPR_of_table_not_including_me = {5: 0.07, 6: 1.22, 1: 2.68, 2: 5.67, 3: 3.81}
        am_i_in_position_to_bettor = True
        extra_information = {'my_on_flop_action': 'FOLD', 'i_bet_on_flop': False, 'opp_bet_on_flop': False,
                             'checked_on_flop': False, 'pos_of_bettor_on_flop': 3, 'pot_size_on_flop': 18.0,
                             'total_pot_incl_bets_on_flop': 24.6}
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