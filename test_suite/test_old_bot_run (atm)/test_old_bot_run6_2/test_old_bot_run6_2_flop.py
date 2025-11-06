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


    # scenario1 02:49
    def test_bot_run_scenario1(self):
        """
        I would BET, important I am 'in_position' in this case I am third last to act in 6 way.
        Nut flush draw and inside straight draw to nuts, other flop top two pair on one-toned flop;
        N.B. in these cases where two pair, should have high cards to accompany, like A Q 10 in this case in my hand
        so it is quite strong.

        CODEWISE;
        - Nut flush draw with inside straight draw one flop
        - Other flop top two pair rainbow flop nothing completed -> BET
        (In particular if IP; in this case 6 players and I am third last to act)

        IT is betting in_position :) so just add to 6 players and I'm third last to act to the scenario.
        """
        my_position = 4
        num_list = [14, 12, 10, 8, 3, 2]
        suit_list = ['S', 'S', 'S', 'C', 'S', 'S']
        big_blind = 0.2

        flop1, flop2 = [[10, 'H'], [8, 'S'], [4, 'D']], [[13, 'S'], [12, 'D'], [6, 'S']]
        pot_size = 2.1
        total_pot_incl_bets = 2.1
        biggest_bet = 0
        chips_detection = {4: False, 5: False, 6: False, 1: False, 2: False, 3: False}
        guy_to_right_bet_size = False
        has_it_been_three_bet = False
        fold_tracker = {5: False, 6: False, 1: False, 2: False, 3: False, 4: False}
        no_players_to_act_ahead_of_me = 2
        no_players_in_pot = 6
        my_SPR_before_any_betting = 0.14
        SPR_of_table_not_including_me = {5: 0.38, 6: 0.18, 1: 0.03, 2: 0.04, 3: 0.27}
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


# scenario2 14:39
    def test_bot_run_scenario2(self):
        """
        I would call this IP to bettor for sure.
        Other flop not completed.

        I have house with overhouse avail, other board not completed and IP to bettor.
        It has been bet but not three bet.

        I think what makes this worth calling is that all the cards are high where the board is paired.

        ADDING: board paired with all cards >= 10
        is_board_paired_with_all_nums_ten_or_higher_flop_gen
        """
        my_position = 6
        num_list = [12, 11, 10, 7, 6, 3]
        suit_list = ['H', 'H', 'S', 'D', 'H', 'D']
        big_blind = 0.2

        flop1, flop2 = [[14, 'H'], [13, 'C'], [2, 'C']], [[12, 'C'], [10, 'D'], [10, 'C']]
        pot_size = 4.5
        total_pot_incl_bets = 6.75
        biggest_bet = 2.25
        chips_detection = {6: False, 1: False, 2: False, 3: False, 4: False, 5: True}
        guy_to_right_bet_size = True
        has_it_been_three_bet = False
        fold_tracker = {1: False, 2: False, 3: True, 4: False, 5: False, 6: False}
        no_players_to_act_ahead_of_me = 3
        no_players_in_pot = 5
        my_SPR_before_any_betting = 6.96
        SPR_of_table_not_including_me = {1: 18.62, 2: 7.29, 3: 0.0, 4: 2.23, 5: 13.86}
        am_i_in_position_to_bettor = True
        extra_information = {'my_on_flop_action': 'FOLD', 'i_bet_on_flop': False, 'opp_bet_on_flop': False,
                             'checked_on_flop': False, 'pos_of_bettor_on_flop': 5, 'i_bet_on_turn': False,
                             'opp_bet_on_turn': True, 'checked_on_turn': False, 'pos_of_bettor_on_turn': 5,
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


# scenario3 24:09
    def test_bot_run_scenario3(self):
        """
        TODO: add scenario below
        Same spot as previously where short stack BET, and I would ordinarily BET this if checked to me I think
        (check that I do).


        So not bad spot to raise;
        Somehow I want to 'ignore' a BET from a short stack, and if it says BET if checked to me, then I should BET with this.
        V IMP, need to be careful not to do this with SEMI-BLUFFS;
        TODO: add semi-bluff distinction, there is for sure an appetite for this.

        ADDING; adding if I am SEMI-BLUFFING***

        Have a think about the best way to organise it.
        """
        my_position = 4
        num_list = [14, 12, 11, 10, 9, 5]
        suit_list = ['H', 'D', 'S', 'C', 'S', 'C']
        big_blind = 0.2

        flop1, flop2 = [[10, 'H'], [8, 'D'], [3, 'C']], [[14, 'C'], [12, 'H'], [3, 'S']]
        pot_size = 3.0
        total_pot_incl_bets = 9
        biggest_bet = 3.0
        chips_detection = {4: False, 5: False, 6: False, 1: True, 2: False, 3: True}
        guy_to_right_bet_size = True
        has_it_been_three_bet = False
        fold_tracker = {5: False, 6: False, 1: False, 2: True, 3: False, 4: False}
        no_players_to_act_ahead_of_me = 2
        no_players_in_pot = 5
        my_SPR_before_any_betting = 9.12
        SPR_of_table_not_including_me = {5: 26.94, 6: 11.61, 1: 2.25, 2: 6.15, 3: 22.55}
        am_i_in_position_to_bettor = True
        extra_information = {'my_on_flop_action': 'CALL', 'i_bet_on_flop': False, 'opp_bet_on_flop': True,
                             'checked_on_flop': False, 'pos_of_bettor_on_flop': 3, 'i_bet_on_turn': False,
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



# scenario4 25:48
    def test_bot_run_scenario4(self):
        """
        Should call this rather than bet it is a special scenario.

        CODEWISE:
        Changed so that if I have nut flush and top set, and other flop is nothing is completed, then check.
        As I am not scared of seeing a turn and it hides my nut flush ;)
        """
        my_position = 2
        num_list = [14, 11, 10, 10, 8, 6]
        suit_list = ['D', 'H', 'H', 'C', 'C', 'D']
        big_blind = 0.2

        flop1, flop2 = [[8, 'S'], [6, 'C'], [2, 'C']], [[10, 'D'], [5, 'D'], [3, 'D']]
        pot_size = 5.4
        total_pot_incl_bets = 5.4
        biggest_bet = 0
        chips_detection = {2: False, 3: False, 4: False, 5: False, 6: False, 1: False}
        guy_to_right_bet_size = False
        has_it_been_three_bet = False
        fold_tracker = {3: False, 4: False, 5: False, 6: False, 1: False, 2: False}
        no_players_to_act_ahead_of_me = 4
        no_players_in_pot = 6
        my_SPR_before_any_betting = 4.81
        SPR_of_table_not_including_me = {3: 15.14, 4: 6.21, 5: 1.45, 6: 3.17, 1: 12.74}
        am_i_in_position_to_bettor = False
        extra_information = {'my_on_flop_action': 'BET', 'i_bet_on_flop': True, 'opp_bet_on_flop': False,
                             'checked_on_flop': False, 'pos_of_bettor_on_flop': None, 'i_bet_on_turn': False,
                             'opp_bet_on_turn': True, 'checked_on_turn': False, 'pos_of_bettor_on_turn': 3,
                             'my_on_river_action': 'FOLD'}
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


# scenario5 26:59
    def test_bot_run_scenario5(self):
        """
        I should raise this, or at least CALL a bet on the turn given SPR.
        Raise because top set nothing completed one board.
        Other one I have overpair and two inside straight draws to the nuts; about 50%?

        CODEWISE:
        - top set on any flop nothing complete
        - Other flop I have overpair and two inside straight draws on rainbow flop.
        Should BET and be glad to get it in.

        ADDING new attribute: two inside nut straight draws; reason being I think sometimes my
        inside straight draw is NOT to the nuts.

        TODO: JUST A NOTE, if you want to be tighter since we are on the flop; you can code it
            such that if it is a rainbow flop, or flush draw flop but you have the flush draw then
            get it in otherwise call to be sure.
        """
        my_position = 1
        num_list = [14, 12, 11, 11, 8, 7]
        suit_list = ['S', 'C', 'S', 'H', 'H', 'S']
        big_blind = 0.2

        flop1, flop2 = [[10, 'C'], [6, 'H'], [4, 'D']], [[11, 'D'], [10, 'S'], [6, 'D']]
        pot_size = 2.5
        total_pot_incl_bets = 5.0
        biggest_bet = 2.5
        chips_detection = {1: False, 2: False, 3: False, 4: False, 5: True, 6: False}
        guy_to_right_bet_size = True
        has_it_been_three_bet = False
        fold_tracker = {2: False, 3: False, 4: False, 5: False, 6: True, 1: False}
        no_players_to_act_ahead_of_me = 3
        no_players_in_pot = 5
        my_SPR_before_any_betting = 11.87
        SPR_of_table_not_including_me = {2: 32.51, 3: 13.22, 4: 2.94, 5: 6.66, 6: 0.0}
        am_i_in_position_to_bettor = False
        extra_information = {'my_on_flop_action': 'CALL', 'i_bet_on_flop': False, 'opp_bet_on_flop': True,
                             'checked_on_flop': False, 'pos_of_bettor_on_flop': 5, 'i_bet_on_turn': False,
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


# scenario6 35:14
    def test_bot_run_scenario6(self):
        """
        In position you can torture others, can BET this if checked to me.

        CODEWISE:
        - A2345 straight completed and I have two pair with Ace pair.
        - Other flop one-toned flush and I have flush draw above ten and top pair;
        should add that all the cards are at least 4 away from each other - it is dry in this sense.

        ADDING new attribute to say that all three cards have a gap of 4 between each or more.
        """
        my_position = 6
        num_list = [14, 13, 10, 8, 5, 4]
        suit_list = ['H', 'H', 'S', 'S', 'S', 'S']
        big_blind = 0.2

        flop1, flop2 = [[14, 'C'], [4, 'C'], [3, 'S']], [[13, 'S'], [6, 'C'], [2, 'S']]
        pot_size = 1.2
        total_pot_incl_bets = 1.2
        biggest_bet = 0
        chips_detection = {6: False, 1: False, 2: False, 3: False, 4: False, 5: False}
        guy_to_right_bet_size = False
        has_it_been_three_bet = False
        fold_tracker = {1: False, 2: False, 3: False, 4: False, 5: False, 6: False}
        no_players_to_act_ahead_of_me = 0
        no_players_in_pot = 6
        my_SPR_before_any_betting = 23.98
        SPR_of_table_not_including_me = {1: 65.14, 2: 26.77, 3: 8.55, 4: 26.31, 5: 8.08}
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


# scenario7 39:33
    def test_bot_run_scenario7(self):
        """
        TODO: COME BACK, not sure. I don't hate the fold here, there are better spots.
            below has been changed.

        Interesting one.

        I have nut straight closed with higher straight draw, and 10 or higher flush draw.
        And other fop I have nothing but nut flush blocker (I don't actually have the flush draw).

        Last guy BET. I think folding is okay.

        I don't hate a call if IN POSITION, but OOP is awkward hard to continue if he say bets when flush completes.
        """
        my_position = 3
        num_list = [13, 12, 9, 7, 5, 2]
        suit_list = ['D', 'C', 'H', 'C', 'S', 'C']
        big_blind = 0.2

        flop1, flop2 = [[8, 'C'], [6, 'S'], [4, 'C']], [[14, 'D'], [9, 'S'], [6, 'D']]
        pot_size = 1.5
        total_pot_incl_bets = 2.5
        biggest_bet = 1.0
        chips_detection = {3: False, 4: False, 5: False, 6: True, 1: False, 2: False}
        guy_to_right_bet_size = True
        has_it_been_three_bet = False
        fold_tracker = {4: False, 5: False, 6: False, 1: True, 2: True, 3: False}
        no_players_to_act_ahead_of_me = 2
        no_players_in_pot = 4
        my_SPR_before_any_betting = 22.27
        SPR_of_table_not_including_me = {4: 51.28, 5: 20.85, 6: 9.18, 1: 18.61, 2: 3.31}
        am_i_in_position_to_bettor = False
        extra_information = {'my_on_flop_action': 'FOLD', 'i_bet_on_flop': False, 'opp_bet_on_flop': False,
                             'checked_on_flop': False, 'pos_of_bettor_on_flop': 6, 'i_bet_on_turn': False,
                             'opp_bet_on_turn': True, 'checked_on_turn': False, 'pos_of_bettor_on_turn': 2,
                             'my_on_river_action': 'BET'}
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