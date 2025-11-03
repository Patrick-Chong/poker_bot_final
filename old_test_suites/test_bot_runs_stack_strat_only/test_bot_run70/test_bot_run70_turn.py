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
                     my_SPR_before_any_betting, has_it_been_three_bet, player_plaques, SPR_of_table,
                     no_players_in_pot, total_pot_including_bets, am_i_in_position_to_bettor, AMHOF, SPR_of_table_not_including_me):

        ATD = AnalyseTurnDecision(guy_to_right_bet_size,pot_size, my_position, num_list, suit_list, big_blind)
        action_on_turn, check_raise_hand_condition = ATD.analyse_action_on_turn(hand_ratings_turn1_summary, hand_ratings_turn2_summary, extra_information,
                                                                                AMHOF, AMHOT, my_SPR, my_SPR_before_any_betting, no_players_to_act_ahead_of_me,
                                                                                guy_to_right_bet_size, has_it_been_three_bet, no_players_in_pot, am_i_in_position_to_bettor,
                                                                                SPR_of_table_not_including_me)

        return action_on_turn, check_raise_hand_condition

class TestScenarios(TestTurnScenarios):

    # bot_run70 46:47
    def test_bot_run_scenario1(self):
        """
        Simply quads was not detected on turn2, turn was K 8 8 8 and I had an 8 in my hand.

        Yepp wasn't being detected, but now fixed.
        """
        my_position = 1
        num_list = [14, 12, 8, 5, 4, 3]
        suit_list = ['C', 'S', 'S', 'S', 'C', 'H']
        big_blind = 0.4

        turn1, turn2 = [[7, 'S'], [7, 'C'], [6, 'C'], [5, 'C']], [[13, 'S'], [8, 'H'], [8, 'C'], [8, 'D']]
        pot_size = 2.4
        total_pot_including_bets = 8.0
        guy_to_right_bet_size = 2.4
        has_it_been_three_bet = False
        player_plaques = {1: 'grey', 2: 'orange', 3: 'grey', 4: 'grey', 5: 'orange', 6: 'grey'}
        no_players_to_act_ahead_of_me = 2
        no_players_in_pot = 3
        my_SPR = 26.416666666666668
        my_SPR_before_any_betting = 26.416666666666668
        stack_tracker = {1: 63.4, 2: 157.09, 3: 0, 4: 0, 5: 83.06, 6: 0}
        SPR_of_table_not_including_me = {1: 0, 2: 66.7875, 3: 0, 4: 0, 5: 35.94166666666667, 6: 0}
        am_i_in_position_to_bettor = False
        extra_information = {'my_on_flop_action': 'CALL', 'i_bet_on_flop': False, 'opp_bet_on_flop': False,
                             'checked_on_flop': True, 'i_bet_on_turn': False, 'opp_bet_on_turn': True,
                             'checked_on_turn': False}
        # action_on_flop = CALLd just as a filler so things don't break downstream
        AMHOF = FillHandOnFlop(num_list, suit_list, [[7, 'S'], [6, 'C'], [5, 'C']], [[13, 'S'], [8, 'H'], [8, 'C']], my_position, extra_information)


        hand_ratings_board1_summary, hand_ratings_board2_summary, AMHOT = self.set_up_fill_turn_ratings(num_list, suit_list, turn1, turn2, extra_information, AMHOF)

        action_on_turn, check_raise_hand_condition = self.analyse_turn(guy_to_right_bet_size, pot_size, my_position, num_list, suit_list, big_blind,
                                                                       hand_ratings_board1_summary, hand_ratings_board2_summary, AMHOT,
                                                                       extra_information, no_players_to_act_ahead_of_me, my_SPR,
                                                                       my_SPR_before_any_betting, has_it_been_three_bet, player_plaques,SPR_of_table_not_including_me,
                                                                       no_players_in_pot, total_pot_including_bets, am_i_in_position_to_bettor, AMHOF,
                                                                       SPR_of_table_not_including_me)
        breakpoint()
        assert action_on_turn == 'CALL'
        assert not check_raise_hand_condition

# bot_run70 47:47
    def test_bot_run_scenario2(self):
        """
        SPR <= 1, I have nut straight one turn and other turn flush completed I
        have baby flush that wasn't there on the flop, and I was aggressor on flop.
        """
        my_position = 6
        num_list = [14, 10, 7, 6, 4, 3]
        suit_list = ['D', 'D', 'S', 'C', 'C', 'D']
        big_blind = 0.4

        turn1, turn2 = [[13, 'C'], [5, 'C'], [4, 'H'], [2, 'D']], [[14, 'S'],[7, 'C'],  [4, 'C'], [2, 'C']]
        pot_size = 43.2
        total_pot_including_bets = 43.2
        guy_to_right_bet_size = 43.2
        has_it_been_three_bet = False
        player_plaques = {1: 'grey', 2: 'grey', 3: 'grey', 4: 'grey', 5: 'orange', 6: None}
        no_players_to_act_ahead_of_me = 0
        no_players_in_pot = 2
        my_SPR = 1
        my_SPR_before_any_betting = 1.01
        stack_tracker = {1: 0, 2: 0, 3: 0, 4: 0, 5: 1.5, 6: 1.01}
        SPR_of_table_not_including_me = {1: 0, 2: 0, 3: 0, 4: 0, 5: 1.5, 6: 0}
        am_i_in_position_to_bettor = False
        extra_information = {'my_on_flop_action': 'CALL', 'i_bet_on_flop': False, 'opp_bet_on_flop': False,
                             'checked_on_flop': True, 'i_bet_on_turn': False, 'opp_bet_on_turn': True,
                             'checked_on_turn': False}
        # action_on_flop = CALLd just as a filler so things don't break downstream
        AMHOF = FillHandOnFlop(num_list, suit_list, [[5, 'C'], [4, 'H'], [2, 'D']], [[14, 'S'], [4, 'C'], [2, 'C']], my_position, extra_information)


        hand_ratings_board1_summary, hand_ratings_board2_summary, AMHOT = self.set_up_fill_turn_ratings(num_list, suit_list, turn1, turn2, extra_information, AMHOF)

        action_on_turn, check_raise_hand_condition = self.analyse_turn(guy_to_right_bet_size, pot_size, my_position, num_list, suit_list, big_blind,
                                                                       hand_ratings_board1_summary, hand_ratings_board2_summary, AMHOT,
                                                                       extra_information, no_players_to_act_ahead_of_me, my_SPR,
                                                                       my_SPR_before_any_betting, has_it_been_three_bet, player_plaques,SPR_of_table_not_including_me,
                                                                       no_players_in_pot, total_pot_including_bets, am_i_in_position_to_bettor, AMHOF,
                                                                       SPR_of_table_not_including_me)
        breakpoint()
        assert action_on_turn == 'CALL'
        assert not check_raise_hand_condition