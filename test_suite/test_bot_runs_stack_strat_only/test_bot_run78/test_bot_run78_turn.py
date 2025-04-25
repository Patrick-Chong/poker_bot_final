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

    # bot_run78 07:28
    def test_bot_run_scenario1(self):
        """
        It was checked on flop, where I had second nut flush and nut straight.

        On turn the board paired where I had nut straight and I still have second nut flush.
        I am first to act in 3 way pot.

        ADDING:
        - if 3 way pot and checked on flop and I have 10+ high flush, BET on turn no matter what position I am in,
        if the flop was checked. Fold to any resistance.
        - if it is multiway more than 3 way, do the same but with second nut flush only.
        """
        my_position = 1
        num_list = [12, 8, 7, 6, 5, 4]
        suit_list = ['H', 'D', 'C', 'H', 'S', 'S']
        big_blind = 0.2

        pot_size = 0.75
        total_pot_including_bets = 0.75
        guy_to_right_bet_size = 0
        has_it_been_three_bet = False
        player_plaques = {1: 'grey', 2: 'grey', 3: 'grey', 4: 'grey', 5: 'grey', 6: 'grey'}
        fold_tracker = {2: False, 3: True, 4: True, 5: False, 6: True, 1: False}
        no_players_to_act_ahead_of_me = 2
        no_players_in_pot = 3
        my_SPR = 98.96
        my_SPR_before_any_betting = 98.96
        stack_tracker = {1: 74.22, 2: 54.55, 3: 0, 4: 0, 5: 11.55, 6: 0}
        SPR_of_table_not_including_me = {1: 0, 2: 72.73333333333333, 3: 0.0, 4: 0.0, 5: 15.4, 6: 0.0}
        am_i_in_position_to_bettor = False
        extra_information = {'my_on_flop_action': 'CALL', 'i_bet_on_flop': False, 'opp_bet_on_flop': False,
                             'checked_on_flop': True, 'i_bet_on_turn': False, 'opp_bet_on_turn': False,
                             'checked_on_turn': True, 'my_on_river_action': 'FOLD'}

        turn1, turn2 = [[4, 'H'], [4, 'D'], [3, 'C'], [2, 'D']], [[13, 'H'], [10, 'S'], [8, 'H'], [3, 'H']]

        AMHOF = FillHandOnFlop(num_list, suit_list, [[4, 'H'], [3, 'C'], [2, 'D']], [[13, 'H'], [8, 'H'], [3, 'H']], my_position, extra_information)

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

    # bot_run78 10:25
    def test_bot_run_scenario2(self):
        """
        I checked a straight flush on the turn?

        Ahh yes, because 14 was not considered a 1 in straight flush calculation.

        Added it to the bottom of function is_straight_flush_on_turn()
        """
        my_position = 3
        num_list = [11, 9, 6, 4, 3, 2]
        suit_list = ['S', 'C', 'S', 'D', 'D', 'S']
        big_blind = 0.2

        pot_size = 14.4
        total_pot_including_bets = 14.4
        guy_to_right_bet_size = 0
        has_it_been_three_bet = False
        player_plaques = {3: 'grey', 4: 'grey', 5: 'grey', 6: 'grey', 1: 'grey', 2: 'grey'}
        fold_tracker = {4: False, 5: True, 6: True, 1: True, 2: True, 3: False}
        no_players_to_act_ahead_of_me = 1
        no_players_in_pot = 2
        my_SPR = 2.388888888888889
        my_SPR_before_any_betting = 2.388888888888889
        stack_tracker = {3: 34.4, 4: 25.18, 5: 0, 6: 0, 1: 0, 2: 0}
        SPR_of_table_not_including_me = {3: 0, 4: 1.7486111111111111, 5: 0.0, 6: 0.0, 1: 0.0, 2: 0.0}
        am_i_in_position_to_bettor = False
        extra_information = {'my_on_flop_action': 'BET', 'i_bet_on_flop': True, 'opp_bet_on_flop': False,
                             'checked_on_flop': False, 'i_bet_on_turn': False, 'opp_bet_on_turn': False,
                             'checked_on_turn': True}

        turn1, turn2 = [[10, 'H'], [6, 'H'], [5, 'C'], [3, 'H']], [[14, 'D'], [13, 'S'], [5, 'D'], [2, 'D']]

        AMHOF = FillHandOnFlop(num_list, suit_list, [[10, 'H'], [6, 'H'], [3, 'H']], [[14, 'D'], [5, 'D'], [2, 'D']], my_position, extra_information)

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