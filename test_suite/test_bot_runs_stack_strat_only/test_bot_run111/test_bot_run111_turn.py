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

    # bot_run111 scenario1 11:17
    def test_bot_run_scenario1(self):
        """
        Another great example of evaluation SPR of bettor.

        I would raise in real life because of shallow SPR short stack and higher SPR bigger stack.

        TODO: come back to make sure I am RAISING on flop, or at least CALLING off or raising on TURN. Given low SPR.
        """
        my_position = 6
        num_list = [10, 9, 8, 7, 6, 4]
        suit_list = ['D', 'S', 'H', 'S', 'C', 'C']
        big_blind = 0.2

        turn1, turn2 = [[13, 'C'], [9, 'H'], [9, 'C'], [8, 'D']], [[14, 'C'], [12, 'S'], [6, 'D'], [4, 'H']]
        pot_size = 6
        total_pot_including_bets = 12
        guy_to_right_bet_size = 6
        has_it_been_three_bet = False
        player_plaques = {6: None, 1: 'grey', 2: 'orange', 3: 'grey', 4: 'grey', 5: 'grey'}
        fold_tracker = {1: True, 2: False, 3: True, 4: True, 5: True, 6: False}
        chips_detection = {6: False, 1: False, 2: True, 3: False, 4: False, 5: False}
        no_players_to_act_ahead_of_me = 0
        no_players_in_pot = 2
        my_SPR = 1
        my_SPR_before_any_betting = 2.2
        stack_tracker = {6: 13.62, 1: 0, 2: 8.78, 3: 0, 4: 0, 5: 0}
        SPR_of_table_not_including_me = {1: 6.173333333333333, 2: 6.853333333333333, 3: 0, 4: 40.72666666666667, 5: 0,
                                         6: 0}
        am_i_in_position_to_bettor = True
        extra_information = {'my_on_flop_action': 'CALL', 'i_bet_on_flop': False, 'opp_bet_on_flop': True,
                             'checked_on_flop': False, 'i_bet_on_turn': False, 'opp_bet_on_turn': True,
                             'checked_on_turn': False, 'my_on_river_action': 'FOLD'}
        # action_on_flop = CALLd just as a filler so things don't break downstream
        AMHOF = FillHandOnFlop(num_list, suit_list, [[9, 'H'], [9, 'C'], [8, 'D']], [[14, 'C'], [6, 'D'], [4, 'H']], my_position, extra_information)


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

# bot_run111 scenario1 12:58
    def test_bot_run_scenario2(self):
        """
        Continuation from flop scenario, in game I folded, but with current code I'd continue,
        then I expect to BET on the turn being last to act IP.

        It is checking....

        I hit second nut flush that wasn't there on the flop, and trips on other turn.
        """
        my_position = 5
        num_list = [13, 11, 9, 7, 7, 3]
        suit_list = ['D', 'C', 'D', 'S', 'D', 'H']
        big_blind = 0.2

        turn1, turn2 = [[12, 'C'], [9, 'S'], [9, 'H'], [4, 'D']], [[11, 'D'], [6, 'S'], [5, 'D'], [3, 'D']]
        pot_size = 5.2
        total_pot_including_bets = 5.2
        guy_to_right_bet_size = 0
        has_it_been_three_bet = False
        player_plaques = {5: 'grey', 6: 'grey', 1: 'blue', 2: 'blue', 3: 'orange', 4: 'green'}
        fold_tracker = {6: False, 1: False, 2: False, 3: False, 4: False, 5: False}
        chips_detection = {5: False, 6: False, 1: False, 2: False, 3: True, 4: True}
        no_players_to_act_ahead_of_me = 0
        no_players_in_pot = 3
        my_SPR = 2.6708333333333334
        my_SPR_before_any_betting = 2.6708333333333334
        stack_tracker = {5: 12.82, 6: 8.46, 1: 13.62, 2: 26.25, 3: 58.59, 4: 31.28}
        SPR_of_table_not_including_me = {6: 1.7625000000000002, 1: 2.8375, 2: 5.46875, 3: 11.289583333333335,
                                         4: 5.6000000000000005, 5: 0}
        am_i_in_position_to_bettor = True
        extra_information = {'my_on_flop_action': 'FOLD', 'i_bet_on_flop': False, 'opp_bet_on_flop': False,
                             'checked_on_flop': False, 'i_bet_on_turn': False, 'opp_bet_on_turn': True,
                             'checked_on_turn': False, 'my_on_river_action': 'FOLD'}

        AMHOF = FillHandOnFlop(num_list, suit_list, [[12, 'C'], [9, 'S'], [4, 'D']], [[11, 'D'], [6, 'S'], [3, 'D']], my_position, extra_information)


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