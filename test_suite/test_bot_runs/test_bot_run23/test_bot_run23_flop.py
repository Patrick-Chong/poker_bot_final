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
                     no_players_in_pot, total_pot_including_bets, am_i_in_position_to_bettor):
        AFD = AnalyseFlopDecision(guy_to_right_bet_size, pot_size, my_position, num_list, suit_list, big_blind)
        action_on_flop, check_raise_hand_condition = AFD.analyse_action_on_flop(hand_ratings_board1_summary, hand_ratings_board2_summary,
                                                                                AMHOF, guy_to_right_bet_size, no_players_to_act_ahead_of_me,
                                                                                my_SPR, my_SPR_before_any_betting, extra_information,
                                                                                has_it_been_three_bet, SPR_of_table, my_position, player_plaques,
                                                                                no_players_in_pot, pot_size, total_pot_including_bets, am_i_in_position_to_bettor)

        return action_on_flop, check_raise_hand_condition


class TestScenarios(TestFlopScenarios):

    # 00:43
    # bot_run23 - scenario1
    def test_bot_run_scenario1(self):
        """
        Interesting one - where I have middle set on one board.
        And other board straight draw + flush draw.

        The thing is that top card is on both flops!

        So of course while it is possible you are dominated, chances are
        that someone has just top pair on both boards.
        But I think this is just a cooler!

        CHANGING HERE: if top pair on both flops, and I have middle set on one of them,
        I will mark it as top set on one.
        ACTUALLY, no.
        I will make this a special case.
        Because this is not th same as having top set, sinc I won't continue
        if this is the case and i have nothing on other flop.
        """
        guy_to_right_bet_size = 3.6
        pot_size = 3.6
        total_pot_including_bets = 10.8
        my_position = 5
        num_list = [11, 10, 9, 7, 7, 4]
        suit_list = ['D', 'H', 'H', 'S', 'D', 'S']
        big_blind = 0.6

        flop1, flop2 = [[12,'S'], [10,'D'], [2,'S']], [[12,'C'], [7,'H'], [2,'H']]
        extra_information = {}
        no_players_to_act_ahead_of_me = 1
        my_SPR = 20
        my_SPR_before_any_betting = 20
        has_it_been_three_bet = False
        player_plaques = {1:'blue', 2: 'blue', 3: 'orange', 4:'green', 5:None, 6: None}
        SPR_of_table = {1:20, 2: 20, 3: 20, 4: 20, 5:20, 6: 20}
        no_players_in_pot = 1
        am_i_in_position_to_bettor = False

        hand_ratings_board1_summary, hand_ratings_board2_summary, AMHOF = self.set_up_fill_flop_ratings(num_list, suit_list, flop1, flop2, my_position, extra_information)

        action_on_flop, check_raise_hand_condition = self.analyse_flop(guy_to_right_bet_size, pot_size, my_position, num_list, suit_list, big_blind,
                                                                       hand_ratings_board1_summary, hand_ratings_board2_summary, AMHOF,
                                                                       extra_information, no_players_to_act_ahead_of_me, my_SPR,
                                                                       my_SPR_before_any_betting, has_it_been_three_bet, player_plaques,SPR_of_table,
                                                                       no_players_in_pot, total_pot_including_bets, am_i_in_position_to_bettor)
        breakpoint()
        assert action_on_flop == 'BET'
        assert not check_raise_hand_condition

    # 02:03
    # bot_run23 - scenario2
    def test_bot_run_scenario2(self):
        """
        Not sure why in game it is raising this hand, when I put it in here it just calls...

        Latest it folds, which I am find with.
        I AM DOMINATED BY TOP SET OR ANY SET ON BOARD I HAVE NOTHING ON, with a flush draw on the same
        flop I have nut straight!

        REMINDER: Anytime there is a good chance I am getting rolled, FOLD.
        """
        guy_to_right_bet_size = 3.6
        pot_size = 3.6
        total_pot_including_bets = 7.2
        my_position = 5
        num_list = [14, 11, 9, 7, 6, 3]
        suit_list = ['H', 'C', 'D', 'H', 'C', 'S']
        big_blind = 0.6

        flop1, flop2 = [[10,'H'], [8,'D'], [7,'D']], [[12,'S'], [8,'H'], [2,'D']]
        extra_information = {}
        no_players_to_act_ahead_of_me = 1
        my_SPR = 17
        my_SPR_before_any_betting = 17
        has_it_been_three_bet = False
        player_plaques = {1:'blue', 2: 'orange', 3: 'grey', 4:'grey', 5:None, 6: None}
        SPR_of_table = {1:17, 2: 10, 3: 0, 4: 0, 5:17, 6: 16}
        no_players_in_pot = 4
        am_i_in_position_to_bettor = False

        hand_ratings_board1_summary, hand_ratings_board2_summary, AMHOF = self.set_up_fill_flop_ratings(num_list, suit_list, flop1, flop2, my_position, extra_information)

        action_on_flop, check_raise_hand_condition = self.analyse_flop(guy_to_right_bet_size, pot_size, my_position, num_list, suit_list, big_blind,
                                                                       hand_ratings_board1_summary, hand_ratings_board2_summary, AMHOF,
                                                                       extra_information, no_players_to_act_ahead_of_me, my_SPR,
                                                                       my_SPR_before_any_betting, has_it_been_three_bet, player_plaques,SPR_of_table,
                                                                       no_players_in_pot, total_pot_including_bets, am_i_in_position_to_bettor)
        breakpoint()
        assert action_on_flop == 'FOLD'
        assert not check_raise_hand_condition

    # 03:25
    # bot_run23 - scenario3
    def test_bot_run_scenario3(self):
        """
        Plays it right the bot - I initially thought BET, but look how it turns out, someone had nut house!
        Not worth it.

        I've added trips bcp and <= 3 players in pot and IP and checked to me -> BET.
        """
        guy_to_right_bet_size = 0
        pot_size = 3.6
        total_pot_including_bets = 3.6
        my_position = 6
        num_list = [14, 11, 9, 8, 7, 4]
        suit_list = ['H', 'S', 'S', 'C', 'H', 'D']
        big_blind = 0.6

        flop1, flop2 = [[10, 'S'], [9, 'D'], [9, 'H']], [[8, 'D'], [4, 'H'], [2, 'S']]
        extra_information = {}
        no_players_to_act_ahead_of_me = 0
        my_SPR = 14
        my_SPR_before_any_betting = 14
        has_it_been_three_bet = False
        player_plaques = {1: 'blue', 2: 'blue', 3: 'blue', 4: 'blue', 5: 'blue', 6:None}
        SPR_of_table = {1: 20, 2: 40, 3: 40, 4: 20, 5: 17, 6: 14}
        no_players_in_pot = 6
        am_i_in_position_to_bettor = False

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
                                                                       no_players_in_pot, total_pot_including_bets,
                                                                       am_i_in_position_to_bettor)
        breakpoint()
        assert action_on_flop == 'CALL'
        assert not check_raise_hand_condition

    # 05:47
    # bot_run23 - scenario4
    def test_bot_run_scenario4(self):
        """
        Initially in the video I said it bets but some clicking issue, but after seeing more,
        I don't think I was to raise the pot unless I have good equity on both boards,

        Perhaps worth one bet in position? - YES. Fold to any resistance since I have nothing on other board.
        """
        guy_to_right_bet_size = 0
        pot_size = 3.6
        total_pot_including_bets = 3.6
        my_position = 5
        num_list = [13, 12, 10, 7, 7, 6]
        suit_list = ['D', 'C', 'D', 'C', 'D', 'C']
        big_blind = 0.6

        flop1, flop2 = [[14, 'H'], [13, 'S'], [2, 'C']], [[11, 'S'], [9, 'H'], [8, 'C']]
        extra_information = {}
        no_players_to_act_ahead_of_me = 1
        my_SPR = 12
        my_SPR_before_any_betting = 12
        has_it_been_three_bet = False
        player_plaques = {1: 'blue', 2: 'blue', 3: 'blue', 4: 'blue', 5: None, 6:None}
        SPR_of_table = {1: 20, 2: 40, 3: 40, 4: 20, 5: 17, 6: 14}
        no_players_in_pot = 6
        am_i_in_position_to_bettor = False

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
                                                                       no_players_in_pot, total_pot_including_bets,
                                                                       am_i_in_position_to_bettor)
        breakpoint()
        assert action_on_flop == 'BET'
        assert not check_raise_hand_condition

    # 07:09
    # bot_run23 - scenario5
    def test_bot_run_scenario5(self):
        """
        I bet if checked to me, I call a bet and fold to 3-bet in this situation.
        Which is good.
        In the bot it gets it in, but calling a BET is better to see turn.

        THEN I AM ADDING A TURN scenario that continues - I hit nut house, even with overhouse avail.
        BUT this situation is not 'normal', and should get it in.
        """
        guy_to_right_bet_size = 3.6
        pot_size = 3.6
        total_pot_including_bets = 3.6
        my_position = 3
        num_list = [14, 13, 6, 5, 4, 3]
        suit_list = ['C', 'S', 'D', 'S', 'S', 'D']
        big_blind = 0.6

        flop1, flop2 = [[4, 'C'], [4, 'H'], [2, 'H']], [[11, 'D'], [6, 'H'], [5, 'C']]
        extra_information = {}
        no_players_to_act_ahead_of_me = 3
        my_SPR = 10
        my_SPR_before_any_betting = 10
        has_it_been_three_bet = True
        player_plaques = {1: 'blue', 2: 'blue', 3: None, 4: None, 5: None, 6:None}
        SPR_of_table = {1: 20, 2: 40, 3: 40, 4: 20, 5: 17, 6: 14}
        no_players_in_pot = 6
        am_i_in_position_to_bettor = False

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
                                                                       no_players_in_pot, total_pot_including_bets,
                                                                       am_i_in_position_to_bettor)
        breakpoint()
        assert action_on_flop == 'BET'
        assert not check_raise_hand_condition

    # 09:02
    # bot_run23 - scenario6
    def test_bot_run_scenario6(self):
        """
        It was raising when I had some non-nutted stuff and lots of players ahead of me.

        With latest bot run it fold to bet and checks if not bet, which is what I want.
        """
        guy_to_right_bet_size = 0
        pot_size = 3.6
        total_pot_including_bets = 7.2
        my_position = 2
        num_list = [14, 9, 7, 6, 5, 5]
        suit_list = ['S', 'D', 'C', 'H', 'H', 'C']
        big_blind = 0.6

        flop1, flop2 = [[14, 'C'], [13, 'H'], [9, 'H']], [[11, 'C'], [5, 'S'], [3, 'S']]
        extra_information = {}
        no_players_to_act_ahead_of_me = 4
        my_SPR = 7
        my_SPR_before_any_betting = 17
        has_it_been_three_bet = False
        player_plaques = {1: 'blue', 2: 'blue', 3: 'blue', 4: 'blue', 5: 'blue', 6:'blue'}
        SPR_of_table = {1: 20, 2: 40, 3: 40, 4: 20, 5: 17, 6: 14}
        no_players_in_pot = 6
        am_i_in_position_to_bettor = False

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
                                                                       no_players_in_pot, total_pot_including_bets,
                                                                       am_i_in_position_to_bettor)
        breakpoint()
        assert action_on_flop == 'BET'
        assert not check_raise_hand_condition

    # 12:16
    # bot_run23 - scenario7
    def test_bot_run_scenario7(self):
        """
        It bet in the bot_run but now checking so that's good.
        """
        guy_to_right_bet_size = 0
        pot_size = 3
        total_pot_including_bets = 3
        my_position = 1
        num_list = [13, 10, 7, 7, 6, 2]
        suit_list = ['D', 'S', 'C', 'D', 'S', 'H']
        big_blind = 0.6

        flop1, flop2 = [[14, 'S'], [14, 'H'], [5, 'D']], [[13, 'C'], [9, 'S'], [7, 'S']]
        extra_information = {}
        no_players_to_act_ahead_of_me = 5
        my_SPR = 20
        my_SPR_before_any_betting = 20
        has_it_been_three_bet = False
        player_plaques = {1: None, 2: None, 3: None, 4: None, 5: None, 6: None}
        SPR_of_table = {1: 20, 2: 40, 3: 40, 4: 20, 5: 17, 6: 14}
        no_players_in_pot = 6
        am_i_in_position_to_bettor = False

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
                                                                       no_players_in_pot, total_pot_including_bets,
                                                                       am_i_in_position_to_bettor)
        breakpoint()
        assert action_on_flop == 'BET'
        assert not check_raise_hand_condition

    # 13:14
    # bot_run23 - scenario8
    def test_bot_run_scenario8(self):
        """
        In the bot run it raised??

        But now it FOLDs, which is what is expected.
        """
        guy_to_right_bet_size = 0
        pot_size = 4
        total_pot_including_bets = 6
        my_position = 5
        num_list = [12, 12, 9, 6, 3, 2]
        suit_list = ['H', 'D', 'H', 'C', 'H', 'H']
        big_blind = 0.6

        flop1, flop2 = [[5, 'H'], [4, 'C'], [3, 'C']], [[13, 'C'], [10, 'S'], [5, 'D']]
        extra_information = {}
        no_players_to_act_ahead_of_me = 0
        my_SPR = 21
        my_SPR_before_any_betting = 21
        has_it_been_three_bet = False
        player_plaques = {1: 'blue', 2: 'blue', 3: 'blue', 4: 'orange', 5: None, 6: 'grey'}
        SPR_of_table = {1: 20, 2: 40, 3: 40, 4: 20, 5: 17, 6: 0}
        no_players_in_pot = 5
        am_i_in_position_to_bettor = False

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
                                                                       no_players_in_pot, total_pot_including_bets,
                                                                       am_i_in_position_to_bettor)
        breakpoint()
        assert action_on_flop == 'BET'
        assert not check_raise_hand_condition