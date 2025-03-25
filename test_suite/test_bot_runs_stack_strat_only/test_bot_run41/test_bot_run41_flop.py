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

    # bot_run41
    #
    def test_bot_run_scenario1(self):
        """
        I am not in this hand, but very important in terms of three betting.

        Someone bet in position 9, and another guy raised all in 22.

        If I was that someone that bet the 9, the 22 should not be considered a 3-bet.

        But also if I had the guy's hand, I shouldn't fold! - so check that here too.
        Yepp, it's betting no matter what and getting it in.

        But that's because it hit the default if < 1 SPR anything decent rated -> GO ALL IN.



        DIFFERENT SCENARIO:
        Another thing, if someone bet before me and I am IP, and everyone has decent SPR, it folds.
        I don't think it should. it has nut straight on rainbow board on one flop.
        But nothing rated on other flop that is not completed.
        On the non-completed flop2, I have overpair, two inside straight draws -> should be rated weak draw.
        But there is a fllush draw on flop2.

        Adding -> separate function for nut straight. Then adding the combination above to it.
        Don't like rating overpair with inside straight draw - seems too weak.
        """
        guy_to_right_bet_size = 10
        pot_size = 3
        total_pot_including_bets = 35.6
        my_position = 5
        num_list = [14, 13, 13, 11, 8, 7]
        suit_list = ['D', 'S', 'C', 'H', 'C', 'H']
        big_blind = 0.4

        flop1, flop2 = [[12,'H'], [10,'C'], [9,'D']], [[12,'S'], [9,'H'], [5,'S']]
        extra_information = {}
        no_players_to_act_ahead_of_me = 0
        my_SPR = 2
        my_SPR_before_any_betting = 20
        has_it_been_three_bet = True
        player_plaques = {1:'grey', 2: 'pink', 3: 'grey', 4: 'grey', 5:'orange', 6: 'grey'}
        SPR_of_table = {1:0, 2: 0, 3: 0, 4: 0, 5:20, 6: 0}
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
        assert action_on_flop == 'CALL'
        assert check_raise_hand_condition

    # bot_run41, 2:41
    def test_bot_run_scenario2(self):
        """
        I am OOP, with trips bottom card paired with 3 or more overcards.
        Other flop I have open ended straight draw on rainbow board with overpair.
        """
        guy_to_right_bet_size = 0
        pot_size = 7
        total_pot_including_bets = 7
        my_position = 4
        num_list = [14, 14, 13, 11, 5, 3]
        suit_list = ['C', 'D', 'S', 'D', 'D', 'S']
        big_blind = 0.4

        flop1, flop2 = [[6,'S'], [5,'C'], [5,'H']], [[12,'H'], [6,'C'], [4,'D']]
        extra_information = {}
        no_players_to_act_ahead_of_me = 2
        my_SPR = 12
        my_SPR_before_any_betting = 12
        has_it_been_three_bet = False
        player_plaques = {1:'blue', 2: 'blue', 3: None, 4: None,  5:None, 6: None}
        SPR_of_table = {1:10, 2: 10, 3: 10, 4: 10, 5:20, 6: 10}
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
        assert check_raise_hand_condition


    # bot_run41, 4:17
    def test_bot_run_scenario3(self):
        """
        Special case, where I have nut flush, but other board paired, and there is a  bet and call behind me.

        If it was heads up, and SPR is high, I would fold.

        But if SPR is say <= 5, which is what it was in this situation, and there is a BET and call ; or at least
        two people who have shown interest in the pot, then I have odds to call and get it in.
        """
        guy_to_right_bet_size = 12
        pot_size = 12
        total_pot_including_bets = 57
        my_position = 6
        num_list = [13, 13, 12, 9, 7, 3]
        suit_list = ['S', 'H', 'H', 'C', 'D', 'S']
        big_blind = 0.4

        flop1, flop2 = [[11,'S'], [9,'S'], [7,'S']], [[14,'S'], [14,'D'], [2,'S']]
        extra_information = {}
        no_players_to_act_ahead_of_me = 1
        my_SPR = 1.8
        my_SPR_before_any_betting = 8
        has_it_been_three_bet = False
        player_plaques = {1:'orange', 2: 'grey', 3: 'grey', 4: 'grey',  5:'pink', 6: None}
        SPR_of_table = {1:3, 2: 0, 3: 0, 4: 0, 5:1.8, 6: 0}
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
        assert action_on_flop == 'CALL'
        assert check_raise_hand_condition

    # bot_run41, 3:24
    def test_bot_run_scenario4(self):
        """
        One thing noticed in this one, but I noticed while playing too.

        SPR of 5 is quite special, because if you bet and there is a call, on the turn you
        will be getting it in with a BET!
        So if you have something quite decent and the highest SPR of you or the highest of the table
        is <= 5, you should BET, even if OOP!

        Especially on the flop, check raising isn't as effective/valuable.

        This hand, if I have top two AK or AQ with nut flush draw on one board, and other board
        not completed AND SPR <= 5 and no one BET -> BET.

        If someone bet and you have nothing on other board, can FOLD as your hand is weak/could be dead.
        """
        guy_to_right_bet_size = 0
        pot_size = 10
        total_pot_including_bets = 10
        my_position = 2
        num_list = [14, 13, 12, 12, 7, 3]
        suit_list = ['C', 'D', 'C', 'D', 'C', 'C']
        big_blind = 0.4

        flop1, flop2 = [[11,'D'], [6,'S'], [5,'S']], [[14,'D'], [13,'H'], [5,'D']]
        extra_information = {}
        no_players_to_act_ahead_of_me = 4
        my_SPR = 9
        my_SPR_before_any_betting = 9
        has_it_been_three_bet = False
        player_plaques = {1:'grey', 2: None, 3: None, 4: None,  5:None, 6: None}
        SPR_of_table = {1:0, 2: 9, 3: 3, 4: 1.3, 5:4.2, 6: 1.9}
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
        assert check_raise_hand_condition

    # bot_run41, 4:14
    def test_bot_run_scenario5(self):
        """
        I have nut flush. But other board paired.
        Highest SPR of opp is <= 5.

        One of them bet, the other raised; likely they both have a hand on the paired board!
        So worth calling.

        Important things that needs to be met for me to call:
        - SPR <= 5 of myself or highest_SPR of others
        - Needs to have been bet and raised/called, i.e. two people showing interest.
        (Though the second condition idk, even if one person showing interest I think a call is worth it,
        then if nothing changes on the turn, then go with it)
        But if two people show interest, then raise and get it in.
        """
        guy_to_right_bet_size = 12
        pot_size = 12
        total_pot_including_bets = 57
        my_position = 6
        num_list = [13, 13, 12, 9, 7, 3]
        suit_list = ['S', 'H', 'H', 'C', 'D', 'S']
        big_blind = 0.4

        flop1, flop2 = [[11,'S'], [9,'S'], [7,'S']], [[14,'S'], [14,'D'], [2,'S']]
        extra_information = {}
        no_players_to_act_ahead_of_me = 0
        my_SPR = 1.8
        my_SPR_before_any_betting = 7.5
        has_it_been_three_bet = False
        player_plaques = {1:'orange', 2: 'grey', 3: 'grey', 4: 'grey',  5:'pink', 6: None}
        SPR_of_table = {1:1.1, 2:0, 3: 0, 4: 0, 5:0, 6: 7.5}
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
        # breakpoint()
        assert action_on_flop == 'BET'
        assert not check_raise_hand_condition

    # bot_run41, 5:40
    def test_bot_run_scenario6(self):
        """

        """
        guy_to_right_bet_size = 0
        pot_size = 4.8
        total_pot_including_bets = 4.8
        my_position = 3
        num_list = [11, 9, 8, 5, 4, 3]
        suit_list = ['D', 'D', 'S', 'S', 'C', 'D']
        big_blind = 0.4

        flop1, flop2 = [[14,'S'], [8,'C'], [2,'D']], [[8,'D'], [8,'H'], [2,'C']]
        extra_information = {}
        no_players_to_act_ahead_of_me = 2
        my_SPR = 22
        my_SPR_before_any_betting = 22
        has_it_been_three_bet = False
        player_plaques = {1:None, 2: 'blue', 3: None, 4: None,  5:None, 6: None}
        SPR_of_table = {1:0, 2:10, 3: 22, 4: 10, 5:0, 6: 18}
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
        # N.B. it says check raise, in the logic of analyse_flop, but in check_raise condition it won't check raise due to low SPR.
        assert action_on_flop == 'BET'
        assert check_raise_hand_condition

    # bot_run41, 7:23
    def test_bot_run_scenario7(self):
        """
        Both flops paired I have nut house on one flop.
        I am last to act, should be betting.

        Hmm strange, the bot does bet, but in game it doesn't.
        I've changed a few things since then so maybe it does bet now.
        """
        guy_to_right_bet_size = 0
        pot_size = 5.6
        total_pot_including_bets = 5.6
        my_position = 6
        num_list = [9, 9, 5, 4, 3, 2]
        suit_list = ['H', 'D', 'H', 'H', 'D', 'C']
        big_blind = 0.4

        flop1, flop2 = [[4,'C'], [2,'S'], [2,'H']], [[14,'S'], [12,'S'], [12,'D']]
        extra_information = {}
        no_players_to_act_ahead_of_me = 0
        my_SPR = 20
        my_SPR_before_any_betting = 20
        has_it_been_three_bet = False
        player_plaques = {1:'blue', 2: 'grey', 3: 'blue', 4: None,  5:'blue', 6: None}
        SPR_of_table = {1:3, 2:0, 3: 20, 4: 0, 5:7, 6: 20}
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
        # N.B. it says check raise, in the logic of analyse_flop, but in check_raise condition it won't check raise due to low SPR.
        assert action_on_flop == 'BET'
        assert check_raise_hand_condition