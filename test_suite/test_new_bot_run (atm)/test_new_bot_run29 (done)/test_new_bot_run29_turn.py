from analyse_my_hand_on_flop_turn_river.fill_my_hand_on_flop import FillHandOnFlop
from analyse_my_hand_on_flop_turn_river.fill_my_hand_on_turn import FillMyHandOnTurn
from analyse_my_hand_on_flop_turn_river.analyse_my_hand_on_turn import AnalyseTurnDecision

class TestTurnScenarios:

    def set_up_fill_turn_ratings(self, num_list, suit_list, turn1, turn2, extra_information, AMHOF):
        AMHOT = FillMyHandOnTurn(num_list, suit_list, turn1, turn2, extra_information, AMHOF)
        my_hand_rating_made_on_board1, my_hand_rating_made_on_board2, \
        my_hand_rating_draw_on_board1, my_hand_rating_draw_on_board2,\
        hand_ratings_board1_summary, hand_ratings_board2_summary = AMHOT.my_hand_ratings_on_both_turns()
        return hand_ratings_board1_summary, hand_ratings_board2_summary, AMHOT

    def analyse_turn(self, guy_to_right_bet_size, pot_size, my_position, num_list, suit_list, big_blind,
                     hand_ratings_turn1_summary, hand_ratings_turn2_summary, AMHOT,
                     extra_information, no_players_to_act_ahead_of_me,
                     my_SPR_before_any_betting, has_it_been_three_bet,
                     no_players_in_pot, am_i_in_position_to_bettor, AMHOF, SPR_of_table_not_including_me,
                     pos_of_bettor_on_flop, chips_detection, short_stack_all_in_bet):

        ATD = AnalyseTurnDecision(guy_to_right_bet_size,pot_size, my_position, num_list, suit_list, big_blind)
        action_on_turn, check_raise_hand_condition = ATD.analyse_action_on_turn(hand_ratings_turn1_summary, hand_ratings_turn2_summary, extra_information,
                                                                               AMHOF, AMHOT, my_SPR_before_any_betting, no_players_to_act_ahead_of_me,
                                                                               guy_to_right_bet_size, has_it_been_three_bet, no_players_in_pot, am_i_in_position_to_bettor,
                                                                               SPR_of_table_not_including_me, pos_of_bettor_on_flop, my_position, chips_detection, short_stack_all_in_bet)

        return action_on_turn, check_raise_hand_condition

class TestScenarios(TestTurnScenarios):

    # scenario1 03:28
    def test_new_bot_run_scenario1(self):
        """
        Check that I am getting it in, if I was in the pot.
        And I was NOT the bettor on the flop.

        CODEWISE: middle set with top card blocker on flop; or just middle set on flop.

        Yes it is already raising a BET.
        """
        my_position = 5
        num_list = [10, 9, 9, 6, 5, 2]
        suit_list = ['H', 'C', 'D', 'H', 'S', 'C']
        big_blind = 0.2

        turn1, turn2 = [[14, 'D'], [10, 'C'], [9, 'S'], [4, 'S']], [[11, 'D'], [8, 'S'], [7, 'C'], [3, 'H']]
        pot_size = 1.8
        total_pot_incl_bets = 5.4
        biggest_bet = 3.6000000000000005
        chips_detection = {2: False, 3: False, 4: False, 5: True, 6: True, 1: False}
        guy_to_right_bet_size = True
        has_it_been_three_bet = False
        fold_tracker = {3: False, 4: False, 5: False, 6: False, 1: True, 2: False}
        no_players_to_act_ahead_of_me = 2
        no_players_in_pot = 5
        my_SPR_before_any_betting = 25.46
        SPR_of_table_not_including_me = {3: 11.49, 4: 10.98, 5: 10.64, 6: 8.93, 1: 13.31}
        stack_tracker_start_of_street = {2: 45.82, 3: 20.69, 4: 19.76, 5: 19.15, 6: 16.07, 1: 23.96}
        stack_tracker_my_turn_on_turn = {2: 45.82, 3: 20.69, 4: 19.76, 5: 17.35, 6: 14.27, 1: 0}
        am_i_in_position_to_bettor = False
        extra_information = {'my_on_flop_action': 'CALL', 'i_bet_on_flop': False, 'opp_bet_on_flop': False,
                             'checked_on_flop': True, 'pos_of_bettor_on_flop': None, 'i_bet_on_turn': False,
                             'opp_bet_on_turn': True, 'checked_on_turn': False, 'pos_of_bettor_on_turn': 6,
                             'my_on_river_action': 'CALL'}
        # action_on_turn = FOLD
        short_stack_all_in_bet = False

        AMHOF = FillHandOnFlop(num_list, suit_list, [[10, 'C'], [9, 'S'], [4, 'S']], [[11, 'D'], [8, 'S'], [3, 'H']], my_position, extra_information)


        hand_ratings_turn1_summary, hand_ratings_turn2_summary, AMHOT = self.set_up_fill_turn_ratings(num_list, suit_list, turn1, turn2, extra_information, AMHOF)

        action_on_turn, check_raise_hand_condition = self.analyse_turn(
            guy_to_right_bet_size, pot_size, my_position, num_list, suit_list, big_blind,
             hand_ratings_turn1_summary, hand_ratings_turn2_summary, AMHOT,
             extra_information, no_players_to_act_ahead_of_me,
             my_SPR_before_any_betting, has_it_been_three_bet,
             no_players_in_pot, am_i_in_position_to_bettor, AMHOF, SPR_of_table_not_including_me,
             extra_information.get('pos_of_bettor_on_flop'), chips_detection, short_stack_all_in_bet)
        breakpoint()
        assert action_on_turn == 'BET'
        assert not check_raise_hand_condition


# scenario2 11:49
    def test_new_bot_run_scenario2(self):
        """

        SEMI-BLUFF spot in OLESCHEMEON worth noting
        and coding up. He was aggressor on flop.

        It's not so much what OLE has, it's more what
        did opp call with on the flop, unlikely to have
        hit the turn* or they wouldn't have played it like that
        i.e. they would have raised etc.

        CODEWISE:
        - heads up, in position
        - flush completes one turn and other turn non-top card paired.
        - 'I' was aggressor on the flop. If SPR >= 3 between myself and opp for sure worth betting one more time.
        - Code that I DO NOT have the flush? - if I do worth getting to show down, but in reality I would bet. So let's do that;
        the board got tighter and I was aggressor so should favour me.


        Ooo nice, it is betting already!
        I have something quite specific coded where heads up, I am IP and aggressor on the flop, and checked to me on the turn.
        """
        my_position = 2
        num_list = [14, 13, 11, 8, 6, 2]
        suit_list = ['S', 'D', 'C', 'D', 'C', 'H']
        big_blind = 0.2

        turn1, turn2 = [[14, 'D'], [13, 'D'], [12, 'D'], [5, 'S']], [[5, 'D'], [4, 'H'], [4, 'C'], [2, 'H']]
        pot_size = 4.5
        total_pot_incl_bets = 4.5
        biggest_bet = 3.6000000000000005
        chips_detection = {2: False, 3: False, 4: False, 5: False, 6: False, 1: False}
        guy_to_right_bet_size = False
        has_it_been_three_bet = False
        no_players_to_act_ahead_of_me = 0
        no_players_in_pot = 2
        my_SPR_before_any_betting = 25.46
        SPR_of_table_not_including_me = {3: 11.49, 4: 10.98, 5: 10.64, 6: 8.93, 1: 13.31}
        stack_tracker_start_of_street = {2: 45.82, 3: 20.69, 4: 19.76, 5: 19.15, 6: 16.07, 1: 23.96}
        stack_tracker_my_turn_on_turn = {2: 45.82, 3: 20.69, 4: 19.76, 5: 17.35, 6: 14.27, 1: 0}
        am_i_in_position_to_bettor = False
        extra_information = {'my_on_flop_action': 'CALL', 'i_bet_on_flop': True, 'opp_bet_on_flop': False,
                             'checked_on_flop': False, 'pos_of_bettor_on_flop': None}
        # action_on_turn = FOLD
        short_stack_all_in_bet = False

        AMHOF = FillHandOnFlop(num_list, suit_list, [[13, 'D'], [12, 'D'], [5, 'S']], [[5, 'D'], [4, 'H'], [2, 'H']], my_position, extra_information)


        hand_ratings_turn1_summary, hand_ratings_turn2_summary, AMHOT = self.set_up_fill_turn_ratings(num_list, suit_list, turn1, turn2, extra_information, AMHOF)

        action_on_turn, check_raise_hand_condition = self.analyse_turn(
            guy_to_right_bet_size, pot_size, my_position, num_list, suit_list, big_blind,
             hand_ratings_turn1_summary, hand_ratings_turn2_summary, AMHOT,
             extra_information, no_players_to_act_ahead_of_me,
             my_SPR_before_any_betting, has_it_been_three_bet,
             no_players_in_pot, am_i_in_position_to_bettor, AMHOF, SPR_of_table_not_including_me,
             extra_information.get('pos_of_bettor_on_flop'), chips_detection, short_stack_all_in_bet)
        breakpoint()
        assert action_on_turn == 'BET'
        assert not check_raise_hand_condition


# scenario3 5:33
    def test_new_bot_run_scenario3(self):
        """
        Check that I am raising.

        Many times hit this scenario where I have nut straight closed
        on rainbow and AKQJ10 wrap.

        Other flop any two pair with flush draw above 10.
        BOTH straights completed on the turn.
        But even if it didn't if MINE completed on the turn you
        would want to get it in.

        Check that I am getting it in.

        It is already indeed getting it in :)
        """
        my_position = 3
        num_list = [14, 14, 13, 12, 11, 4]
        suit_list = ['S', 'C', 'D', 'C', 'D', 'D']
        big_blind = 0.2

        turn1 = [[12, 'D'], [6, 'D'], [5, 'H'], [4, 'H']]
        turn2 = [[12, 'S'], [10, 'D'], [9, 'C'], [8, 'H']]
        pot_size = 1.5
        total_pot_incl_bets = 2.25
        biggest_bet = 0.75
        chips_detection = {3: False, 4: False, 5: False, 6: False, 1: False, 2: True}
        guy_to_right_bet_size = True
        has_it_been_three_bet = True
        fold_tracker = {4: False, 5: False, 6: False, 1: False, 2: False, 3: False}
        no_players_to_act_ahead_of_me = 4
        no_players_in_pot = 6
        my_SPR_before_any_betting = 18.5
        SPR_of_table_not_including_me = {4: 26.77, 5: 8.26, 6: 33.25, 1: 10.67, 2: 20.85}
        stack_tracker_start_of_street = {3: 27.75, 4: 40.15, 5: 12.39, 6: 49.88, 1: 16.01, 2: 31.27}
        stack_tracker_my_turn_on_turn = {3: 27.75, 4: 40.15, 5: 12.39, 6: 49.88, 1: 16.01, 2: 30.52}
        am_i_in_position_to_bettor = True
        extra_information = {'my_on_flop_action': 'CALL', 'i_bet_on_flop': False, 'opp_bet_on_flop': False,
                             'checked_on_flop': True, 'pos_of_bettor_on_flop': None, 'pot_size_on_flop': 1.5,
                             'total_pot_incl_bets_on_flop': 1.5, 'i_bet_on_turn': True, 'opp_bet_on_turn': True,
                             'checked_on_turn': False, 'pos_of_bettor_on_turn': 2, 'pot_size_on_turn': 1.5,
                             'total_pot_incl_bets_on_turn': 2.25}
        # action_on_turn = BET
        short_stack_all_in_bet = False

        AMHOF = FillHandOnFlop(num_list, suit_list, [[12, 'D'], [6, 'D'], [4, 'H']], [[12, 'S'], [9, 'C'], [8, 'H']], my_position, extra_information)


        hand_ratings_turn1_summary, hand_ratings_turn2_summary, AMHOT = self.set_up_fill_turn_ratings(num_list, suit_list, turn1, turn2, extra_information, AMHOF)

        action_on_turn, check_raise_hand_condition = self.analyse_turn(
            guy_to_right_bet_size, pot_size, my_position, num_list, suit_list, big_blind,
             hand_ratings_turn1_summary, hand_ratings_turn2_summary, AMHOT,
             extra_information, no_players_to_act_ahead_of_me,
             my_SPR_before_any_betting, has_it_been_three_bet,
             no_players_in_pot, am_i_in_position_to_bettor, AMHOF, SPR_of_table_not_including_me,
             extra_information.get('pos_of_bettor_on_flop'), chips_detection, short_stack_all_in_bet)
        breakpoint()
        assert action_on_turn == 'BET'
        assert not check_raise_hand_condition