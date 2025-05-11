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

    # bot_run119 scenario1 3:26
    def test_bot_run_scenario1(self):
        """
        Continuation from the flop, one board paired and I hit nut flush on other one, should continue
        with one card to come.

        Yes it does! - nothing added here.
        """
        my_position = 3
        num_list = [14, 14, 13, 10, 9, 7]
        suit_list = ['H', 'D', 'S', 'D', 'S', 'S']
        big_blind = 0.1

        turn1, turn2 = [[8, 'H'], [8, 'S'], [4, 'S'], [3, 'C']], [[10, 'S'], [9, 'D'], [7, 'D'], [5, 'D']]
        pot_size = 8.1
        total_pot_including_bets = 8.1
        guy_to_right_bet_size = 0
        has_it_been_three_bet = False
        player_plaques = {1: 'grey', 2: 'grey', 3: None, 4: None, 5: 'grey', 6: None}
        no_players_to_act_ahead_of_me = 2
        no_players_in_pot = 3
        my_SPR = 2.7878787878787876
        my_SPR_before_any_betting = 2.7878787878787876
        stack_tracker = {1: 18.4, 2: 83.09, 3: 0, 4: 0, 5: 0, 6: 12.3}
        SPR_of_table_not_including_me = {1: 0, 2: 12.58939393939394, 3: 0.0, 4: 0.0, 5: 0.0, 6: 1.8636363636363638}
        am_i_in_position_to_bettor = False
        extra_information = {'my_on_flop_action': 'CALL', 'i_bet_on_flop': False, 'opp_bet_on_flop': False,
                             'checked_on_flop': True, 'i_bet_on_turn': False, 'opp_bet_on_turn': False,
                             'checked_on_turn': True}
        # action_on_flop = CALLd just as a filler so things don't break downstream
        AMHOF = FillHandOnFlop(num_list, suit_list, [[8, 'H'], [8, 'S'], [4, 'S']], [[10, 'S'], [7, 'D'], [5, 'D']], my_position, extra_information)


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
