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

    # bot_run96 scenario1 2:31
    def test_bot_run_scenario1(self):
        """
        Continuation from flop scenario, where I folded but now would have called.

        On the turn I have nut straight AQKJ10, and on other board I have flush draw (above 10) and inside straight draw.

        Should defo get it in, especially since making the straight that was NOT there on the flop.

        Nice, yes it gets it in, even if 3-bet! Niceee
        """
        my_position = 3
        num_list = [14, 13, 11, 11, 6, 5]
        suit_list = ['S', 'S', 'H', 'C', 'S', 'C']
        big_blind = 0.6

        turn1, turn2 = [[14, 'C'], [12, 'D'], [10, 'H'], [4, 'C']], [[13, 'C'], [10, 'S'], [7, 'D'], [6, 'C']]
        pot_size = 10.8
        total_pot_including_bets = 10.8
        guy_to_right_bet_size = 10.8
        has_it_been_three_bet = True
        player_plaques = {6: None, 1: 'orange', 2: 'grey', 3: None, 4: 'grey', 5: 'pink'}
        fold_tracker = {1: False, 2: True, 3: False, 4: True, 5: True, 6: False}
        no_players_to_act_ahead_of_me = 1
        no_players_in_pot = 3
        my_SPR = 2
        my_SPR_before_any_betting = 4
        stack_tracker = {6: 50, 1:17, 2: 0, 3: 41, 4: 0, 5: 0.0}
        SPR_of_table_not_including_me = {1: 2, 2: 0, 3: 4, 4: 0, 5: 10, 6: 5}
        am_i_in_position_to_bettor = True
        extra_information = {'my_on_flop_action': 'CALL', 'i_bet_on_flop': False, 'opp_bet_on_flop': True,
                             'checked_on_flop': False,}
        # action_on_flop = CALLd just as a filler so things don't break downstream
        AMHOF = FillHandOnFlop(num_list, suit_list, [[12, 'D'], [10, 'H'], [4, 'C']], [[10, 'S'], [7, 'D'], [6, 'C']], my_position, extra_information)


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

# bot_run96 scenario2 3:31
    def test_bot_run_scenario2(self):
        """
        A small one, someone fake bet and I fold (presuming because nothing rated, but stuff should be rated).
        I have trips on one board, and other nut flush draw with inside straight draw.

        Wasn't detecting inside straight draw, I missed a combination.
        It is added now so it detects it.
        """
        my_position = 3
        num_list = [14, 12, 12, 10, 8, 6]
        suit_list = ['C', 'S', 'C', 'H', 'C', 'C']
        big_blind = 0.6

        turn1, turn2 = [[13, 'H'], [8, 'S'], [8, 'H'], [5, 'D']], [[13, 'D'], [7, 'C'], [6, 'S'], [3, 'C']]
        pot_size = 3.0
        total_pot_including_bets = 3.6
        guy_to_right_bet_size = 3.0
        has_it_been_three_bet = False
        player_plaques = {3: 'grey', 4: 'grey', 5: 'blue', 6: 'grey', 1: 'grey', 2: 'orange'}
        fold_tracker = {4: False, 5: False, 6: False, 1: True, 2: False, 3: False}
        no_players_to_act_ahead_of_me = 4
        no_players_in_pot = 5
        my_SPR = 13.799999999999999
        my_SPR_before_any_betting = 13.799999999999999
        stack_tracker = {3: 41.4, 4: 12.99, 5: 53.45, 6: 75.09, 1: 0, 2: 22.25}
        SPR_of_table_not_including_me = {4: 4.33, 5: 17.816666666666666, 6: 25.03, 1: 0, 2: 7.616666666666667, 3: 0}
        am_i_in_position_to_bettor = True
        extra_information = {'my_on_flop_action': 'CALL', 'i_bet_on_flop': False, 'opp_bet_on_flop': False,
                             'checked_on_flop': True, 'i_bet_on_turn': False, 'opp_bet_on_turn': True,
                             'checked_on_turn': False}
        # action_on_flop = CALLd just as a filler so things don't break downstream
        AMHOF = FillHandOnFlop(num_list, suit_list, [[8, 'S'], [8, 'H'], [5, 'D']], [[13, 'D'], [6, 'S'], [3, 'C']], my_position, extra_information)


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