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

    # scenario1 17:39.
    def test_new_bot_run_scenario1(self):
        """
        TODO: haven't changed the below it is from another bot run.

        Check that I am BETTING IP. When checked to me.

        Important thing is that I have nuts on one turn, and other turn nuts changed and I have something strong.
        And opp who bet on the flop are checking on the turn.

        SPR is around 3.
        """
        my_position = 2
        num_list = [14, 12, 9, 7, 5, 2]
        suit_list = ['C', 'S', 'H', 'D', 'S', 'H']
        big_blind = 0.4

        turn1, turn2 = [[12, 'C'], [10, 'C'], [7, 'S'], [6, 'D']], [[12, 'D'], [6, 'H'], [4, 'S'], [3, 'D']]
        pot_size = 21.6
        chips_detection = {6: False, 1: False, 3: True, 4: False, 5: False}
        guy_to_right_bet_size = True
        has_it_been_three_bet = False
        no_players_to_act_ahead_of_me = 0
        no_players_in_pot = 2
        my_SPR_before_any_betting = 3
        SPR_of_table_not_including_me = {1: 0, 3: 2, 4: 0, 5:0, 6:0}
        am_i_in_position_to_bettor = False
        extra_information = {'my_on_flop_action': 'CALL', 'i_bet_on_flop': False, 'opp_bet_on_flop': False,
                             'checked_on_flop': True, 'pos_of_bettor_on_flop': None}

        AMHOF = FillHandOnFlop(num_list, suit_list, [[12, 'C'], [10, 'C'], [6, 'D']], [[12, 'D'], [4, 'S'], [3, 'D']], my_position, extra_information)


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

# scenario2 22:26
    def test_new_bot_run_scenario2(self):
        """
        TODO: haven't changed the below it is from another bot run.

        BLocking the nut straight on both and having top set with nut flush, I should 100% be betting the POT.
        And if nothing changes on the river for the A K 10 board, I should POT it again if checked to m.
        """
        my_position = 2
        num_list = [14, 12, 9, 7, 5, 2]
        suit_list = ['C', 'S', 'H', 'D', 'S', 'H']
        big_blind = 0.4

        turn1, turn2 = [[12, 'C'], [10, 'C'], [7, 'S'], [6, 'D']], [[12, 'D'], [6, 'H'], [4, 'S'], [3, 'D']]
        pot_size = 21.6
        chips_detection = {6: False, 1: False, 3: True, 4: False, 5: False}
        guy_to_right_bet_size = True
        has_it_been_three_bet = False
        no_players_to_act_ahead_of_me = 0
        no_players_in_pot = 2
        my_SPR_before_any_betting = 3
        SPR_of_table_not_including_me = {1: 0, 3: 2, 4: 0, 5:0, 6:0}
        am_i_in_position_to_bettor = False
        extra_information = {'my_on_flop_action': 'CALL', 'i_bet_on_flop': False, 'opp_bet_on_flop': False,
                             'checked_on_flop': True, 'pos_of_bettor_on_flop': None}

        AMHOF = FillHandOnFlop(num_list, suit_list, [[12, 'C'], [10, 'C'], [6, 'D']], [[12, 'D'], [4, 'S'], [3, 'D']], my_position, extra_information)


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


# scenario3 28:12
    def test_new_bot_run_scenario3(self):
        """
        TODO: haven't changed the below it is from another bot run.

        Checked on flop, on turn I turned second nut house tcp, other turn non-top card paired -> BET.
        If raised then can reconsider.
        """
        my_position = 2
        num_list = [14, 12, 9, 7, 5, 2]
        suit_list = ['C', 'S', 'H', 'D', 'S', 'H']
        big_blind = 0.4

        turn1, turn2 = [[12, 'C'], [10, 'C'], [7, 'S'], [6, 'D']], [[12, 'D'], [6, 'H'], [4, 'S'], [3, 'D']]
        pot_size = 21.6
        chips_detection = {6: False, 1: False, 3: True, 4: False, 5: False}
        guy_to_right_bet_size = True
        has_it_been_three_bet = False
        no_players_to_act_ahead_of_me = 0
        no_players_in_pot = 2
        my_SPR_before_any_betting = 3
        SPR_of_table_not_including_me = {1: 0, 3: 2, 4: 0, 5:0, 6:0}
        am_i_in_position_to_bettor = False
        extra_information = {'my_on_flop_action': 'CALL', 'i_bet_on_flop': False, 'opp_bet_on_flop': False,
                             'checked_on_flop': True, 'pos_of_bettor_on_flop': None}

        AMHOF = FillHandOnFlop(num_list, suit_list, [[12, 'C'], [10, 'C'], [6, 'D']], [[12, 'D'], [4, 'S'], [3, 'D']], my_position, extra_information)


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



# scenario3 34:38
    def test_new_bot_run_scenario4(self):
        """
        TODO: haven't changed the below it is from another bot run.

        Check that if I called on the flop I am calling again on the turn given my hand and SPR and op's SPR.
        """
        my_position = 2
        num_list = [14, 12, 9, 7, 5, 2]
        suit_list = ['C', 'S', 'H', 'D', 'S', 'H']
        big_blind = 0.4

        turn1, turn2 = [[12, 'C'], [10, 'C'], [7, 'S'], [6, 'D']], [[12, 'D'], [6, 'H'], [4, 'S'], [3, 'D']]
        pot_size = 21.6
        chips_detection = {6: False, 1: False, 3: True, 4: False, 5: False}
        guy_to_right_bet_size = True
        has_it_been_three_bet = False
        no_players_to_act_ahead_of_me = 0
        no_players_in_pot = 2
        my_SPR_before_any_betting = 3
        SPR_of_table_not_including_me = {1: 0, 3: 2, 4: 0, 5:0, 6:0}
        am_i_in_position_to_bettor = False
        extra_information = {'my_on_flop_action': 'CALL', 'i_bet_on_flop': False, 'opp_bet_on_flop': False,
                             'checked_on_flop': True, 'pos_of_bettor_on_flop': None}

        AMHOF = FillHandOnFlop(num_list, suit_list, [[12, 'C'], [10, 'C'], [6, 'D']], [[12, 'D'], [4, 'S'], [3, 'D']], my_position, extra_information)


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


# scenario5 36:05
    def test_new_bot_run_scenario5(self):
        """
        TODO: haven't changed the below it is from another bot run.

        What is this fold? SPR misdetected?
        Should have bet and got it in? Or at the ver least called.
        """
        my_position = 2
        num_list = [14, 12, 9, 7, 5, 2]
        suit_list = ['C', 'S', 'H', 'D', 'S', 'H']
        big_blind = 0.4

        turn1, turn2 = [[12, 'C'], [10, 'C'], [7, 'S'], [6, 'D']], [[12, 'D'], [6, 'H'], [4, 'S'], [3, 'D']]
        pot_size = 21.6
        chips_detection = {6: False, 1: False, 3: True, 4: False, 5: False}
        guy_to_right_bet_size = True
        has_it_been_three_bet = False
        no_players_to_act_ahead_of_me = 0
        no_players_in_pot = 2
        my_SPR_before_any_betting = 3
        SPR_of_table_not_including_me = {1: 0, 3: 2, 4: 0, 5:0, 6:0}
        am_i_in_position_to_bettor = False
        extra_information = {'my_on_flop_action': 'CALL', 'i_bet_on_flop': False, 'opp_bet_on_flop': False,
                             'checked_on_flop': True, 'pos_of_bettor_on_flop': None}

        AMHOF = FillHandOnFlop(num_list, suit_list, [[12, 'C'], [10, 'C'], [6, 'D']], [[12, 'D'], [4, 'S'], [3, 'D']], my_position, extra_information)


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



# scenario5 42:42
    def test_new_bot_run_scenario6(self):
        """
        TODO: haven't changed the below it is from another bot run.

        After it is checked on the flop, I should BET this on the turn for sure.

        Check why it is betting on the river.
        """
        my_position = 2
        num_list = [14, 12, 9, 7, 5, 2]
        suit_list = ['C', 'S', 'H', 'D', 'S', 'H']
        big_blind = 0.4

        turn1, turn2 = [[12, 'C'], [10, 'C'], [7, 'S'], [6, 'D']], [[12, 'D'], [6, 'H'], [4, 'S'], [3, 'D']]
        pot_size = 21.6
        chips_detection = {6: False, 1: False, 3: True, 4: False, 5: False}
        guy_to_right_bet_size = True
        has_it_been_three_bet = False
        no_players_to_act_ahead_of_me = 0
        no_players_in_pot = 2
        my_SPR_before_any_betting = 3
        SPR_of_table_not_including_me = {1: 0, 3: 2, 4: 0, 5:0, 6:0}
        am_i_in_position_to_bettor = False
        extra_information = {'my_on_flop_action': 'CALL', 'i_bet_on_flop': False, 'opp_bet_on_flop': False,
                             'checked_on_flop': True, 'pos_of_bettor_on_flop': None}

        AMHOF = FillHandOnFlop(num_list, suit_list, [[12, 'C'], [10, 'C'], [6, 'D']], [[12, 'D'], [4, 'S'], [3, 'D']], my_position, extra_information)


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


# scenario7 47:39
    def test_new_bot_run_scenario7(self):
        """
        TODO: haven't changed the below it is from another bot run.

        Short-handed I like to semi-bluff spots like this if first to act.
        Where turns are very tight and completed. ANd checked on flop crucially.
        """
        my_position = 2
        num_list = [14, 12, 9, 7, 5, 2]
        suit_list = ['C', 'S', 'H', 'D', 'S', 'H']
        big_blind = 0.4

        turn1, turn2 = [[12, 'C'], [10, 'C'], [7, 'S'], [6, 'D']], [[12, 'D'], [6, 'H'], [4, 'S'], [3, 'D']]
        pot_size = 21.6
        chips_detection = {6: False, 1: False, 3: True, 4: False, 5: False}
        guy_to_right_bet_size = True
        has_it_been_three_bet = False
        no_players_to_act_ahead_of_me = 0
        no_players_in_pot = 2
        my_SPR_before_any_betting = 3
        SPR_of_table_not_including_me = {1: 0, 3: 2, 4: 0, 5:0, 6:0}
        am_i_in_position_to_bettor = False
        extra_information = {'my_on_flop_action': 'CALL', 'i_bet_on_flop': False, 'opp_bet_on_flop': False,
                             'checked_on_flop': True, 'pos_of_bettor_on_flop': None}

        AMHOF = FillHandOnFlop(num_list, suit_list, [[12, 'C'], [10, 'C'], [6, 'D']], [[12, 'D'], [4, 'S'], [3, 'D']], my_position, extra_information)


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