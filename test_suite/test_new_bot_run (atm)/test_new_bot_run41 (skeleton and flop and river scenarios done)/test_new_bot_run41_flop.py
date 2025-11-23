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


    # scenario1 00:27
    def test_bot_run_scenario1(self):
        """
        I like a bet here OOP full ring, as long as it's been checked to me.
        I would call a 3-bet.

        It is checking.

        CODEWISE:
        - AKQJ10 nut wrap with two pair on rainbow flop
        - Other flop AKQJ10 nut wrap, non rainbow flop; code two pair or overpair
        """
        my_position = 3
        num_list = [14, 13, 13, 11, 10, 8]
        suit_list = ['S', 'S', 'H', 'C', 'S', 'H']
        big_blind = 0.2

        flop1, flop2 = [[12, 'S'], [11, 'H'], [8, 'C']], [[12, 'D'], [10, 'D'], [7, 'C']]
        pot_size = 4.2
        total_pot_incl_bets = 5.1
        biggest_bet = 0
        chips_detection = {1: False, 2: False, 3: False, 4: False, 5: False, 6: False}
        guy_to_right_bet_size = False
        has_it_been_three_bet = False
        no_players_to_act_ahead_of_me = 3
        no_players_in_pot = 5
        my_SPR_before_any_betting = 6.3
        SPR_of_table_not_including_me = {2: 0.0, 3: 0.0, 4: 23.15, 5: 30.01, 6: 40.88}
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

    # scenario2 16:49
    def test_bot_run_scenario2(self):
        """

        Two things:
        1) check that I am betting - I like it here, but if raised then reconsider.
        2) It broke in the code if you fast forward a few seconds, or rather it hit that breakpoint,
        see if you can decipher it from this scenario.

        CODEWISE:
        - nut straight closed with higher straight re-draw with nut flush draw
        - Other flop completed in this case; or not completed and I have anything -> BET if not bet before me
        regardless of position and no. players in pot.
        - Add that I have THIRD NUT FLUSH. Or top set too -> get it in in this case.

        To note that this is very much a SEMI bluff. If someone raises you snap fold.
        But if you had two pair then can continue.
        """
        my_position = 2
        num_list = [14, 12, 8, 6, 5, 3]
        suit_list = ['H', 'C', 'C', 'D', 'H', 'S']
        big_blind = 0.2

        flop1, flop2 = [[14, 'D'], [4, 'H'], [2, 'H']], [[5, 'C'], [4, 'C'], [2, 'C']]
        pot_size = 3
        total_pot_incl_bets = 3
        biggest_bet = 0
        chips_detection = {1: False, 2: False, 3: False, 4: False, 5: False, 6: False}
        guy_to_right_bet_size = False
        has_it_been_three_bet = False
        no_players_to_act_ahead_of_me = 4
        no_players_in_pot = 6
        my_SPR_before_any_betting = 11
        SPR_of_table_not_including_me = {2: 0.0, 3: 0.0, 4: 23.15, 5: 30.01, 6: 40.88}
        am_i_in_position_to_bettor = False
        extra_information = {}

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
                                                                       no_players_to_act_ahead_of_me,
                                                                       my_SPR_before_any_betting,
                                                                       has_it_been_three_bet,
                                                                       no_players_in_pot,
                                                                       SPR_of_table_not_including_me,
                                                                       am_i_in_position_to_bettor, chips_detection)
        breakpoint()
        assert action_on_flop == 'BET'
        assert not check_raise_hand_condition



# scenario3 23:45
    def test_bot_run_scenario3(self):
        """
        TODO: change below - 2) done, need to do 1) (BOTH FIXED)
        TWO THINGS:
        1)
        Pointless calling if both flops are completed and I have nothing on either flops;
        WEIRD I do have provisions that says if both flops completed and I have nothing rated then treat it as a BET, even if it is min bet.
        OKAY logic was a bit off, but got it right now.

        2)
        Why is 3-bet being detected???
        (It's because one of the stacks was detected as 2: 73327.0 on start of street, then 2: 72.87 on my_turn.
        Then it multiplied 72.87 up to 7287)
        (FIXED- towards the top of validate_stacks, I referenced this scenario)
        """

    # scenario4 39:53
    def test_bot_run_scenario4(self):
        """
        Add to special scenario. ADDED.

        N.B.
        CODEWISE:
        - if lots of people ahead of my or behind me, and I have something strong on BOTH boards;
        You want to go for the check raise on this street or the next one.

        Look at how turn and river developed, given on the turn you were in a bit of trouble, but
        it's just a cooler, on the flop look how good you were, if the act did not hit on the turn, the guy
        would for sure continue too.
        """
        my_position = 2
        num_list = [13, 10, 10, 5, 4, 3]
        suit_list = ['D', 'C', 'D', 'D', 'S', 'C']
        big_blind = 0.2

        flop1, flop2 = [[11, 'H'], [10, 'H'], [5, 'C']], [[14, 'D'], [12, 'D'], [9, 'D']]
        pot_size = 1.5
        total_pot_incl_bets = 1.5
        biggest_bet = 0
        stack_tracker_start_of_street = {2: 45.94, 3: 27.44, 4: 120.54, 5: 31.12, 6: 29.85, 1: 72.48}
        stack_tracker_my_turn_on_flop = {2: 45.94, 3: 27.44, 4: 120.54, 5: 31.12, 6: 29.85, 1: 72.48}
        chips_detection = {2: False, 3: False, 4: False, 5: False, 6: False, 1: False}
        guy_to_right_bet_size = False
        has_it_been_three_bet = False
        fold_tracker = {3: False, 4: False, 5: False, 6: False, 1: False, 2: False}
        no_players_to_act_ahead_of_me = 4
        no_players_in_pot = 6
        my_SPR_before_any_betting = 30.63
        SPR_of_table_not_including_me = {3: 18.29, 4: 80.36, 5: 20.75, 6: 19.9, 1: 48.32}
        am_i_in_position_to_bettor = False
        extra_information = {'my_on_flop_action': 'BET', 'i_bet_on_flop': True, 'opp_bet_on_flop': False,
                             'checked_on_flop': False, 'pos_of_bettor_on_flop': None, 'pot_size_on_flop': 1.5,
                             'total_pot_incl_bets_on_flop': 1.5}
        # action_on_flop = BET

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

    # scenario5 47:01
    def test_bot_run_scenario5(self):
        """
        Interesting 3-bet call, I don't hate it, I don't love it.
        I would call in real life tbf.

        Though I would prefer the nut wrap.

        It is running through general code where strong_draw + strong_draw -> CALL a three-bet.
        TBF it's rating non-dominated rap on rainbow flop as strong draw, which is arguable.

        I've removed it from calling three-bets I want to have something made if money is likely going in.
        """
        my_position = 1
        num_list = [11, 10, 6, 6, 5, 2]
        suit_list = ['H', 'S', 'S', 'H', 'D', 'C']
        big_blind = 0.2

        flop1, flop2 = [[13, 'H'], [4, 'D'], [3, 'C']], [[11, 'C'], [4, 'S'], [3, 'D']]
        pot_size = 2.4
        total_pot_incl_bets = 14.4
        biggest_bet = 9.600000000000001
        stack_tracker_start_of_street = {1: 43.59, 2: 20.84, 3: 9.6, 4: 29.53, 5: 24.55, 6: 83.11}
        stack_tracker_my_turn_on_flop = {1: 43.59, 2: 20.84, 3: 7.2, 4: 19.93, 5: 0, 6: 0}
        chips_detection = {1: False, 2: False, 3: True, 4: True, 5: False, 6: False}
        guy_to_right_bet_size = True
        has_it_been_three_bet = True
        fold_tracker = {2: False, 3: False, 4: False, 5: True, 6: True, 1: False}
        no_players_to_act_ahead_of_me = 1
        no_players_in_pot = 4
        my_SPR_before_any_betting = 18.16
        SPR_of_table_not_including_me = {2: 8.68, 3: 4.0, 4: 12.3, 5: 10.23, 6: 34.63}
        am_i_in_position_to_bettor = False
        extra_information = {'my_on_flop_action': 'CALL', 'i_bet_on_flop': False, 'opp_bet_on_flop': True,
                             'checked_on_flop': False, 'pos_of_bettor_on_flop': 4, 'pot_size_on_flop': 2.4,
                             'total_pot_incl_bets_on_flop': 14.4, 'i_bet_on_turn': False, 'opp_bet_on_turn': True,
                             'checked_on_turn': False, 'pos_of_bettor_on_turn': 4, 'pot_size_on_turn': 4.5,
                             'total_pot_incl_bets_on_turn': 7.5}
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