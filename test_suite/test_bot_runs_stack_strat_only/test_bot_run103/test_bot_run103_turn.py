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

    # bot_run103 scenario1 1:10
    def test_bot_run_scenario1(self):
        """
        Top set both turns straight completed, SPR of myself and opp >= 3.
        Call a BET.
        """
        my_position = 5
        num_list = [14, 14, 9, 9, 5, 4]
        suit_list = ['S', 'C', 'H', 'C', 'C', 'C']
        big_blind = 0.4

        turn1, turn2 = [[9, 'D'], [8, 'H'], [7, 'H'], [6, 'D']], [[14, 'H'], [7, 'S'], [5, 'D'], [3, 'H']]
        pot_size = 9.0
        total_pot_including_bets = 13.5
        guy_to_right_bet_size = 9.0
        has_it_been_three_bet = False
        player_plaques = {5: 'grey', 6: 'orange', 1: 'grey', 2: 'grey', 3: 'grey', 4: 'grey'}
        fold_tracker = {6: False, 1: True, 2: True, 3: True, 4: True, 5: False}
        no_players_to_act_ahead_of_me = 0
        no_players_in_pot = 2
        my_SPR = 4.055555555555555
        my_SPR_before_any_betting = 4.055555555555555
        stack_tracker = {5: 36.5, 6: 52.54, 1: 0, 2: 0, 3: 0, 4: 0}
        SPR_of_table_not_including_me = {6: 6.337777777777777, 1: 0, 2: 0, 3: 0, 4: 0, 5: 0}
        am_i_in_position_to_bettor = False
        extra_information = {'my_on_flop_action': 'BET', 'i_bet_on_flop': True, 'opp_bet_on_flop': False,
                             'checked_on_flop': False, 'i_bet_on_turn': False, 'opp_bet_on_turn': True,
                             'checked_on_turn': False}
        AMHOF = FillHandOnFlop(num_list, suit_list, [[8, 'H'], [7, 'H'], [6, 'D']], [[14, 'H'], [7, 'S'], [3, 'H']], my_position, extra_information)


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

# bot_run103 scenario2 2:24
    def test_bot_run_scenario2(self):
        """
        I had top set on one flop nothing completed, and nothing completed on turn; except I now have second nut flush draw as well.

        On other turn non-obvious straight completed, and I have second nut flush draw as well.

        Should bet and be happy to get it in, not much beats me.

        Thing I need to correct/add is that if I am OOP it checks.
        But I want to add that if SPR <= 2.2 between myself and opp then BET OOP too.
        This should be contingent that I have flush draw above 10 on the other turn, and say overpair / any two pair / set
        (In scenario straight completed on other turn) ; above still stands.
        """
        my_position = 5
        num_list = [14, 13, 13, 10, 5, 3]
        suit_list = ['S', 'S', 'D', 'H', 'D', 'H']
        big_blind = 0.4

        turn1, turn2 = [[13, 'H'], [7, 'D'], [3, 'D'], [2, 'C']], [[12, 'D'], [6, 'D'], [5, 'H'], [2, 'S']]
        pot_size = 22.8
        total_pot_including_bets = 22.8
        guy_to_right_bet_size = 0
        has_it_been_three_bet = False
        player_plaques = {5: 'grey', 6: 'grey', 1: 'grey', 2: 'grey', 3: 'grey', 4: 'grey'}
        fold_tracker = {6: True, 1: True, 2: True, 3: True, 4: False, 5: False}
        no_players_to_act_ahead_of_me = 1
        no_players_in_pot = 2
        my_SPR = 2.1228070175438596
        my_SPR_before_any_betting = 2.1228070175438596
        stack_tracker = {5: 48.4, 6: 0, 1: 0, 2: 0, 3: 0, 4: 9412.0}
        SPR_of_table_not_including_me = {5: 0, 6: 0.0, 1: 0.0, 2: 0.0, 3: 0.0, 4: 412.8070175438596}
        am_i_in_position_to_bettor = False
        extra_information = {'my_on_flop_action': 'BET', 'i_bet_on_flop': True, 'opp_bet_on_flop': False,
                             'checked_on_flop': False, 'i_bet_on_turn': True, 'opp_bet_on_turn': False,
                             'checked_on_turn': False}
        AMHOF = FillHandOnFlop(num_list, suit_list, [[13, 'H'], [3, 'D'], [2, 'C']], [[12, 'D'], [6, 'D'], [2, 'S']], my_position, extra_information)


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

# bot_run103 scenario3 3:44
    def test_bot_run_scenario3(self):
        """
        Checked on flop flush completed one board, I have made flush above 10.
        Top set on other flop with nut flush draw.

        On turn it is bet and still flush above 10, and other board I have top set nut flush draw (straight completed).
        I should call if SPR >= 3, because I have good chance to hit the nuts on non-flush completed board, and
        even on flush completed board I could be good.
        """
        my_position = 1
        num_list = [14, 11, 11, 9, 3, 2]
        suit_list = ['C', 'S', 'D', 'C', 'H', 'S']
        big_blind = 0.4

        turn1, turn2 = [[9, 'S'], [7, 'S'], [3, 'S'], [2, 'C']], [[11, 'C'], [9, 'D'], [8, 'C'], [2, 'D']]
        pot_size = 1.6
        total_pot_including_bets = 3.2
        guy_to_right_bet_size = 1.6
        has_it_been_three_bet = False
        player_plaques = {1: 'grey', 2: 'grey', 3: 'grey', 4: 'blue', 5: 'grey', 6: 'orange'}
        fold_tracker = {2: True, 3: True, 4: False, 5: False, 6: False, 1: False}
        no_players_to_act_ahead_of_me = 2
        no_players_in_pot = 4
        my_SPR = 40.51875
        my_SPR_before_any_betting = 40.51875
        stack_tracker = {1: 64.83, 2: 0, 3: 0, 4: 53.93, 5: 61.66, 6: 114.8}
        SPR_of_table_not_including_me = {2: 0, 3: 0, 4: 33.70625, 5: 38.537499999999994, 6: 72.74999999999999, 1: 0}
        am_i_in_position_to_bettor = False
        extra_information = {'my_on_flop_action': 'CALL', 'i_bet_on_flop': False, 'opp_bet_on_flop': False,
                             'checked_on_flop': True, 'i_bet_on_turn': False, 'opp_bet_on_turn': True,
                             'checked_on_turn': False}
        AMHOF = FillHandOnFlop(num_list, suit_list, [[9, 'S'], [7, 'S'], [3, 'S']], [[11, 'C'], [8, 'C'], [2, 'D']], my_position, extra_information)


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