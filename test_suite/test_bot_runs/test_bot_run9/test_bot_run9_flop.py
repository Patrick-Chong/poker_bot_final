from poker_bot_final.analyse_my_hand_on_flop_turn_river.fill_my_hand_on_flop import FillHandOnFlop
from poker_bot_final.analyse_my_hand_on_flop_turn_river.analyse_my_hand_on_flop import AnalyseFlopDecision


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
                     my_SPR_before_any_betting, has_it_been_three_bet, player_plaques, SPR_of_table,
                     no_players_in_pot, total_pot_including_bets):
        # I don't think any of the made or draw variables actually are used, so set them to empty dicts
        my_hand_rating_made_on_flop1, my_hand_rating_made_on_flop2 = {}, {}
        my_hand_rating_draw_on_flop1, my_hand_rating_draw_on_flop2 = {}, {}
        AFD = AnalyseFlopDecision(guy_to_right_bet_size, pot_size, my_position, num_list, suit_list, big_blind)
        action_on_flop, check_raise_hand_condition = AFD.analyse_action_on_flop(my_hand_rating_made_on_flop1, my_hand_rating_made_on_flop2,
                                                                                my_hand_rating_draw_on_flop1, my_hand_rating_draw_on_flop2,
                                                                                hand_ratings_board1_summary, hand_ratings_board2_summary,
                                                                                AMHOF, guy_to_right_bet_size, no_players_to_act_ahead_of_me,
                                                                                my_SPR, my_SPR_before_any_betting, extra_information,
                                                                                has_it_been_three_bet, SPR_of_table, my_position, player_plaques,
                                                                                no_players_in_pot, pot_size, total_pot_including_bets)

        return action_on_flop, check_raise_hand_condition


class TestScenarios(TestFlopScenarios):

    # bot_run9 - scenario1
    # 00:56 -> 2:15
    def test_bot_run_scenario1(self):
        """
        I am heads up, opp has low SPR, and I flopped second nut straight one flop.
        And other flop nut flush with two pair.
        But I check; I am OOP.
        Opponent's SPR is 2.5ish on the flop

        Even if I check on the flop, which I shoudln't, but if I did on turn when
        nothing changes on the straight board, I should 100% bet, but I check again.

        ************
        IDEA: relating to the low SPR situation, I should run a check that if SPR of everyone in the pot
        is <= 4 on the flop, and I have 50%+ equity on one flop, and ANYTHING rated on the other, simply BET.
        ************
        The above is a very good idea. Consider it.

        """
        guy_to_right_bet_size = 0
        pot_size = 4.5
        total_pot_including_bets = 4.5
        my_position = 5
        num_list = [14, 12, 9, 7, 3, 2]
        suit_list = ['H', 'H', 'C', 'C', 'D', 'C']
        big_blind = 0.6

        flop1, flop2 = [[6,'S'], [5,'S'], [4,'H']], [[12,'D'], [5,'H'], [2,'H']]
        extra_information = {}
        no_players_to_act_ahead_of_me = 1
        my_SPR = 24
        my_SPR_before_any_betting = 24
        has_it_been_three_bet = False
        player_plaques = {1:'grey', 2: None, 3: 'grey', 4:None, 5:None, 6: None}
        SPR_of_table = {1:0, 2: 0, 3: 0, 4: 0, 5:24, 6: 2.3}
        no_players_in_pot = 2

        hand_ratings_board1_summary, hand_ratings_board2_summary, AMHOF = self.set_up_fill_flop_ratings(num_list, suit_list, flop1, flop2, my_position, extra_information)

        action_on_flop, check_raise_hand_condition = self.analyse_flop(guy_to_right_bet_size, pot_size, my_position, num_list, suit_list, big_blind,
                                                                       hand_ratings_board1_summary, hand_ratings_board2_summary, AMHOF,
                                                                       extra_information, no_players_to_act_ahead_of_me, my_SPR,
                                                                       my_SPR_before_any_betting, has_it_been_three_bet, player_plaques,SPR_of_table,
                                                                       no_players_in_pot, total_pot_including_bets)
        breakpoint()
        assert action_on_flop == 'CALL'
        assert not check_raise_hand_condition
