from analyse_my_hand_on_flop_turn_river.fill_my_hand_on_flop import FillHandOnFlop
from analyse_my_hand_on_flop_turn_river.fill_my_hand_on_turn import FillMyHandOnTurn
from analyse_my_hand_on_flop_turn_river.analyse_my_hand_on_turn import AnalyseTurnDecision

class TestTurnScenarios:

    def set_up_fill_turn_ratings(self, num_list, suit_list, turn1, turn2):
        AMHOT = FillMyHandOnTurn(num_list, suit_list, turn1, turn2)
        my_hand_rating_made_on_board1, my_hand_rating_made_on_board2, \
        my_hand_rating_draw_on_board1, my_hand_rating_draw_on_board2,\
        hand_ratings_board1_summary, hand_ratings_board2_summary = AMHOT.my_hand_ratings_on_both_turns()
        return hand_ratings_board1_summary, hand_ratings_board2_summary, AMHOT

    def analyse_turn(self, guy_to_right_bet_size, pot_size, my_position, num_list, suit_list, big_blind,
                     hand_ratings_turn1_summary, hand_ratings_turn2_summary, AMHOT,
                     extra_information, no_players_to_act_ahead_of_me, my_SPR,
                     my_SPR_before_any_betting, has_it_been_three_bet, player_plaques, SPR_of_table,
                     no_players_in_pot, total_pot_including_bets, am_i_in_position_to_bettor, AMHOF, SPR_of_table_not_including_me):

        ATD = AnalyseTurnDecision(guy_to_right_bet_size,pot_size, my_position, num_list, suit_list, big_blind)
        action_on_turn, check_raise_hand_condition = ATD.analyse_action_on_turn(hand_ratings_turn1_summary, hand_ratings_turn2_summary, extra_information,
                                                                                AMHOF, AMHOT, my_SPR, my_SPR_before_any_betting, no_players_to_act_ahead_of_me,
                                                                                guy_to_right_bet_size, has_it_been_three_bet, no_players_in_pot, am_i_in_position_to_bettor,
                                                                                SPR_of_table_not_including_me)

        return action_on_turn, check_raise_hand_condition

class TestScenarios(TestTurnScenarios):

    # bot_run42, 3:03
    def test_bot_run_scenario1(self):
        """
        I have nut straight on flop IP, and I bet, it is called by one person.

        On turn my nut straight becomes second nut straight.
        It is checked to me - opp has 1.2ish SPR.
        I should get it in... Other board still not completed, but regardless of other flop
        AND the opp checking AND low SPR, 100% get it in.

        Need to be careful actually, because if lots of players in pot 1.2SPR could be a lot.
        I would want to quantify it with a number.

        In this case big_blind is 0.4 and pot 7.2, if pot was <= 15 I would want to run this.
        Actually it's fine, the way it's played if opp can check call and then check again then he deserves
        the money.
        It's the play that tells me he doesn't have straight more than anything.

        SEPARATE ISSUE - V IMP:

        - In the bot run their SPR is 1.2, if I bet pot, which is SPR 1, and they get in 1.2
        I think bot would consider it a guy_to_right_bet_size (I think) or maybe it won't
        because of the detection if 1/3 or 1/4 pot bet then not guy_to_right_bet_size.

        Or actually guy has 1.8 SPR in this scenario; I need to get it in somehow.

        Need a variable that says if my_plaque=orange, and other guy bet is small (calculated
        by pot_size and total_pot_incl_bet, then get it in)
        """
        guy_to_right_bet_size = 10
        pot_size = 7.2
        total_pot_including_bets = 7.2
        my_position = 5
        num_list = [13, 9, 6, 5, 4, 2]
        suit_list = ['H', 'D', 'S', 'H', 'S', 'D']
        big_blind = 0.2

        turn1, turn2 = [[10,'H'], [8,'H'], [7,'S'], [5, 'C']], [[14,'D'], [11,'C'], [7, 'H'], [3,'S']]
        extra_information = {'i_bet_on_flop':True}
        no_players_to_act_ahead_of_me = 0
        my_SPR = 5
        my_SPR_before_any_betting = 5
        has_it_been_three_bet = False
        player_plaques = {1:'grey', 2: 'grey', 3: 'blue', 4: 'grey', 5:None, 6: 'grey'}
        SPR_of_table = {1:0, 2: 0, 3:1.2, 4: 0, 5:5, 6: 0}
        no_players_in_pot = 2
        am_i_in_position_to_bettor = False
        SPR_of_table_not_including_me = {plyr: SPR_of_table[plyr] for plyr in SPR_of_table if plyr != my_position}

        # AMHOF is added just as a filler so things don't break downstream
        AMHOF = FillHandOnFlop(num_list, suit_list, [[8,'H'], [7,'S'], [5, 'C']], [[11,'C'], [7, 'H'], [3,'S']], my_position, extra_information)
        # AMHOF.is_straight_completed_on_flop1 = True

        hand_ratings_board1_summary, hand_ratings_board2_summary, AMHOT = self.set_up_fill_turn_ratings(num_list, suit_list, turn1, turn2)

        action_on_turn, check_raise_hand_condition = self.analyse_turn(guy_to_right_bet_size, pot_size, my_position, num_list, suit_list, big_blind,
                                                                       hand_ratings_board1_summary, hand_ratings_board2_summary, AMHOT,
                                                                       extra_information, no_players_to_act_ahead_of_me, my_SPR,
                                                                       my_SPR_before_any_betting, has_it_been_three_bet, player_plaques,SPR_of_table,
                                                                       no_players_in_pot, total_pot_including_bets, am_i_in_position_to_bettor, AMHOF,
                                                                       SPR_of_table_not_including_me)
        breakpoint()
        assert action_on_turn == 'BET'
        assert not check_raise_hand_condition

    # bot_run42, 16:35
    def test_bot_run_scenario2(self):
        """
        I have nut flush but it's not being detected on flop or turn??
        Of club variety.

        Just like on flop, when I run it here it detects nut flush and bets.

        But in the bot run it doesn't for some reason.

        I see why.
        turn1 looks like [(14, 'H'), (10, 'H'), (7, 'S'), [2, 'D']]
        turn2 looks like [(14, 'C'), [13, 'H'], (11, 'C'), (3, 'C')]
        Look at the last item and the second item in turn1 and turn2 respectively.

        When I change it to this -> it FOLDs.

        It's not exactly because of the above, but it is as well, inside fill_hand_turn
        the function flush_completed_on_turn() uses [] brackets to check the nut flush
        nums and suit.

        Make them all square brackets.

        It's why it's not detecting it on the flop either.
        Because flop1 looks like [(14, 'H'), (10, 'H'), (7, 'S')]
        with the rounded brackets.

        Corrected now. Turn and river cards are added as square brackets, just the
        flop was rounded brackets.
        """
        guy_to_right_bet_size = 1.6
        pot_size = 1.6
        total_pot_including_bets = 3.2
        my_position = 1
        num_list = [13, 10 , 8, 8, 4, 3]
        suit_list = ['C', 'D', 'C', 'D', 'D', 'D']
        big_blind = 0.2

        turn1, turn2 = [(14, 'H'), (10, 'H'), (7, 'S'), [2, 'D']], [(14, 'C'), [13, 'H'], (11, 'C'), (3, 'C')]
        extra_information = {'chcked_on_flop':True}
        no_players_to_act_ahead_of_me = 0
        my_SPR = 60
        my_SPR_before_any_betting = 60
        has_it_been_three_bet = False
        player_plaques = {1:'blue', 2: 'orange', 3: 'grey', 4: 'grey', 5:'grey', 6: 'grey'}
        SPR_of_table = {1:70, 2: 70, 3:0, 4: 0, 5:0, 6: 0}
        no_players_in_pot = 2
        am_i_in_position_to_bettor = False
        SPR_of_table_not_including_me = {plyr: SPR_of_table[plyr] for plyr in SPR_of_table if plyr != my_position}

        # AMHOF is added just as a filler so things don't break downstream
        AMHOF = FillHandOnFlop(num_list, suit_list, [[8,'H'], [7,'S'], [5, 'C']], [[11,'C'], [7, 'H'], [3,'S']], my_position, extra_information)
        # AMHOF.is_straight_completed_on_flop1 = True

        hand_ratings_board1_summary, hand_ratings_board2_summary, AMHOT = self.set_up_fill_turn_ratings(num_list, suit_list, turn1, turn2)

        action_on_turn, check_raise_hand_condition = self.analyse_turn(guy_to_right_bet_size, pot_size, my_position, num_list, suit_list, big_blind,
                                                                       hand_ratings_board1_summary, hand_ratings_board2_summary, AMHOT,
                                                                       extra_information, no_players_to_act_ahead_of_me, my_SPR,
                                                                       my_SPR_before_any_betting, has_it_been_three_bet, player_plaques,SPR_of_table,
                                                                       no_players_in_pot, total_pot_including_bets, am_i_in_position_to_bettor, AMHOF,
                                                                       SPR_of_table_not_including_me)
        breakpoint()
        assert action_on_turn == 'BET'
        assert not check_raise_hand_condition

    # bot_run42, 28:31
    def test_bot_run_scenario3(self):
        """
        This is a continuation of the flop, where I had a set,
        and the set card made the closed straight on the other flop.

        If no flush completed on either flops:
        If I am in position and it is checked to me:
            if board with nut straight non flush completed or board paired
            OR
            nothing completed on board where I had set
            THEN BET.
        If I am OOP:
            If nothing completed on board where I have set
            AND
            If nut straight is still nut straight on turn
            THEN BET.
            (Be stricter OOP)
        """
        guy_to_right_bet_size = 0
        pot_size = 3
        total_pot_including_bets = 3
        my_position = 6
        num_list = [14, 11, 7, 6, 3, 3]
        suit_list = ['C', 'C', 'S', 'C', 'C', 'D']
        big_blind = 0.2

        turn1, turn2 = [[12,'H'],[5, 'S'], [3,'H'], [2,'C']], [[14,'D'], [11, 'D'], [4,'S'], [2,'H']]
        extra_information = {'i_bet_on_flop':True}
        no_players_to_act_ahead_of_me = 0
        my_SPR = 5
        my_SPR_before_any_betting = 5
        has_it_been_three_bet = False
        player_plaques = {1:'grey', 2: 'grey', 3: 'grey', 4: 'blue', 5:'grey', 6: None}
        SPR_of_table = {1:0, 2: 0, 3:0, 4: 5, 5:0, 6: 5}
        no_players_in_pot = 2
        am_i_in_position_to_bettor = False
        SPR_of_table_not_including_me = {plyr: SPR_of_table[plyr] for plyr in SPR_of_table if plyr != my_position}

        # AMHOF is added just as a filler so things don't break downstream
        AMHOF = FillHandOnFlop(num_list, suit_list, [[12,'H'], [3,'H'], [2,'C']], [[14,'D'], [4,'S'], [2,'H']], my_position, extra_information)

        hand_ratings_board1_summary, hand_ratings_board2_summary, AMHOT = self.set_up_fill_turn_ratings(num_list, suit_list, turn1, turn2)

        action_on_turn, check_raise_hand_condition = self.analyse_turn(guy_to_right_bet_size, pot_size, my_position, num_list, suit_list, big_blind,
                                                                       hand_ratings_board1_summary, hand_ratings_board2_summary, AMHOT,
                                                                       extra_information, no_players_to_act_ahead_of_me, my_SPR,
                                                                       my_SPR_before_any_betting, has_it_been_three_bet, player_plaques,SPR_of_table,
                                                                       no_players_in_pot, total_pot_including_bets, am_i_in_position_to_bettor, AMHOF,
                                                                       SPR_of_table_not_including_me)
        breakpoint()
        assert action_on_turn == 'BET'
        assert not check_raise_hand_condition

    # bot_run42, 29:48
    def test_bot_run_scenario4(self):
        """
        Here I have top set one board.

        Other board I have second nut flush draw and inside straight draw to the nut straight.
        Where it was A 10 5, then J hit on the turn to make the straight.

        The important thing here that I need to add, and looking at the code, it is missing.
        If I have top set nothing completed, right at the top, I need to write what
        hands I will shove with!
        THIS ONE IS ONE OF THEM! 100%

        Actually a lot of them are added this one is just special because straight completed on one turn.
        But on that turn I have inside straight draw to the nuts, second nut flush draw and two pair.

        ADDING:
        So I'll rate this as weaker_draw; if I have any flush draw, any two pair and inside straight draw.
        Then this scenario will be BET!

        ALso, I adjusted the top of the function so that if nothing is completed on flop on the other board,
        and SPR <= 1.5 on the turn, then just bet.
        """
        guy_to_right_bet_size = 0
        pot_size = 32.4
        total_pot_including_bets = 32.4
        my_position = 5
        num_list = [12, 11, 10, 9, 8, 8]
        suit_list = ['S', 'H', 'H', 'S', 'S', 'H']
        big_blind = 0.2

        turn1, turn2 = [[14,'S'], [11, 'C'], [10,'C'], [5,'S']], [[11,'D'], [8,'D'], [5, 'H'], [2,'H']]
        extra_information = {'opp_bet_on_flop':True}
        no_players_to_act_ahead_of_me = 1
        my_SPR = 1.3
        my_SPR_before_any_betting = 1.3
        has_it_been_three_bet = False
        player_plaques = {1:'grey', 2: 'grey', 3: 'grey', 4: 'grey', 5:None, 6: None}
        SPR_of_table = {1:0, 2: 0, 3:0, 4: 5, 5:1.3, 6: 2}
        no_players_in_pot = 2
        am_i_in_position_to_bettor = False
        SPR_of_table_not_including_me = {plyr: SPR_of_table[plyr] for plyr in SPR_of_table if plyr != my_position}

        # AMHOF is added just as a filler so things don't break downstream
        AMHOF = FillHandOnFlop(num_list, suit_list, [[14,'S'], [10,'C'], [5,'S']], [[11,'D'], [8,'D'], [2,'H']], my_position, extra_information)

        hand_ratings_board1_summary, hand_ratings_board2_summary, AMHOT = self.set_up_fill_turn_ratings(num_list, suit_list, turn1, turn2)

        action_on_turn, check_raise_hand_condition = self.analyse_turn(guy_to_right_bet_size, pot_size, my_position, num_list, suit_list, big_blind,
                                                                       hand_ratings_board1_summary, hand_ratings_board2_summary, AMHOT,
                                                                       extra_information, no_players_to_act_ahead_of_me, my_SPR,
                                                                       my_SPR_before_any_betting, has_it_been_three_bet, player_plaques,SPR_of_table,
                                                                       no_players_in_pot, total_pot_including_bets, am_i_in_position_to_bettor, AMHOF,
                                                                       SPR_of_table_not_including_me)
        breakpoint()
        assert action_on_turn == 'BET'
        assert not check_raise_hand_condition

    # bot_run42, 38:06
    def test_bot_run_scenario5(self):
        """
        I have nut straight on one turn.

        And other turn I have a set and inside straight draw on a straight completed board.
        Expects bot to go all in.

        But it doesn't it folds at a 3-bet from opp.


        Need to sort out:
        1) SPR of mine and opp when it has been 3-bet doesn't look right in logs
        2) If I have this hand in this scenario, regardless of SPR I should be shoving ALL-IN.

        For 2)
        Adding that if I have set on other flop and inside straight draw -> BET and get it in.

        For 1)
        Sorted the SPR_of_opps; read the function description - I spent quite a bit of time on it.
        """
        guy_to_right_bet_size = 14
        pot_size = 14
        total_pot_including_bets = 98.08
        my_position = 2
        num_list = [13, 12, 10, 8, 8, 3]
        suit_list = ['H', 'H', 'D', 'H', 'D', 'H']
        big_blind = 0.2

        turn1, turn2 = [[12,'S'], [9, 'C'], [8,'S'], [2,'C']], [[11,'S'], [10,'H'], [9, 'D'], [7,'H']]
        extra_information = {'i_bet_on_flop':True}
        no_players_to_act_ahead_of_me = 1
        my_SPR = 20
        my_SPR_before_any_betting = 20
        has_it_been_three_bet = True
        player_plaques = {1:'grey', 2: 'orange', 3: 'orange', 4: 'pink', 5:None, 6: 'grey'}
        SPR_of_table = {1:0, 2: 0, 3: 7.2299999999999995, 4: 1.0057142857142858, 5:0, 6: 0}
        no_players_in_pot = 3
        am_i_in_position_to_bettor = False
        SPR_of_table_not_including_me = {plyr: SPR_of_table[plyr] for plyr in SPR_of_table if plyr != my_position}

        # AMHOF is added just as a filler so things don't break downstream
        AMHOF = FillHandOnFlop(num_list, suit_list, [[12,'S'], [8,'S'], [2,'C']], [ [10,'H'], [9, 'D'], [7,'H']], my_position, extra_information)

        hand_ratings_board1_summary, hand_ratings_board2_summary, AMHOT = self.set_up_fill_turn_ratings(num_list, suit_list, turn1, turn2)

        action_on_turn, check_raise_hand_condition = self.analyse_turn(guy_to_right_bet_size, pot_size, my_position, num_list, suit_list, big_blind,
                                                                       hand_ratings_board1_summary, hand_ratings_board2_summary, AMHOT,
                                                                       extra_information, no_players_to_act_ahead_of_me, my_SPR,
                                                                       my_SPR_before_any_betting, has_it_been_three_bet, player_plaques,SPR_of_table,
                                                                       no_players_in_pot, total_pot_including_bets, am_i_in_position_to_bettor, AMHOF,
                                                                       SPR_of_table_not_including_me)
        breakpoint()
        assert action_on_turn == 'BET'
        assert not check_raise_hand_condition

    #  bot_run42, 35:39
    def test_bot_run_scenario6(self):
        """
        It is an exploit.

        If checked on flop, and no flush completed, on turn flush completed and I have Ace of that suit only, no flush.
        And other board either not completed, or straight completed that was not there on the flop.
        OR
        if straight was there on flop, and I have trips on the straight completed board on the turn.

        If checked to me in any position -> everyone's SPR is >= 2.5; -> BET.
        """
        guy_to_right_bet_size = 0
        pot_size = 4.5
        total_pot_including_bets = 4.5
        my_position = 2
        num_list = [14, 14, 14, 13, 10, 8]
        suit_list = ['S', 'H', 'C', 'C', 'C', 'C']
        big_blind = 0.2

        turn1, turn2 = [[14,'D'], [11, 'H'], [5,'H'], [2,'S']], [[11,'S'], [7,'S'], [4, 'S'], [3,'D']]
        extra_information = {'checked_on_flop':True}
        no_players_to_act_ahead_of_me = 2
        my_SPR = 20
        my_SPR_before_any_betting = 20
        has_it_been_three_bet = False
        player_plaques = {1:'blue', 2: None, 3: None, 4: None, 5:None, 6: None}
        SPR_of_table = {1:3, 2: 20, 3: 0, 4: 4, 5:0, 6: 2.5}
        no_players_in_pot = 4
        am_i_in_position_to_bettor = False
        SPR_of_table_not_including_me = {plyr: SPR_of_table[plyr] for plyr in SPR_of_table if plyr != my_position}

        # AMHOF is added just as a filler so things don't break downstream
        AMHOF = FillHandOnFlop(num_list, suit_list, [[14,'D'], [11, 'H'], [5,'H']], [[7,'S'], [4, 'S'], [3,'D']], my_position, extra_information)

        hand_ratings_board1_summary, hand_ratings_board2_summary, AMHOT = self.set_up_fill_turn_ratings(num_list, suit_list, turn1, turn2)

        action_on_turn, check_raise_hand_condition = self.analyse_turn(guy_to_right_bet_size, pot_size, my_position, num_list, suit_list, big_blind,
                                                                       hand_ratings_board1_summary, hand_ratings_board2_summary, AMHOT,
                                                                       extra_information, no_players_to_act_ahead_of_me, my_SPR,
                                                                       my_SPR_before_any_betting, has_it_been_three_bet, player_plaques,SPR_of_table,
                                                                       no_players_in_pot, total_pot_including_bets, am_i_in_position_to_bettor, AMHOF,
                                                                       SPR_of_table_not_including_me)
        # breakpoint()
        assert action_on_turn == 'BET'
        assert not check_raise_hand_condition