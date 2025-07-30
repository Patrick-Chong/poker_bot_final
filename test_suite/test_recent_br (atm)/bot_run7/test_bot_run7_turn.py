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

    # bot_run6 4:12
    def test_detection_rec_scenario1(self):
        """
        Continuation from flop scenario3, making sure that I BET on the turn.

        I still ahve top set one turn and other I still have top two pair and nothing completed on either flops;
        I was aggressor on the flop, but doesn't matter if I was aggressor should bet in ALL scenarios.

        Yepp, it is getting it in in all scenarios even if SPR is high and it has been 3-bet.
        """
        my_position = 3
        num_list = [14, 13, 13, 10, 9, 9]
        suit_list = ['C', 'C', 'D', 'D', 'H', 'D']
        big_blind = 0.6

        turn1, turn2 = [[10, 'C'], [9, 'S'], [4, 'H'], [2, 'D']], [[13, 'S'], [10, 'H'], [7, 'D'], [3, 'H']]
        biggest_bet = 0
        pot_size = 34.8
        guy_to_right_bet_size = True
        has_it_been_three_bet = True
        no_players_to_act_ahead_of_me = 1
        no_players_in_pot = 3
        my_SPR = 1.6
        my_SPR_before_any_betting = 40
        SPR_of_table_not_including_me = {1: 5.16, 2: 5, 6: 1.4, 4: 0, 5: 0.0}
        am_i_in_position_to_bettor = False
        extra_information = {'my_on_flop_action': 'CALL', 'i_bet_on_flop': False, 'opp_bet_on_flop': True,
                             'checked_on_flop': False, 'pos_of_bettor_on_flop': 5, 'i_bet_on_turn': True,
                             'opp_bet_on_turn': True, 'checked_on_turn': False, 'pos_of_bettor_on_turn': 4}

        bet_tracker = {5: False, 2: False, 4: True, 1: False, 3: False}
        AMHOF = FillHandOnFlop(num_list, suit_list, [[10, 'C'], [9, 'S'], [4, 'H']], [[13, 'S'], [10, 'H'], [7, 'D']], my_position, extra_information)


        hand_ratings_board1_summary, hand_ratings_board2_summary, AMHOT = self.set_up_fill_turn_ratings(num_list, suit_list, turn1, turn2, extra_information, AMHOF)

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
