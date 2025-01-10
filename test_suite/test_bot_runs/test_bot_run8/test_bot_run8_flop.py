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

    # bot_run8 - scenario1_nut_flush_both_boards_nut_wrap_one_and_top_pair_ob
    # 00:54 -> 1:19
    def test_bot_run_scenario1(self):
        """
        I have top set of aces on flop1 and other flop1 straight completed with AQ.

        It was bet 1.5, my stack is 20 and others are too.
        Should call at least, but my bot folds.

        # Say the bet is 10% or less of my stack, I will call.

        ****** TO DO: TO CONSIDER LATER: *********
        - I think this play is more effective in this exactly scenario where nuts can change on other flop!
        And I am in position!
        It let's me bluff if nuts change on other board! And nothing changes on the flop where I have top set nothing completed.
        It doesn't even need to pair!
        """
        guy_to_right_bet_size = 1.5
        pot_size = 1.5
        total_pot_including_bets = 4.5
        my_position = 6
        num_list = [14, 14, 10, 8, 6, 3]
        suit_list = ['C', 'D', 'S', 'S', 'C', 'S']
        big_blind = 2

        flop1, flop2 = [[14,'S'], [9,'S'], [2,'H']], [[13,'S'], [11,'S'], [10,'H']]
        extra_information = {}
        no_players_to_act_ahead_of_me = 1
        my_SPR = 4
        my_SPR_before_any_betting = 12
        has_it_been_three_bet = False
        player_plaques = {1:'orange', 2: 'green', 3: 'grey', 4: 'grey', 5:'grey', 6: None}
        SPR_of_table = {1:4.5, 2: 9, 3: 9, 4: 1.3, 5:10, 6: 9.3}
        no_players_in_pot = 3

        hand_ratings_board1_summary, hand_ratings_board2_summary, AMHOF = self.set_up_fill_flop_ratings(num_list, suit_list, flop1, flop2, my_position, extra_information)

        action_on_flop, check_raise_hand_condition = self.analyse_flop(guy_to_right_bet_size, pot_size, my_position, num_list, suit_list, big_blind,
                                                                       hand_ratings_board1_summary, hand_ratings_board2_summary, AMHOF,
                                                                       extra_information, no_players_to_act_ahead_of_me, my_SPR,
                                                                       my_SPR_before_any_betting, has_it_been_three_bet, player_plaques,SPR_of_table,
                                                                       no_players_in_pot, total_pot_including_bets)
        assert action_on_flop == 'CALL'
        assert not check_raise_hand_condition

    # bot_run8 - scenario2_trips_top_card_paired_fourth_card_on_other_flop
    # 01:25 -> 2:25
    def test_bot_run_scenario2(self):
        """
        It plays correctly, I just want to make sure it is for the right reasons.

        I have trips on one flop top paired, and the 4th card that makes the trips is on the other board!
        And other board is not completed.

        Added to board_paired_on_flop function().
        """
        guy_to_right_bet_size = 0
        pot_size = 2.7
        total_pot_including_bets = 2.7
        my_position = 5
        num_list = [12, 12, 11, 9, 7, 6]
        suit_list = ['S', 'C', 'D', 'H', 'C', 'S']
        big_blind = 2

        flop1, flop2 = [[7, 'D'], [7, 'S'], [3, 'C']], [[11, 'C'], [7, 'H'], [4, 'S']]
        extra_information = {}
        no_players_to_act_ahead_of_me = 1
        my_SPR = 8
        my_SPR_before_any_betting = 8
        has_it_been_three_bet = False
        player_plaques = {1: 'blue', 2: 'blue', 3: 'blue', 4: 'blue', 5: None, 6: None}
        SPR_of_table = {1: 4.5, 2: 9, 3: 9, 4: 1.3, 5: 10, 6: 9.3}
        no_players_in_pot = 6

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

        assert action_on_flop == 'BET'
        assert not check_raise_hand_condition

    # bot_run8 - scenario3_top_set_with_second_nut_straight
    # 08:42 ->8:57
    def test_bot_run_scenario3(self):
        """
        Top set nothing complete one board and second nut straight on other.

        Should have bet, but bot didn't detect the second nut straight that i had.
        Flop is 10 8 7 and I have 9 6.

        I didn't have it rated, so I was going to add it to made_hand_but_pot_dominated,
        but looking at other things rated, I don't think it's a great idea, so instead add it as an
        individual thing - can add it later to made_hand_but_pot_dominated if I think appropriate.

        Adding:
        flopped_second_nut_straight_flop1
        flopped_some_straight_flop1

        N.B. With this vulnerableish hand, I want to be somewhat in position.
        Otherwise if someone has nut straight I could be getting rolled.
        """
        guy_to_right_bet_size = 0
        pot_size = 3
        total_pot_including_bets = 3
        my_position = 4
        num_list = [14, 14, 9, 6, 5, 4]
        suit_list = ['H', 'D', 'D', 'C', 'C', 'C']
        big_blind = 2

        flop1, flop2 = [[10, 'H'], [8, 'S'], [7, 'S']], [[14, 'S'], [7, 'H'], [3, 'C']]
        extra_information = {}
        no_players_to_act_ahead_of_me = 2
        my_SPR = 8
        my_SPR_before_any_betting = 8
        has_it_been_three_bet = False
        player_plaques = {1: 'blue', 2: 'blue', 3: 'blue', 4: None, 5: None, 6: None}
        SPR_of_table = {1: 4.5, 2: 9, 3: 9, 4: 1.3, 5: 10, 6: 9.3}
        no_players_in_pot = 6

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
        # breakpoint()

        assert action_on_flop == 'BET'
        assert not check_raise_hand_condition

    # testing two scenarios from email
    def test_bot_run_scenario4(self):
        """
        nut flush draw with inside straight d
        """
        guy_to_right_bet_size = 0
        pot_size = 3
        total_pot_including_bets = 3
        my_position = 4
        num_list = [14, 14, 13, 12, 2, 2]
        suit_list = ['H', 'D', 'D', 'C', 'C', 'C']
        big_blind = 2

        flop1, flop2 = [[14, 'S'], [3, 'D'], [2, 'D']], [[14, 'C'], [7, 'C'], [3, 'C']]
        extra_information = {}
        no_players_to_act_ahead_of_me = 2
        my_SPR = 8
        my_SPR_before_any_betting = 8
        has_it_been_three_bet = False
        player_plaques = {1: 'blue', 2: 'blue', 3: 'blue', 4: None, 5: None, 6: None}
        SPR_of_table = {1: 4.5, 2: 9, 3: 9, 4: 1.3, 5: 10, 6: 9.3}
        no_players_in_pot = 6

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
        breakpoint()

        assert action_on_flop == 'BET'
        assert not check_raise_hand_condition