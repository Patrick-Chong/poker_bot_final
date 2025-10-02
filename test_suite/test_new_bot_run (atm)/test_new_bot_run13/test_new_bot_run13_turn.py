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

    # scenario1 10:26
    def test_new_bot_run_scenario1(self):
        """
        TODO: add the timestamp, I have not added it.
            below is a copy and paste from previous scenario above

        FOllow on from flop scenario2.

        I should be getting it in and the bot is getting it in, just check it's for the right reasons :)
        """
        my_position = 4
        num_list = [13, 10, 9, 8, 4, 2]
        suit_list = ['C', 'H', 'H', 'S', 'C', 'D']
        big_blind = 0.2

        turn1, turn2 = [[11, 'C'], [10, 'D'], [7, 'H'], [2, 'C']], [[12, 'S'], [10, 'S'], [6, 'C'], [5, 'D']]
        pot_size = 1.8
        total_pot_incl_bets = 1.8
        biggest_bet = 0
        chips_detection = {4: False, 5: False, 6: False, 1: False, 2: False, 3: False}
        guy_to_right_bet_size = False
        has_it_been_three_bet = False
        fold_tracker = {5: False, 6: False, 1: False, 2: False, 3: False, 4: False}
        no_players_to_act_ahead_of_me = 2
        no_players_in_pot = 6
        my_SPR_before_any_betting = 16.5
        SPR_of_table_not_including_me = {5: 21.83, 6: 19.08, 1: 34.3, 2: 15.76, 3: 33.72}
        stack_tracker_start_of_street = {4: 29.7, 5: 39.3, 6: 34.35, 1: 61.74, 2: 28.37, 3: 60.7}
        stack_tracker_my_turn_on_turn = {}
        am_i_in_position_to_bettor = False
        extra_information = {'my_on_flop_action': 'CALL', 'i_bet_on_flop': False, 'opp_bet_on_flop': False,
                             'checked_on_flop': True, 'pos_of_bettor_on_flop': None, 'i_bet_on_turn': False,
                             'opp_bet_on_turn': False, 'checked_on_turn': True, 'pos_of_bettor_on_turn': None}
        # action_on_turn = CALL

        AMHOF = FillHandOnFlop(num_list, suit_list, [[11, 'C'], [7, 'H'], [2, 'C']], [[12, 'S'], [10, 'S'], [6, 'C']], my_position, extra_information)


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


# scenario1 18:37
    def test_new_bot_run_scenario1(self):
        """
        TODO: add the timestamp, I have not added it.
            below is a copy and paste from previous scenario above

        WHy is it betting?
        """
        my_position = 4
        num_list = [13, 10, 9, 8, 4, 2]
        suit_list = ['C', 'H', 'H', 'S', 'C', 'D']
        big_blind = 0.2

        turn1, turn2 = [[11, 'C'], [10, 'D'], [7, 'H'], [2, 'C']], [[12, 'S'], [10, 'S'], [6, 'C'], [5, 'D']]
        pot_size = 1.8
        total_pot_incl_bets = 1.8
        biggest_bet = 0
        chips_detection = {4: False, 5: False, 6: False, 1: False, 2: False, 3: False}
        guy_to_right_bet_size = False
        has_it_been_three_bet = False
        fold_tracker = {5: False, 6: False, 1: False, 2: False, 3: False, 4: False}
        no_players_to_act_ahead_of_me = 2
        no_players_in_pot = 6
        my_SPR_before_any_betting = 16.5
        SPR_of_table_not_including_me = {5: 21.83, 6: 19.08, 1: 34.3, 2: 15.76, 3: 33.72}
        stack_tracker_start_of_street = {4: 29.7, 5: 39.3, 6: 34.35, 1: 61.74, 2: 28.37, 3: 60.7}
        stack_tracker_my_turn_on_turn = {}
        am_i_in_position_to_bettor = False
        extra_information = {'my_on_flop_action': 'CALL', 'i_bet_on_flop': False, 'opp_bet_on_flop': False,
                             'checked_on_flop': True, 'pos_of_bettor_on_flop': None, 'i_bet_on_turn': False,
                             'opp_bet_on_turn': False, 'checked_on_turn': True, 'pos_of_bettor_on_turn': None}
        # action_on_turn = CALL

        AMHOF = FillHandOnFlop(num_list, suit_list, [[11, 'C'], [7, 'H'], [2, 'C']], [[12, 'S'], [10, 'S'], [6, 'C']], my_position, extra_information)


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


# scenario1 41:30
    def test_new_bot_run_scenario1(self):
        """
        TODO: add the timestamp, I have not added it.
            below is a copy and paste from previous scenario above

        It i betting which is GREAT, but check WHY***
        """
        my_position = 4
        num_list = [13, 10, 9, 8, 4, 2]
        suit_list = ['C', 'H', 'H', 'S', 'C', 'D']
        big_blind = 0.2

        turn1, turn2 = [[11, 'C'], [10, 'D'], [7, 'H'], [2, 'C']], [[12, 'S'], [10, 'S'], [6, 'C'], [5, 'D']]
        pot_size = 1.8
        total_pot_incl_bets = 1.8
        biggest_bet = 0
        chips_detection = {4: False, 5: False, 6: False, 1: False, 2: False, 3: False}
        guy_to_right_bet_size = False
        has_it_been_three_bet = False
        fold_tracker = {5: False, 6: False, 1: False, 2: False, 3: False, 4: False}
        no_players_to_act_ahead_of_me = 2
        no_players_in_pot = 6
        my_SPR_before_any_betting = 16.5
        SPR_of_table_not_including_me = {5: 21.83, 6: 19.08, 1: 34.3, 2: 15.76, 3: 33.72}
        stack_tracker_start_of_street = {4: 29.7, 5: 39.3, 6: 34.35, 1: 61.74, 2: 28.37, 3: 60.7}
        stack_tracker_my_turn_on_turn = {}
        am_i_in_position_to_bettor = False
        extra_information = {'my_on_flop_action': 'CALL', 'i_bet_on_flop': False, 'opp_bet_on_flop': False,
                             'checked_on_flop': True, 'pos_of_bettor_on_flop': None, 'i_bet_on_turn': False,
                             'opp_bet_on_turn': False, 'checked_on_turn': True, 'pos_of_bettor_on_turn': None}
        # action_on_turn = CALL

        AMHOF = FillHandOnFlop(num_list, suit_list, [[11, 'C'], [7, 'H'], [2, 'C']], [[12, 'S'], [10, 'S'], [6, 'C']], my_position, extra_information)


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


# scenario7 58:42 / 59:08
    def test_bot_run_scenario7(self):
        """
        TODO: add the timestamp, I have not added it.
            below is a copy and paste from previous scenario above

        SHould defo bet IP.
        """
        my_position = 4
        num_list = [13, 10, 9, 8, 4, 2]
        suit_list = ['C', 'H', 'H', 'S', 'C', 'D']
        big_blind = 0.2

        turn1, turn2 = [[11, 'C'], [10, 'D'], [7, 'H'], [2, 'C']], [[12, 'S'], [10, 'S'], [6, 'C'], [5, 'D']]
        pot_size = 1.8
        total_pot_incl_bets = 1.8
        biggest_bet = 0
        chips_detection = {4: False, 5: False, 6: False, 1: False, 2: False, 3: False}
        guy_to_right_bet_size = False
        has_it_been_three_bet = False
        fold_tracker = {5: False, 6: False, 1: False, 2: False, 3: False, 4: False}
        no_players_to_act_ahead_of_me = 2
        no_players_in_pot = 6
        my_SPR_before_any_betting = 16.5
        SPR_of_table_not_including_me = {5: 21.83, 6: 19.08, 1: 34.3, 2: 15.76, 3: 33.72}
        stack_tracker_start_of_street = {4: 29.7, 5: 39.3, 6: 34.35, 1: 61.74, 2: 28.37, 3: 60.7}
        stack_tracker_my_turn_on_turn = {}
        am_i_in_position_to_bettor = False
        extra_information = {'my_on_flop_action': 'CALL', 'i_bet_on_flop': False, 'opp_bet_on_flop': False,
                             'checked_on_flop': True, 'pos_of_bettor_on_flop': None, 'i_bet_on_turn': False,
                             'opp_bet_on_turn': False, 'checked_on_turn': True, 'pos_of_bettor_on_turn': None}
        # action_on_turn = CALL

        AMHOF = FillHandOnFlop(num_list, suit_list, [[11, 'C'], [7, 'H'], [2, 'C']], [[12, 'S'], [10, 'S'], [6, 'C']],
                               my_position, extra_information)

        hand_ratings_turn1_summary, hand_ratings_turn2_summary, AMHOT = self.set_up_fill_turn_ratings(num_list,
                                                                                                      suit_list, turn1,
                                                                                                      turn2,
                                                                                                      extra_information,
                                                                                                      AMHOF)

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


# scenario7 1:05:33; I folded in game but pretend that I called and on the turn nothing changed and I didn't hit any
    # flush but board did not pair either.
    def test_bot_run_scenario8(self):
        """
        Continuation from flop scenario8; where I have nut flush draw on both flops and some straights completed.

        I folded in game but pretend that I called and on the turn nothing changed and I didn't hit any
        flush but board did not pair either.

        As long as SPR >= 3.5 I should be calling.

        Nicee it is calling; it is in stack_strat function where it is CALLING.

        TODO: finish off coding this; see breakpoint in turn analysis.
        """
        my_position = 3
        num_list = [14, 14, 13, 10, 4, 2]
        suit_list = ['S', 'C', 'H', 'H', 'C', 'S']
        big_blind = 0.2

        turn1, turn2 = [[8, 'S'], [6, 'C'], [5, 'H'], [3, 'C']], [[7, 'S'], [6, 'S'], [3, 'D'], [2, 'D']]
        pot_size = 3
        chips_detection = {4: False, 5: False, 6: True, 1: False, 2: False, 3: False}
        guy_to_right_bet_size = True
        has_it_been_three_bet = False
        no_players_to_act_ahead_of_me = 1
        no_players_in_pot = 2
        my_SPR_before_any_betting = 30
        SPR_of_table_not_including_me = {5: 21.83, 6: 19.08, 1: 34.3, 2: 15.76, 3: 33.72}
        am_i_in_position_to_bettor = False
        extra_information = {'my_on_flop_action': 'CALL', 'i_bet_on_flop': False, 'opp_bet_on_flop': True,
                             'checked_on_flop': False, 'pos_of_bettor_on_flop': 6}
        # action_on_turn = CALL

        AMHOF = FillHandOnFlop(num_list, suit_list, [[6, 'C'], [5, 'H'], [3, 'C']], [[7, 'S'], [6, 'S'], [3, 'D']],
                               my_position, extra_information)

        hand_ratings_turn1_summary, hand_ratings_turn2_summary, AMHOT = self.set_up_fill_turn_ratings(num_list,
                                                                                                      suit_list, turn1,
                                                                                                      turn2,
                                                                                                      extra_information,
                                                                                                      AMHOF)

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