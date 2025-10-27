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

    # scenario1 3:47
    def test_new_bot_run_scenario1(self):
        """
        TODO: change below.

        With mine and opp's SPR >= 4 defo should call in position heeads up; and given the nut straight turn
        is double suited flush and I have one of the suits,

        Top set both turns!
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


# scenario1 4:51
    def test_new_bot_run_scenario2(self):
        """
        TODO: change below.

        Nothing to do just look at the situation and imagine we were heads up;
        Look on the river what Velvet has. Unlikely someone can have something on BOTH turns;
        Even aces you're doing okay against, you're getting rolled, but you're doing okay.

        But best to fold ofc, unless SPR is <= 1 or 1.5 then go in.
        My ace on other board is a saver in some ways
        Think about what hands beat you on both, not many.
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


# scenario2 15:39
    def test_new_bot_run_scenario3(self):
        """
        TODO: change below.

        Notice the power of position multi-way.
        Maybe Velvet has something, but on flop he didn't bet it was guy to his left that bet then checked on turn.
        And notice the low paired board one turn, and other turn quite dry-ish.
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


# scenario4 24:12
    def test_new_bot_run_scenario4(self):
        """
        TODO: change below.

        Need to get it in here for sure, given my SPR.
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



# scenario5 29:22
    def test_new_bot_run_scenario5(self):
        """
        TODO: MONITOR; fix put in place to correct the positions in my_stack for both old and new laptop

        Something went quite wrong with stack detection;
        1) My stack on my turn was detected as 0, hence <= 20% of pot so it went all in
        2) It says I bet on flop (which I didn't hence it is going all in with 20% of stack)
        3) Stack tracker on my turn looks wrong; the position of the stacks are wrong

        Found the issue..
        When I added this:

            if not chips_detection.get(pos):
                first_run_stacks.append(str(stack_tracker_start_of_street[pos]))
                continue

        'pos' references the images starting from my stack.
        But I use it to reference the pos in chips_detection, which is wrong.
        And they guy in position 1 (seat was empty so stack set to 0, hence it set my stack to 0)....
        """


# scenario6 42:04
    def test_new_bot_run_scenario6(self):
        """
        TODO: change below.

        Check what happens if my SPR was >= 3 in this case; should still be calling for sure.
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


# scenario7 46:44
    def test_new_bot_run_scenario7(self):
        """
        TODO: change below.

        Notice the SEMI-BLUFF from babamama; maybe he has it, but I doubt it with a 4 in my hand.
        Notice his position, short-handed, check you are doing the same; he could have 3 5 to be fair or be
        repping it, since he bet flop, in which case check you are playing it the same way, I'm sure my bot is.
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



# scenario8 56:06
    def test_new_bot_run_scenario8(self):
        """
        TODO: change below.

        Interesting bluff/semi-bluff spot if SPR >= 3 and heads up.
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



# scenario9 1:06:21
    def test_new_bot_run_scenario9(self):
        """
        TODO: change below.

        Worth a call given odds? - special scenatio to capture if you have big wrap draw and like top two pair
        (i.e. drawing to the nuts) and price is very good, e.g. 3 people bet and called behind you.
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


# scenario10 13:18 / 14:00
    def test_bot_run_scenario10(self):
        """
        TODO: change below

        Should either bet out, or call a bet, I prefer calling a bet to control size of pot.
        Especially when I have made flush on other turn.


        CODEWISE:
        - Say made flush above 10, and other turn, turned trips tcp (wasn't paired on flop).
        - What makes me want to call is that there are so many clubs across both turns.
        And house is closed A A K on the turn.
        Can code out that there are 5 clubs across both flops and I have 10 or higher flush and trips tcp.
        - And it was checked on flop.

        WAS ADDING THIS TO THE FLOP BY ACCIDENT THEN REALISED IT IS A TURN SCENARIO:
        # VERY SIMILAR TO ABOVE
        # difference is that trips tcp is closed A A K; it was checked on the flop though but no paired on the flop
        # So call to SEMI-BLUFF call; I have above 10 flush and there are 5 flush cards across both boards*
        if extra_information.get('checked_on_flop'):
            if (AMHOF.flopped_trips_tcp_flop1  and AMHOF.is_board_not_paired_on_flop2 and AMHOF.closed_ace_king_trips_tcp_flop1 and AMHOF.flopped_flush_above_ten_flop2) or \
        """
        my_position = 6
        num_list = [13, 12, 11, 9, 4, 3]
        suit_list = ['D', 'H', 'C', 'S', 'C', 'S']
        big_blind = 0.2

        flop1, flop2 = [[12, 'C'], [8, 'S'], [4, 'D']], [[13, 'C'], [9, 'D'], [8, 'H']]
        pot_size = 1.2
        total_pot_incl_bets = 1.2
        biggest_bet = 0
        chips_detection = {6: False, 1: False, 2: False, 3: False, 4: False, 5: False}
        guy_to_right_bet_size = False
        has_it_been_three_bet = False
        fold_tracker = {1: False, 2: False, 3: False, 4: False, 5: False, 6: False}
        no_players_to_act_ahead_of_me = 0
        no_players_in_pot = 6
        my_SPR_before_any_betting = 39.85
        SPR_of_table_not_including_me = {1: 25.32, 2: 8.83, 3: 17.62, 4: 8.17, 5: 11.68}
        am_i_in_position_to_bettor = False
        extra_information = {'my_on_flop_action': 'CALL', 'i_bet_on_flop': False, 'opp_bet_on_flop': False,
                             'checked_on_flop': True, 'pos_of_bettor_on_flop': None, 'i_bet_on_turn': False,
                             'opp_bet_on_turn': False, 'checked_on_turn': True, 'pos_of_bettor_on_turn': None,
                             'my_on_river_action': 'CALL'}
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