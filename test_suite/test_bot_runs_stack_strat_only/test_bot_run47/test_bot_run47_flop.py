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

    # bot_run47 07:58
    def test_bot_run_scenario1(self):
        """
        I have nut flush draw and nut wrap (monster draw) one flop.
        Other flop I have open-ended straight draw on non-rainbow board and i don't have flush draw,
        AND two overpairs.

        I should BET and RAISE get it in.
        """
        guy_to_right_bet_size = 2.4
        pot_size = 3.6
        total_pot_including_bets = 8.4
        my_position = 1
        num_list = [14, 14, 12, 12, 10, 2]
        suit_list = ['S', 'D', 'C', 'D', 'H', 'S']
        big_blind = 0.6

        flop1, flop2 = [[13,'D'], [11,'D'], [7,'H']], [[11,'H'], [9,'S'], [3,'H']]
        extra_information = {}
        no_players_to_act_ahead_of_me = 4
        my_SPR = 6.5
        my_SPR_before_any_betting = 18
        has_it_been_three_bet = False
        player_plaques = {1:'blue', 2: 'blue', 3: 'orange', 4: 'green', 5:'grey', 6: 'grey'}
        SPR_of_table = {1:20, 2: 20, 3: 11, 4: 31, 5:0, 6: 0}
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
        assert not check_raise_hand_condition

    # bot_run47 10:39
    def test_bot_run_scenario2(self):
        """
        I have a lot of equity but the bot is checking.

        I have nut wrap AKQJ10 on one flop with second nut flush draw.

        Other board is one-toned flush draw and I have second nut flush draw on that board.
        AND I have backdoor nut wrap.

        ADDING potentially:
        - Backdoor nut wrap with AKQJ10.
        Quite easy to add if I have any 3 of AKQJ10, and there is a 4th on the flop, then I have the backdoor.

        Add code around the board where I have nut wrap and second nut flush draw, then on other board,
        try different combi's.

        I should BET if no one BET, and call even if three bet or more.
        Call if it is just BET. Don't like raising two draws, where one is not nutted.

        ADDING:
        - One toned flush draw flop, I have second nut flush draw and backdoor wrap => weak_draw
        """
        guy_to_right_bet_size = 0
        pot_size = 3
        total_pot_including_bets = 3
        my_position = 4
        num_list = [14, 13, 12, 10, 6, 3]
        suit_list = ['S', 'D', 'H', 'H', 'D', 'D']
        big_blind = 0.6

        flop1, flop2 = [[13,'H'], [11,'H'], [4,'S']], [[11,'D'], [7,'C'], [2,'D']]
        extra_information = {}
        no_players_to_act_ahead_of_me = 2
        my_SPR = 18
        my_SPR_before_any_betting = 18
        has_it_been_three_bet = False
        player_plaques = {1:'blue', 2: 'blue', 3: 'grey', 4: None, 5:None, 6: None}
        SPR_of_table = {1:20, 2: 20, 3: 0, 4: 31, 5:10, 6: 20}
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

    # bot_run47 13:47
    def test_bot_run_scenario3(self):
        """
        I have monster draw on second flop, which looks good.

        On first flop, I have top two pair on one-toned flush draw board, I think I should rate it as weak_draw.

        Nahh it's too weak, only 4 cards on the turn would make me feel good.

        Rather, ADDING:
        - if I am in position and have MONSTER_draw, and ANYTHING weak on other flop - then call a BET.
        Fold to 3-bet.
        """
        guy_to_right_bet_size = 3.6
        pot_size = 3.6
        total_pot_including_bets = 7.2
        my_position = 6
        num_list = [14, 11, 10, 7, 6, 3]
        suit_list = ['S', 'S', 'C', 'S', 'C', 'S']
        big_blind = 0.6

        flop1, flop2 = [[10,'D'], [7,'D'], [4,'C']], [[12,'D'], [9,'S'], [2,'S']]
        extra_information = {}
        no_players_to_act_ahead_of_me = 4
        my_SPR = 18
        my_SPR_before_any_betting = 18
        has_it_been_three_bet = False
        player_plaques = {1:'blue', 2: 'blue', 3: 'blue', 4: 'blue', 5:'orange', 6: None}
        SPR_of_table = {1:20, 2: 20, 3: 20, 4: 31, 5:10, 6: 20}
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
        assert not check_raise_hand_condition

    # bot_run47 42:37
    def test_bot_run_scenario4(self):
        """
        I am folding when I have nut flush on one flop1?

        The other board is paired, but when I look at the logs,
        hand_ratings_flop1_summary looks like: {'made_hand_wont_change': False,
        'made_hand_unlikely_to_change': False, 'made_nuts_but_likely_to_change': False,
        'made_hand_but_pot_dominated': False, 'monster_draw': False, 'weak_draw': False,
        'strong_draw': False}

        It's not detecting that I have nut flush.


        Ahh reminder: I treat nut flush separately if other board is paired - i.e. it is not
        rated as made_hand_wont_to_change.

        So it gets handled in board_Paired_on_flop
        """
        guy_to_right_bet_size = 3.6
        pot_size = 3.6
        total_pot_including_bets = 9.6
        my_position = 4
        num_list = [14, 12, 11, 9, 6, 2]
        suit_list = ['D', 'H', 'C', 'D', 'D', 'C']
        big_blind = 0.6

        flop1, flop2 = [[13, 'D'], [12, 'D'], [2, 'D']], [[11, 'S'], [7, 'S'], [7, 'C']]
        extra_information = {}
        no_players_to_act_ahead_of_me = 2
        my_SPR = 18
        my_SPR_before_any_betting = 5
        has_it_been_three_bet = False
        player_plaques = {1:'blue', 2: 'blue', 3: 'orange', 4: 'green', 5:None, 6: None}
        SPR_of_table = {1:20, 2: 20, 3: 20, 4: 31, 5:10, 6: 20}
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
        assert not check_raise_hand_condition

    # bot_run47 44:00
    def test_bot_run_scenario5(self):
        """
        In this hand I have nut straight with 11 10 9 on the flop, I have 12 13 14 with the nut
        flush draw.
        And on other flop I have second nut flush draw on a straight completed board.

        I want to get it ALL in on the flop.

        How to code:
        - If I have nut straight with nut wrap on one flop with nut flush draw or ANY set.
        (The nut straight with nu wrap is important)
        - On other board, if I have any draw or anything decent -> BET and get it in.

        As things stand now, I think the first flop would be considered monster draw?
        Or not sure actually because I have something made made.

        (R)/ N.B!!!
        AHH I GOT IT!!!
        CAN CODE COMBINATION OF made_hand_unlikely_to_change + monster_draw ;
        this encapsulates perfectly what i have!


        ADDING:
        - If I have flush draw higher than 10 on a straight completed board -> rate weak_draw

        - If monster_draw + made_hand_unlikely_to_change ;
        if anything rated on the other board, or anything weak on other board -> BET and get it in.

        N.B. code this in straight completed function, because that is where this will go,
        since the only way to have both monster draw and made hand unlikely to change is
        via a flopped nut straight.
        """
        guy_to_right_bet_size = 10
        pot_size = 3.6
        total_pot_including_bets = 3.6
        my_position = 3
        num_list = [14, 13, 13, 12, 8, 4]
        suit_list = ['C', 'S', 'C', 'H', 'D', 'S']
        big_blind = 0.6

        flop1, flop2 = [[6, 'S'], [4, 'D'], [2, 'S']], [[11, 'D'], [10, 'C'], [9, 'C']]
        extra_information = {}
        no_players_to_act_ahead_of_me = 3
        my_SPR = 18
        my_SPR_before_any_betting = 18
        has_it_been_three_bet = True
        player_plaques = {1:'blue', 2: 'blue', 3: None, 4: None, 5:None, 6: None}
        SPR_of_table = {1:20, 2: 20, 3: 20, 4: 31, 5:10, 6: 20}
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

    # bot_run47 45:25
    def test_bot_run_scenario6(self):
        """
        Interesting one;

        - One flop I have some straight with nut flush draw.
        Importantly on this straight I have two of the nut straight blockers and other one is
        on the other flop.
        - Other flop I have top set on a straight completed flop.

        Way to code it:
        - I can code it such that if there is a CLOSED made straight, then check that i have two of the
        nut straight cards in my hand from the first item in two_card_straight_completing combis.
        Then the rest should be easy to code according to the above.

        WHY THIS HAND IS VERY STRONG;
        - Because I am drawing to the nuts on both flops.
        I have something made on both flops!!! That could likely be good!

        ADDING:
        - Note that 5 4 3, if I have 3 7 and it considers this an inside striaght draw
        but it is not, it's dominated. So change it and remove this combi!
        I already rate this somewhere else non_nutted_straight_draw_on_straight_ccompleted

        At the moment it rates flop1 as monster, but it is not monster...
        Monster should draw to the NUTS two ways.

        I have simply nullified it if straight is completed;
        I am aware this rules out some combis where it is drawing to the nuts, but
        too often it will mark it wrongly if straight is completed.

        - Adding the above scenario as a special case to get it in!!!


        SEPARATELY:If I have nut flush draw one flop and top set other flop and both flops board completed.
        if it's been BET but not 3-bet, I should defo call!
        Heads up my odds aren't super great, but if more than one person in pot then odds are VERY good.
        Value in seeing turn is there, but NOT getting it in.

        Believe at the moment it will fold to a bet because it will be rated weak_draw for both flops.
        """
        guy_to_right_bet_size = 3.6
        pot_size = 3.6
        total_pot_including_bets = 7.2
        my_position = 2
        num_list = [14, 14, 7, 7, 3, 2]
        suit_list = ['S', 'H', 'S', 'H', 'D', 'D']
        big_blind = 0.6

        flop1, flop2 = [[5, 'H'], [4, 'H'], [3, 'C']], [[7, 'C'], [6, 'D'], [4, 'S']]
        extra_information = {}
        no_players_to_act_ahead_of_me = 4
        my_SPR = 18
        my_SPR_before_any_betting = 9
        has_it_been_three_bet = False
        player_plaques = {1:'orange', 2: None, 3: None, 4: None, 5:None, 6: None}
        SPR_of_table = {1:20, 2: 20, 3: 20, 4: 31, 5:10, 6: 20}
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


    # bot_run47 48:00
    def test_bot_run_scenario7(self):
        """
        I have nut wrap on both flops, one flop is rainbow other is not. I am IN POSITION, which is crucial.
        Checked to me, I should defo BET.

        Right it actually does BET two wrap draws one on rainbow other non-rainbow.

        THe issue is that it wasn't detecting it as nut wrap on flop1, because I added a check that
        said if the distance between first two cards is >=5 only then does it qualify as a nut wrap draw.
        But I changed it so that if distance is >= 4 then only it is. Like in this case.
        """
        guy_to_right_bet_size = 0
        pot_size = 3.6
        total_pot_including_bets = 3.6
        my_position = 5
        num_list = [14, 13, 8, 7, 5, 3]
        suit_list = ['H', 'C', 'H', 'D', 'C', 'C']
        big_blind = 0.6

        flop1, flop2 = [[10, 'S'], [6, 'D'], [4, 'C']], [[13, 'D'], [6, 'H'], [4, 'D']]
        extra_information = {}
        no_players_to_act_ahead_of_me = 1
        my_SPR = 18
        my_SPR_before_any_betting = 18
        has_it_been_three_bet = False
        player_plaques = {1:'blue', 2: 'blue', 3: 'blue', 4: 'blue', 5:None, 6: None}
        SPR_of_table = {1:20, 2: 20, 3: 20, 4: 31, 5:10, 6: 20}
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


    # bot_run47 53:23
    def test_bot_run_scenario8(self):
        """
        I have nut straight on closed board and second nut fush draw one board.

        Other board I have two pair on dry-ish flop, where only connection is straight draw two-gapper.

        ADDING:
        - If top two pair where top card is on the other board as well -> made_hand_but_pot_dominated rate it.

        Note in this case at the end of the hand it is this that won me the other half of the board!

        REMINDER:
        - You want to avoid any situation where you are dominated if you are getting money in.
        One hand that dominated you is nut flush draw on the board I have straight on and if someone has set on other board.

        So better to CALL rather than raise and get it in.
        """
        guy_to_right_bet_size = 10
        pot_size = 2.4
        total_pot_including_bets = 2.4
        my_position = 1
        num_list = [13, 12, 11, 9, 8, 5]
        suit_list = ['H', 'D', 'D', 'C', 'H', 'D']
        big_blind = 0.6

        flop1, flop2 = [[11, 'H'], [10, 'H'], [9, 'S']], [[11, 'C'], [5, 'H'], [2, 'S']]
        extra_information = {}
        no_players_to_act_ahead_of_me = 3
        my_SPR = 20
        my_SPR_before_any_betting = 20
        has_it_been_three_bet = False
        player_plaques = {1:None, 2: 'grey', 3: 'grey', 4: None, 5:None, 6: None}
        SPR_of_table = {1:20, 2: 0, 3: 0, 4: 31, 5:10, 6: 20}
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

    # bot_run47 1:02:44
    def test_bot_run_scenario9(self):
        """

        """
        guy_to_right_bet_size = 0
        pot_size = 3.6
        total_pot_including_bets = 3.6
        my_position = 1
        num_list = [14, 13, 11, 9, 8, 8]
        suit_list = ['C', 'D', 'D', 'S', 'C', 'D']
        big_blind = 0.6

        flop1, flop2 = [[10, 'D'], [9, 'C'], [7, 'C']], [[14, 'D'], [13, 'H'], [6, 'D']]
        extra_information = {}
        no_players_to_act_ahead_of_me = 5
        my_SPR = 25
        my_SPR_before_any_betting = 25
        has_it_been_three_bet = False
        player_plaques = {1:None, 2: None, 3: None, 4: None, 5:None, 6: None}
        SPR_of_table = {1:20, 2: 20, 3: 20, 4: 31, 5:10, 6: 20}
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