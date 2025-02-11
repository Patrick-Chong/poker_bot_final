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
                                                                                no_players_in_pot, pot_size, total_pot_including_bets, am_i_in_position_to_bettor)

        return action_on_flop, check_raise_hand_condition


class TestScenarios(TestFlopScenarios):

    # 8:18
    # bot_run21 - scenario1_straight_detected_when_board_paired
    def test_bot_run_scenario1(self):
        """
        Some issue with two_card_combis_completing_straight, but fixed now.
        It was calculating distance between all 3 cards <= some amount.
        But when board paired it fits! So I changed it.
        """
        guy_to_right_bet_size = 0
        pot_size = 4.5
        total_pot_including_bets = 4.5
        my_position = 2
        num_list = [11, 10, 9, 7, 7, 4]
        suit_list = ['C', 'D', 'S', 'C', 'D', 'S']
        big_blind = 0.6

        flop1, flop2 = [[14,'S'], [12,'S'], [12,'H']], [[11,'D'], [8,'H'], [6,'H']]
        extra_information = {}
        no_players_to_act_ahead_of_me = 4
        my_SPR = 20
        my_SPR_before_any_betting = 20
        has_it_been_three_bet = False
        player_plaques = {1:'blue', 2: None, 3: None, 4:None, 5:None, 6: None}
        SPR_of_table = {1:30, 2: 30, 3: 30, 4: 30, 5:30, 6: 30}
        no_players_in_pot = 6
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

    # 9:59
    # bot_run21 - scenario2
    def test_bot_run_scenario2(self):
        """
        The flopped_top_two_pair_above_ten_flop2 was being misdetected; I forgot to check
        that both cards were above 10! I just checked that flop1_nums[0] and flop1_nums[1]
        were in my hand.
        Fixed now.
        """
        guy_to_right_bet_size = 0
        pot_size = 3.6
        total_pot_including_bets = 3.6
        my_position = 1
        num_list = [13, 13, 12, 9, 8, 4]
        suit_list = ['S', 'H', 'C', 'H', 'H', 'H']
        big_blind = 0.6

        flop1, flop2 = [[8,'C'], [2,'S'], [2,'H']], [[8,'S'], [4,'D'], [2,'D']]
        extra_information = {}
        no_players_to_act_ahead_of_me = 5
        my_SPR = 20
        my_SPR_before_any_betting = 20
        has_it_been_three_bet = False
        player_plaques = {1:None, 2: None, 3: None, 4:None, 5:None, 6: None}
        SPR_of_table = {1:30, 2: 30, 3: 30, 4: 30, 5:30, 6: 30}
        no_players_in_pot = 6
        am_i_in_position_to_bettor = False

        hand_ratings_board1_summary, hand_ratings_board2_summary, AMHOF = self.set_up_fill_flop_ratings(num_list, suit_list, flop1, flop2, my_position, extra_information)

        action_on_flop, check_raise_hand_condition = self.analyse_flop(guy_to_right_bet_size, pot_size, my_position, num_list, suit_list, big_blind,
                                                                       hand_ratings_board1_summary, hand_ratings_board2_summary, AMHOF,
                                                                       extra_information, no_players_to_act_ahead_of_me, my_SPR,
                                                                       my_SPR_before_any_betting, has_it_been_three_bet, player_plaques,SPR_of_table,
                                                                       no_players_in_pot, total_pot_including_bets, am_i_in_position_to_bettor)
        breakpoint()
        assert action_on_flop == 'CALL'
        assert not check_raise_hand_condition

    # 13:54
    # bot_run21 - scenario3
    def test_bot_run_scenario3(self):
        """

        """
        guy_to_right_bet_size = 0
        pot_size = 16.2
        total_pot_including_bets = 16.2
        my_position = 4
        num_list = [14, 11, 7, 6, 5, 4]
        suit_list = ['H', 'H', 'C', 'S', 'D', 'D']
        big_blind = 0.6

        flop1, flop2 = [[13,'C'], [8,'D'], [2,'C']], [[9,'H'], [7,'S'], [6,'H']]
        extra_information = {}
        no_players_to_act_ahead_of_me = 2
        my_SPR = 5
        my_SPR_before_any_betting = 5
        has_it_been_three_bet = False
        player_plaques = {1:None, 2: None, 3: None, 4:None, 5:None, 6: None}
        SPR_of_table = {1:10, 2: 3, 3: 10, 4: 30, 5:7, 6: 10}
        no_players_in_pot = 6
        am_i_in_position_to_bettor = False

        hand_ratings_board1_summary, hand_ratings_board2_summary, AMHOF = self.set_up_fill_flop_ratings(num_list, suit_list, flop1, flop2, my_position, extra_information)

        action_on_flop, check_raise_hand_condition = self.analyse_flop(guy_to_right_bet_size, pot_size, my_position, num_list, suit_list, big_blind,
                                                                       hand_ratings_board1_summary, hand_ratings_board2_summary, AMHOF,
                                                                       extra_information, no_players_to_act_ahead_of_me, my_SPR,
                                                                       my_SPR_before_any_betting, has_it_been_three_bet, player_plaques,SPR_of_table,
                                                                       no_players_in_pot, total_pot_including_bets, am_i_in_position_to_bettor)
        breakpoint()
        assert action_on_flop == 'CALL'
        assert not check_raise_hand_condition
