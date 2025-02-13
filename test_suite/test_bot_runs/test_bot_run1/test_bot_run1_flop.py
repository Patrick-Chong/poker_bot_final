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
        AFD = AnalyseFlopDecision(guy_to_right_bet_size, pot_size, my_position, num_list, suit_list, big_blind)
        action_on_flop, check_raise_hand_condition = AFD.analyse_action_on_flop(hand_ratings_board1_summary, hand_ratings_board2_summary,
                                                                                AMHOF, guy_to_right_bet_size, no_players_to_act_ahead_of_me,
                                                                                my_SPR, my_SPR_before_any_betting, extra_information,
                                                                                has_it_been_three_bet, SPR_of_table, my_position, player_plaques,
                                                                                no_players_in_pot, pot_size, total_pot_including_bets,
                                                                                am_i_in_position_to_bettor)

        return action_on_flop, check_raise_hand_condition


class TestScenarios(TestFlopScenarios):

    # bot_run1 - 00:00 -> 1:01
    def test_bot_run_scenario1(self):
        """
        I have nut flush draw one board and nothing completed on other.
        Someone bet (not 3-bet) and either there are multiple callers in pot, or more ppl to act behind me.
        And SPR_before_any_betting >= 10, then CALL a bet.
        ALSO, other board should not be completed.
        (R)!!! you can figure multiple callers by comparing total pot to pot size.
        If it is more than double, you know there's more than one person who bet/called.

        NOTE: I REMOVED THIS FROM THE CODE; IF YOU THINK ABOUT IT, EVEN IF FLUSH GETS THERE.
        WIll you be making any more? Not really, unless you have something on other board.
        Just equity wise the downside vs. upside is not there.
        Let's stick to playing more solid hands only.
        Or even if I had something with the nut flush draw, then it could be justified, but just
        flush draw, not really.
        """
        guy_to_right_bet_size = 10
        pot_size = 3
        total_pot_including_bets = 9
        my_position = 2
        num_list = [14, 13, 12, 10, 4, 3]
        suit_list = ['C', 'C', 'D', 'H', 'D', 'H']
        big_blind = 2

        flop1, flop2 = [[13,'C'], [7,'C'], [6,'D']], [[8,'S'], [3,'C'], [2,'D']]
        extra_information = {}
        no_players_to_act_ahead_of_me = 2
        my_SPR = 10
        my_SPR_before_any_betting = 14
        has_it_been_three_bet = False
        player_plaques = {1:None, 2: None, 3: None, 4: None, 5:None, 6: None}
        SPR_of_table = {1:7, 2: 12, 3: 14, 4: 2, 5:20, 6: 11}
        no_players_in_pot = 3
        am_i_in_position_to_bettor = False

        hand_ratings_board1_summary, hand_ratings_board2_summary, AMHOF = self.set_up_fill_flop_ratings(num_list, suit_list, flop1, flop2, my_position, extra_information)

        action_on_flop, check_raise_hand_condition = self.analyse_flop(guy_to_right_bet_size, pot_size, my_position, num_list, suit_list, big_blind,
                                                                       hand_ratings_board1_summary, hand_ratings_board2_summary, AMHOF,
                                                                       extra_information, no_players_to_act_ahead_of_me, my_SPR,
                                                                       my_SPR_before_any_betting, has_it_been_three_bet, player_plaques, SPR_of_table,
                                                                       no_players_in_pot, total_pot_including_bets, am_i_in_position_to_bettor)
        # breakpoint()
        assert action_on_flop == 'CALL'
        assert not check_raise_hand_condition

    # bot_run2 - 3:06 -> 4:35
    def test_bot_run_scenario2(self):
        """
        I have closed nut straight with flush redraw one board, and open ended-straight other board.
        Second last to act in full-ring. Checked to me.
        I reckon in any scenario I would get this in, if someone three and four bet, but I would always just call in position.

        *** THIS BOT SCENARIO IS FOR NOTING ONLY! - I INITIALLY WASN'T CAPTURING THE STRAIGHT DRAW PROPERLY.
        BUT ONCE I FIXED THAT THE BOT ACTUALLY BETS! So nothing to add for this scenario.
        But leaving it here just for reference.
        """
        guy_to_right_bet_size = 0
        pot_size = 3.5
        total_pot_including_bets = 3.5
        my_position = 5
        num_list = [12, 8, 8, 5, 4, 3]
        suit_list = ['C', 'H', 'D', 'C', 'H', 'H']
        big_blind = 2

        flop1, flop2 = [[6, 'H'], [3, 'D'], [2, 'H']], [[12, 'H'], [6, 'D'], [3, 'C']]
        extra_information = {}
        no_players_to_act_ahead_of_me = 1
        my_SPR = 11.5
        my_SPR_before_any_betting = 11.5
        has_it_been_three_bet = False
        player_plaques = {1: None, 2: None, 3: None, 4: None, 5: None, 6: None}
        SPR_of_table = {1: 12.5, 2: 8, 3: 10.5, 4: 12, 5: 8, 6: 0}
        no_players_in_pot = 5

        hand_ratings_board1_summary, hand_ratings_board2_summary, AMHOF = self.set_up_fill_flop_ratings(num_list,
                                                                                                        suit_list,
                                                                                                        flop1,
                                                                                                        flop2,
                                                                                                        my_position,
                                                                                                        extra_information)

        action_on_flop, check_raise_hand_condition = self.analyse_flop(guy_to_right_bet_size, pot_size, my_position,
                                                                       num_list, suit_list, big_blind,
                                                                       hand_ratings_board1_summary,
                                                                       hand_ratings_board2_summary, AMHOF,
                                                                       extra_information,
                                                                       no_players_to_act_ahead_of_me, my_SPR,
                                                                       my_SPR_before_any_betting,
                                                                       has_it_been_three_bet, player_plaques,
                                                                       SPR_of_table,
                                                                       no_players_in_pot, total_pot_including_bets)

        assert action_on_flop == 'CALL'
        assert not check_raise_hand_condition
