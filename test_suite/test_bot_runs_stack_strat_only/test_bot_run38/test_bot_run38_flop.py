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

    # bot_run38
    # 17:15
    def test_bot_run_scenario1(self):
        """
        I only have the bare ace, but before it thought I had the nut flush.

        Issue is that I didn't check that I have the actual flush, and instead
        only check that nut_flush_nums and suit were in my hand.
        """
        guy_to_right_bet_size = 0
        pot_size = 2.1
        total_pot_including_bets = 2.1
        my_position = 6
        num_list = [14, 14, 10, 9, 7, 5]
        suit_list = ['H', 'D', 'D', 'S', 'D', 'S']
        big_blind = 0.1

        flop1, flop2 = [[10,'H'], [7,'H'], [2,'H']], [[5,'D'], [3,'C'], [2,'D']]
        extra_information = {}
        no_players_to_act_ahead_of_me = 0
        my_SPR = 10
        my_SPR_before_any_betting = 10
        has_it_been_three_bet = False
        player_plaques = {1:'blue', 2: 'blue', 3: 'blue', 4: 'blue', 5:'blue', 6: 'blue'}
        SPR_of_table = {1:15, 2: 9, 3: 9, 4: 13, 5:10, 6: 9.3}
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
        assert action_on_flop == 'CALL'
        assert check_raise_hand_condition

    # bot_run38
    # 23:05
    def test_bot_run_scenario2(self):
        """
        HAVE NOT DONE THE BELOW YET - TO DO

        0.10 was bet when 1.8 was in the pot and I folded.

        But besides the above, I should be calling a real bet too.
        Or even if not, the thing that was missing here is that on a 9 7 5 flop, suited.
        I have 10 8, but no 6. And I had a set of 5's -> this should be rated decently, but
        I'm not sure it currently is, so check
        """
        guy_to_right_bet_size = 0
        pot_size = 2.1
        total_pot_including_bets = 2.1
        my_position = 6
        num_list = [14, 14, 10, 9, 7, 5]
        suit_list = ['H', 'D', 'D', 'S', 'D', 'S']
        big_blind = 0.1

        flop1, flop2 = [[10,'H'], [7,'H'], [2,'H']], [[5,'D'], [3,'C'], [2,'D']]
        extra_information = {}
        no_players_to_act_ahead_of_me = 0
        my_SPR = 10
        my_SPR_before_any_betting = 10
        has_it_been_three_bet = False
        player_plaques = {1:'blue', 2: 'blue', 3: 'blue', 4: 'blue', 5:'blue', 6: 'blue'}
        SPR_of_table = {1:15, 2: 9, 3: 9, 4: 13, 5:10, 6: 9.3}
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
        assert action_on_flop == 'CALL'
        assert check_raise_hand_condition

    # bot_run38
    # 31:55
    def test_bot_run_scenario3(self):
        """
        I have nut flush queen high but fold to a bet.

        Nope, without changing anything it bets.
        """
        guy_to_right_bet_size = 0.1
        pot_size = 0.85
        total_pot_including_bets = 0.95
        my_position = 3
        num_list = [13, 12, 10, 9, 6, 3]
        suit_list = ['S', 'H', 'C', 'D', 'C', 'H']
        big_blind = 0.1

        flop1, flop2 = [[14,'H'], [13,'H'], [6,'H']], [[10,'D'], [9,'C'], [3,'D']]
        extra_information = {}
        no_players_to_act_ahead_of_me = 0
        my_SPR = 27
        my_SPR_before_any_betting = 27
        has_it_been_three_bet = False
        player_plaques = {1:'grey', 2: 'blue', 3: 'blue', 4: 'orange', 5:'grey', 6: 'grey'}
        SPR_of_table = {1:0, 2: 9, 3: 9, 4: 13, 5:0, 6: 0}
        no_players_in_pot = 3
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
        assert check_raise_hand_condition


    # bot_run38
    # 36:38
    def test_bot_run_scenario4(self):
        """
        I have nut house with overhouse avail one board, and not much on other; nothing completed on other board.
        I am last to act and it checks?

        Ah actually it does bet, I think I clicked something manually and got in its way.
        """
        guy_to_right_bet_size = 0
        pot_size = 2.25
        total_pot_including_bets = 2.25
        my_position = 6
        num_list = [14, 11, 10, 5, 4, 2]
        suit_list = ['C', 'D', 'D', 'S', 'H', 'D']
        big_blind = 0.1

        flop1, flop2 = [[13,'S'], [9,'S'], [4,'C']], [[14,'S'], [11,'C'], [11,'H']]
        extra_information = {}
        no_players_to_act_ahead_of_me = 0
        my_SPR = 8
        my_SPR_before_any_betting = 8
        has_it_been_three_bet = False
        player_plaques = {1:'blue', 2: 'blue', 3: 'blue', 4: 'blue', 5:'blue', 6: None}
        SPR_of_table = {1:0, 2: 10, 3: 9, 4: 13, 5:10, 6: 10}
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
        assert check_raise_hand_condition

    # bot_run38
    # 44:00
    def test_bot_run_scenario5(self):
        """
        I have nut wrap on a straight completed board on flop1.

        Other flop straight completed, I have bottom set with second nut straight.

        This is quite specific, I think I should go all in, or even call a 3-bet; I have enough equity
        for sure.

        In this scenario someone bet, I am OOP.

        TBF it calls a 3-bet! So not too shabby.

        This is good - but on the turn, need to make sure I go with it, especially if SPR is shallow.
        """
        guy_to_right_bet_size = 10
        pot_size = 1.02
        total_pot_including_bets = 1.02
        my_position = 1
        num_list = [13, 10, 10, 9, 8, 7]
        suit_list = ['C', 'S', 'H', 'C', 'C', 'S']
        big_blind = 0.1

        flop1, flop2 = [[7, 'C'], [6,'D'], [3,'S']], [[12,'H'], [11,'H'], [10,'D']]
        extra_information = {}
        no_players_to_act_ahead_of_me = 5
        my_SPR = 24
        my_SPR_before_any_betting = 24
        has_it_been_three_bet = True
        player_plaques = {1:None, 2: None, 3: None, 4: None, 5:None, 6: None}
        SPR_of_table = {1:20, 2: 10, 3: 19, 4: 13, 5:10, 6: 10}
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
        assert check_raise_hand_condition