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

    # scenario1 7:16
    def test_new_bot_run_scenario1(self):
        """
        TODO: change below.

        I have folded here, but if I hadn't check that I do BET
        given it was checked on the flop, and I am IP.
        WHere 3 of the 7's are accounted for.

        Perhaps look on river, if t.me
        chcked to me and SPR is whatever it is
        I SHOULD BET.
        """
        my_position = 4
        num_list = [12, 7, 7, 6, 5, 2]
        suit_list = ['D', 'S', 'H', 'H', 'C', 'S']
        big_blind = 0.2

        turn1, turn2 = [[10, 'S'], [7, 'D'], [5, 'H'], [3, 'S']], [[8, 'D'], [7, 'C'], [6, 'D'], [4, 'C']]
        pot_size = 4.5
        total_pot_incl_bets = 9
        biggest_bet = 4.5
        chips_detection = {4: False, 5: False, 6: False, 1: False, 2: True, 3: False}
        guy_to_right_bet_size = True
        has_it_been_three_bet = False
        fold_tracker = {5: True, 6: True, 1: True, 2: False, 3: True, 4: False}
        no_players_to_act_ahead_of_me = 0
        no_players_in_pot = 2
        my_SPR_before_any_betting = 5.39
        SPR_of_table_not_including_me = {5: 0.0, 6: 0.0, 1: 0.0, 2: 5.53, 3: 0.0}
        stack_tracker_start_of_street = {4: 24.25, 5: 0, 6: 0, 1: 0, 2: 24.89, 3: 0}
        stack_tracker_my_turn_on_turn = {4: 0.0, 5: 0, 6: 0, 1: 0, 2: 0.0, 3: 0}
        am_i_in_position_to_bettor = True
        extra_information = {'my_on_flop_action': 'CALL', 'i_bet_on_flop': False, 'opp_bet_on_flop': True,
                             'checked_on_flop': False, 'pos_of_bettor_on_flop': 2, 'i_bet_on_turn': False,
                             'opp_bet_on_turn': True, 'checked_on_turn': False, 'pos_of_bettor_on_turn': 2}

        AMHOF = FillHandOnFlop(num_list, suit_list, [[10, 'S'], [5, 'H'], [3, 'S']], [[7, 'C'], [6, 'D'], [4, 'C']], my_position, extra_information)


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


# scenario2 37:14
    def test_new_bot_run_scenario2(self):
        """
        TODO: change below.

        If heads up, and I bet on the flop, better to check on the turn?
        If I have nothing on the other completed flop?
        """
        my_position = 4
        num_list = [12, 7, 7, 6, 5, 2]
        suit_list = ['D', 'S', 'H', 'H', 'C', 'S']
        big_blind = 0.2

        turn1, turn2 = [[10, 'S'], [7, 'D'], [5, 'H'], [3, 'S']], [[8, 'D'], [7, 'C'], [6, 'D'], [4, 'C']]
        pot_size = 4.5
        total_pot_incl_bets = 9
        biggest_bet = 4.5
        chips_detection = {4: False, 5: False, 6: False, 1: False, 2: True, 3: False}
        guy_to_right_bet_size = True
        has_it_been_three_bet = False
        fold_tracker = {5: True, 6: True, 1: True, 2: False, 3: True, 4: False}
        no_players_to_act_ahead_of_me = 0
        no_players_in_pot = 2
        my_SPR_before_any_betting = 5.39
        SPR_of_table_not_including_me = {5: 0.0, 6: 0.0, 1: 0.0, 2: 5.53, 3: 0.0}
        stack_tracker_start_of_street = {4: 24.25, 5: 0, 6: 0, 1: 0, 2: 24.89, 3: 0}
        stack_tracker_my_turn_on_turn = {4: 0.0, 5: 0, 6: 0, 1: 0, 2: 0.0, 3: 0}
        am_i_in_position_to_bettor = True
        extra_information = {'my_on_flop_action': 'CALL', 'i_bet_on_flop': False, 'opp_bet_on_flop': True,
                             'checked_on_flop': False, 'pos_of_bettor_on_flop': 2, 'i_bet_on_turn': False,
                             'opp_bet_on_turn': True, 'checked_on_turn': False, 'pos_of_bettor_on_turn': 2}

        AMHOF = FillHandOnFlop(num_list, suit_list, [[10, 'S'], [5, 'H'], [3, 'S']], [[7, 'C'], [6, 'D'], [4, 'C']], my_position, extra_information)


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

# scenario3 39:24
    def test_new_bot_run_scenario3(self):
        """
        TODO: change below.

        In this cae opp has tiny SPR, but if he had big SPR, check
        that I am raising it and getting it in.
        Or betting if it is checked to me.
        """
        my_position = 4
        num_list = [12, 7, 7, 6, 5, 2]
        suit_list = ['D', 'S', 'H', 'H', 'C', 'S']
        big_blind = 0.2

        turn1, turn2 = [[10, 'S'], [7, 'D'], [5, 'H'], [3, 'S']], [[8, 'D'], [7, 'C'], [6, 'D'], [4, 'C']]
        pot_size = 4.5
        total_pot_incl_bets = 9
        biggest_bet = 4.5
        chips_detection = {4: False, 5: False, 6: False, 1: False, 2: True, 3: False}
        guy_to_right_bet_size = True
        has_it_been_three_bet = False
        fold_tracker = {5: True, 6: True, 1: True, 2: False, 3: True, 4: False}
        no_players_to_act_ahead_of_me = 0
        no_players_in_pot = 2
        my_SPR_before_any_betting = 5.39
        SPR_of_table_not_including_me = {5: 0.0, 6: 0.0, 1: 0.0, 2: 5.53, 3: 0.0}
        stack_tracker_start_of_street = {4: 24.25, 5: 0, 6: 0, 1: 0, 2: 24.89, 3: 0}
        stack_tracker_my_turn_on_turn = {4: 0.0, 5: 0, 6: 0, 1: 0, 2: 0.0, 3: 0}
        am_i_in_position_to_bettor = True
        extra_information = {'my_on_flop_action': 'CALL', 'i_bet_on_flop': False, 'opp_bet_on_flop': True,
                             'checked_on_flop': False, 'pos_of_bettor_on_flop': 2, 'i_bet_on_turn': False,
                             'opp_bet_on_turn': True, 'checked_on_turn': False, 'pos_of_bettor_on_turn': 2}

        AMHOF = FillHandOnFlop(num_list, suit_list, [[10, 'S'], [5, 'H'], [3, 'S']], [[7, 'C'], [6, 'D'], [4, 'C']], my_position, extra_information)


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


# scenario4 58:16
    def test_new_bot_run_scenario4(self):
        """
        TODO: change below.

        What a great bet by worawut.

        Look at it, short-handed checked to him last to act.
        And both turns closed, Either you have it or you don't
        type situation.
        """
        my_position = 4
        num_list = [12, 7, 7, 6, 5, 2]
        suit_list = ['D', 'S', 'H', 'H', 'C', 'S']
        big_blind = 0.2

        turn1, turn2 = [[10, 'S'], [7, 'D'], [5, 'H'], [3, 'S']], [[8, 'D'], [7, 'C'], [6, 'D'], [4, 'C']]
        pot_size = 4.5
        total_pot_incl_bets = 9
        biggest_bet = 4.5
        chips_detection = {4: False, 5: False, 6: False, 1: False, 2: True, 3: False}
        guy_to_right_bet_size = True
        has_it_been_three_bet = False
        fold_tracker = {5: True, 6: True, 1: True, 2: False, 3: True, 4: False}
        no_players_to_act_ahead_of_me = 0
        no_players_in_pot = 2
        my_SPR_before_any_betting = 5.39
        SPR_of_table_not_including_me = {5: 0.0, 6: 0.0, 1: 0.0, 2: 5.53, 3: 0.0}
        stack_tracker_start_of_street = {4: 24.25, 5: 0, 6: 0, 1: 0, 2: 24.89, 3: 0}
        stack_tracker_my_turn_on_turn = {4: 0.0, 5: 0, 6: 0, 1: 0, 2: 0.0, 3: 0}
        am_i_in_position_to_bettor = True
        extra_information = {'my_on_flop_action': 'CALL', 'i_bet_on_flop': False, 'opp_bet_on_flop': True,
                             'checked_on_flop': False, 'pos_of_bettor_on_flop': 2, 'i_bet_on_turn': False,
                             'opp_bet_on_turn': True, 'checked_on_turn': False, 'pos_of_bettor_on_turn': 2}

        AMHOF = FillHandOnFlop(num_list, suit_list, [[10, 'S'], [5, 'H'], [3, 'S']], [[7, 'C'], [6, 'D'], [4, 'C']], my_position, extra_information)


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


# scenario5 1:06:something
    def test_new_bot_run_scenario5(self):
        """
        TODO: change below.

        Wonder whether to call here if multiple people
        have called; not many river cards bad for me.

        And since it was checked on the flop and low card paired on
        the turn on the other turn.
        Take a look at river. But even if it bricked.
        As long as fliush didn't come in.
        """
        my_position = 4
        num_list = [12, 7, 7, 6, 5, 2]
        suit_list = ['D', 'S', 'H', 'H', 'C', 'S']
        big_blind = 0.2

        turn1, turn2 = [[10, 'S'], [7, 'D'], [5, 'H'], [3, 'S']], [[8, 'D'], [7, 'C'], [6, 'D'], [4, 'C']]
        pot_size = 4.5
        total_pot_incl_bets = 9
        biggest_bet = 4.5
        chips_detection = {4: False, 5: False, 6: False, 1: False, 2: True, 3: False}
        guy_to_right_bet_size = True
        has_it_been_three_bet = False
        fold_tracker = {5: True, 6: True, 1: True, 2: False, 3: True, 4: False}
        no_players_to_act_ahead_of_me = 0
        no_players_in_pot = 2
        my_SPR_before_any_betting = 5.39
        SPR_of_table_not_including_me = {5: 0.0, 6: 0.0, 1: 0.0, 2: 5.53, 3: 0.0}
        stack_tracker_start_of_street = {4: 24.25, 5: 0, 6: 0, 1: 0, 2: 24.89, 3: 0}
        stack_tracker_my_turn_on_turn = {4: 0.0, 5: 0, 6: 0, 1: 0, 2: 0.0, 3: 0}
        am_i_in_position_to_bettor = True
        extra_information = {'my_on_flop_action': 'CALL', 'i_bet_on_flop': False, 'opp_bet_on_flop': True,
                             'checked_on_flop': False, 'pos_of_bettor_on_flop': 2, 'i_bet_on_turn': False,
                             'opp_bet_on_turn': True, 'checked_on_turn': False, 'pos_of_bettor_on_turn': 2}

        AMHOF = FillHandOnFlop(num_list, suit_list, [[10, 'S'], [5, 'H'], [3, 'S']], [[7, 'C'], [6, 'D'], [4, 'C']], my_position, extra_information)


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
