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

    # bot_run24_recent 10:57
    def test_detection_rec_scenario1(self):
        """
        Was checked on the flop, I am not in position and it is full-ring.

        On the turn I have open ended straight draw (weak wrap) one turn, and nut flush draw on both turns.

        I should 100% bet. SPR's are quite high.

        Ahh it is betting, in the actual scenario, it broke with an error
        """

        my_position = 3
        num_list = [14, 11, 10, 8, 5, 3]
        suit_list = ['C', 'S', 'H', 'H', 'D', 'C']
        big_blind = 0.1

        turn1, turn2 = [[12, 'S'], [11, 'C'], [7, 'C'], [3, 'H']], [[12, 'D'], [9, 'C'], [6, 'C'], [2, 'S']]
        biggest_bet = 0
        pot_size = 3.2
        guy_to_right_bet_size = False
        has_it_been_three_bet = False
        no_players_to_act_ahead_of_me = 2
        no_players_in_pot = 4
        my_SPR = 8.3
        my_SPR_before_any_betting = 8.3
        SPR_of_table_not_including_me = {2: 6.4, 3: 0.0, 4: 0.0, 5: 3.57, 6: 0.0}
        am_i_in_position_to_bettor = False
        extra_information = {'my_on_flop_action': 'CALL', 'i_bet_on_flop': False, 'opp_bet_on_flop': False,
                             'checked_on_flop': True, 'pos_of_bettor_on_flop': None, 'i_bet_on_turn': False,
                             'opp_bet_on_turn': False, 'checked_on_turn': False, 'pos_of_bettor_on_turn': None}
        # action_on_turn = FOLD

        bet_tracker = {5: False, 2: False, 4: False, 1: False, 3: False}
        AMHOF = FillHandOnFlop(num_list, suit_list, [[12, 'S'], [11, 'C'], [3, 'H']], [[12, 'D'], [6, 'C'], [2, 'S']],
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

    # bot_run24_recent 23:16
    def test_detection_rec_scenario2(self):
        """
        On the turn I have  nut flush draw on both turns.

        open-ended straight draw one turn.
        Other turn I have inside straight draw (and other baby-flush draw).

        Nothing completed on either turn.

        I folded to 3-bet, but annoying thing is that lots of 'dead' money in the pot.
        So I wouldn't have minded a call.

        N.B. Calculation:
        - I have 37%ish equity on the turn if my baby flush draw is no good.
        - And other outs like A, which I wouldn't expect would have been good is actually good.

        N.B. I would want to call if more players in the pot, which there defo was in this case.

        It's close.
        I reckon can code that if I have nut flush draw on both turns and open-ended straight draw on one.
        Then call. I have enough equity.
        Other cards may also be good on one turn or other.

        I am drawing to the NUTS, so worth it.

        N.B. can also add condition that if more than one player to act or in pot :)
        """

        my_position = 1
        num_list = [14, 10, 9, 5, 5, 3]
        suit_list = ['D', 'H', 'S', 'S', 'D', 'H']
        big_blind = 0.2

        turn1, turn2 = [[13, 'S'], [12, 'D'], [7, 'D'], [3, 'S']], [[13, 'H'], [8, 'D'], [7, 'C'], [4, 'D']]
        pot_size = 1.02
        guy_to_right_bet_size = True
        has_it_been_three_bet = True
        no_players_to_act_ahead_of_me = 4
        no_players_in_pot = 5
        my_SPR = 1.4
        my_SPR_before_any_betting = 20
        SPR_of_table_not_including_me = {2: 6.4, 3: 20, 4: 0.0, 5: 3.57, 6: 0.0}
        am_i_in_position_to_bettor = False
        extra_information = {'my_on_flop_action': 'CALL', 'i_bet_on_flop': False, 'opp_bet_on_flop': False,
                             'checked_on_flop': True, 'pos_of_bettor_on_flop': None, 'i_bet_on_turn': False,
                             'opp_bet_on_turn': False, 'checked_on_turn': False, 'pos_of_bettor_on_turn': None}
        # action_on_turn = FOLD

        bet_tracker = {5: True, 2: False, 4: True, 1: False, 3: False}
        AMHOF = FillHandOnFlop(num_list, suit_list, [[13, 'S'], [12, 'D'], [7, 'D']], [[13, 'H'], [7, 'C'], [4, 'D']],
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