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

    # bot_run43 09:56
    def test_bot_run_scenario1(self):
        """
        I have top set on a one-toned flop1.
        Other flop is dry and I have top pair K.

        Should bet out from any position!
        Not check raise, as my hand is still vulnerable.
        But it is definitely strong enough for a bet.
        """
        guy_to_right_bet_size = 0
        pot_size = 2
        total_pot_including_bets = 2
        my_position = 4
        num_list = [14, 14, 13, 8, 5, 4]
        suit_list = ['H', 'C', 'H', 'H', 'S', 'S']
        big_blind = 0.2

        flop1, flop2 = [[14,'D'], [13,'S'], [9,'H']], [[13,'C'], [7,'S'], [2,'H']]
        extra_information = {}
        no_players_to_act_ahead_of_me = 1
        my_SPR = 20
        my_SPR_before_any_betting = 20
        has_it_been_three_bet = False
        player_plaques = {1:'blue', 2: 'blue', 3: 'blue', 4: None, 5:None, 6: None}
        SPR_of_table = {1:10, 2: 10, 3: 10, 4: 10, 5:0, 6: 10}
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

    # bot_run43 13:22
    def test_bot_run_scenario2(self):
        """
        Hmmm not sure about this one - the BET is not being detected, which is why I CALL, supposed to be a check.

        Plaque detection is orange, ahh;
        total_pot_size is 6.5 and pot_size is 4.2.

        Ahh it was a fake bet - added more logging to make it clearer as it wasn't.
        """
        guy_to_right_bet_size = 2.3
        pot_size = 2.3
        total_pot_including_bets = 2.3
        my_position = 2
        num_list = [10, 8, 5, 4, 4, 2]
        suit_list = ['D', 'C', 'C', 'H', 'C', 'S']
        big_blind = 0.2

        flop1, flop2 = [[11,'H'], [11,'S'], [9,'H']], [[14,'C'], [5,'S'], [3,'C']]
        extra_information = {}
        no_players_to_act_ahead_of_me = 3
        my_SPR = 10
        my_SPR_before_any_betting = 10
        has_it_been_three_bet = False
        player_plaques = {1:'orange', 2: None, 3: None, 4: None, 5:None, 6: None}
        SPR_of_table = {1:10, 2: 10, 3: 10, 4: 10, 5:0, 6: 10}
        no_players_in_pot = 6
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

    # bot_run43 17:40
    def test_bot_run_scenario3(self):
        """
        It is betting in the logs, but it checked on the vid for some reason - I think I got in the way.

        One thing is, if one-toned straight, and I have inside straight draw + overpair : Rate it weak_draw
        (Logic is nut straight possible, top set possible, and if other card pairs, my overpair is strong)
        (Or if there is flush draw on board and I have it, then rate it weak_draw too)
        """
        guy_to_right_bet_size = 0
        pot_size = 1.75
        total_pot_including_bets = 1.75
        my_position = 5
        num_list = [14, 13, 13, 11, 10, 4]
        suit_list = ['C', 'C', 'D', 'D', 'C', 'D']
        big_blind = 0.2

        flop1, flop2 = [[12,'D'], [8,'S'], [5,'D']], [[12,'C'], [10,'S'], [2,'C']]
        extra_information = {}
        no_players_to_act_ahead_of_me = 0
        my_SPR = 20
        my_SPR_before_any_betting = 20
        has_it_been_three_bet = False
        player_plaques = {1:'blue', 2: 'blue', 3: 'blue', 4: 'blue', 5:None, 6: None}
        SPR_of_table = {1:10, 2: 10, 3: 10, 4: 10, 5:0, 6: 0}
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