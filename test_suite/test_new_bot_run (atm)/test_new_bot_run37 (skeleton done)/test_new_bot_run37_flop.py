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


    # scenario1 4:25
    def test_bot_run_scenario1(self):
        """
        TODO: change below

        I bet manually, check I bot is betting.
        One factor is that it is quite dry- even though I don't have much on the other board;
        I like coding out this specific scenario, where the top pair on the other
        board is either in my hand or on the other flop too- both rainbow etc.

        Since I dont' have much on the other flop.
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

    # scenario1 9:50
    def test_bot_run_scenario2(self):
        """
        TODO: change below

        If other flop is NOT completed 100% you should bet here, with trips non-shared.
        And checked to you in ANY POSITION.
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


# scenario1 9:50
    def test_bot_run_scenario3(self):
        """
        TODO: change below

        It is temping to bet here as a SEMI-BLUFF; I don't love it because I have literally NOTHING
        on the other baord, and the other board is likely to complete/draw heavy, no overpair or pairs at all
        in fact I have an underpair of 4's to the board, which is not good.

        So, this is very much a SEMI-BLUFF, if someone shows a lot of interest, FOLD if you get
        raised.
        Can see the river, you are indeed losing to another A Q, but they have something decent on the
        other board, and were waitning to raise.

        MORAL: CHECK THAT I AM EITHER BETTING THE FLOP OR TURN BUT NOT*** BOTH
        I PREFER THE TURN ONCE EVERYONE HAS CHECKED ON THE FLOP AND IT'S BEEN CHECKED TO ME.
        Then on the river, call a bet if I still have nuts on one board;

        N.B. if other board something completes like flush, and I am IP heads up on the river
        and it is checked to me, 100% bet.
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

    # scenario4 20:44
    def test_bot_run_scenario4(self):
        """
        TODO: change below

        Check why I am calling here, I don't love it but I don't hate it either.
        I don't love it because i am OOP.
        I also don't love it because I am not drawing to the nuts with straight draws.

        I don't hate it because my equity is not bad, and a lot of the hearts are accounted for.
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

    # scenario5 21:49
    def test_bot_run_scenario5(self):
        """
        TODO: change below

        Check why I am betting here.

        I don't hate it at all. But make sure it is for the right reasons.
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

    # scenario3 23:01
    def test_new_bot_run_scenario6(self):
        """
        TODO: FIXED
            EMERGENCY - BET WAS NOT DETECTED. check why and fix it.

        Ahh, total_pot_incl_bets = 18
        pot_size = 3
        biggest_bet = 0.12 ????

        It is because biggest_bet calculation was calculated as last of the stack_tracker differences,
        rather than taking the largest diff, but now I've changed it to take the largest diff.
        """

    # scenario4 CONTINUATION from scenario6 above
    def test_new_bot_run_scenario7(self):
        """
        Even though the bug in scenario6 has been resolved.
        There is still an issue it would have hit with the bug fix, and I believe I hit it later on.

        The issue is that his stack is reported as 1.55 rather than 155 on first time on street.
        And then on stack tracker my turn it is detected as 1.43;

        So the difference is 0.12, but in fact it went from 155 to 143,
        so the bet is actually 12.
        And he happens to be the last guy's stack, which is why the biggest_bet was set at 0.12.

        TODO: it's because there is no decimal point, so I believe I hard code it in.
            if I am going to play bigger tables, I defo should not hard code that.

            FIX: N.B. not too often someone's stack will be a whole number.
            Can put in these checks:
            1) if it puts their stack to less than 1; then DO NOT divide it by 100
            2) if 3 or more players has stack size >= their stack/10, then DO NOT divide by 100
            you can check start of street stacks so you have more stacks ot work with.
        """


# scenario6 25:55
    def test_bot_run_scenario6(self):
        """
        TODO: change below

        Check it is betting, I like a bet here.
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


# scenario7 33:05
    def test_bot_run_scenario7(self):
        """
        TODO: change below

        Very specific one to add, if you are full-ring last to act.

        Think about blockers if you had that you would BET this with.
        Look at guy betting, everyone folded; it's because it's so hard to have something
        super strong here unless you have the nut striaght with the nut flush re-draw.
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


# scenario8 39:23
    def test_bot_run_scenario8(self):
        """
        TODO: change below

        Code roughly this SPR on the flop, <= 5?

        SHould get it in - middle set with top set blocker.
        Other flop top pair, flush draw higher than 10, inside straight draw.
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


# scenario9 41:43
    def test_bot_run_scenario9(self):
        """
        TODO: change below

        Should get this in if SPR <= 4;
        given my blockers and equity.

        This SPR will be quite common when playing 0.2/0.4 or 0.3/0.6 so worth coding up.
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


# scenario10 54:23
    def test_bot_run_scenario10(self):
        """
        TODO: change below

        SPR <= 4/5 I think it's right to get it in.
        Have a think, but it worked out in this hand.

        N.B. one consideration is that we are NOT multiway? I prefer it like that.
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


# scenario11 55:29
    def test_bot_run_scenario11(self):
        """
        TODO: change below

        SPR <= 4/5 I like getting it in here for sure.

        Look at what he has - a cautionary tale about having middle set with top set blocker.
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


# scenario12 58:12
    def test_bot_run_scenario12(self):
        """
        TODO: change below

        Another one to add to special case, where quads but the paired card is low, and the intention
        is for a higher card to hit and someone to have an overhouse.

        Other board you should have some draws, and ideally it is not completed**
        Like in this case, inside straight draw and backdoor flush draws.

        TODO: Watch the turn and river, and put in provisions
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


# scenario13 1:00:42
    def test_bot_run_scenario13(self):
        """
        TODO: change below

        TODO: watch the turn and river.

        I like the turn call (I think) even if he had bigger stack, or I would say especially if he had bigger stack.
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


# scenario14 1:08:52
    def test_bot_run_scenario14(self):
        """
        TODO: change below

        I like a bet from one of the later positions after it was checked on the flop,
        I wouldn't love it too much if I was first to act.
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


# scenario15 1:11:04
    def test_bot_run_scenario15(self):
        """
        TODO: change below

        I intervened manually or was playing manually, check what the bot would do.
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


# scenario16 1:34:39
    def test_bot_run_scenario16(self):
        """
        TODO: change below
            EMERGENCY!! NEED TO THINK ABOUT HOW TO HANDLE THIS
                trouble is that i don't know whether to divide one by 100 or multiply other by 100

        stack_tracker_start_of_street is: {3: 95.81, 4: 93.2, 5: 257.84, 6: 18.78, 1: 94.91, 2: 1.65}
        stack_tracker_my_turn is: {3: 95.81, 4: 93.2, 5: 257.84, 6: 18.78, 1: 94.91, 2: 157.8}

        Guy in position 2 bet, and his stack first time on street is 165

        CONSIDER ADDING PROVISION:
        -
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