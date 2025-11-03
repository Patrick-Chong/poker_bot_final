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

    # bot_run110 scenario1 3:18
    def test_bot_run_scenario1(self):
        """
        Yepp, I was SEMI-bluffing, but I tightened this up now, as I lost quite a bit doing this to shallower stacks.
        Since there were other higher stacks in pot at the time who then folded when I BET.
        """
        my_position = 6
        num_list = [13, 11, 11, 8, 6, 2]
        suit_list = ['H', 'S', 'D', 'H', 'S', 'H']
        big_blind = 0.1

        turn1, turn2 = [[13, 'S'], [8, 'D'], [4, 'H'], [2, 'D']], [[14, 'D'], [14, 'C'], [10, 'S'], [3, 'H']]
        pot_size = 2.1
        total_pot_including_bets = 3.6
        guy_to_right_bet_size = 0
        has_it_been_three_bet = False
        player_plaques = {6: 'grey', 1: 'orange', 2: 'green', 3: 'grey', 4: 'green', 5: 'grey'}
        fold_tracker = {1: False, 2: False, 3: True, 4: False, 5: True, 6: False}
        no_players_to_act_ahead_of_me = 0
        no_players_in_pot = 4
        my_SPR = 5.458333333333333
        my_SPR_before_any_betting = 5.458333333333333
        stack_tracker = {6: 19.65, 1: 8.38, 2: 52.68, 3: 0, 4: 875.0, 5: 0}
        SPR_of_table_not_including_me = {6: 0, 1: 2.327777777777778, 2: 14.633333333333333, 3: 0.0,
                                         4: 243.05555555555554, 5: 0.0}
        am_i_in_position_to_bettor = False
        extra_information = {'my_on_flop_action': 'CALL', 'i_bet_on_flop': False, 'opp_bet_on_flop': False,
                             'checked_on_flop': True, 'i_bet_on_turn': True, 'opp_bet_on_turn': False,
                             'checked_on_turn': False}
        AMHOF = FillHandOnFlop(num_list, suit_list, [[13, 'S'], [8, 'D'], [2, 'D']], [[14, 'D'], [14, 'C'], [3, 'H']], my_position, extra_information)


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

# bot_run110 scenario1 6:18
    def test_bot_run_scenario2(self):
        """
        I BET on flop with top set of aces nothing completed flop. Other flop I have nut flush draw on non-completed flop.
        On turn I still have top set of aces nothing completed, and other board board paired.

        I am IP heads up, opp checked to me -> BET
        I should bet if it is 3-ways even, but max 3 ways I reckon.
        """
        my_position = 2
        num_list = [14, 14, 13, 11, 9, 9]
        suit_list = ['C', 'D', 'D', 'D', 'S', 'C']
        big_blind = 0.1

        turn1, turn2 = [[7, 'C'], [4, 'C'], [4, 'D'], [2, 'D']], [[14, 'H'], [13, 'H'], [6, 'C'], [5, 'S']]
        pot_size = 10.8
        total_pot_including_bets = 10.8
        guy_to_right_bet_size = 0
        has_it_been_three_bet = False
        player_plaques = {2: 'grey', 3: 'grey', 4: 'grey', 5: 'grey', 6: 'grey', 1: 'grey'}
        fold_tracker = {3: True, 4: True, 5: True, 6: True, 1: False, 2: False}
        no_players_to_act_ahead_of_me = 0
        no_players_in_pot = 2
        my_SPR = 1.3888888888888888
        my_SPR_before_any_betting = 1.3888888888888888
        stack_tracker = {2: 15.0, 3: 0, 4: 0, 5: 0, 6: 0, 1: 100.05}
        SPR_of_table_not_including_me = {2: 0, 3: 0.0, 4: 0.0, 5: 0.0, 6: 0.0, 1: 9.263888888888888}
        am_i_in_position_to_bettor = False
        extra_information = {'my_on_flop_action': 'BET', 'i_bet_on_flop': True, 'opp_bet_on_flop': False,
                             'checked_on_flop': False, 'i_bet_on_turn': False, 'opp_bet_on_turn': False,
                             'checked_on_turn': True, 'my_on_river_action': 'CALL'}
        AMHOF = FillHandOnFlop(num_list, suit_list, [[7, 'C'], [4, 'C'], [2, 'D']], [[14, 'H'], [6, 'C'], [5, 'S']], my_position, extra_information)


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

# bot_run110 scenario1 16:18
    def test_bot_run_scenario3(self):
        """
        I have nut straight closed with flush re-draw.

        And on other board, flop was rainbow and I had nut wrap, and I still have wrap on turn but board no longer rainbow

        If I am in position, and BET into me, Raise it.

        I basically want to get this hand in.

        Make sure flush draw is above 10.
        """
        my_position = 5
        num_list = [14, 13, 11, 10, 7, 3]
        suit_list = ['C', 'C', 'S', 'C', 'S', 'H']
        big_blind = 0.1

        turn1, turn2 = [[14, 'H'], [12, 'D'], [5, 'C'], [2, 'H']], [[12, 'S'], [11, 'C'], [9, 'S'], [3, 'D']]
        pot_size = 3.06
        total_pot_including_bets = 6.12
        guy_to_right_bet_size = 3.06
        has_it_been_three_bet = False
        player_plaques = {2: 'grey', 3: 'grey', 4: 'grey', 5: None, 6: 'grey', 1: 'orange'}
        fold_tracker = {3: True, 4: True, 5: False, 6: True, 1: False, 2: True}
        no_players_to_act_ahead_of_me = 0
        no_players_in_pot = 2
        my_SPR = 8
        my_SPR_before_any_betting = 8
        stack_tracker = {2: 0, 3: 0, 4: 0, 5: 28.82, 6: 0, 1: 71}
        SPR_of_table_not_including_me = {2: 0, 3: 0.0, 4: 0.0, 5: 9, 6: 0.0, 1: 10}
        am_i_in_position_to_bettor = False
        extra_information = {'my_on_flop_action': 'BET', 'i_bet_on_flop': True, 'opp_bet_on_flop': False,
                             'checked_on_flop': False, 'i_bet_on_turn': False, 'opp_bet_on_turn': False,
                             'checked_on_turn': True, 'my_on_river_action': 'CALL'}
        AMHOF = FillHandOnFlop(num_list, suit_list, [[14, 'H'], [12, 'D'], [5, 'C']], [[12, 'S'], [11, 'C'], [3, 'D']], my_position, extra_information)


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