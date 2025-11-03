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

    # bot_run83 5:12
    def test_bot_run_scenario1(self):
        """
        I have nut straight (AKQJ10) on one board, and other board I have a set on a straight completed board,
        where weired straight complete on the turn that was not there on the flop.

        Let's say on the turn where I hit nut straight it is a CLOSED nut straight.
        """
        my_position = 1
        num_list = [13, 10, 6, 6, 3, 3]
        suit_list = ['S', 'C', 'S', 'D', 'S', 'H']
        big_blind = 0.1

        pot_size = 3.1
        total_pot_including_bets = 24.52
        guy_to_right_bet_size = 3.1
        has_it_been_three_bet = True
        player_plaques = {1: 'orange', 2: 'grey', 3: 'grey', 4: 'green', 5: 'grey', 6: 'pink'}
        fold_tracker = {2: True, 3: True, 4: False, 5: True, 6: False, 1: False}
        no_players_to_act_ahead_of_me = 2
        no_players_in_pot = 3
        my_SPR = 5.3999999999999995
        my_SPR_before_any_betting = 5.3999999999999995
        stack_tracker = {1: 16.74, 2: 0, 3: 0, 4: 26.18, 5: 0, 6: 0.0}
        SPR_of_table_not_including_me ={2: 0, 3: 0, 4: 13.354838709677418, 5: 0, 6: 4.909677419354838, 1: 0}
        am_i_in_position_to_bettor =True
        extra_information = {'my_on_flop_action': 'CALL', 'i_bet_on_flop': False, 'opp_bet_on_flop': False, 'checked_on_flop': True, 'i_bet_on_turn': False, 'opp_bet_on_turn': True, 'checked_on_turn': False}


        turn1, turn2 = [[13, 'H'], [6, 'C'], [5, 'H'], [3, 'C']], [[14, 'C'], [12, 'H'], [11, 'S'], [9, 'H']]

        AMHOF = FillHandOnFlop(num_list, suit_list, [[13, 'H'], [5, 'H'], [3, 'C']], [[14, 'C'], [11, 'S'], [9, 'H']], my_position, extra_information)

        hand_ratings_board1_summary, hand_ratings_board2_summary, AMHOT = self.set_up_fill_turn_ratings(num_list, suit_list, turn1, turn2, extra_information, AMHOF)

        action_on_turn, check_raise_hand_condition = self.analyse_turn(guy_to_right_bet_size, pot_size, my_position, num_list, suit_list, big_blind,
                                                                       hand_ratings_board1_summary, hand_ratings_board2_summary, AMHOT,
                                                                       extra_information, no_players_to_act_ahead_of_me, my_SPR,
                                                                       my_SPR_before_any_betting, has_it_been_three_bet, player_plaques,SPR_of_table_not_including_me,
                                                                       no_players_in_pot, total_pot_including_bets, am_i_in_position_to_bettor, AMHOF,
                                                                       SPR_of_table_not_including_me)

        breakpoint()
        assert action_on_turn == 'BET'
        assert not check_raise_hand_condition

# bot_run83 08:52
    def test_bot_run_scenario2(self):
        """
        Nothing to do with the play, just that I want to BET but there is only a CALL button
        since someone is all in with less than the pot amount.

        ADDING:
        When I BET, I will do the usual click BET, then click the top of chips stack, then click BET.
        But then I will also click on the left button, in case there is only a CALL there.
        There is no harm in doing this.
        N.B. I can use the old way of betting's coordinates to click on the call button it is exactly
        in that spot.

        I don't like adding more clicking unecessarily, so I'll only do this if an All-in is detected.
        """
        my_position = 6
        num_list = [14, 14, 9, 8, 7, 5]
        suit_list = ['S', 'C', 'S', 'H', 'S', 'C']
        big_blind = 0.1

        pot_size = 3.75
        total_pot_including_bets = 7.23
        guy_to_right_bet_size = 3.75
        has_it_been_three_bet = False
        player_plaques = {6: 'grey', 1: 'pink', 2: 'grey', 3: 'grey', 4: 'grey', 5: 'grey'}
        fold_tracker = {1: False, 2: True, 3: True, 4: True, 5: True, 6: False}
        no_players_to_act_ahead_of_me = 0
        no_players_in_pot = 2
        my_SPR = 5.328
        my_SPR_before_any_betting = 5.328
        stack_tracker = {6: 19.98, 1: 0.0, 2: 0, 3: 0, 4: 0, 5: 0}
        SPR_of_table_not_including_me ={1: -0.07199999999999988, 2: 0, 3: 0, 4: 0, 5: 0, 6: 0}
        am_i_in_position_to_bettor =True
        extra_information = {'my_on_flop_action': 'CALL', 'i_bet_on_flop': False, 'opp_bet_on_flop': True, 'checked_on_flop': False, 'i_bet_on_turn': True, 'opp_bet_on_turn': True, 'checked_on_turn': False}


        turn1, turn2 = [[14, 'D'], [7, 'C'], [5, 'S'], [2, 'H']], [[12, 'C'], [10, 'S'], [9, 'C'], [8, 'C']]

        AMHOF = FillHandOnFlop(num_list, suit_list, [[14, 'D'], [5, 'S'], [2, 'H']], [[12, 'C'], [10, 'S'], [8, 'C']], my_position, extra_information)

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

    # bot_run83 13:04
    def test_bot_run_scenario3(self):
        """
        No idea why I am betting here.
        """
        my_position = 3
        num_list = [13, 9, 6, 6, 5, 3]
        suit_list = ['C', 'S', 'H', 'D', 'S', 'D']
        big_blind = 0.1

        pot_size = 1.5
        total_pot_including_bets = 1.5
        guy_to_right_bet_size = 0
        has_it_been_three_bet = False
        player_plaques = {3: 'grey', 4: 'grey', 5: 'grey', 6: 'grey', 1: 'grey', 2: 'grey'}
        fold_tracker = {4: False, 5: False, 6: False, 1: False, 2: False, 3: False}
        no_players_to_act_ahead_of_me = 3
        no_players_in_pot = 6
        my_SPR = 13.166666666666666
        my_SPR_before_any_betting = 13.166666666666666
        stack_tracker = {3: 19.75, 4: 9.45, 5: 24.64, 6: 28.38, 1: 8.09, 2: 19.81}
        SPR_of_table_not_including_me ={3: 0, 4: 6.3, 5: 16.426666666666666, 6: 18.919999999999998, 1: 5.3933333333333335, 2: 13.206666666666665}
        am_i_in_position_to_bettor =False
        extra_information = {'my_on_flop_action': 'CALL', 'i_bet_on_flop': False, 'opp_bet_on_flop': False, 'checked_on_flop': True, 'i_bet_on_turn': True, 'opp_bet_on_turn': False, 'checked_on_turn': False, 'my_on_river_action': 'FOLD'}

        turn1, turn2 = [[14, 'C'], [11, 'C'], [8, 'H'], [4, 'C']], [[13, 'H'], [10, 'H'], [7, 'S'], [2, 'H']]

        AMHOF = FillHandOnFlop(num_list, suit_list, [[14, 'C'], [11, 'C'], [8, 'H']], [[13, 'H'], [7, 'S'], [2, 'H']], my_position, extra_information)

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
