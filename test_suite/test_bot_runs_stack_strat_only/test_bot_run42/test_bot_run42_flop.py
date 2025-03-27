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

    # bot_run42 00:00
    def test_bot_run_scenario1(self):
        """
        Worth a semi-bluff if I am in position, and I have trips, and not with three-overcards
        But the other card on the trips board is a A K or Q.
        Then it is pretty 'made'.
        If other board is not completed -> BET.
        Could do it such that if other board is ONE TONED -> BET.

        Because I want ppl to fold in this case and if board is two toned they may hand on
        to hit the draw.
        """
        guy_to_right_bet_size = 0
        pot_size = 5.4
        total_pot_including_bets = 5.4
        my_position = 6
        num_list = [12, 10, 8, 7, 4, 3]
        suit_list = ['S', 'S', 'S', 'C', 'H', 'D']
        big_blind = 0.4

        flop1, flop2 = [[11,'H'], [8,'C'], [5,'S']], [[14,'H'], [12,'D'], [12,'C']]
        extra_information = {}
        no_players_to_act_ahead_of_me = 0
        my_SPR = 6
        my_SPR_before_any_betting = 6
        has_it_been_three_bet = False
        player_plaques = {1:'blue', 2: 'blue', 3: 'blue', 4: 'blue', 5:'blue', 6: None}
        SPR_of_table = {1:10, 2: 10, 3: 10, 4: 10, 5:10, 6: 6}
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

    # bot_run42 3:56
    def test_bot_run_scenario2(self):
        """
        It is betting because it detects my stack as 0.39 and so my_SPR_before betting is 0.065...

        Ahh it's because my stack is exactly 39, and it always looks for '.', so adding logic to stack_tracker
        """
        guy_to_right_bet_size = 0
        pot_size = 6
        total_pot_including_bets = 6
        my_position = 4
        num_list = [14, 10, 9, 7, 7, 5]
        suit_list = ['S', 'C', 'S', 'S', 'D', 'H']
        big_blind = 0.4

        flop1, flop2 = [[13,'D'], [12,'D'], [12,'H']], [[13,'C'], [7,'C'], [4,'D']]
        extra_information = {}
        no_players_to_act_ahead_of_me = 2
        my_SPR = 6
        my_SPR_before_any_betting = 6
        has_it_been_three_bet = False
        player_plaques = {1:'blue', 2: 'blue', 3: 'blue', 4: None, 5:None, 6: None}
        SPR_of_table = {1:10, 2: 10, 3: 10, 4: 6, 5:10, 6: 10}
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

    # bot_run42 7:32
    def test_bot_run_scenario3(self):
        """
        On flop1 straight completed but i have nut flush with middle set.

        Other flop board is paired (low card paired) and I have trips.

        The way to code this is that flop1 I believe I should have monster draw;
        And if anything decent on second board -> BET! and get it in.

        Monster DRAW yes, detected on flop1.

        Got to be careful, someone could have overhouse, so I make the distinction
        that if on the board I have monster draw, straight is completed, then
        go crazy since there is high likelihood someone bet with the nut straight.
        Rather than the overhouse.
        But if no straight completed, continue but don't go crazy.
        """
        guy_to_right_bet_size = 2.1
        pot_size = 2.1
        total_pot_including_bets = 6.3
        my_position = 4
        num_list = [13, 13, 12, 9, 7, 2]
        suit_list = ['S', 'H', 'C', 'S', 'H', 'D']
        big_blind = 0.2

        flop1, flop2 = [[14,'H'], [13,'C'], [12,'H']], [[3,'S'], [2,'H'], [2,'S']]
        extra_information = {}
        no_players_to_act_ahead_of_me = 2
        my_SPR = 7
        my_SPR_before_any_betting = 22
        has_it_been_three_bet = False
        player_plaques = {1:'blue', 2: 'blue', 3: 'orange', 4: 'grey', 5:'green', 6: None}
        SPR_of_table = {1:10, 2: 10, 3: 10, 4: 0, 5:10, 6: 22}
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

    # bot_run42 8:32
    def test_bot_run_scenario4(self):
        """
        I have a weak draw, not sure why it is continuing with a CALL when opp bet.

        It is because while rating stronger_draw for
        'flopped_any_wrap_non_dominated_on_rainbow_board_flop1'

        Forgot to check whether the flop is rainbow.

        Now that the check is in place, it is no longer rated stronger draw.
        """
        guy_to_right_bet_size = 6
        pot_size = 6
        total_pot_including_bets = 12
        my_position = 6
        num_list = [14, 13, 12, 11, 6, 4]
        suit_list = ['D', 'H', 'C', 'C', 'D', 'C']
        big_blind = 0.2

        flop1, flop2 = [[9,'S'], [5,'S'], [3,'H']], [[12,'H'], [10,'H'], [3,'D']]
        extra_information = {}
        no_players_to_act_ahead_of_me = 6
        my_SPR = 7
        my_SPR_before_any_betting = 14
        has_it_been_three_bet = False
        player_plaques = {1:'blue', 2: 'blue', 3: 'blue', 4: 'blue', 5:'orange', 6: None}
        SPR_of_table = {1:10, 2: 10, 3: 10, 4: 10, 5:10, 6: 22}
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

    # bot_run42 13:33
    def test_bot_run_scenario5(self):
        """
        COME BACK TO ADD, NOT CRUCIAL BUT NICE TO HAVE
        """
        guy_to_right_bet_size = 6
        pot_size = 6
        total_pot_including_bets = 12
        my_position = 6
        num_list = [14, 13, 12, 11, 6, 4]
        suit_list = ['D', 'H', 'C', 'C', 'D', 'C']
        big_blind = 0.2

        flop1, flop2 = [[9,'S'], [5,'S'], [3,'H']], [[12,'H'], [10,'H'], [3,'D']]
        extra_information = {}
        no_players_to_act_ahead_of_me = 6
        my_SPR = 7
        my_SPR_before_any_betting = 14
        has_it_been_three_bet = False
        player_plaques = {1:'blue', 2: 'blue', 3: 'blue', 4: 'blue', 5:'orange', 6: None}
        SPR_of_table = {1:10, 2: 10, 3: 10, 4: 10, 5:10, 6: 22}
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

    # bot_run42 15:30
    def test_bot_run_scenario6(self):
        """
        I have nut flush but doesn't seem to be detected.

        But even in the logs it says
        hand_ratings_flop2_summary looks like: {'made_hand_wont_change': False,
        'made_hand_unlikely_to_change': False, 'made_nuts_but_likely_to_change': False,
        'made_hand_but_pot_dominated': True, 'monster_draw': False,
        'weak_draw': False, 'strong_draw': False}

        But when I run it here, made_hand_wont_change: True ???

        FIXED - flop1 was [(14, 'C'), (11, 'C'), (3, 'C')]
        And when I look for nut_flush_num and nut_flush_suit it was looking for square
        brackets! Corrected now.
        """
        guy_to_right_bet_size = 0
        pot_size = 1.6
        total_pot_including_bets = 1.6
        my_position = 1
        num_list = [13, 10, 8, 8, 4, 3]
        suit_list = ['C', 'D', 'C', 'D', 'D', 'D']
        big_blind = 0.2

        flop1, flop2 = [[14,'H'], [10,'H'], [7,'S']], [[14,'C'], [11,'C'], [3,'C']]
        extra_information = {}
        no_players_to_act_ahead_of_me = 3
        my_SPR = 60
        my_SPR_before_any_betting = 60
        has_it_been_three_bet = False
        player_plaques = {1:None, 2: None, 3: None, 4: None, 5:None, 6: None}
        SPR_of_table = {1:10, 2: 10, 3: 10, 4: 0, 5:0, 6: 22}
        no_players_in_pot = 4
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

    # bot_run42 19:08
    def test_bot_run_scenario7(self):
        """
        Initially I thought should raise, but when I think about it OOP, I think call is good.
        Especially since top board is draw heavy and I just have nut flush draw on second flop.
        """
        guy_to_right_bet_size = 1.9
        pot_size = 1
        total_pot_including_bets = 3.2
        my_position = 1
        num_list = [14, 13, 13, 10, 3, 3]
        suit_list = ['D', 'C', 'D', 'H', 'S', 'H']
        big_blind = 0.2

        flop1, flop2 = [[10,'C'], [3,'C'], [2,'H']], [[7,'D'], [6,'D'], [2,'S']]
        extra_information = {}
        no_players_to_act_ahead_of_me = 1
        my_SPR = 20
        my_SPR_before_any_betting = 67
        has_it_been_three_bet = False
        player_plaques = {1:'blue', 2: 'orange', 3: 'orange', 4: 'grey', 5:'grey', 6: 'grey'}
        SPR_of_table = {1:20, 2: 20, 3: 10, 4: 0, 5:0, 6: 0}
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

    # bot_run42 21:12
    def test_bot_run_scenario8(self):
        """
        Right, in this scenario the bot is betting, which is great.
        Because it has a set and nut flush draw on flop1 (monster draw)
        I am last to act and on flop2 straight completed.

        however if I change it so that I don't have a flush draw on flop1,
        and just a set, it checks

        Here is what I want to add.
        I have 3 3 in my hand and flop1 is 12, 3, 2
        Flop2 is A 4 2.

        So I am covering two of the 3's and a third one is on the other flop, where I have
        trips. I should 100% bet in this scenario!

        So in code, if I have flopped a set on one board and that set is one of the straight
        completing cards on the other flop, where crucially the straight is CLOSED.
        Then BET from any position.
        """
        guy_to_right_bet_size = 0
        pot_size = 3
        total_pot_including_bets = 3
        my_position = 6
        num_list = [14, 11, 7, 6, 3, 3]
        suit_list = ['C', 'C', 'S', 'C', 'C', 'D']
        big_blind = 0.2

        flop1, flop2 = [[12,'H'], [3,'H'], [2,'C']], [[14,'D'], [4,'S'], [2,'H']]
        extra_information = {}
        no_players_to_act_ahead_of_me = 0
        my_SPR = 17
        my_SPR_before_any_betting = 17
        has_it_been_three_bet = True
        player_plaques = {1:'blue', 2: 'blue', 3: None, 4: 'blue', 5:'blue', 6: None}
        SPR_of_table = {1:20, 2: 20, 3: 20, 4: 20, 5:20, 6: 17}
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

    # bot_run42 29:37
    def test_bot_run_scenario9(self):
        """
        Hand where I have a lot of equity and I am raised OOP.

        It does call a 3-bet, I'm wondering if it should just shove.
        I think it should.

        If I didn't have the wrap on the baord where I have the set, then CALL is fine.
        But I have way too much to just call, and i don't want to lose action if the
        turn card changes things.

        ADDING:
        Here is what to add to get it in:
        - If I have 'top' set, and a wrap on one flop (nut wrap).
        - Other flop I have flush draw + inside straight draw.

        MISCELLANEOUS ADDING:
        - If I have second nut flush draw + inside straight draw in AKQJ10 -> weak draw.
        """
        guy_to_right_bet_size = 3.6
        pot_size = 3.6
        total_pot_including_bets = 21.6
        my_position = 5
        num_list = [12, 11, 10, 9, 8, 8]
        suit_list = ['S', 'H', 'H', 'S', 'S', 'H']
        big_blind = 0.2

        flop1, flop2 = [[14,'S'], [10,'C'], [5,'S']], [[11,'D'], [8,'D'], [2,'H']]
        extra_information = {}
        no_players_to_act_ahead_of_me = 0
        my_SPR = 3.1
        my_SPR_before_any_betting = 20
        has_it_been_three_bet = False
        player_plaques = {1:'grey', 2: 'grey', 3: 'grey', 4: 'grey', 5:'orange', 6: 'orange'}
        SPR_of_table = {1:0, 2: 0, 3: 0, 4: 0, 5:20, 6: 23}
        no_players_in_pot = 2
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
