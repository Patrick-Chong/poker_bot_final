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

    # miscellaneous_ss1 - trips with 3 or more overcards and set or monster_draw other flop
    def test_miscellaneous_ss1(self):
        """
        In the screenshot I folded a bet.

        Now, before making any changes, my bot calls a bet.
        But in fact, if I have trips with 3 or more overcards and a set on the other board.
        I think a raise is in order for sure!
        Anything but a set on other board, I would call.

        Change made: if I have monster draw or set I will get it in.
        Otherwise call, if something rated on other flop.
        """
        guy_to_right_bet_size = 0.44
        pot_size = 0.44
        total_pot_including_bets = 0.44
        my_position = 6
        num_list = [13, 10, 9, 5, 5, 3]
        suit_list = ['H', 'H', 'H', 'H', 'D', 'S']
        big_blind = 2

        flop1, flop2 = [[8,'S'], [5,'S'], [2,'H']], [[9,'S'], [9,'D'], [2,'S']]
        extra_information = {}
        no_players_to_act_ahead_of_me = 0
        my_SPR = 40
        my_SPR_before_any_betting = 40
        has_it_been_three_bet = False
        player_plaques = {1:None, 2: None, 3: None, 4: None, 5:None, 6: None}
        SPR_of_table = {1:7, 2: 12, 3: 14, 4: 2, 5:20, 6: 11}
        no_players_in_pot = 2

        hand_ratings_board1_summary, hand_ratings_board2_summary, AMHOF = self.set_up_fill_flop_ratings(num_list, suit_list, flop1, flop2, my_position, extra_information)

        action_on_flop, check_raise_hand_condition = self.analyse_flop(guy_to_right_bet_size, pot_size, my_position, num_list, suit_list, big_blind,
                                                                       hand_ratings_board1_summary, hand_ratings_board2_summary, AMHOF,
                                                                       extra_information, no_players_to_act_ahead_of_me, my_SPR,
                                                                       my_SPR_before_any_betting, has_it_been_three_bet, player_plaques,SPR_of_table,
                                                                       no_players_in_pot, total_pot_including_bets)
        assert action_on_flop == 'BET'
        assert check_raise_hand_condition

    # miscellaneous_ss2 -
    def test_miscellaneous_ss2(self):
        """
        My bot now correctly calls - these screenshots are from a while ago.
        """
        guy_to_right_bet_size = 2.1
        pot_size = 2.1
        total_pot_including_bets = 6.3
        my_position = 3
        num_list = [14, 14, 11, 10, 6, 6]
        suit_list = ['H', 'C', 'D', 'H', 'H', 'C']
        big_blind = 0.2

        flop1, flop2 = [[9,'C'], [7,'C'], [3,'D']], [[12,'D'], [4,'D'], [3,'C']]
        extra_information = {}
        no_players_to_act_ahead_of_me = 0
        my_SPR = 5
        my_SPR_before_any_betting = 19
        has_it_been_three_bet = False
        player_plaques = {1:'grey', 2: 'grey', 3: None, 4: 'blue', 5: 'orange', 6: 'green'}
        SPR_of_table = {1:7, 2: 12, 3: 14, 4: 2, 5:20, 6: 11}
        no_players_in_pot = 4

        hand_ratings_board1_summary, hand_ratings_board2_summary, AMHOF = self.set_up_fill_flop_ratings(num_list, suit_list, flop1, flop2, my_position, extra_information)

        action_on_flop, check_raise_hand_condition = self.analyse_flop(guy_to_right_bet_size, pot_size, my_position, num_list, suit_list, big_blind,
                                                                       hand_ratings_board1_summary, hand_ratings_board2_summary, AMHOF,
                                                                       extra_information, no_players_to_act_ahead_of_me, my_SPR,
                                                                       my_SPR_before_any_betting, has_it_been_three_bet, player_plaques,SPR_of_table,
                                                                       no_players_in_pot, total_pot_including_bets)
        assert action_on_flop == 'CALL'
        assert not check_raise_hand_condition

    # miscellaneous_ss3 - strong_draw + made_hand_pot_dominated combination adjustment
    def test_miscellaneous_ss3(self):
        """
        Combination of strong_draw + made_hand_pot_dominated is a bet if <=3 players.
        And some other stuff like if I am in position.
        But I am adding now that if my_SPR >= 15, then worth a bet, my hand is too strong to check.
        """
        guy_to_right_bet_size = 0
        pot_size = 3.6
        total_pot_including_bets = 3.6
        my_position = 3
        num_list = [13, 11, 10, 6, 6, 3]
        suit_list = ['H', 'S', 'D', 'H', 'C', 'C']
        big_blind = 0.6

        flop1, flop2 = [[14,'S'], [12,'C'], [4,'C']], [[13,'D'], [6,'S'], [3,'H']]
        extra_information = {}
        no_players_to_act_ahead_of_me = 3
        my_SPR = 20
        my_SPR_before_any_betting = 20
        has_it_been_three_bet = False
        player_plaques = {1:'blue', 2: 'blue', 3: None, 4: None, 5: None, 6: None}
        SPR_of_table = {1:7, 2: 12, 3: 14, 4: 2, 5:20, 6: 11}
        no_players_in_pot = 6

        hand_ratings_board1_summary, hand_ratings_board2_summary, AMHOF = self.set_up_fill_flop_ratings(num_list, suit_list, flop1, flop2, my_position, extra_information)

        action_on_flop, check_raise_hand_condition = self.analyse_flop(guy_to_right_bet_size, pot_size, my_position, num_list, suit_list, big_blind,
                                                                       hand_ratings_board1_summary, hand_ratings_board2_summary, AMHOF,
                                                                       extra_information, no_players_to_act_ahead_of_me, my_SPR,
                                                                       my_SPR_before_any_betting, has_it_been_three_bet, player_plaques,SPR_of_table,
                                                                       no_players_in_pot, total_pot_including_bets)

        assert action_on_flop == 'BET'
        assert not check_raise_hand_condition

    # miscellaneous_ss4 Misdetecting nut flush, finally found the issue and resolved it.
    def test_miscellaneous_ss4(self):
        """
        OK I mystery solved on why it is not detecting nut flushes sometimes.
        It is nothing to do with the suits, which I initially thought.

        It is to do with the way I am identifying nut flush, e.g. if
        Nut flush is ace of hearts, and i have two aces in my hand.
        And the second ace is the ace of heart in my hand,
        because i use indexing wrongly, it isn't picking up that I have
        ace of hearts but only ace of spades!!!

        Solution: fixed the indexing; before I did num_list.index() to
        get the index but this returns the first index it finds each time.
        Now I use enumerate to capture the correct index of the num.
        """
        guy_to_right_bet_size = 0
        pot_size = 3.6
        total_pot_including_bets = 3.6
        my_position = 3
        num_list = [14, 14, 8, 7, 5, 3]
        suit_list = ['S', 'H', 'H', 'C', 'D', 'C']
        big_blind = 0.6

        flop1, flop2 = [[10,'H'], [10,'C'], [9,'H']], [[12,'H'], [4,'H'], [3,'H']]
        extra_information = {}
        no_players_to_act_ahead_of_me = 3
        my_SPR = 20
        my_SPR_before_any_betting = 20
        has_it_been_three_bet = False
        player_plaques = {1:'blue', 2: 'blue', 3: None, 4: None, 5: None, 6: None}
        SPR_of_table = {1:7, 2: 12, 3: 14, 4: 2, 5:20, 6: 11}
        no_players_in_pot = 6

        hand_ratings_board1_summary, hand_ratings_board2_summary, AMHOF = self.set_up_fill_flop_ratings(num_list, suit_list, flop1, flop2, my_position, extra_information)

        action_on_flop, check_raise_hand_condition = self.analyse_flop(guy_to_right_bet_size, pot_size, my_position, num_list, suit_list, big_blind,
                                                                       hand_ratings_board1_summary, hand_ratings_board2_summary, AMHOF,
                                                                       extra_information, no_players_to_act_ahead_of_me, my_SPR,
                                                                       my_SPR_before_any_betting, has_it_been_three_bet, player_plaques,SPR_of_table,
                                                                       no_players_in_pot, total_pot_including_bets)

        assert action_on_flop == 'BET'
        assert check_raise_hand_condition
