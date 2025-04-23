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

    # bot_run70 11:23
    def test_bot_run_scenario1(self):
        """

        """
        my_position = 2
        num_list = [13, 10, 9, 8, 6, 2]
        suit_list = ['S', 'C', 'C', 'C', 'D', 'C']
        big_blind = 0.2

        turn1, turn2 = [[14, 'D'], [10, 'D'], [4, 'S'], [2, 'D']], [[9, 'H'], [9, 'S'], [7, 'H'], [6, 'S']]
        pot_size = 4.2
        total_pot_including_bets = 4.2
        guy_to_right_bet_size = 0
        has_it_been_three_bet = False
        player_plaques = {2: 'grey', 3: 'grey', 4: 'grey', 5: 'grey', 6: 'grey', 1: 'grey'}
        no_players_to_act_ahead_of_me = 4
        no_players_in_pot = 6
        my_SPR = 9.690476190476192
        my_SPR_before_any_betting = 9.690476190476192
        stack_tracker = {2: 40.7, 3: 50.21, 4: 46.0, 5: 14.3, 6: 39.71, 1: 42.91}
        SPR_of_table_not_including_me ={2: 9.690476190476192, 3: 11.954761904761904, 4: 10.952380952380953, 5: 3.4047619047619047, 6: 9.454761904761904, 1: 10.216666666666665}
        am_i_in_position_to_bettor =False
        extra_information = {'my_on_flop_action': 'CALL', 'i_bet_on_flop': False, 'opp_bet_on_flop': False, 'checked_on_flop': True, 'i_bet_on_turn': False, 'opp_bet_on_turn': False, 'checked_on_turn': True}
        # action_on_flop = CALLd just as a filler so things don't break downstream
        AMHOF = FillHandOnFlop(num_list, suit_list, [[14, 'D'], [10, 'D'], [2, 'D']], [[9, 'H'], [7, 'H'], [6, 'S']], my_position, extra_information)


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
