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

    # scenario1 15:07
    def test_new_bot_run_scenario1(self):
        """
        I would call on the turn for sure after the check on the flop
        with other board straight completed already and nothing changing on
        the turn plus low SPR plus I have top two pair on it.

        And other turn also decent hand top two pair with second nut flush draw
        when there are two flush draws out there.

        CODEWISE:
        - straight closed completed on flop I have two pair with top pair, checked through on flop.
        - Other flop I had top two pair (3 pair actually).
        - On the turn I have top two pair still and second nut flush draw now (two flush draws on turn)
        - other turn rainbow, and I still have top two pair and same nut straight on turn.

        - Full ring, some guy IP bet, SPR's are 10 for others I should for sure call at least once.
        I would in person.
        Say SPR >= 9 for myself and opponents.
        """
        my_position = 2
        num_list = [14, 13, 11, 8, 6, 2]
        suit_list = ['S', 'D', 'C', 'D', 'C', 'H']
        big_blind = 0.2

        turn1, turn2 = [[8, 'H'], [6, 'S'], [4, 'C'], [3, 'D']], [[13, 'H'], [11, 'D'], [7, 'D'], [6, 'H']]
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

        AMHOF = FillHandOnFlop(num_list, suit_list, [[8, 'H'], [6, 'S'], [4, 'C']], [[13, 'H'], [11, 'D'], [6, 'H']], my_position, extra_information)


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


# scenario2 17:50
    def test_new_bot_run_scenario2(self):
        """
        TODO below not changed.

        Check that I am getting this in.
        I did lose the pot in the end, but I would get this in, as I am rolling a lot of hands.
        And in this case we are flipping ish. Defo enough equity.

        Made a note that guy top of screen's stack was misdetected; the note comes a few
        hands late in the recording.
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


# scenario3 19:32
    def test_new_bot_run_scenario3(self):
        """
        TODO below not changed.

        I think the BOT called, which I like, but check that it wasn't me manually.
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


# scenario4 33:18
    def test_new_bot_run_scenario4(self):
        """
        TODO below not changed.

        I am not in the pot, but study the flop and turn spots between
        the two guys heads up; guy who donk bet on the flop then check folded
        on the turn when the flush completed.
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


# scenario5 35:59
    def test_new_bot_run_scenario5(self):
        """
        TODO below not changed.

        I would defo call if playing.
        With or without players behind me.

        Note what happens if you were heads up against 263 guy.
        And board pairs on the turn, I check he checks, and on the river,
        No matter what almost, I should BET; if things miss on the other board.
        or weird straights complete (which it does in this case); moreso going
        for that no flush completed or set became a house.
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