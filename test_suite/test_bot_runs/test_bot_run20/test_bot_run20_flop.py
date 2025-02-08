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
                     no_players_in_pot, total_pot_including_bets, am_i_in_position_to_bettor):
        # I don't think any of the made or draw variables actually are used, so set them to empty dicts
        AFD = AnalyseFlopDecision(guy_to_right_bet_size, pot_size, my_position, num_list, suit_list, big_blind)
        action_on_flop, check_raise_hand_condition = AFD.analyse_action_on_flop(hand_ratings_board1_summary, hand_ratings_board2_summary,
                                                                                AMHOF, guy_to_right_bet_size, no_players_to_act_ahead_of_me,
                                                                                my_SPR, my_SPR_before_any_betting, extra_information,
                                                                                has_it_been_three_bet, SPR_of_table, my_position, player_plaques,
                                                                                no_players_in_pot, pot_size, total_pot_including_bets,
                                                                                am_i_in_position_to_bettor)

        return action_on_flop, check_raise_hand_condition


class TestScenarios(TestFlopScenarios):

    # bot_run20 - scenario1_misdetected_nut_flush_draw
    def test_bot_run_scenario1(self):
        """
        It was betting I thought for exploit but it is detecting monster_draw on flop1.
        But I don't have it, the flush draw is clearly being misdetected; as I
        don't have a flush draw.
        It's because I have the nut flush draw suit ace but no flush draw;
        I corrected it before for flop2 but forgot to do it for flop1, done now.
        """
        guy_to_right_bet_size = 0
        pot_size = 3.6
        total_pot_including_bets = 3.6
        my_position = 5
        num_list = [14, 9, 8, 3, 3, 2]
        suit_list = ['C', 'S', 'H', 'S', 'D', 'D']
        big_blind = 0.6

        flop1, flop2 = [[11,'H'], [5,'C'], [3,'C']], [[13,'C'], [11,'C'], [11,'D']]
        extra_information = {}
        no_players_to_act_ahead_of_me = 2
        my_SPR = 25
        my_SPR_before_any_betting = 25
        has_it_been_three_bet = False
        player_plaques = {1:None, 2: 'blue', 3: 'blue', 4:None, 5:None, 6: None}
        SPR_of_table = {1:0, 2:25, 3: 20, 4: 17, 5:14, 6: 20}
        no_players_in_pot = 5
        am_i_in_position_to_bettor = False

        hand_ratings_board1_summary, hand_ratings_board2_summary, AMHOF = self.set_up_fill_flop_ratings(num_list, suit_list, flop1, flop2, my_position, extra_information)

        action_on_flop, check_raise_hand_condition = self.analyse_flop(guy_to_right_bet_size, pot_size, my_position, num_list, suit_list, big_blind,
                                                                       hand_ratings_board1_summary, hand_ratings_board2_summary, AMHOF,
                                                                       extra_information, no_players_to_act_ahead_of_me, my_SPR,
                                                                       my_SPR_before_any_betting, has_it_been_three_bet, player_plaques,SPR_of_table,
                                                                       no_players_in_pot, total_pot_including_bets, am_i_in_position_to_bettor)
        # breakpoint()
        assert action_on_flop == 'CALL'
        assert not check_raise_hand_condition


    # bot_run20 - scenario2_bottom_set_on_one_toned_board_nut_wrap_ob_but_flush_draw_avail
    def test_bot_run_scenario2(self):
        """
        When bot was running I went all in, with my code now, it is folding to a bet...
        Truth is somewhere inbetween, I don't think I would get it in with this hand.
        It was three-bet and I could have called; deifnitely the right place.
        And on the turn would get it in as my hand is very strong, and SPR was small.
        But my hand was strong.
        ANd I could have got away if turn was very ugly.

        So change it so I just call the thre-bet
        It is now rated strong_draw + made_hand_but_pot_dominated.

        One thing this hand shows is HOW POWERFUL NUT WRAP IS!
        EVEN ON NON-RAINBOW BOARD WHERE I DON'T HAVE FLUSH DRAW.
        NOTICE NO ONE ELSE DID!! 
        """
        guy_to_right_bet_size = 10
        pot_size = 3
        total_pot_including_bets = 3
        my_position = 6
        num_list = [14, 14, 13, 12, 2, 2]
        suit_list = ['S', 'D', 'D', 'H', 'S', 'C']
        big_blind = 0.6

        flop1, flop2 = [[11,'H'], [10,'C'], [4,'H']], [[13,'C'], [3,'H'], [2,'D']]
        extra_information = {}
        no_players_to_act_ahead_of_me = 0
        my_SPR = 8
        my_SPR_before_any_betting = 8
        has_it_been_three_bet = False
        player_plaques = {1:'blue', 2: 'blue', 3: None, 4:'blue', 5:'grey', 6: None}
        SPR_of_table = {1:20, 2:25, 3: 0, 4: 17, 5:0, 6: 20}
        no_players_in_pot = 5
        am_i_in_position_to_bettor = True

        hand_ratings_board1_summary, hand_ratings_board2_summary, AMHOF = self.set_up_fill_flop_ratings(num_list, suit_list, flop1, flop2, my_position, extra_information)

        action_on_flop, check_raise_hand_condition = self.analyse_flop(guy_to_right_bet_size, pot_size, my_position, num_list, suit_list, big_blind,
                                                                       hand_ratings_board1_summary, hand_ratings_board2_summary, AMHOF,
                                                                       extra_information, no_players_to_act_ahead_of_me, my_SPR,
                                                                       my_SPR_before_any_betting, has_it_been_three_bet, player_plaques,SPR_of_table,
                                                                       no_players_in_pot, total_pot_including_bets, am_i_in_position_to_bettor)
        breakpoint()
        assert action_on_flop == 'CALL'
        assert not check_raise_hand_condition
