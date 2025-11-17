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
        TODO: MONITOR
        HAVE A LOOK AT THE CLICKING? It didn't go up.
        One off glitch?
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


# scenario2 3:07
    def test_bot_run_scenario2(self):
        """
        Not the first time recently I hit this scenario where I have middle
        set with top set blocker either in my hand or on the other flop.
        Code up a new attribute.
        DONE;

        ADDED some scenarios where i have middle set with top set blocker
        ADDING also that if I am IP and checked to me that I am BETTING
        """
        my_position = 5
        num_list = [10, 9, 9, 6, 5, 2]
        suit_list = ['H', 'C', 'D', 'H', 'S', 'C']
        big_blind = 0.2

        flop1, flop2 = [[10, 'C'], [9, 'S'], [4, 'S']], [[11, 'D'], [8, 'S'], [3, 'H']]
        pot_size = 1.8
        total_pot_incl_bets = 5.4
        biggest_bet = 1.8000000000000043
        chips_detection = {5: False, 6: False, 1: True, 2: False, 3: False, 4: False}
        guy_to_right_bet_size = False
        has_it_been_three_bet = False
        fold_tracker = {6: False, 1: False, 2: False, 3: True, 4: True, 5: False}
        no_players_to_act_ahead_of_me = 1
        no_players_in_pot = 4
        my_SPR_before_any_betting = 15.39
        SPR_of_table_not_including_me = {6: 10.56, 1: 7.52, 2: 28.35, 3: 9.59, 4: 18.07}
        am_i_in_position_to_bettor = True
        extra_information = {'my_on_flop_action': 'FOLD', 'i_bet_on_flop': False, 'opp_bet_on_flop': False,
                             'checked_on_flop': False, 'pos_of_bettor_on_flop': 2, 'pot_size_on_flop': 1.8,
                             'total_pot_incl_bets_on_flop': 5.4}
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



# scenario3 4:21
    def test_bot_run_scenario3(self):
        """
        Is it really calling a 3-bet or biggest_bet misdetected?

        It should for sure fold to a 3-bet unless I have something
        very strong on other flop; but no, there is over num to
        any of my cards, and all I have is a baby flush draw -
        very weak.

        It misdetected the first '2' on the flop.
        So I'll add the scenario and check what it would have done.

        Right, how odd, it detected A 6 2 on the flop correctly, but misdetects it on the turn?
        I thought I am just adding the turn card to flop and not re-detecting flop**

        It did NOT detect 3-bet. I think it would now** atfer I changed things

        But if I change it manually,still calling a 3-bet, should not be.

        Ahh there is a specific scenario where I code if highest SPR of others is <= 3 (which it is exactly in this case) on the flop
        and other board nothing completed to call a 3-bet; but I've made it a bit stricter now to adding if I have anything rated on
        the other board to call a 3-bet.
        """
        my_position = 4
        num_list = [12, 11, 10, 9, 8, 2]
        suit_list = ['C', 'S', 'S', 'S', 'H', 'H']
        big_blind = 0.2

        flop1, flop2 = [[14, 'S'], [6, 'D'], [2, 'S']], [[9, 'D'], [8, 'D'], [8, 'C']]
        pot_size = 6.0
        total_pot_incl_bets = 30.0
        biggest_bet = 18.0
        chips_detection = {4: True, 5: True, 6: False, 1: False, 2: False, 3: False}
        guy_to_right_bet_size = True
        has_it_been_three_bet = True
        fold_tracker = {5: False, 6: True, 1: True, 2: True, 3: True, 4: False}
        no_players_to_act_ahead_of_me = 0
        no_players_in_pot = 2
        my_SPR_before_any_betting = 4.5
        SPR_of_table_not_including_me = {5: 3.0, 6: 2.11, 1: 8.36, 2: 2.71, 3: 5.25}
        am_i_in_position_to_bettor = False
        extra_information = {'my_on_flop_action': 'CALL', 'i_bet_on_flop': False, 'opp_bet_on_flop': True,
                             'checked_on_flop': False, 'pos_of_bettor_on_flop': 5, 'pot_size_on_flop': 6.0,
                             'total_pot_incl_bets_on_flop': 30.0}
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


# scenario5 8:06
    def test_bot_run_scenario5(self):
        """
        TODO: NOTHING LEFT TO DO;
            JUST TO EMPHASISE THIS SCENARIO AS IT HAS COME UP A FEW TIMES SIMILAR BEFORE

        QUITE IMPORTANT AND EASILY OVERLOOKED.

        THIS IS A WWEEEAAAKKK HAND OOP.

        IF IT WAS IP, THEN A CALL WOULD NOT BE SO BAD.

        But given I have nothing on the other flop and there is
        is an overcard to all my nums, and I just have baby flush draw
        EXACTLY like scenario3 above.

        IT IS FOLDING, WHICH IS GREAT.
        """
        my_position = 1
        num_list = [12, 11, 11, 10, 8, 5]
        suit_list = ['D', 'H', 'C', 'C', 'S', 'S']
        big_blind = 0.2

        flop1, flop2 = [[12, 'C'], [8, 'S'], [4, 'D']], [[13, 'C'], [9, 'D'], [8, 'H']]
        pot_size = 4.2
        total_pot_incl_bets = 8.4
        biggest_bet = 4.2
        chips_detection = {1: False, 2: False, 3: True, 4: False, 5: False, 6: False}
        guy_to_right_bet_size = True
        has_it_been_three_bet = False
        fold_tracker = {2: False, 3: False, 4: True, 5: True, 6: True, 1: False}
        no_players_to_act_ahead_of_me = 1
        no_players_in_pot = 3
        my_SPR_before_any_betting = 16.79
        SPR_of_table_not_including_me = {2: 9.35, 3: 2.74, 4: 11.45, 5: 4.55, 6: 1.08}
        am_i_in_position_to_bettor = False
        extra_information = {'my_on_flop_action': 'FOLD', 'i_bet_on_flop': False, 'opp_bet_on_flop': False,
                             'checked_on_flop': False, 'pos_of_bettor_on_flop': 3, 'pot_size_on_flop': 4.2,
                             'total_pot_incl_bets_on_flop': 8.4, 'i_bet_on_turn': True, 'opp_bet_on_turn': True,
                             'checked_on_turn': False, 'pos_of_bettor_on_turn': 2, 'pot_size_on_turn': 1.5,
                             'total_pot_incl_bets_on_turn': 25.5}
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


# scenario6 12:51
    def test_bot_run_scenario6(self):
        """
        TODO: (FIXED) - why is the 3-bet not being detected
            Weird I do get the "THREE BET DETECTED,HERE ARE THE DETAILS#"
            But then in the actual logs it says has_it_been_three_bet = False

            Ahhhhh it's because I reinitialise it after setting it...

            FIXED NOW.

        ALSO NOTE THE HAND AND THINK WHETHER IT'S WORTH CALLING ACTUALLY.
        SPR is not super with others in pot.
        """
        my_position = 6
        num_list = [13, 12, 11, 9, 4, 3]
        suit_list = ['D', 'H', 'C', 'S', 'C', 'S']
        big_blind = 0.2

        flop1, flop2 = [[12, 'H'], [4, 'H'], [2, 'C']]
        pot_size = 1.2
        total_pot_incl_bets = 7.2
        biggest_bet = 4.8
        chips_detection = {3: False, 4: False, 5: False, 6: False, 1: True, 2: True}
        guy_to_right_bet_size = True
        has_it_been_three_bet = False
        fold_tracker = {4: False, 5: False, 6: False, 1: False, 2: False, 3: False}
        no_players_to_act_ahead_of_me = 3
        no_players_in_pot = 6
        my_SPR_before_any_betting = 53.06
        SPR_of_table_not_including_me ={4: 33.12, 5: 20.43, 6: 31.71, 1: 10.78, 2: 5.55}
        am_i_in_position_to_bettor =True
        extra_information = {'my_on_flop_action': 'CALL', 'i_bet_on_flop': False, 'opp_bet_on_flop': True, 'checked_on_flop': False, 'pos_of_bettor_on_flop': 2, 'pot_size_on_flop': 1.2, 'total_pot_incl_bets_on_flop': 7.2}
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


# scenario6 17:18
    def test_bot_run_scenario7(self):
        """
        TODO: fixed - negative biggest_bet if you go forward a few secs.
            Yepp because of misdetection.. guy start of street stack is 19.1, then on my turn it is detected as 117 rather than 17 after calling bet of 2.1.
            ADDING:
            AFTER SOME THOUGHT;
                you can actually work out quite a lot without stacks, stacks should be the last thing to rely on.


        ADDING: biggest_bet as the smallest positive stack difference, and if none detected then set it to POT_SIZE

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