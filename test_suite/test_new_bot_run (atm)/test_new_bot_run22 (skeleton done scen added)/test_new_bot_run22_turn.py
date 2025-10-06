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

    # scenario1 2:05
    def test_new_bot_run_scenario1(self):
        """
        TODO: haven't changed the below it is from another bot run.

        I should call for sure given two players in pot shown interest and I have nut draws on BOTH turns!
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


# scenario1 8:57 EMERGENCY!!! WHY IS IT BETTING???; LOOK AT STACKS MAYBE THAT'S WHY OR POT SIZE
    def test_new_bot_run_scenario2(self):
        """
        TODO: haven't changed the below it is from another bot run.

        Ahh three-bet detected when it has not been, only one person bet how to be 3-bet??
        """
        my_position = 4
        num_list = [14, 13, 13, 11, 9, 8]
        suit_list = ['H', 'C', 'D', 'H', 'H', 'C']
        big_blind = 1.0

        turn1, turn2 = [[11, 'D'], [10, 'D'], [8, 'D'], [6, 'C']], [[11, 'C'], [9, 'S'], [3, 'S'], [2, 'S']]
        pot_size = 30.0
        total_pot_incl_bets = 50.0
        biggest_bet = 50.0
        chips_detection = {4: False, 5: False, 6: False, 1: True, 2: False, 3: False}
        guy_to_right_bet_size = True
        has_it_been_three_bet = True
        fold_tracker = {5: False, 6: False, 1: False, 2: True, 3: True, 4: False}
        no_players_to_act_ahead_of_me = 2
        no_players_in_pot = 4
        my_SPR_before_any_betting = 0.07
        SPR_of_table_not_including_me = {5: 2.38, 6: 21.08, 1: 6.96, 2: 4.47, 3: 12.64}
        stack_tracker_start_of_street = {4: 1.95, 5: 71.38, 6: 632.46, 1: 208.76, 2: 133.96, 3: 379.26}
        stack_tracker_my_turn_on_turn = {4: 1.95, 5: 71.38, 6: 632.46, 1: 188.76, 2: 0, 3: 0}
        am_i_in_position_to_bettor = True
        extra_information = {'my_on_flop_action': 'CALL', 'i_bet_on_flop': False, 'opp_bet_on_flop': False,
                             'checked_on_flop': True, 'pos_of_bettor_on_flop': None, 'i_bet_on_turn': True,
                             'opp_bet_on_turn': True, 'checked_on_turn': False, 'pos_of_bettor_on_turn': 1}
        # action_on_turn = BET

        AMHOF = FillHandOnFlop(num_list, suit_list, [[11, 'D'], [10, 'D'], [6, 'C']], [[11, 'C'], [3, 'S'], [2, 'S']], my_position, extra_information)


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

# scenario1 11:50
    def test_new_bot_run_scenario3(self):
        """
        TODO: haven't changed the below it is from another bot run.

        Look at what a great bet he is doing, need to emulate that!
        Note the SPR and play on flop and the turn cards that complete both turns!
        The fear that he will bet again on the river is enough to get everyone including myself with
        a flush to fold.

        Guy who is last to act, short-handed did not bet on the flop but was in position to guy who was,
        and guy who bet checks the turn.

        On flop board paired bottom card, on turn Ace hit on that board.
        And flush completed on the other.

        Checked to him, out SPR's are around 4.

        He bet and everyone folded.

        N.B. I think this is effective if SPR's are precisely around 4, because threat of all in on river
        makes people fold on turn.
        """
        my_position = 1
        num_list = [14, 11, 11, 10, 3, 3]
        suit_list = ['H', 'H', 'D', 'C', 'S', 'D']
        big_blind = 0.4

        turn1, turn2 = [[14, 'D'], [12, 'H'], [5, 'D'], [5, 'C']], [[13, 'D'], [11, 'C'], [8, 'D'], [4, 'D']]
        pot_size = 51
        chips_detection = {6: False, 1: False, 3: True, 4: False, 5: False}
        guy_to_right_bet_size = False
        has_it_been_three_bet = False
        no_players_to_act_ahead_of_me = 2
        no_players_in_pot = 3
        my_SPR_before_any_betting = 4
        SPR_of_table_not_including_me = {1: 0, 3: 4, 4: 10, 5:0, 6:0}
        am_i_in_position_to_bettor = False
        extra_information = {'my_on_flop_action': 'CALL', 'i_bet_on_flop': False, 'opp_bet_on_flop': False,
                             'checked_on_flop': True, 'pos_of_bettor_on_flop': None}

        AMHOF = FillHandOnFlop(num_list, suit_list, [[12, 'H'], [5, 'D'], [5, 'C']], [[11, 'C'], [8, 'D'], [4, 'D']], my_position, extra_information)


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

# scenario1 25:27
    def test_new_bot_run_scenario4(self):
        """
        TODO: haven't changed the below it is from another bot run.

        NOTE THE TURN AND RIVER PLAY, HEADS UP IP, AND TO CALL ON THE TURN RATHER THAN RAISE!

        Then check on river that I am BETTING with nut flush.

        CODEWISE:
        - if one board paired and non-paired card not very high, and I don't have any of it.
        - if I am IP to bettor,
        - CALL a bet if he bets.
        - Then on river if I still have nut flush raise then?

        I was going to write a don't hate a raise on the turn, but I kinda do, because
        if he happens to have trips on the board I have nut flush, I am getting rolled.

        BOT right now would raise, so get it to CALL instead.

        Three bet detected again on flop?? Pattern, whenever it is min bet it detects it as three-bet. NOt sure why.
        """
        my_position = 2
        num_list = [14, 13, 10, 8, 3, 2]
        suit_list = ['D', 'C', 'D', 'C', 'C', 'D']
        big_blind = 1.0

        turn1, turn2 = [[12, 'D'], [8, 'D'], [6, 'H'], [3, 'D']], [[6, 'C'], [5, 'H'], [5, 'C'], [2, 'H']]
        pot_size = 28
        chips_detection = {6: False, 1: True, 3: False, 4: False, 5: False}
        guy_to_right_bet_size = True
        has_it_been_three_bet = False
        no_players_to_act_ahead_of_me = 0
        no_players_in_pot = 2
        my_SPR_before_any_betting = 8
        SPR_of_table_not_including_me = {1: 13, 3: 0, 4: 0, 5:0, 6:0}
        am_i_in_position_to_bettor = False
        extra_information = {'my_on_flop_action': 'CALL', 'i_bet_on_flop': False, 'opp_bet_on_flop': True,
                             'checked_on_flop': False, 'pos_of_bettor_on_flop': 1}

        AMHOF = FillHandOnFlop(num_list, suit_list, [[8, 'D'], [6, 'H'], [3, 'D']], [[6, 'C'], [5, 'H'], [5, 'C']], my_position, extra_information)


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