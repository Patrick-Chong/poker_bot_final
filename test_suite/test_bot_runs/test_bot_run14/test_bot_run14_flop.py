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

    # bot_run13 - strong_weak_draw_last_to_act_checked_to_me
    def test_bot_run_scenario1(self):
        """
        I am second last to act, checked to me.
        I have nut flush draw and two pair on one flop; top pair with some pair.
        BUT straight completed on first flop. But even if someone raises, it's okay.
        I have enough equity to continue!!!!
        (ADD THE SCENARIO MAYBE BELOW THIS where someone raises my bet)

        And I have two pair with top pair on second flop too.

        ISSUE: first flop rated monster draw, which is good.
        But second flop nothing rated.
        ADDING: monster draw + something weak + second last or last to check + checked to me => BET

        """
        guy_to_right_bet_size = 0
        pot_size = 3.6
        total_pot_including_bets = 3.6
        my_position = 5
        num_list = [14, 12, 9, 7, 5, 4]
        suit_list = ['C', 'C', 'S', 'C', 'H', 'H']
        big_blind = 0.6

        flop1, flop2 = [[9,'C'], [6,'S'], [5,'C']], [[12,'S'], [10,'C'], [5,'S']]
        extra_information = {}
        no_players_to_act_ahead_of_me = 1
        my_SPR = 14
        my_SPR_before_any_betting = 14
        has_it_been_three_bet = False
        player_plaques = {1:'blue', 2: 'blue', 3: 'blue', 4:'blue', 5:None, 6: None}
        SPR_of_table = {1:40, 2:9, 3: 4, 4: 17, 5:14, 6: 4}
        no_players_in_pot = 6

        hand_ratings_board1_summary, hand_ratings_board2_summary, AMHOF = self.set_up_fill_flop_ratings(num_list, suit_list, flop1, flop2, my_position, extra_information)

        action_on_flop, check_raise_hand_condition = self.analyse_flop(guy_to_right_bet_size, pot_size, my_position, num_list, suit_list, big_blind,
                                                                       hand_ratings_board1_summary, hand_ratings_board2_summary, AMHOF,
                                                                       extra_information, no_players_to_act_ahead_of_me, my_SPR,
                                                                       my_SPR_before_any_betting, has_it_been_three_bet, player_plaques,SPR_of_table,
                                                                       no_players_in_pot, total_pot_including_bets)
        breakpoint()
        assert action_on_flop == 'CALL'
        assert not check_raise_hand_condition


