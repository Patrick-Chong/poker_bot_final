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
                     my_SPR_before_any_betting, has_it_been_three_bet, player_plaques, SPR_of_table,
                     no_players_in_pot, total_pot_including_bets, SPR_of_table_not_including_me, am_i_in_position_to_bettor):
        AFD = AnalyseFlopDecision(guy_to_right_bet_size, pot_size, my_position, num_list, suit_list, big_blind)
        action_on_flop, check_raise_hand_condition = AFD.analyse_action_on_flop(hand_ratings_board1_summary, hand_ratings_board2_summary,
                                                                                AMHOF, guy_to_right_bet_size, no_players_to_act_ahead_of_me,
                                                                                my_SPR, my_SPR_before_any_betting, extra_information, has_it_been_three_bet,
                                                                                SPR_of_table_not_including_me, my_position, player_plaques, no_players_in_pot,
                                                                                pot_size, total_pot_including_bets, am_i_in_position_to_bettor)

        return action_on_flop, check_raise_hand_condition


class TestScenarios(TestFlopScenarios):

    # bot_run60 02:08
    def test_bot_run_scenario1(self):
        """
        I have middle set on one-toned straight flop.

        Other flop I have nut straight OPEN.

        In practice, I would get this in for sure.
        I could be dominated if someone has top set on other board.
        But it's just a cooler I reckon.

        I'll add scenario to get this in.
        It is folding to a BET as it is because the second set is rated made_hand_pot_dominated, which is accurateish.
        And other flop where I have nut straight on OPEN straight is made_nuts_but_likely_to_change.

        But second set with nut straight I will check raise all in. Or CALL at the very least a BET.
        Let's get it in for now - I am not aggro enough, and in this situation my second set was good.

        So I would check-raise this rather than BET out.

        N.B. Later can consider adding condition that if on the flop I have middle set, only get it in if it is one-toned (flush or straight)
        """
        guy_to_right_bet_size = 10
        pot_size = 5
        total_pot_including_bets = 5
        my_position = 2
        num_list = [10, 10, 10, 5, 4, 3]
        suit_list = ['H', 'C', 'D', 'C', 'C', 'H']
        big_blind = 0.6

        flop1, flop2 = [[6, 'D'], [5, 'S'], [2, 'D']], [[14, 'C'], [10, 'S'], [9, 'D']]
        extra_information = {}
        no_players_to_act_ahead_of_me = 4
        my_SPR = 28
        my_SPR_before_any_betting = 28
        has_it_been_three_bet = False
        player_plaques = {1:'blue', 2: None, 3: None, 4: None, 5:'grey', 6: None}
        SPR_of_table = {1:20, 2: 20, 3: 11, 4: 31, 5:0, 6: 20}
        no_players_in_pot = 5
        SPR_of_table_not_including_me = {plyr: SPR_of_table[plyr] for plyr in SPR_of_table if plyr != my_position}
        am_i_in_position_to_bettor = False

        hand_ratings_board1_summary, hand_ratings_board2_summary, AMHOF = self.set_up_fill_flop_ratings(num_list, suit_list, flop1, flop2, my_position, extra_information)

        action_on_flop, check_raise_hand_condition = self.analyse_flop(guy_to_right_bet_size, pot_size, my_position, num_list, suit_list, big_blind,
                                                                       hand_ratings_board1_summary, hand_ratings_board2_summary, AMHOF,
                                                                       extra_information, no_players_to_act_ahead_of_me, my_SPR,
                                                                       my_SPR_before_any_betting, has_it_been_three_bet, player_plaques, SPR_of_table,
                                                                       no_players_in_pot, total_pot_including_bets, SPR_of_table_not_including_me,
                                                                       am_i_in_position_to_bettor)
        breakpoint()
        assert action_on_flop == 'BET'
        assert not check_raise_hand_condition
