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

    # bot_run75 00:40
    def test_bot_run_scenario1(self):
        """
        (R)!!! V IMP:
        If anything rated on current street and I was aggressor on previous street
        and SPR <= 1 between myself and opp -> BET regardless.

        This should be applied on any street!

        It DOES bet in this scenario! - but in others it might now so good idea to add the above.

        I only play bomb pots so add the above to turn and river.

        Having another think - not sure I should add it on the river, I'll only add
        it to the turn for now.
        """
        my_position = 6
        num_list = [14, 12, 11, 5, 5, 3]
        suit_list = ['S', 'C', 'H', 'H', 'C', 'H']
        big_blind = 0.6

        pot_size = 1.8
        total_pot_including_bets = 1.8
        guy_to_right_bet_size = 0
        has_it_been_three_bet = False
        player_plaques = {6: 'grey', 1: 'grey', 2: 'grey', 3: 'blue', 4: 'grey', 5: 'grey'}
        fold_tracker = {1: False, 2: True, 3: False, 4: True, 5: True, 6: False}
        chips_detection = {6: False, 1: False, 2: False, 3: False, 4: False, 5: False}
        no_players_to_act_ahead_of_me = 0
        no_players_in_pot = 3
        my_SPR = 29.0
        my_SPR_before_any_betting = 29.0
        stack_tracker = {6: 52.2, 1: 5.63, 2: 0, 3: 22.57, 4: 0, 5: 0}
        SPR_of_table_not_including_me ={6: 0, 1: 3.1277777777777778, 2: 0.0, 3: 12.538888888888888, 4: 0.0, 5: 0.0}
        am_i_in_position_to_bettor =True
        extra_information = {'my_on_flop_action': 'BET', 'i_bet_on_flop': True, 'opp_bet_on_flop': False, 'checked_on_flop': False}


        turn1, turn2 = [[12, 'D'], [12, 'S'], [9, 'D'], [8, 'H']], [[14, 'C'], [13, 'C'], [7, 'S'], [3, 'D']]

        AMHOF = FillHandOnFlop(num_list, suit_list, [[12, 'D'], [12, 'S'], [9, 'D']], [[14, 'C'], [13, 'C'], [7, 'S']], my_position, extra_information)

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

# bot_run75 02:32
    def test_bot_run_scenario2(self):
        """
        I was aggressor on flop, I hit nut straight on turn CLOSED.
        And other turn I have nut wrap on rainbow non-completed turn.

        Should BET, and CALL a 3-bet.
        Don't think I want to get it in, since chances are raisor has straight too!

        Bot is raising a 3-bet, which I am fine with can change later if it is too agro,
        argument is that maybe opp doesn't have nut straight.
        """
        my_position = 3
        num_list = [7, 7, 6, 5, 4, 3]
        suit_list = ['H', 'C', 'H', 'S', 'D', 'C']
        big_blind = 0.6

        pot_size = 9.6
        total_pot_including_bets = 9.6
        guy_to_right_bet_size = 0
        has_it_been_three_bet = False
        player_plaques = {6: None, 1: 'blue', 2: None, 3: 'grey', 4: 'grey', 5: 'grey'}
        fold_tracker = {1: False, 2: False, 3: False, 4: True, 5: True, 6: True}
        chips_detection = {6: False, 1: False, 2: False, 3: False, 4: False, 5: False}
        no_players_to_act_ahead_of_me = 1
        no_players_in_pot = 3
        my_SPR = 4.5
        my_SPR_before_any_betting = 4.5
        stack_tracker = {6: 2, 1: 0, 2: 2.2, 3: 4.5, 4: 0, 5: 0}
        SPR_of_table_not_including_me ={6: 0, 1: 3.1277777777777778, 2: 0.0, 3: 12.538888888888888, 4: 0.0, 5: 0.0}
        am_i_in_position_to_bettor =True
        extra_information = {'my_on_flop_action': 'BET', 'i_bet_on_flop': True, 'opp_bet_on_flop': False, 'checked_on_flop': False}


        turn1, turn2 = [[12, 'H'], [8, 'D'], [5, 'C'], [4, 'H']], [[14, 'D'], [11, 'C'], [6, 'S'], [3, 'H']]

        AMHOF = FillHandOnFlop(num_list, suit_list, [[12, 'H'], [5, 'C'], [4, 'H']], [[11, 'C'], [6, 'S'], [3, 'H']], my_position, extra_information)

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
