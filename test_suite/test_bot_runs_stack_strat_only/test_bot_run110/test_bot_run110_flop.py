from analyse_my_hand_on_flop_turn_river.fill_my_hand_on_flop import FillHandOnFlop
from analyse_my_hand_on_flop_turn_river.analyse_my_hand_on_flop import AnalyseFlopDecision


class TestFlopScenarios:

    def set_up_fill_flop_ratings(self, num_list, suit_list, flop1, flop2, my_position, extra_information):
        AMHOF = FillHandOnFlop(num_list, suit_list, flop1, flop2, my_position, extra_information)
        my_hand_rating_made_on_board1, my_hand_rating_made_on_board2, \
        my_hand_rating_draw_on_board1, my_hand_rating_draw_on_board2,\
        hand_ratings_board1_summary, hand_ratings_board2_summary = AMHOF.my_hand_ratings_on_both_flops(extra_information)
        return hand_ratings_board1_summary, hand_ratings_board2_summary, AMHOF

    def analyse_flop(self, guy_to_right_bet_size, pot_size, my_position, num_list, suit_list, big_blind,
                     hand_ratings_board1_summary, hand_ratings_board2_summary, AMHOF,
                     extra_information, no_players_to_act_ahead_of_me, my_SPR,
                     my_SPR_before_any_betting, has_it_been_three_bet, player_plaques,
                     no_players_in_pot, total_pot_including_bets, SPR_of_table_not_including_me, am_i_in_position_to_bettor):
        AFD = AnalyseFlopDecision(guy_to_right_bet_size, pot_size, my_position, num_list, suit_list, big_blind)
        action_on_flop, check_raise_hand_condition = AFD.analyse_action_on_flop(hand_ratings_board1_summary, hand_ratings_board2_summary,
                                                                                AMHOF, guy_to_right_bet_size, no_players_to_act_ahead_of_me,
                                                                                my_SPR, my_SPR_before_any_betting, extra_information, has_it_been_three_bet,
                                                                                SPR_of_table_not_including_me, my_position, player_plaques, no_players_in_pot,
                                                                                pot_size, total_pot_including_bets, am_i_in_position_to_bettor)

        return action_on_flop, check_raise_hand_condition


class TestScenarios(TestFlopScenarios):

    # bot_run110 00:00
    def test_bot_run_scenario1(self):
        """
        I have nut straight closed, with second nut flush redraw.

        Other board is one-toned straight rainbow and I have top pair.
        I got it in, I think I should?
        I am being dominated by top set with nut flush draw though. But more likely someone has nut straight like me
        with something else on other board.

        ADDING:
        - Importantly, whether the straight making cards are the first two cards or second two cards.
        If it is the second two cards, and I have top pair, then my hand is MUCH STRONGER. Because it means the
        two other cards are lower!!!
        Added: flop1_one_toned_lower_cards_straight_draw and flop2_one_toned_lower_cards_straight_draw

        - Adding that if I am in position and it has been BET, but not 3-bet, then I will three bet this hand.
        - If 3-bet better to call in position. Then if flush doesn't come in,then go all in on other turn.
        """
        my_position = 6
        num_list = [14, 13, 12, 8, 7, 2]
        suit_list = ['C', 'H', 'S', 'C', 'C', 'H']
        big_blind = 0.2

        flop1, flop2 = [[13, 'S'], [5, 'D'], [3, 'C']], [[6, 'S'], [5, 'H'], [4, 'H']]
        pot_size = 3.75
        total_pot_including_bets = 11.25
        guy_to_right_bet_size = 3.75
        has_it_been_three_bet = False
        player_plaques = {6: 'blue', 1: 'blue', 2: 'grey', 3: 'orange', 4: 'green', 5: None}
        fold_tracker = {1: False, 2: False, 3: True, 4: False, 5: False, 6: False}
        chips_detection = {6: False, 1: False, 2: False, 3: False, 4: True, 5: True}
        no_players_to_act_ahead_of_me = 2
        no_players_in_pot = 5
        my_SPR = 19
        my_SPR_before_any_betting = 19
        stack_tracker = {6: 15.35, 1: 11.08, 2: 42.23, 3: 25.79, 4: 3112.0, 5: 31.65}
        SPR_of_table_not_including_me = {6: 0, 1: 5.276190476190476, 2: 20.109523809523807, 3: 12.28095238095238,
                                         4: 1481.904761904762, 5: 15.07142857142857}
        am_i_in_position_to_bettor = False
        extra_information = {'my_on_flop_action': 'CALL', 'i_bet_on_flop': False, 'opp_bet_on_flop': False,
                             'checked_on_flop': True, 'i_bet_on_turn': False, 'opp_bet_on_turn': False,
                             'checked_on_turn': True, 'my_on_river_action': 'FOLD'}

        hand_ratings_board1_summary, hand_ratings_board2_summary, AMHOF = self.set_up_fill_flop_ratings(num_list, suit_list, flop1, flop2, my_position, extra_information)

        action_on_flop, check_raise_hand_condition = self.analyse_flop(guy_to_right_bet_size, pot_size, my_position, num_list, suit_list, big_blind,
                                                                       hand_ratings_board1_summary, hand_ratings_board2_summary, AMHOF,
                                                                       extra_information, no_players_to_act_ahead_of_me, my_SPR,
                                                                       my_SPR_before_any_betting, has_it_been_three_bet, player_plaques,
                                                                       no_players_in_pot, total_pot_including_bets, SPR_of_table_not_including_me,
                                                                       am_i_in_position_to_bettor)
        breakpoint()
        assert action_on_flop == 'BET'
        assert check_raise_hand_condition

