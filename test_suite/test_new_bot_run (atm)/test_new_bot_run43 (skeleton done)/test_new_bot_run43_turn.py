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

    # scenario1 40:28
    def test_new_bot_run_scenario1(self):
        """
        TODO: change below.

        Should never be folding here, raising if anything.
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

    # scenario2 43:31
    def test_new_bot_run_scenario2(self):
        """
        TODO: change below.

        On the turn, if I had an open ended straight draw on flop1,
        given SPR I should call this off, my K 9 is likely good.
        """
        my_position = 3
        num_list = [14, 13, 13, 11, 10, 8]
        suit_list = ['S', 'S', 'H', 'C', 'S', 'H']
        big_blind = 0.2

        turn1, turn2 = [[14, 'H'], [12, 'S'], [11, 'H'], [8, 'C']], [[12, 'D'], [10, 'D'], [7, 'C'], [7, 'H']]
        pot_size = 15.8
        total_pot_incl_bets = 15.8
        biggest_bet = 0
        chips_detection = {1: True, 2: False, 3: False, 4: False, 5: False, 6: False}
        guy_to_right_bet_size = True
        has_it_been_three_bet = False
        no_players_to_act_ahead_of_me = 0
        no_players_in_pot = 2
        my_SPR_before_any_betting = 1.3
        SPR_of_table_not_including_me = {1: 1.3, 2: 0, 3: 0, 4: 0, 5: 0, 6: 0}
        stack_tracker_start_of_street = {1: 56.25, 2: 0, 3: 39.68, 4: 0, 5: 79.37, 6: 96.01}
        stack_tracker_my_turn_on_turn = {}
        am_i_in_position_to_bettor = False
        short_stack_all_in_bet = False
        extra_information = {'my_on_flop_action': 'CALL', 'i_bet_on_flop': True, 'opp_bet_on_flop': False,
                             'checked_on_flop': False, 'pos_of_bettor_on_flop': 3, 'pot_size_on_flop': 4.2,
                             'total_pot_incl_bets_on_flop': 9.0, }
        # action_on_turn = BET
        AMHOF = FillHandOnFlop(num_list, suit_list, [[12, 'S'], [11, 'H'], [8, 'C']], [[12, 'D'], [10, 'D'], [7, 'C']],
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


