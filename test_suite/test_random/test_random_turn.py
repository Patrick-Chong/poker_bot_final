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


    def test_detection_rec_scenario1(self):
        """
        Continuation from scenario1 where I had nut flush and trips on bcp.

        I want to make sure that I continue if I hit house or still have nut flush.

        I am making up the turn, let's say nut flush is still good, and trips on other board only.

        Okay I am betting and getting it in, I like it.

        In general I won't play super deep so if I still have nut flush, on the turn just get it in.
        """
        my_position = 6
        num_list = [14, 10, 9, 9, 6, 2]
        suit_list = ['H', 'C', 'S', 'H', 'C', 'D']
        big_blind = 0.4

        turn1, turn2 = [[5, 'H'], [5, 'C'], [2, 'S'], [2, 'C']], [[13, 'H'], [4, 'H'], [3, 'H'], [2, 'D']]
        biggest_bet = 1.8000000000000114
        pot_size = 4.8
        is_pot_size_same_as_total_pot_size = False
        guy_to_right_bet_size = True
        has_it_been_three_bet = False
        fold_tracker = {1: False, 2: False, 3: False, 4: False, 5: True, 6: False}
        no_players_to_act_ahead_of_me = 4
        no_players_in_pot = 5
        my_SPR = 30.67
        my_SPR_before_any_betting = 11.5
        SPR_of_table_not_including_me = {6: 11.5, 1: 2.33, 2: 22.04, 3: 3.4, 4: 47.29, 5: 13.29}
        am_i_in_position_to_bettor = True
        bet_tracker = {5: False, 2: False, 3: False, 4: True, 6: False}
        extra_information = {'my_on_flop_action': 'CALL', 'i_bet_on_flop': True, 'opp_bet_on_flop': True,
                             'checked_on_flop': False, 'pos_of_bettor_on_flop': None, 'i_bet_on_turn': True,
                             'opp_bet_on_turn': False, 'checked_on_turn': False, 'pos_of_bettor_on_turn': None}
        # action_on_turn = BET
        bet_tracker = {5: False, 2: False, 4: False, 1: False, 3: True}
        AMHOF = FillHandOnFlop(num_list, suit_list, [[5, 'H'], [2, 'S'], [2, 'C']], [[13, 'H'], [4, 'H'], [3, 'H']], my_position, extra_information)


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
