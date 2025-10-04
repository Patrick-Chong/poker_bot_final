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
                     pos_of_bettor_on_flop, chips_detection):

        ATD = AnalyseTurnDecision(guy_to_right_bet_size,pot_size, my_position, num_list, suit_list, big_blind)
        action_on_turn, check_raise_hand_condition = ATD.analyse_action_on_turn(hand_ratings_turn1_summary, hand_ratings_turn2_summary, extra_information,
                                                                               AMHOF, AMHOT, my_SPR_before_any_betting, no_players_to_act_ahead_of_me,
                                                                               guy_to_right_bet_size, has_it_been_three_bet, no_players_in_pot, am_i_in_position_to_bettor,
                                                                               SPR_of_table_not_including_me, pos_of_bettor_on_flop, my_position, chips_detection)

        return action_on_turn, check_raise_hand_condition

class TestScenarios(TestTurnScenarios):

    # scenario1 1:37:01
    def test_new_bot_run_scenario1(self):
        """
        Not sure why I am betting here, SPR isn't super low and I don't have much.

        Logic error in and + or's, corrected now.
        """
        my_position = 5
        num_list = [14, 12, 12, 8, 7, 6]
        suit_list = ['D', 'H', 'C', 'D', 'C', 'C']
        big_blind = 0.2

        turn1, turn2 = [[13, 'S'], [11, 'D'], [9, 'S'], [9, 'D']], [[13, 'C'], [5, 'D'], [4, 'D'], [4, 'C']]
        pot_size = 12.8
        total_pot_incl_bets = 12.8
        biggest_bet = 0
        chips_detection = {5: False, 6: False, 1: False, 2: False, 3: False, 4: False}
        guy_to_right_bet_size = False
        has_it_been_three_bet = False
        fold_tracker = {6: False, 1: False, 2: False, 3: True, 4: True, 5: False}
        no_players_to_act_ahead_of_me = 1
        no_players_in_pot = 4
        my_SPR_before_any_betting = 2.91
        SPR_of_table_not_including_me = {6: 1.04, 1: 9.13, 2: 1.21, 3: 0.0, 4: 0.0}
        stack_tracker_start_of_street = {5: 37.3, 6: 13.3, 1: 116.92, 2: 15.47, 3: 0, 4: 0}
        stack_tracker_my_turn_on_turn = {}
        am_i_in_position_to_bettor = False
        extra_information = {'my_on_flop_action': 'CALL', 'i_bet_on_flop': False, 'opp_bet_on_flop': False,
                             'checked_on_flop': True, 'pos_of_bettor_on_flop': None, 'i_bet_on_turn': True,
                             'opp_bet_on_turn': False, 'checked_on_turn': False, 'pos_of_bettor_on_turn': None,
                             'my_on_river_action': 'FOLD'}
        # action_on_turn = BET

        AMHOF = FillHandOnFlop(num_list, suit_list, [[11, 'D'], [9, 'S'], [9, 'D']], [[13, 'C'], [4, 'D'], [4, 'C']], my_position, extra_information)


        hand_ratings_turn1_summary, hand_ratings_turn2_summary, AMHOT = self.set_up_fill_turn_ratings(num_list, suit_list, turn1, turn2, extra_information, AMHOF)

        action_on_turn, check_raise_hand_condition = self.analyse_turn(
            guy_to_right_bet_size, pot_size, my_position, num_list, suit_list, big_blind,
             hand_ratings_turn1_summary, hand_ratings_turn2_summary, AMHOT,
             extra_information, no_players_to_act_ahead_of_me,
             my_SPR_before_any_betting, has_it_been_three_bet,
             no_players_in_pot, am_i_in_position_to_bettor, AMHOF, SPR_of_table_not_including_me,
             extra_information.get('pos_of_bettor_on_flop'), chips_detection)
        breakpoint()
        assert action_on_turn == 'BET'
        assert not check_raise_hand_condition


# scenario2 1:10:24
    def test_new_bot_run_scenario2(self):
        """
        TODO: below not changed
        """
        my_position = 5
        num_list = [14, 12, 12, 8, 7, 6]
        suit_list = ['D', 'H', 'C', 'D', 'C', 'C']
        big_blind = 0.2

        turn1, turn2 = [[13, 'S'], [11, 'D'], [9, 'S'], [9, 'D']], [[13, 'C'], [5, 'D'], [4, 'D'], [4, 'C']]
        pot_size = 12.8
        total_pot_incl_bets = 12.8
        biggest_bet = 0
        chips_detection = {5: False, 6: False, 1: False, 2: False, 3: False, 4: False}
        guy_to_right_bet_size = False
        has_it_been_three_bet = False
        fold_tracker = {6: False, 1: False, 2: False, 3: True, 4: True, 5: False}
        no_players_to_act_ahead_of_me = 1
        no_players_in_pot = 4
        my_SPR_before_any_betting = 2.91
        SPR_of_table_not_including_me = {6: 1.04, 1: 9.13, 2: 1.21, 3: 0.0, 4: 0.0}
        stack_tracker_start_of_street = {5: 37.3, 6: 13.3, 1: 116.92, 2: 15.47, 3: 0, 4: 0}
        stack_tracker_my_turn_on_turn = {}
        am_i_in_position_to_bettor = False
        extra_information = {'my_on_flop_action': 'CALL', 'i_bet_on_flop': False, 'opp_bet_on_flop': False,
                             'checked_on_flop': True, 'pos_of_bettor_on_flop': None, 'i_bet_on_turn': True,
                             'opp_bet_on_turn': False, 'checked_on_turn': False, 'pos_of_bettor_on_turn': None,
                             'my_on_river_action': 'FOLD'}
        # action_on_turn = BET

        AMHOF = FillHandOnFlop(num_list, suit_list, [[11, 'D'], [9, 'S'], [9, 'D']], [[13, 'C'], [4, 'D'], [4, 'C']], my_position, extra_information)


        hand_ratings_turn1_summary, hand_ratings_turn2_summary, AMHOT = self.set_up_fill_turn_ratings(num_list, suit_list, turn1, turn2, extra_information, AMHOF)

        action_on_turn, check_raise_hand_condition = self.analyse_turn(
            guy_to_right_bet_size, pot_size, my_position, num_list, suit_list, big_blind,
             hand_ratings_turn1_summary, hand_ratings_turn2_summary, AMHOT,
             extra_information, no_players_to_act_ahead_of_me,
             my_SPR_before_any_betting, has_it_been_three_bet,
             no_players_in_pot, am_i_in_position_to_bettor, AMHOF, SPR_of_table_not_including_me,
             extra_information.get('pos_of_bettor_on_flop'), chips_detection)
        breakpoint()
        assert action_on_turn == 'BET'
        assert not check_raise_hand_condition


# scenario3 1:23:00
    def test_new_bot_run_scenario3(self):
        """
        TODO: below not changed
        """
        my_position = 5
        num_list = [14, 12, 12, 8, 7, 6]
        suit_list = ['D', 'H', 'C', 'D', 'C', 'C']
        big_blind = 0.2

        turn1, turn2 = [[13, 'S'], [11, 'D'], [9, 'S'], [9, 'D']], [[13, 'C'], [5, 'D'], [4, 'D'], [4, 'C']]
        pot_size = 12.8
        total_pot_incl_bets = 12.8
        biggest_bet = 0
        chips_detection = {5: False, 6: False, 1: False, 2: False, 3: False, 4: False}
        guy_to_right_bet_size = False
        has_it_been_three_bet = False
        fold_tracker = {6: False, 1: False, 2: False, 3: True, 4: True, 5: False}
        no_players_to_act_ahead_of_me = 1
        no_players_in_pot = 4
        my_SPR_before_any_betting = 2.91
        SPR_of_table_not_including_me = {6: 1.04, 1: 9.13, 2: 1.21, 3: 0.0, 4: 0.0}
        stack_tracker_start_of_street = {5: 37.3, 6: 13.3, 1: 116.92, 2: 15.47, 3: 0, 4: 0}
        stack_tracker_my_turn_on_turn = {}
        am_i_in_position_to_bettor = False
        extra_information = {'my_on_flop_action': 'CALL', 'i_bet_on_flop': False, 'opp_bet_on_flop': False,
                             'checked_on_flop': True, 'pos_of_bettor_on_flop': None, 'i_bet_on_turn': True,
                             'opp_bet_on_turn': False, 'checked_on_turn': False, 'pos_of_bettor_on_turn': None,
                             'my_on_river_action': 'FOLD'}
        # action_on_turn = BET

        AMHOF = FillHandOnFlop(num_list, suit_list, [[11, 'D'], [9, 'S'], [9, 'D']], [[13, 'C'], [4, 'D'], [4, 'C']], my_position, extra_information)


        hand_ratings_turn1_summary, hand_ratings_turn2_summary, AMHOT = self.set_up_fill_turn_ratings(num_list, suit_list, turn1, turn2, extra_information, AMHOF)

        action_on_turn, check_raise_hand_condition = self.analyse_turn(
            guy_to_right_bet_size, pot_size, my_position, num_list, suit_list, big_blind,
             hand_ratings_turn1_summary, hand_ratings_turn2_summary, AMHOT,
             extra_information, no_players_to_act_ahead_of_me,
             my_SPR_before_any_betting, has_it_been_three_bet,
             no_players_in_pot, am_i_in_position_to_bettor, AMHOF, SPR_of_table_not_including_me,
             extra_information.get('pos_of_bettor_on_flop'), chips_detection)
        breakpoint()
        assert action_on_turn == 'BET'
        assert not check_raise_hand_condition


# scenario4 1:27:24
    def test_new_bot_run_scenario4(self):
        """
        TODO: below not changed
        """
        my_position = 5
        num_list = [14, 12, 12, 8, 7, 6]
        suit_list = ['D', 'H', 'C', 'D', 'C', 'C']
        big_blind = 0.2

        turn1, turn2 = [[13, 'S'], [11, 'D'], [9, 'S'], [9, 'D']], [[13, 'C'], [5, 'D'], [4, 'D'], [4, 'C']]
        pot_size = 12.8
        total_pot_incl_bets = 12.8
        biggest_bet = 0
        chips_detection = {5: False, 6: False, 1: False, 2: False, 3: False, 4: False}
        guy_to_right_bet_size = False
        has_it_been_three_bet = False
        fold_tracker = {6: False, 1: False, 2: False, 3: True, 4: True, 5: False}
        no_players_to_act_ahead_of_me = 1
        no_players_in_pot = 4
        my_SPR_before_any_betting = 2.91
        SPR_of_table_not_including_me = {6: 1.04, 1: 9.13, 2: 1.21, 3: 0.0, 4: 0.0}
        stack_tracker_start_of_street = {5: 37.3, 6: 13.3, 1: 116.92, 2: 15.47, 3: 0, 4: 0}
        stack_tracker_my_turn_on_turn = {}
        am_i_in_position_to_bettor = False
        extra_information = {'my_on_flop_action': 'CALL', 'i_bet_on_flop': False, 'opp_bet_on_flop': False,
                             'checked_on_flop': True, 'pos_of_bettor_on_flop': None, 'i_bet_on_turn': True,
                             'opp_bet_on_turn': False, 'checked_on_turn': False, 'pos_of_bettor_on_turn': None,
                             'my_on_river_action': 'FOLD'}
        # action_on_turn = BET

        AMHOF = FillHandOnFlop(num_list, suit_list, [[11, 'D'], [9, 'S'], [9, 'D']], [[13, 'C'], [4, 'D'], [4, 'C']], my_position, extra_information)


        hand_ratings_turn1_summary, hand_ratings_turn2_summary, AMHOT = self.set_up_fill_turn_ratings(num_list, suit_list, turn1, turn2, extra_information, AMHOF)

        action_on_turn, check_raise_hand_condition = self.analyse_turn(
            guy_to_right_bet_size, pot_size, my_position, num_list, suit_list, big_blind,
             hand_ratings_turn1_summary, hand_ratings_turn2_summary, AMHOT,
             extra_information, no_players_to_act_ahead_of_me,
             my_SPR_before_any_betting, has_it_been_three_bet,
             no_players_in_pot, am_i_in_position_to_bettor, AMHOF, SPR_of_table_not_including_me,
             extra_information.get('pos_of_bettor_on_flop'), chips_detection)
        breakpoint()
        assert action_on_turn == 'BET'
        assert not check_raise_hand_condition



# scenario5 1:33:01
    def test_new_bot_run_scenario5(self):
        """
        TODO: below not changed
        """
        my_position = 5
        num_list = [14, 12, 12, 8, 7, 6]
        suit_list = ['D', 'H', 'C', 'D', 'C', 'C']
        big_blind = 0.2

        turn1, turn2 = [[13, 'S'], [11, 'D'], [9, 'S'], [9, 'D']], [[13, 'C'], [5, 'D'], [4, 'D'], [4, 'C']]
        pot_size = 12.8
        total_pot_incl_bets = 12.8
        biggest_bet = 0
        chips_detection = {5: False, 6: False, 1: False, 2: False, 3: False, 4: False}
        guy_to_right_bet_size = False
        has_it_been_three_bet = False
        fold_tracker = {6: False, 1: False, 2: False, 3: True, 4: True, 5: False}
        no_players_to_act_ahead_of_me = 1
        no_players_in_pot = 4
        my_SPR_before_any_betting = 2.91
        SPR_of_table_not_including_me = {6: 1.04, 1: 9.13, 2: 1.21, 3: 0.0, 4: 0.0}
        stack_tracker_start_of_street = {5: 37.3, 6: 13.3, 1: 116.92, 2: 15.47, 3: 0, 4: 0}
        stack_tracker_my_turn_on_turn = {}
        am_i_in_position_to_bettor = False
        extra_information = {'my_on_flop_action': 'CALL', 'i_bet_on_flop': False, 'opp_bet_on_flop': False,
                             'checked_on_flop': True, 'pos_of_bettor_on_flop': None, 'i_bet_on_turn': True,
                             'opp_bet_on_turn': False, 'checked_on_turn': False, 'pos_of_bettor_on_turn': None,
                             'my_on_river_action': 'FOLD'}
        # action_on_turn = BET

        AMHOF = FillHandOnFlop(num_list, suit_list, [[11, 'D'], [9, 'S'], [9, 'D']], [[13, 'C'], [4, 'D'], [4, 'C']], my_position, extra_information)


        hand_ratings_turn1_summary, hand_ratings_turn2_summary, AMHOT = self.set_up_fill_turn_ratings(num_list, suit_list, turn1, turn2, extra_information, AMHOF)

        action_on_turn, check_raise_hand_condition = self.analyse_turn(
            guy_to_right_bet_size, pot_size, my_position, num_list, suit_list, big_blind,
             hand_ratings_turn1_summary, hand_ratings_turn2_summary, AMHOT,
             extra_information, no_players_to_act_ahead_of_me,
             my_SPR_before_any_betting, has_it_been_three_bet,
             no_players_in_pot, am_i_in_position_to_bettor, AMHOF, SPR_of_table_not_including_me,
             extra_information.get('pos_of_bettor_on_flop'), chips_detection)
        breakpoint()
        assert action_on_turn == 'BET'
        assert not check_raise_hand_condition