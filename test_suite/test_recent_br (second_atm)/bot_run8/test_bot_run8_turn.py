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

    # bot_run8 12:58
    def test_detection_rec_scenario1(self):
        """
        Small disaster that could be bad.

        It is basically clicking the 'CALL' button before it is my turn to act.

        YES IT IS QUITE CLEAR IF YOU WATCH THE VIDEO WHY THIS IS.

        IT IS BECAUSE IT RUNS OUT OF TIME, then it clicks where the call button is, but it is no longer
        my turn, so if someone BETs, it has pre-clicked the call button.

        Not quite sure how to resolve this.

        N.B. I know what it is caused by though - it is running SUPER SLOW! If you look at the time it takes to
        kick things off after the new hand has started, it usually doesn't do this.
        Not sure exactly what causes it to run slowly.
        """
        my_position = 6
        num_list = [13, 13, 11, 8, 7, 5]
        suit_list = ['S', 'D', 'C', 'H', 'C', 'C']
        big_blind = 0.4

        turn1, turn2 = [[14, 'D'], [8, 'D'], [6, 'D'], [3, 'C']], [[14, 'S'], [13, 'C'], [11, 'H'], [4, 'S']]
        biggest_bet = 3.8000000000000007
        pot_size = 3.8
        is_pot_size_same_as_total_pot_size = False
        guy_to_right_bet_size = True
        has_it_been_three_bet = False
        fold_tracker = {1: False, 2: True, 3: True, 4: True, 5: True, 6: False}
        no_players_to_act_ahead_of_me = 3
        no_players_in_pot = 2
        my_SPR = 0.0
        my_SPR_before_any_betting = 0.0
        SPR_of_table_not_including_me = {6: 0.0, 1: 5.16, 2: 0.0, 3: 0.0, 4: 25.82, 5: 0.0}
        am_i_in_position_to_bettor = True
        extra_information = {'my_on_flop_action': 'CALL', 'i_bet_on_flop': False, 'opp_bet_on_flop': True,
                             'checked_on_flop': False, 'pos_of_bettor_on_flop': 5, 'i_bet_on_turn': True,
                             'opp_bet_on_turn': True, 'checked_on_turn': False, 'pos_of_bettor_on_turn': 4}
        # action_on_turn = BET

        bet_tracker = {5: False, 2: False, 4: False, 1: True, 3: False}
        AMHOF = FillHandOnFlop(num_list, suit_list, [[14, 'D'], [6, 'D'], [3, 'C']], [[13, 'C'], [11, 'H'], [4, 'S']], my_position, extra_information)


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
