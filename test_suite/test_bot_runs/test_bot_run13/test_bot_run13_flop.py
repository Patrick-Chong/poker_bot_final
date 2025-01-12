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
        This is very similar to bot_run12_flop - scenario2_strong_draw_and_weak_draw_in_position_full_ring

        ADDING:
        Except here I am adding that 11, 10, 8    ; if I have 10 9 in my hand or 11 9.
        I will add that as a straight draw, even though the straight is completed!

        And if MY straight completes, e.g. 7 hits on the turn.
        Then I will correctly have a non-nutted straight. :)

        Note that I DON'T WANT TO BET in this case, after some thought.
        Better to take free card if I have straight draw on both flops.
        can reconsider later but I think take free card for now.
        """
        guy_to_right_bet_size = 0
        pot_size = 3.6
        total_pot_including_bets = 3.6
        my_position = 6
        num_list = [14, 12, 11, 7, 6, 5]
        suit_list = ['C', 'D', 'S', 'C', 'D', 'S']
        big_blind = 0.6

        flop1, flop2 = [[11,'S'], [10,'S'], [8,'H']], [[10,'D'], [9,'H'], [4,'H']]
        extra_information = {}
        no_players_to_act_ahead_of_me = 0
        my_SPR = 20
        my_SPR_before_any_betting = 20
        has_it_been_three_bet = False
        player_plaques = {1:'blue', 2: 'blue', 3: 'blue', 4:'blue', 5:'blue', 6: 'blue'}
        SPR_of_table = {1:1, 2: 7, 3: 7, 4: 20, 5:4, 6: 20}
        no_players_in_pot = 6

        hand_ratings_board1_summary, hand_ratings_board2_summary, AMHOF = self.set_up_fill_flop_ratings(num_list, suit_list, flop1, flop2, my_position, extra_information)

        action_on_flop, check_raise_hand_condition = self.analyse_flop(guy_to_right_bet_size, pot_size, my_position, num_list, suit_list, big_blind,
                                                                       hand_ratings_board1_summary, hand_ratings_board2_summary, AMHOF,
                                                                       extra_information, no_players_to_act_ahead_of_me, my_SPR,
                                                                       my_SPR_before_any_betting, has_it_been_three_bet, player_plaques,SPR_of_table,
                                                                       no_players_in_pot, total_pot_including_bets)
        assert action_on_flop == 'CALL'
        assert not check_raise_hand_condition


    # bot_run13 - nut_straight_nut_wrap_on_non_rainbow_boards
    def test_bot_run_scenario2(self):
        """
        I have nut straight on one flop and nut wrap on the other,
        but actually the other straight is completed.
        flop is 5 8 9 and I have 12, 11, 10.

        ADDING;
        will need to change, just like above when straight is completed,
        not to nullify wrap draw.
        Because at the moment it is not detecting wrap if straight is
        completed, hence it is not betting.
        """
        guy_to_right_bet_size = 0
        pot_size = 3.6
        total_pot_including_bets = 3.6
        my_position = 5
        num_list = [14, 12, 11, 10, 8, 4]
        suit_list = ['S', 'S', 'D', 'C', 'C', 'S']
        big_blind = 0.6

        flop1, flop2 = [[11,'H'], [9,'H'], [7,'S']], [[9,'S'], [8,'H'], [5,'H']]
        extra_information = {}
        no_players_to_act_ahead_of_me = 1
        my_SPR = 17
        my_SPR_before_any_betting = 17
        has_it_been_three_bet = False
        player_plaques = {1:'blue', 2: 'blue', 3: 'blue', 4:'blue', 5:None, 6: None}
        SPR_of_table = {1:6, 2: 7, 3: 20, 4: 6, 5:17, 6: 0.3}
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
