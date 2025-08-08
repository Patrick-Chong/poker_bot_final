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
                     extra_information, no_players_to_act_ahead_of_me, my_SPR,
                     my_SPR_before_any_betting, has_it_been_three_bet, SPR_of_table,
                     no_players_in_pot, am_i_in_position_to_bettor, AMHOF, SPR_of_table_not_including_me,
                     pos_of_bettor_on_flop, bet_tracker={}):

        ATD = AnalyseTurnDecision(guy_to_right_bet_size,pot_size, my_position, num_list, suit_list, big_blind)
        action_on_turn, check_raise_hand_condition = ATD.analyse_action_on_turn(hand_ratings_turn1_summary, hand_ratings_turn2_summary, extra_information,
                                                                                AMHOF, AMHOT, my_SPR, my_SPR_before_any_betting, no_players_to_act_ahead_of_me,
                                                                                guy_to_right_bet_size, has_it_been_three_bet, no_players_in_pot, am_i_in_position_to_bettor,
                                                                                SPR_of_table_not_including_me, pos_of_bettor_on_flop, my_position, bet_tracker)

        return action_on_turn, check_raise_hand_condition

class TestScenarios(TestTurnScenarios):

    # bot_run22_2_recent 35:12
    def test_detection_rec_scenario1(self):
        """
        Not sure why I am betting this hand full-ring in position, I do like it.
        But I'm not sure why I am betting it.

        I think I took over to bet manually, stop interfering with the bot please. thanks.
        """

        my_position = 6
        num_list = [14, 13, 11, 10, 10, 4]
        suit_list = ['H', 'D', 'C', 'S', 'D', 'C']
        big_blind = 0.4

        turn1, turn2 = [[14, 'D'], [13, 'S'], [9, 'D'], [4, 'S']], [[13, 'H'], [7, 'H'], [5, 'S'], [3, 'S']]
        biggest_bet = 0.2
        pot_size = 20.0
        is_pot_size_same_as_total_pot_size = False
        guy_to_right_bet_size = False
        has_it_been_three_bet = False
        fold_tracker = {1: False, 2: True, 3: False, 4: True, 5: False, 6: False}
        no_players_to_act_ahead_of_me = 0
        no_players_in_pot = 4
        my_SPR = 247.5
        my_SPR_before_any_betting = 2.48
        stack_tracker_start_of_street = {6: 49.5, 1: 231.6, 2: 0, 3: 129.9, 4: 0, 5: 36.0}
        stack_tracker_my_turn_on_turn = {6: 49.5, 1: 231.6, 2: 0, 3: 129.9, 4: 0, 5: 36.0}
        SPR_of_table_not_including_me = {1: 11.58, 2: 0.0, 3: 6.5, 4: 0.0, 5: 1.8}
        am_i_in_position_to_bettor = False
        extra_information = {'my_on_flop_action': 'CALL', 'i_bet_on_flop': False, 'opp_bet_on_flop': False,
                             'checked_on_flop': True, 'pos_of_bettor_on_flop': None, 'i_bet_on_turn': False,
                             'opp_bet_on_turn': False, 'checked_on_turn': True, 'pos_of_bettor_on_turn': None}
        # action_on_turn = CALL

        bet_tracker = {5: True, 2: False, 4: False, 1: False, 3: False}
        AMHOF = FillHandOnFlop(num_list, suit_list, [[13, 'S'], [9, 'D'], [4, 'S']], [[13, 'H'], [7, 'H'], [3, 'S']],
                               my_position, extra_information)

        hand_ratings_board1_summary, hand_ratings_board2_summary, AMHOT = self.set_up_fill_turn_ratings(num_list,
                                                                                                        suit_list,
                                                                                                        turn1, turn2,
                                                                                                        extra_information,
                                                                                                        AMHOF)

        action_on_turn, check_raise_hand_condition = self.analyse_turn(guy_to_right_bet_size, pot_size, my_position,
                                                                       num_list, suit_list, big_blind,
                                                                       hand_ratings_board1_summary,
                                                                       hand_ratings_board2_summary, AMHOT,
                                                                       extra_information, no_players_to_act_ahead_of_me,
                                                                       my_SPR,
                                                                       my_SPR_before_any_betting, has_it_been_three_bet,
                                                                       SPR_of_table_not_including_me,
                                                                       no_players_in_pot, am_i_in_position_to_bettor,
                                                                       AMHOF,
                                                                       SPR_of_table_not_including_me,
                                                                       extra_information.get('pos_of_bettor_on_flop'),
                                                                       bet_tracker=bet_tracker)

        breakpoint()
        assert action_on_turn == 'BET'
        assert not check_raise_hand_condition

# bot_run22_1_recent 36:22
    def test_detection_rec_scenario2(self):
        """
        Checking that I bet on the turn in this scenario.

        Checked on flop.

        One turn nothing completed;
        other flop I hit nut straight closed draw heavy.

        Checked to me 3-ways I am in position (last to act), lowest SPR between us is around 4 for everyone.


        It is indeed betting :)
        """

        my_position = 6
        num_list = [14, 13, 10, 8, 7, 7]
        suit_list = ['D', 'D', 'D', 'D', 'S', 'D']
        big_blind = 0.4

        turn1, turn2 = [[11, 'D'], [8, 'C'], [4, 'H'], [2, 'H']], [[11, 'H'], [6, 'H'], [5, 'C'], [4, 'C']]
        biggest_bet = 0.0
        pot_size = 8.4
        is_pot_size_same_as_total_pot_size = True
        guy_to_right_bet_size = False
        has_it_been_three_bet = False
        fold_tracker = {1: False, 2: True, 3: True, 4: True, 5: False, 6: False}
        no_players_to_act_ahead_of_me = 0
        no_players_in_pot = 3
        my_SPR = 6.0
        my_SPR_before_any_betting = 6.0
        stack_tracker_start_of_street = {6: 50.4, 1: 212.2, 2: 0, 3: 0, 4: 0, 5: 57.0}
        stack_tracker_my_turn_on_turn = {6: 50.4, 1: 212.2, 2: 0, 3: 0, 4: 0, 5: 57.0}
        SPR_of_table_not_including_me = {1: 25.26, 2: 0.0, 3: 0.0, 4: 0.0, 5: 6.79}
        am_i_in_position_to_bettor = False
        extra_information = {'my_on_flop_action': 'CALL', 'i_bet_on_flop': False, 'opp_bet_on_flop': False,
                             'checked_on_flop': True, 'pos_of_bettor_on_flop': None, 'i_bet_on_turn': True,
                             'opp_bet_on_turn': False, 'checked_on_turn': False, 'pos_of_bettor_on_turn': None}
        # action_on_turn = BET

        bet_tracker = {5: False, 2: False, 4: False, 1: False, 3: False}
        AMHOF = FillHandOnFlop(num_list, suit_list, [[11, 'D'], [4, 'H'], [2, 'H']], [[11, 'H'], [6, 'H'], [4, 'C']],
                               my_position, extra_information)

        hand_ratings_board1_summary, hand_ratings_board2_summary, AMHOT = self.set_up_fill_turn_ratings(num_list,
                                                                                                        suit_list,
                                                                                                        turn1, turn2,
                                                                                                        extra_information,
                                                                                                        AMHOF)

        action_on_turn, check_raise_hand_condition = self.analyse_turn(guy_to_right_bet_size, pot_size, my_position,
                                                                       num_list, suit_list, big_blind,
                                                                       hand_ratings_board1_summary,
                                                                       hand_ratings_board2_summary, AMHOT,
                                                                       extra_information, no_players_to_act_ahead_of_me,
                                                                       my_SPR,
                                                                       my_SPR_before_any_betting, has_it_been_three_bet,
                                                                       SPR_of_table_not_including_me,
                                                                       no_players_in_pot, am_i_in_position_to_bettor,
                                                                       AMHOF,
                                                                       SPR_of_table_not_including_me,
                                                                       extra_information.get('pos_of_bettor_on_flop'),
                                                                       bet_tracker=bet_tracker)

        breakpoint()
        assert action_on_turn == 'BET'
        assert not check_raise_hand_condition
