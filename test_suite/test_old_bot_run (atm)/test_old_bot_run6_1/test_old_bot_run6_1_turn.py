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

    # scenario1 01:50
    def test_new_bot_run_scenario1(self):
        """
        TODO: RECONSIDER BELOW MAYBE, NOT A MAJOR ONE, I DON'T HATE THE FOLD.

        Perhaps fold here is completely fine.
        with low SPR I don't hate a call with being in position, and it being checked on the flop
        and on turn I turned second nut flush, and other board I have straight and flush draw.
        N.B. I have a set asa well on flush completed board.
        """
        my_position = 2
        num_list = [12, 11, 6, 6, 4, 3]
        suit_list = ['H', 'H', 'S', 'C', 'S', 'D']
        big_blind = 0.2

        turn1, turn2 = [[14, 'H'], [12, 'C'], [7, 'H'], [6, 'H']], [[14, 'D'], [13, 'S'], [7, 'D'], [3, 'S']]
        pot_size = 1.2
        total_pot_incl_bets = 2.4
        biggest_bet = 1.2
        chips_detection = {2: False, 3: False, 4: False, 5: False, 6: False, 1: True}
        guy_to_right_bet_size = True
        has_it_been_three_bet = False
        fold_tracker = {3: False, 4: False, 5: False, 6: False, 1: False, 2: False}
        no_players_to_act_ahead_of_me = 4
        no_players_in_pot = 6
        my_SPR_before_any_betting = 21.5
        SPR_of_table_not_including_me = {3: 22.78, 4: 14.83, 5: 2.68, 6: 49.04, 1: 7.33}
        stack_tracker_start_of_street = {2: 25.8, 3: 27.34, 4: 17.8, 5: 3.21, 6: 58.85, 1: 8.8}
        stack_tracker_my_turn_on_turn = {2: 25.8, 3: 25.8, 4: 27.34, 5: 17.8, 6: 3.21, 1: 58.85}
        am_i_in_position_to_bettor = True
        short_stack_all_in_bet = False
        extra_information = {'my_on_flop_action': 'CALL', 'i_bet_on_flop': False, 'opp_bet_on_flop': False,
                             'checked_on_flop': True, 'pos_of_bettor_on_flop': None, 'i_bet_on_turn': False,
                             'opp_bet_on_turn': True, 'checked_on_turn': False, 'pos_of_bettor_on_turn': 1}
        # action_on_turn = FOLD

        AMHOF = FillHandOnFlop(num_list, suit_list, [[14, 'H'], [12, 'C'], [6, 'H']], [[13, 'S'], [7, 'D'], [3, 'S']], my_position, extra_information)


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


# scenario2 07:44
    def test_new_bot_run_scenario2(self):
        """
        I would for sure call on turn if it was checked on flop and given high SPR.

        Look on river, make sure that I am CALLING a BET on the river-  I think it should be calling.

        CODEWISE:
        - checked on flop;
        - On turn I have SPR >= 10 and bet but not 3-bet I am last to act more than one player in pot
        - both flushes completed on turns, I have second nut flush one turn and second set on other.

        N.B. on river top card paired where I hate middle set, and still have second nut flush on other board.
        Guy who bet checks and other guy bets (we are 3-handed had I called on turn)

        One of those you are calling bluffs, because of how it was played.

        TODO: I am check raising flop in this scenario but no one bets so I don't get a chance,
            however action_on_flop is marked as i_bet_on_flop: True; need to change this somehow.
        """
        my_position = 1
        num_list = [12, 12, 11, 10, 5, 4]
        suit_list = ['S', 'D', 'C', 'S', 'D', 'H']
        big_blind = 0.2

        turn1, turn2 = [[13, 'C'], [12, 'C'], [9, 'S'], [3, 'C']], [[13, 'D'], [11, 'H'], [6, 'D'], [4, 'D']]
        pot_size = 1.5
        total_pot_incl_bets = 4.5
        biggest_bet = 1.5
        chips_detection = {1: False, 2: True, 3: False, 4: False, 5: False, 6: True}
        guy_to_right_bet_size = True
        has_it_been_three_bet = False
        fold_tracker = {2: False, 3: True, 4: True, 5: True, 6: False, 1: False}
        no_players_to_act_ahead_of_me = 0
        no_players_in_pot = 3
        my_SPR_before_any_betting = 17.13
        SPR_of_table_not_including_me = {2: 28.38, 3: 12.42, 4: 0.0, 5: 29.73, 6: 6.11}
        stack_tracker_start_of_street = {1: 25.7, 2: 42.57, 3: 18.63, 4: 0, 5: 44.59, 6: 9.16}
        stack_tracker_my_turn_on_turn = {1: 25.7, 2: 41.07, 3: 0, 4: 0, 5: 0, 6: 0}
        am_i_in_position_to_bettor = False
        short_stack_all_in_bet = False
        extra_information = {'my_on_flop_action': 'BET', 'i_bet_on_flop': True, 'opp_bet_on_flop': False,
                             'checked_on_flop': False, 'pos_of_bettor_on_flop': None, 'i_bet_on_turn': False,
                             'opp_bet_on_turn': True, 'checked_on_turn': False, 'pos_of_bettor_on_turn': 6}
        # action_on_turn = FOLD

        AMHOF = FillHandOnFlop(num_list, suit_list, [[12, 'C'], [9, 'S'], [3, 'C']], [[13, 'D'], [11, 'H'], [6, 'D']], my_position, extra_information)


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


# scenario3 19:17
    def test_new_bot_run_scenario3(self):
        """
        Why is it calling here??

        biggest_bet detected as -44...

        It has been fixed now.
        """
        my_position = 6
        num_list = [14, 13, 10, 9, 3, 2]
        suit_list = ['C', 'S', 'H', 'C', 'S', 'C']
        big_blind = 0.2

        turn1, turn2 = [[14, 'D'], [11, 'H'], [11, 'C'], [9, 'H']], [[9, 'D'], [8, 'H'], [5, 'C'], [4, 'H']]
        pot_size = 0.9
        total_pot_incl_bets = 1.8
        biggest_bet = -88.2
        chips_detection = {6: False, 1: True, 2: False, 3: False, 4: False, 5: False}
        guy_to_right_bet_size = False
        has_it_been_three_bet = False
        fold_tracker = {1: False, 2: True, 3: True, 4: True, 5: True, 6: False}
        no_players_to_act_ahead_of_me = 0
        no_players_in_pot = 2
        my_SPR_before_any_betting = 49.67
        SPR_of_table_not_including_me = {1: 28.64, 2: 0.0, 3: 0.0, 4: 39.77, 5: 0.0}
        stack_tracker_start_of_street = {6: 44.7, 1: 25.78, 2: 0, 3: 0, 4: 35.79, 5: 0}
        stack_tracker_my_turn_on_turn = {6: 44.7, 1: 0.0, 2: 0, 3: 0, 4: 0, 5: 0}
        am_i_in_position_to_bettor = False
        short_stack_all_in_bet = False
        extra_information = {'my_on_flop_action': 'CALL', 'i_bet_on_flop': False, 'opp_bet_on_flop': False,
                             'checked_on_flop': True, 'pos_of_bettor_on_flop': None, 'i_bet_on_turn': False,
                             'opp_bet_on_turn': False, 'checked_on_turn': True, 'pos_of_bettor_on_turn': None,
                             'my_on_river_action': 'BET'}
        # action_on_turn = CALL

        AMHOF = FillHandOnFlop(num_list, suit_list, [[11, 'H'], [11, 'C'], [9, 'H']], [[8, 'H'], [5, 'C'], [4, 'H']], my_position, extra_information)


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


# scenario4 20:17
    def test_new_bot_run_scenario4(self):
        """
        Great bluff spot short-handed only.

        The board is 'locked'; and one of them since flop.

        CODEWISE:
        - short-handed in position;
        - AKQJ10 straight completes on turn that wasn't there on flop
        - Other board 4 4 A on the flop and 6 on turn
        - Checked on flop, BET on the turn if checked to me.

        Crucially-ish, but what makes this better is the A 10 completes the straight on one turn, and there is an ACE on the board paired turn.
        So let's code this. I like blockers, play probability :)

        ADDED the above as described :) as a PURE-BLUFF SPOT.
        """
        my_position = 5
        num_list = [7, 6, 5, 3, 3, 2]
        suit_list = ['D', 'C', 'D', 'C', 'D', 'C']
        big_blind = 0.2

        turn1, turn2 =[[13, 'H'], [12, 'C'], [11, 'S'], [7, 'C']], [[14, 'H'], [6, 'H'], [4, 'S'], [4, 'D']]
        pot_size = 1.2
        total_pot_incl_bets = 1.2
        biggest_bet = 0
        chips_detection = {5: False, 6: False, 1: False, 2: False, 3: False, 4: False}
        guy_to_right_bet_size = False
        has_it_been_three_bet = False
        fold_tracker = {6: False, 1: True, 2: True, 3: False, 4: True, 5: False}
        no_players_to_act_ahead_of_me = 1
        no_players_in_pot = 3
        my_SPR_before_any_betting = 36.17
        SPR_of_table_not_including_me = {6: 22.51, 1: 0.0, 2: 0.0, 3: 29.49, 4: 0.0}
        stack_tracker_start_of_street = {5: 43.4, 6: 27.01, 1: 0, 2: 0, 3: 35.39, 4: 0}
        stack_tracker_my_turn_on_turn = {}
        short_stack_all_in_bet = False
        am_i_in_position_to_bettor = False
        extra_information = {'my_on_flop_action': 'CALL', 'i_bet_on_flop': False, 'opp_bet_on_flop': False,
                             'checked_on_flop': True, 'pos_of_bettor_on_flop': None, 'i_bet_on_turn': False,
                             'opp_bet_on_turn': False, 'checked_on_turn': True, 'pos_of_bettor_on_turn': None,
                             'my_on_river_action': 'FOLD'}
        # action_on_turn = CALL

        AMHOF = FillHandOnFlop(num_list, suit_list, [[12, 'C'], [11, 'S'], [7, 'C']], [[14, 'H'], [4, 'S'], [4, 'D']], my_position, extra_information)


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


# scenario5 21:57
    def test_new_bot_run_scenario5(self):
        """
        TODO: COME BACK MAYBE - on second thought not so great, but maybe? Nothing is blocked or related.
            Below has been changed.

        Again, great spot to bluff SHORT-HANDED only.
        """
        my_position = 2
        num_list = [12, 12, 11, 8, 3, 2]
        suit_list = ['S', 'D', 'H', 'S', 'C', 'S']
        big_blind = 0.2

        turn1, turn2 = [[6, 'C'], [5, 'C'], [5, 'H'], [3, 'S']], [[13, 'H'], [9, 'H'], [9, 'S'], [6, 'S']]
        pot_size = 1.8
        total_pot_incl_bets = 1.8
        biggest_bet = 0
        chips_detection = {2: False, 3: False, 4: False, 5: False, 6: False, 1: False}
        guy_to_right_bet_size = False
        has_it_been_three_bet = False
        fold_tracker = {3: False, 4: True, 5: True, 6: False, 1: True, 2: False}
        no_players_to_act_ahead_of_me = 2
        no_players_in_pot = 3
        my_SPR_before_any_betting = 23.78
        SPR_of_table_not_including_me = {3: 15.29, 4: 0.0, 5: 0.0, 6: 19.33, 1: 0.0}
        stack_tracker_start_of_street = {2: 42.8, 3: 27.53, 4: 0, 5: 0, 6: 34.79, 1: 0}
        stack_tracker_my_turn_on_turn = {}
        am_i_in_position_to_bettor = False
        extra_information = {'my_on_flop_action': 'CALL', 'i_bet_on_flop': False, 'opp_bet_on_flop': False,
                             'checked_on_flop': True, 'pos_of_bettor_on_flop': None, 'i_bet_on_turn': False,
                             'opp_bet_on_turn': False, 'checked_on_turn': True, 'pos_of_bettor_on_turn': None,
                             'my_on_river_action': 'FOLD'}

        AMHOF = FillHandOnFlop(num_list, suit_list, [[5, 'C'], [5, 'H'], [3, 'S']], [[13, 'H'], [9, 'H'], [6, 'S']], my_position, extra_information)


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


# scenario6 28:26
    def test_new_bot_run_scenario6(self):
        """
        Had someone RAISED my bet, check that I am folding.
        Yes.

        But I want to cover other scenarios too, because here likely the person betting has same nut straight, so great scenario of me 3/4 them.

        I would like a call if checked on flop, opp bet on turn and I am IP, and it has NOT been 3-bet.
        Likely opp has same straight as me :)
        And worse case my straight holds on the river.

        CODEWISE:
        - if I bet on flop or it was checked on flop; on turn I have nut straight closed and ANY house
        - if checked to me ip -> BET
        - if bet to me and not 3-bet -> CALL if I am IP to bettor.
        """
        my_position = 6
        num_list = [12, 9, 7, 5, 5, 4]
        suit_list = ['H', 'S', 'C', 'C', 'D', 'S']
        big_blind = 0.2

        turn1, turn2 = [[6, 'S'], [4, 'C'], [3, 'C'], [2, 'H']], [[13, 'H'], [10, 'H'], [10, 'D'], [5, 'H']]
        pot_size = 3.2
        total_pot_incl_bets = 3.2
        biggest_bet = 0
        chips_detection = {6: False, 1: False, 2: False, 3: True, 4: False, 5: False}
        guy_to_right_bet_size = True
        has_it_been_three_bet = False
        fold_tracker = {1: True, 2: False, 3: True, 4: False, 5: True, 6: False}
        no_players_to_act_ahead_of_me = 0
        no_players_in_pot = 3
        my_SPR_before_any_betting = 10.78
        SPR_of_table_not_including_me = {1: 0.0, 2: 14.09, 3: 0.0, 4: 8.81, 5: 0.0}
        stack_tracker_start_of_street = {6: 34.5, 1: 0, 2: 45.09, 3: 0, 4: 28.18, 5: 0}
        stack_tracker_my_turn_on_turn = {}
        am_i_in_position_to_bettor = True
        short_stack_all_in_bet = False
        extra_information = {'my_on_flop_action': 'BET', 'i_bet_on_flop': True, 'opp_bet_on_flop': False,
                             'checked_on_flop': False, 'pos_of_bettor_on_flop': None, 'i_bet_on_turn': True,
                             'opp_bet_on_turn': False, 'checked_on_turn': False, 'pos_of_bettor_on_turn': None,
                             'my_on_river_action': 'FOLD'}
        # action_on_turn = BET

        AMHOF = FillHandOnFlop(num_list, suit_list, [[6, 'S'], [4, 'C'], [3, 'C']], [[10, 'H'], [10, 'D'], [5, 'H']], my_position, extra_information)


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


# scenario7 29:26
    def test_new_bot_run_scenario7(self):
        """
        I would bet this in real-life. (7 suit flush made accounted for scenario) and I am IP checked on flop and checked to me on turn.

        Weird straight completed on one turn, to make it a SINGULAR STRAIGHT possibility (this is another idea) - only 8 9 makes a straight.
        Other turn completed a flush, I am IP full ring, and there is one more of the flush cards on
        the other turn, and I have 3 flush cards in my hand, i.e 7 of the flush cards are accounted for.

        Hmmm look on the river, you would be no good, but maybe they fold.

        CODEWISE:
        - 7 card suit accounted for and I have any made flush
        - Other board closed straight completed, and ANY two of the nut straight cards accounted for;
        (I was going to add that I have 10 or higher flush draw or rainbow turn, but I don't think this is necessary); I'm SEMI-BLUFFING more for my made flush.

        TODO: JUST TO NOTE - I removed need for straight to be closed; not we have K 10 6 7 ; it is NOT rated closed, which is right if you think about it.
        """
        my_position = 5
        num_list = [13, 9, 6, 5, 5, 2]
        suit_list = ['S', 'H', 'D', 'S', 'H', 'H']
        big_blind = 0.2

        turn1, turn2 = [[13, 'D'], [11, 'H'], [10, 'H'], [8, 'H']], [[13, 'H'], [10, 'S'], [7, 'D'], [6, 'S']]
        pot_size = 1.4
        total_pot_incl_bets = 1.4
        biggest_bet = 0
        chips_detection = {5: False, 6: False, 1: False, 2: False, 3: False, 4: False}
        guy_to_right_bet_size = False
        has_it_been_three_bet = False
        fold_tracker = {6: False, 1: False, 2: True, 3: False, 4: True, 5: False}
        no_players_to_act_ahead_of_me = 1
        no_players_in_pot = 4
        my_SPR_before_any_betting = 26.54
        SPR_of_table_not_including_me = {6: 29.63, 1: 31.96, 2: 0.0, 3: 19.88, 4: 0.0}
        stack_tracker_start_of_street = {5: 37.15, 6: 41.48, 1: 44.74, 2: 0, 3: 27.83, 4: 0}
        stack_tracker_my_turn_on_turn = {}
        short_stack_all_in_bet = False
        am_i_in_position_to_bettor = False
        extra_information = {'my_on_flop_action': 'CALL', 'i_bet_on_flop': False, 'opp_bet_on_flop': False,
                             'checked_on_flop': True, 'pos_of_bettor_on_flop': None}
        # action_on_turn = CALL

        AMHOF = FillHandOnFlop(num_list, suit_list, [[13, 'D'], [11, 'H'], [8, 'H']], [[13, 'H'], [10, 'S'], [6, 'S']], my_position, extra_information)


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


# scenario8 25:30
    def test_new_bot_run_scenario8(self):
        """
        Why is it betting? On second thought I don't hate the bet - not loving it but don't hate it either, but let's see why.

        N.B. Other scenarios similar to this one, but I need to BE LAST TO ACT OR
        Have something decent; though it isn't bad actually; on other board I have open ended straight draw + flush draw;
        but non are to the nuts.

        Ahh it's because I have a wrap, but the worst possible one - need to change it.

        NOTE*****
        ADDING (OR RATHER REMOVING) IF MORE THAN ONE WRAPS AND ANY OF THE HAVE GAP OF ONE BETWEEN EACH (THIS IS HOW YOU IDENTIFY THE LOWEST NUT WRAP)
        Then REMOVE IT FROM ANY WRAPS; don't need it.

        Perfect, it is checking after the change- but I like a bet if it is short-handed or heads up and I am last to act
        So let's add that. And I have any straight draw and flush draw on other board.
        And bottom set on one, and nothing completed on other and checked on flop and checked to me on turn.

        CALL down on the river?
        """
        my_position = 4
        num_list = [9, 7, 6, 5, 5, 2]
        suit_list = ['H', 'S', 'S', 'H', 'C', 'H']
        big_blind = 0.2

        turn1, turn2 = [[13, 'C'], [9, 'S'], [8, 'S'], [3, 'H']], [[12, 'H'], [10, 'D'], [6, 'C'], [5, 'D']]
        pot_size = 4.2
        total_pot_incl_bets = 4.2
        biggest_bet = 0
        chips_detection = {4: False, 5: False, 6: False, 1: False, 2: False, 3: False}
        guy_to_right_bet_size = False
        has_it_been_three_bet = False
        fold_tracker = {5: False, 6: True, 1: True, 2: False, 3: True, 4: False}
        no_players_to_act_ahead_of_me = 0
        no_players_in_pot = 3
        my_SPR_before_any_betting = 9.69
        SPR_of_table_not_including_me = {5: 6.59, 6: 0.0, 1: 0.0, 2: 8.19, 3: 0.0}
        stack_tracker_start_of_street = {4: 40.7, 5: 27.68, 6: 0, 1: 0, 2: 34.38, 3: 0}
        stack_tracker_my_turn_on_turn = {}
        am_i_in_position_to_bettor = False
        short_stack_all_in_bet = False
        extra_information = {'my_on_flop_action': 'CALL', 'i_bet_on_flop': False, 'opp_bet_on_flop': False,
                             'checked_on_flop': True, 'pos_of_bettor_on_flop': None, 'i_bet_on_turn': True,
                             'opp_bet_on_turn': False, 'checked_on_turn': False, 'pos_of_bettor_on_turn': None,
                             'my_on_river_action': 'FOLD'}
        # action_on_turn = BET

        AMHOF = FillHandOnFlop(num_list, suit_list,  [[9, 'S'], [8, 'S'], [3, 'H']], [[12, 'H'], [10, 'D'], [6, 'C']], my_position, extra_information)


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