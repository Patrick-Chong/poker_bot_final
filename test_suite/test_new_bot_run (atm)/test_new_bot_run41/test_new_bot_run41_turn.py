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
                                                                                SPR_of_table_not_including_me, pos_of_bettor_on_flop, my_position, chips_detection,
                                                                                short_stack_all_in_bet)

        return action_on_turn, check_raise_hand_condition

class TestScenarios(TestTurnScenarios):

    # scenario1 00:46
    def test_new_bot_run_scenario1(self):
        """
        Continuation from flop scenario 1.

        I was aggressor on flop, on turn I hit nut AKQJ10 straight.

        Other flop no flush completed, board pair non-top card and i have overpair.

        SPR is < 1.5 for both of us. BET.

        It is indeed betting, and raising if someone bet, which is right given SPR.
        """
        my_position = 3
        num_list = [14, 13, 13, 11, 10, 8]
        suit_list = ['S', 'S', 'H', 'C', 'S', 'H']
        big_blind = 0.2

        turn1, turn2 = [[14, 'H'], [12, 'S'], [11, 'H'], [8, 'C']], [[12, 'D'], [10, 'D'], [7, 'C'], [7, 'H']]
        pot_size = 15.8
        total_pot_incl_bets = 15.8
        biggest_bet = 0
        chips_detection = {1: True, 2:False , 3: False, 4: False, 5: False, 6: False}
        guy_to_right_bet_size = True
        has_it_been_three_bet = False
        no_players_to_act_ahead_of_me = 0
        no_players_in_pot = 2
        my_SPR_before_any_betting = 1.3
        SPR_of_table_not_including_me = {1:1.3, 2: 0, 3: 0, 4: 0, 5: 0, 6: 0}
        stack_tracker_start_of_street = {1: 56.25, 2: 0, 3: 39.68, 4: 0, 5: 79.37, 6: 96.01}
        stack_tracker_my_turn_on_turn = {}
        am_i_in_position_to_bettor = False
        short_stack_all_in_bet = False
        extra_information = {'my_on_flop_action': 'CALL', 'i_bet_on_flop': True, 'opp_bet_on_flop': False,
                             'checked_on_flop': False, 'pos_of_bettor_on_flop': 3, 'pot_size_on_flop': 4.2,
                             'total_pot_incl_bets_on_flop': 9.0, }
        # action_on_turn = BET
        AMHOF = FillHandOnFlop(num_list, suit_list, [[12, 'S'], [11, 'H'], [8, 'C']], [[12, 'D'], [10, 'D'], [7, 'C']], my_position, extra_information)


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


# scenario1 02:28
    def test_new_bot_run_scenario2(self):
        """
        It was multi-way on the flop, and someone bet and many including myself called, with good equity.
        I had/have two difference nut flush draws from the flop.
        One straight was completed, other nothing completed, but on the turn a straight completed.

        On the turn I should fold when neither of my flush draws hit.

        SPR is about 1 for all 3 of us, I am closing the action, so I am getting 4 to 1.


        I wonder why it's calling.
        There was an older scenario from bot_run41 (yes coincidence it is the same number bot run as this one) that
        was coded incorrectly, or rather missing some stuff.

        It is now folding after correcting the above.

        TODO: NEED TO GO OVER ALL OF THE EXISTING SCENARIOS CODED AND MAKE SURE THEY ARE 'CORRECT' WITH MY MOST RECENT KNOWLEDGE.
        """
        my_position = 2
        num_list = [14, 14, 14, 9, 9, 5]
        suit_list = ['S', 'H', 'C', 'S', 'C', 'S']
        big_blind = 0.2

        turn1, turn2 = [[10, 'S'], [7, 'S'], [6, 'D'], [2, 'D']], [[13, 'H'], [6, 'C'], [4, 'C'], [3, 'S']]
        pot_size = 27.0
        total_pot_incl_bets = 75.67
        biggest_bet = 30.67
        stack_tracker_start_of_street = {2: 33.66, 3: 39.14, 4: 0, 5: 30.67, 6: 0, 1: 47.08}
        stack_tracker_my_turn_on_turn = {2: 33.66, 3: 21.14, 4: 0, 5: 0, 6: 0, 1: 0}
        chips_detection = {2: False, 3: True, 4: False, 5: True, 6: False, 1: False}
        guy_to_right_bet_size = True
        has_it_been_three_bet = False
        fold_tracker = {3: False, 4: True, 5: False, 6: True, 1: True, 2: False}
        no_players_to_act_ahead_of_me = 0
        no_players_in_pot = 3
        my_SPR_before_any_betting = 1.25
        SPR_of_table_not_including_me = {3: 1.45, 4: 0.0, 5: 1.14, 6: 0.0, 1: 1.74}
        am_i_in_position_to_bettor = False
        short_stack_all_in_bet = False
        extra_information = {'my_on_flop_action': 'CALL', 'i_bet_on_flop': False, 'opp_bet_on_flop': True,
                             'checked_on_flop': False, 'pos_of_bettor_on_flop': 1, 'pot_size_on_flop': 5.4,
                             'total_pot_incl_bets_on_flop': 21.6, 'i_bet_on_turn': False, 'opp_bet_on_turn': True,
                             'checked_on_turn': False, 'pos_of_bettor_on_turn': 5, 'pot_size_on_turn': 27.0,
                             'total_pot_incl_bets_on_turn': 75.67}
        # action_on_turn = CALL
        AMHOF = FillHandOnFlop(num_list, suit_list, [[10, 'S'], [7, 'S'], [6, 'D']], [[13, 'H'], [6, 'C'], [4, 'C']], my_position, extra_information)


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

    # scenario3 5:31
    def test_new_bot_run_scenario3(self):
        """
        TODO: change below, and add the bluff
        I have folded, but what an incredible bluff spot if you were in the pot on the turn here, LAST TO ACT, checked to me.

        CODEWISE:
        - short handed, last to act.
        - OPEN straight completed on flop, on turn middle card paired AND flush came in too, not that it matters BUT it looks scary,
        - Other turn, is quite 'dry', one flush draw but nums are far from each other.
        - IMPORTANT: SPR >= 3 or 4
        """
        my_position = 2
        num_list = [14, 14, 14, 9, 9, 5]
        suit_list = ['S', 'H', 'C', 'S', 'C', 'S']
        big_blind = 0.2

        turn1, turn2 = [[10, 'S'], [7, 'S'], [6, 'D'], [2, 'D']], [[13, 'H'], [6, 'C'], [4, 'C'], [3, 'S']]
        pot_size = 27.0
        total_pot_incl_bets = 75.67
        biggest_bet = 30.67
        stack_tracker_start_of_street = {2: 33.66, 3: 39.14, 4: 0, 5: 30.67, 6: 0, 1: 47.08}
        stack_tracker_my_turn_on_turn = {2: 33.66, 3: 21.14, 4: 0, 5: 0, 6: 0, 1: 0}
        chips_detection = {2: False, 3: True, 4: False, 5: True, 6: False, 1: False}
        guy_to_right_bet_size = True
        has_it_been_three_bet = False
        fold_tracker = {3: False, 4: True, 5: False, 6: True, 1: True, 2: False}
        no_players_to_act_ahead_of_me = 0
        no_players_in_pot = 3
        my_SPR_before_any_betting = 1.25
        SPR_of_table_not_including_me = {3: 1.45, 4: 0.0, 5: 1.14, 6: 0.0, 1: 1.74}
        am_i_in_position_to_bettor = False
        short_stack_all_in_bet = False
        extra_information = {'my_on_flop_action': 'CALL', 'i_bet_on_flop': False, 'opp_bet_on_flop': True,
                             'checked_on_flop': False, 'pos_of_bettor_on_flop': 1, 'pot_size_on_flop': 5.4,
                             'total_pot_incl_bets_on_flop': 21.6, 'i_bet_on_turn': False, 'opp_bet_on_turn': True,
                             'checked_on_turn': False, 'pos_of_bettor_on_turn': 5, 'pot_size_on_turn': 27.0,
                             'total_pot_incl_bets_on_turn': 75.67}
        # action_on_turn = CALL
        AMHOF = FillHandOnFlop(num_list, suit_list, [[10, 'S'], [7, 'S'], [6, 'D']], [[13, 'H'], [6, 'C'], [4, 'C']],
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
            extra_information.get('pos_of_bettor_on_flop'), chips_detection, short_stack_all_in_bet)
        breakpoint()
        assert action_on_turn == 'BET'
        assert not check_raise_hand_condition


# scenario4 48:28
    def test_new_bot_run_scenario4(self):
        """
        TODO: change below


        Opp checked to me in this case, but had it bet, check that I am calling with SPR <= 1
        """
        my_position = 2
        num_list = [14, 14, 14, 9, 9, 5]
        suit_list = ['S', 'H', 'C', 'S', 'C', 'S']
        big_blind = 0.2

        turn1, turn2 = [[10, 'S'], [7, 'S'], [6, 'D'], [2, 'D']], [[13, 'H'], [6, 'C'], [4, 'C'], [3, 'S']]
        pot_size = 27.0
        total_pot_incl_bets = 75.67
        biggest_bet = 30.67
        stack_tracker_start_of_street = {2: 33.66, 3: 39.14, 4: 0, 5: 30.67, 6: 0, 1: 47.08}
        stack_tracker_my_turn_on_turn = {2: 33.66, 3: 21.14, 4: 0, 5: 0, 6: 0, 1: 0}
        chips_detection = {2: False, 3: True, 4: False, 5: True, 6: False, 1: False}
        guy_to_right_bet_size = True
        has_it_been_three_bet = False
        fold_tracker = {3: False, 4: True, 5: False, 6: True, 1: True, 2: False}
        no_players_to_act_ahead_of_me = 0
        no_players_in_pot = 3
        my_SPR_before_any_betting = 1.25
        SPR_of_table_not_including_me = {3: 1.45, 4: 0.0, 5: 1.14, 6: 0.0, 1: 1.74}
        am_i_in_position_to_bettor = False
        short_stack_all_in_bet = False
        extra_information = {'my_on_flop_action': 'CALL', 'i_bet_on_flop': False, 'opp_bet_on_flop': True,
                             'checked_on_flop': False, 'pos_of_bettor_on_flop': 1, 'pot_size_on_flop': 5.4,
                             'total_pot_incl_bets_on_flop': 21.6, 'i_bet_on_turn': False, 'opp_bet_on_turn': True,
                             'checked_on_turn': False, 'pos_of_bettor_on_turn': 5, 'pot_size_on_turn': 27.0,
                             'total_pot_incl_bets_on_turn': 75.67}
        # action_on_turn = CALL
        AMHOF = FillHandOnFlop(num_list, suit_list, [[10, 'S'], [7, 'S'], [6, 'D']], [[13, 'H'], [6, 'C'], [4, 'C']],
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
            extra_information.get('pos_of_bettor_on_flop'), chips_detection, short_stack_all_in_bet)
        breakpoint()
        assert action_on_turn == 'BET'
        assert not check_raise_hand_condition