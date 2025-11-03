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

    # bot_run46 01:12
    def test_bot_run_scenario1(self):
        """
        COME BACK later, not sure, I think should BET.
        IF straight/wrap draws are similar on both boards makes it stronger I feel, especially if high cards.
        """
        guy_to_right_bet_size = 0
        pot_size = 3.6
        total_pot_including_bets = 3.6
        my_position = 2
        num_list = [13, 12, 11, 11, 11, 10]
        suit_list = ['H', 'C', 'S', 'C', 'D', 'D']
        big_blind = 0.6

        flop1, flop2 = [[14,'H'], [9,'H'], [8,'S']], [[13,'S'], [10,'C'], [6,'C']]
        extra_information = {}
        no_players_to_act_ahead_of_me = 4
        my_SPR = 18
        my_SPR_before_any_betting = 18
        has_it_been_three_bet = False
        player_plaques = {1:'blue', 2: None, 3: None, 4: None, 5:None, 6: None}
        SPR_of_table = {1:20, 2: 20, 3: 11, 4: 31, 5:18, 6: 18}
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

    # bot_run46 01:13
    def test_bot_run_scenario2(self):
        """
        This is an awkward one to code.

        What I have is:
        flop1: nut wrap on flush draw board where I don't have the flush draw
        flop2: Top two pair with strong (third nut flush draw) and open ended-straight draw.

        I think what makes this strong is that all the draws are above 10.
        On the wrap it is 10 J Q, and on the straight draw it is J Q.

        Sub-thought:
        - I initially thought it makes it stronger if the draws are the same on both boards, but in
        fact this makes them weaker!
        What makes it strong is that they are to the nuts and high cards!


        ADDING:
        - one flop I have nut wrap where all cards above 10, on any flop texture.
        - second flop I have top two pair (or set) with nut straight draw and flush draw (any)
        Should BET, both IP and OOP.
        ALSO: if both wrap and straight draw are above 10?
        (the only benefit I can think of is that on the turn there won't be higher straight or wraps draws made)

        What if someone raises? Call if SPR >= 13 both ours and Opps.

        On second thought if it has been 3-bet I would prefer a stronger/more dominating hand, like a set with flush
        draw.
        So only call if it has been bet and not 3-bet.

        My hand is strong, BET if no one BET.


        TODO: N.B. I havent' added that the wrap and straight cards need to be higher than a 10.
        """
        guy_to_right_bet_size = 0
        pot_size = 3.6
        total_pot_including_bets = 3.6
        my_position = 2
        num_list = [13, 12, 11, 11, 11, 10]
        suit_list = ['H', 'C', 'S', 'C', 'D', 'D']
        big_blind = 0.6

        flop1, flop2 = [[14,'H'], [9, 'H'], [8,'S']], [[13,'S'], [10,'C'], [6,'C']]
        extra_information = {}
        no_players_to_act_ahead_of_me = 4
        my_SPR = 18
        my_SPR_before_any_betting = 18
        has_it_been_three_bet = False
        player_plaques = {1:'blue', 2: None, 3: None, 4: None, 5:None, 6: None}
        SPR_of_table = {1:20, 2: 20, 3: 11, 4: 0, 5:18, 6: 18}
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

    # bot_run46 01:13
    def test_bot_run_scenario3(self):
        """
        I have nut straight on closed rainbow board.

        On other board I have non-nutted straight draw on straight completed flop, where there is a flush draw.

        Won't be exactly as the vid because I am in the office and don't want to bring up the screen too much.

        ADDING:
        - This scenario to nut_straight.
        - closed straight caveat when cards are above 10.
        In this case where flop is K Q 9, and I have 11 10, it is closed nut straight, because there is no 15, 14
        higher open-ended straight.
        (Nothing was added - it is already added from a previous bot_run, where if the smallest num in the straight
        completed flop is 9 or higher, than the straight is closed).

        N.B. I will include scenario where I have the flush draw OR backdoor flush draw on second flop.
        I WILL NOT include scenario where it is rainbow, because the idea is that on the turn,
        I have nut + something drawing

        Note that you don't want to go crazy on the flop, because someone could have both straights!
        Unlikely but possible, so proceed with caution.
        """
        guy_to_right_bet_size = 10
        pot_size = 3.6
        total_pot_including_bets = 6.6
        my_position = 5
        num_list = [11, 10, 6, 4, 3, 2]
        suit_list = ['D', 'H', 'H', 'D', 'D', 'S']
        big_blind = 0.6

        flop1, flop2 = [[13,'C'], [12, 'D'], [9,'S']], [[10,'C'], [9,'C'], [8,'H']]
        extra_information = {}
        no_players_to_act_ahead_of_me = 1
        my_SPR = 10
        my_SPR_before_any_betting = 18
        has_it_been_three_bet = False
        player_plaques = {1:'blue', 2: 'blue', 3: 'orange', 4: 'grey', 5:None, 6: None}
        SPR_of_table = {1:20, 2: 20, 3: 11, 4: 0, 5:18, 6: 18}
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
        assert action_on_flop == 'CALL'
        assert not check_raise_hand_condition

    # bot_run46 06:40
    def test_bot_run_scenario4(self):
        """
        Look at flop2, I will be adding backdoor wrap draw.

        On the turn if I have wrap draw with flush draw, it is 12 + 9 = 21 outs; 42% on the turn, very decent.

        ADDING:
        - Top two pair on one toned board - rate it a made_hand_pot_dominated, where top pair is either A or K.
        I was on the fence about adding, but it's more to get the stronger hands to see one more card on the turn.
        But also, this would be good agianst a draw! So rate it.
        I never go crazy with made_hand_but_pot_dominated

        - backdoor_wrap_draw
        """
        guy_to_right_bet_size = 3
        pot_size = 3
        total_pot_including_bets = 6
        my_position = 3
        num_list = [13, 12, 10, 8, 7, 3]
        suit_list = ['H', 'S', 'S', 'S', 'C', 'H']
        big_blind = 0.6

        flop1, flop2 = [[13,'D'], [8, 'C'], [5,'D']], [[14,'H'], [6,'H'], [3,'S']]
        extra_information = {}
        no_players_to_act_ahead_of_me = 2
        my_SPR = 18
        my_SPR_before_any_betting = 18
        has_it_been_three_bet = False
        player_plaques = {1:'orange', 2: 'grey', 3: None, 4: None, 5:None, 6: None}
        SPR_of_table = {1:20, 2: 0, 3: 11, 4: 20, 5:18, 6: 18}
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
        assert action_on_flop == 'CALL'
        assert not check_raise_hand_condition

    # bot_run46 18:09
    def test_bot_run_scenario5(self):
        """
        In this scenario I have nut straight (ON CLOSED STRAIGHT FLOP) with third nut flush draw on one flop.
        Second flop I have third nut flush draw and non-nut_straight draw on straight completed board.

        I should 100% BET. Or Raise if it has been BET before me.
        It is checking at the mo.

        ADDING:
        1) 'One thing I think worth adding is flush draw above 10 high'; as a way to differentiate a decent flush draw.
        At the moment I have nut, second nut and some flush draw, I think something in the middle is missing.

        2) If nut closed straight with flush draw above 10 one flop.
        And on other flop Some straight draw and flush draw above 10.

        Then BET. And call a raise. I don't think should get it in.
        At least see turn. Remember the aim on flop is get have nut made hand on one turn, with some draw on other turn!!!

        ADDED:
        see special case in function flopped_non_nutted_straight_draw_on_straight_completed_flop_gen()
        """
        guy_to_right_bet_size = 0
        pot_size = 3
        total_pot_including_bets = 3
        my_position = 1
        num_list = [12, 10, 10, 8, 6, 2]
        suit_list = ['S', 'S', 'C', 'H', 'C', 'C']
        big_blind = 0.6

        flop1, flop2 = [[9,'S'], [8, 'D'], [6,'S']], [[14,'C'], [13,'C'], [11,'D']]
        extra_information = {}
        no_players_to_act_ahead_of_me = 4
        my_SPR = 22
        my_SPR_before_any_betting = 22
        has_it_been_three_bet = False
        player_plaques = {1:None, 2: None, 3: None, 4: None, 5:None, 6: None}
        SPR_of_table = {1:20, 2: 20, 3: 11, 4: 20, 5:18, 6: 0}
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
        assert action_on_flop == 'CALL'
        assert not check_raise_hand_condition