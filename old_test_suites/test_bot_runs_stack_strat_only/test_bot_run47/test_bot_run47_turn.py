from analyse_my_hand_on_flop_turn_river.fill_my_hand_on_flop import FillHandOnFlop
from analyse_my_hand_on_flop_turn_river.fill_my_hand_on_turn import FillMyHandOnTurn
from analyse_my_hand_on_flop_turn_river.analyse_my_hand_on_turn import AnalyseTurnDecision

class TestTurnScenarios:

    def set_up_fill_turn_ratings(self, num_list, suit_list, turn1, turn2, extra_information, AMHOF):
        AMHOT = FillMyHandOnTurn(num_list, suit_list, turn1, turn2, extra_information, AMHOF)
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

    # bot_run47, 01:13
    def test_bot_run_scenario1(self):
        """
        I have nut straight one turn and other turn, just nut wrap.
        It was bet before me and two callers inbetween, defo should raise it.
        Should raise it in any situation.

        Note that actually all things considered a call is not bad.

        But what makes this a raise after something thinking is that the straight was not there on the flop
        where I hit the straight and it was checked on the flop. So maybe no one has straight.

        Also note that on the board where I have the nut wrap it is rainbow, if it was non-rainbow and I had the wrap + flush draw
        I think that would be rated enough for me to raise.
        Yes it is I checked - even if it is 3-bet I raise all in!
        I have made hand + super strong draw.
        """
        guy_to_right_bet_size = 2.1
        pot_size = 2.1
        total_pot_including_bets = 9.9
        my_position = 4
        num_list = [14, 11, 10, 8, 7, 4]
        suit_list = ['H', 'H', 'D', 'D', 'C', 'H']
        big_blind = 0.6

        turn1, turn2 = [[13,'C'], [6, 'S'], [5,'H'], [3, 'S']], [[13,'H'], [12,'C'], [4, 'D'], [2,'S']]
        extra_information = {'checked_on_flop':True}
        no_players_to_act_ahead_of_me = 2
        my_SPR = 7
        my_SPR_before_any_betting = 18
        has_it_been_three_bet = False
        player_plaques = {1:'orange', 2: 'blue', 3: 'blue', 4: None, 5:None, 6: None}
        SPR_of_table = {1:20, 2: 10, 3:17, 4: 17, 5:10, 6: 12}
        no_players_in_pot = 6
        am_i_in_position_to_bettor = False
        SPR_of_table_not_including_me = {plyr: SPR_of_table[plyr] for plyr in SPR_of_table if plyr != my_position}

        # AMHOF is added just as a filler so things don't break downstream
        AMHOF = FillHandOnFlop(num_list, suit_list, [[13,'C'], [6, 'S'], [5,'H'], [3, 'S']], [[13,'H'], [12,'C'], [4, 'D'], [2,'S']], my_position, extra_information)


        hand_ratings_board1_summary, hand_ratings_board2_summary, AMHOT = self.set_up_fill_turn_ratings(num_list, suit_list, turn1, turn2, extra_information, AMHOF)

        action_on_turn, check_raise_hand_condition = self.analyse_turn(guy_to_right_bet_size, pot_size, my_position, num_list, suit_list, big_blind,
                                                                       hand_ratings_board1_summary, hand_ratings_board2_summary, AMHOT,
                                                                       extra_information, no_players_to_act_ahead_of_me, my_SPR,
                                                                       my_SPR_before_any_betting, has_it_been_three_bet, player_plaques,SPR_of_table,
                                                                       no_players_in_pot, total_pot_including_bets, am_i_in_position_to_bettor, AMHOF,
                                                                       SPR_of_table_not_including_me)
        breakpoint()
        assert action_on_turn == 'BET'
        assert not check_raise_hand_condition

    # bot_run47, 05:35
    def test_bot_run_scenario2(self):
        """
        I have nut flush same one on both turns, and SPR of myself and opps is >= 4.
        Should all at least.
        In this case I also have two pair on straight completed turn - on one of the turns.

        N.B. By making it such that SPR of myself and Opp is >=4, ir guarantees that the pot is not huge.
        """
        guy_to_right_bet_size = 3.6
        pot_size = 3.6
        total_pot_including_bets = 10.8
        my_position = 5
        num_list = [14, 13, 8, 5, 5, 3]
        suit_list = ['D', 'S', 'C', 'S', 'H', 'H']
        big_blind = 0.6

        turn1, turn2 = [[14,'S'], [9, 'H'], [8,'D'], [7, 'S']], [[10,'C'], [9,'S'], [8, 'S'], [7,'D']]
        extra_information = {'checked_on_flop':True}
        no_players_to_act_ahead_of_me = 2
        my_SPR = 5
        my_SPR_before_any_betting = 18
        has_it_been_three_bet = False
        player_plaques = {1:'blue', 2: 'orange', 3: 'grey', 4: 'green', 5:None, 6: None}
        SPR_of_table = {1:20, 2: 10, 3:0, 4: 17, 5:10, 6: 12}
        no_players_in_pot = 5
        am_i_in_position_to_bettor = False
        SPR_of_table_not_including_me = {plyr: SPR_of_table[plyr] for plyr in SPR_of_table if plyr != my_position}

        # AMHOF is added just as a filler so things don't break downstream
        AMHOF = FillHandOnFlop(num_list, suit_list, [[14,'S'], [9, 'H'], [8,'D']], [[9,'S'], [8, 'S'], [7,'D']], my_position, extra_information)


        hand_ratings_board1_summary, hand_ratings_board2_summary, AMHOT = self.set_up_fill_turn_ratings(num_list, suit_list, turn1, turn2, extra_information, AMHOF)

        action_on_turn, check_raise_hand_condition = self.analyse_turn(guy_to_right_bet_size, pot_size, my_position, num_list, suit_list, big_blind,
                                                                       hand_ratings_board1_summary, hand_ratings_board2_summary, AMHOT,
                                                                       extra_information, no_players_to_act_ahead_of_me, my_SPR,
                                                                       my_SPR_before_any_betting, has_it_been_three_bet, player_plaques,SPR_of_table,
                                                                       no_players_in_pot, total_pot_including_bets, am_i_in_position_to_bettor, AMHOF,
                                                                       SPR_of_table_not_including_me)
        breakpoint()
        assert action_on_turn == 'CALL'
        assert not check_raise_hand_condition

    # bot_run47, 09:58
    def test_bot_run_scenario3(self):
        """
        I had top set on the flop one board - quite dry.

        Nothing on the other flop - my hands are all low cards and on other flop cards are high.
        So I literally have nothing.

        On the turn, nothing completes on board where I had top set, except a higher card 10
        is now on the turn, but there is a 10 on the other turn too, so I have 'top' set
        I'm quite sure according to my rankings.

        However, on other board a straight has completed, and I do not have the straight, but
        I have a flush draw! - albeit a weak one.

        I am in position, and it is heads up - I should 100% bet.
        If he raises I know he has the straight, but even then I'm okay, because I have
        flush outs!

        My hand looks weak but the way it is played, my hand is NOT weak, and given I am in
        position I should 100% bet.

        Our SPR is 5 and 6.

        I initially thought I was semi-bluffing, which in a way I am, but also I am betting
        to win the pot here and now, as I am unlikely to be good on the other board where
        straight completed.

        ADDING:
        Ahh, the thing is that it wasn't detecting top set, because before I only considered the
        if the top card blocker was in my hand! - but now I am adding that if it is on the other turn,
        then I will consider myself having top set too!

        Then the bot bets in this scenario.
        """
        guy_to_right_bet_size = 0
        pot_size = 9
        total_pot_including_bets = 9
        my_position = 6
        num_list = [9, 9, 7, 6, 6, 4]
        suit_list = ['S', 'C', 'S', 'C', 'D', 'D']
        big_blind = 0.6

        turn1, turn2 = [[10,'D'], [9, 'H'], [5,'S'], [3, 'C']], [[12,'C'], [11,'C'], [10, 'S'], [3,'D']]
        extra_information = {'i_bet_on_flop':True}
        no_players_to_act_ahead_of_me = 0
        my_SPR = 5
        my_SPR_before_any_betting = 5
        has_it_been_three_bet = False
        player_plaques = {1:'grey', 2: 'blue', 3: 'grey', 4: 'grey', 5:'grey', 6: None}
        SPR_of_table = {1:0, 2: 6, 3:0, 4: 0, 5:0, 6: 5}
        no_players_in_pot = 2
        am_i_in_position_to_bettor = False
        SPR_of_table_not_including_me = {plyr: SPR_of_table[plyr] for plyr in SPR_of_table if plyr != my_position}

        # AMHOF is added just as a filler so things don't break downstream
        AMHOF = FillHandOnFlop(num_list, suit_list, [[9, 'H'], [5,'S'], [3, 'C']], [[12,'C'], [10, 'S'], [3,'D']], my_position, extra_information)


        hand_ratings_board1_summary, hand_ratings_board2_summary, AMHOT = self.set_up_fill_turn_ratings(num_list, suit_list, turn1, turn2, extra_information, AMHOF)

        action_on_turn, check_raise_hand_condition = self.analyse_turn(guy_to_right_bet_size, pot_size, my_position, num_list, suit_list, big_blind,
                                                                       hand_ratings_board1_summary, hand_ratings_board2_summary, AMHOT,
                                                                       extra_information, no_players_to_act_ahead_of_me, my_SPR,
                                                                       my_SPR_before_any_betting, has_it_been_three_bet, player_plaques,SPR_of_table,
                                                                       no_players_in_pot, total_pot_including_bets, am_i_in_position_to_bettor, AMHOF,
                                                                       SPR_of_table_not_including_me)
        breakpoint()
        assert action_on_turn == 'CALL'
        assert not check_raise_hand_condition

    # bot_run47, 11:15
    def test_bot_run_scenario4(self):
        """
        Was checked on flop and I have second nut flush on both boards.
        Someone bet, I should call on turn and river if there is just a bet.
        But if any raises then fold.
        Need to add scenario to river too, if second nut flush hit after checking on flop and calling bet
        on turn. Then call bet on river, as long as it hasn't been 3-bet.
        """
        guy_to_right_bet_size = 3
        pot_size = 3
        total_pot_including_bets = 6
        my_position = 3
        num_list = [14, 13, 12, 10, 6, 3]
        suit_list = ['S', 'D', 'H', 'H', 'D', 'D']
        big_blind = 0.6

        turn1, turn2 = [[13,'H'], [11, 'H'], [6,'H'], [4, 'S']], [[12,'D'], [11,'D'], [7, 'C'], [2,'D']]
        extra_information = {'checked_on_flop':True}
        no_players_to_act_ahead_of_me = 2
        my_SPR = 18
        my_SPR_before_any_betting = 18
        has_it_been_three_bet = False
        player_plaques = {1:'orange', 2: 'grey', 3: 'grey', 4: None, 5:None, 6: None}
        SPR_of_table = {1:10, 2: 0, 3:0, 4: 10, 5:20, 6: 5}
        no_players_in_pot = 4
        am_i_in_position_to_bettor = False
        SPR_of_table_not_including_me = {plyr: SPR_of_table[plyr] for plyr in SPR_of_table if plyr != my_position}

        # AMHOF is added just as a filler so things don't break downstream
        AMHOF = FillHandOnFlop(num_list, suit_list, [[13,'H'], [11, 'H'], [4, 'S']], [[11,'D'], [7, 'C'], [2,'D']], my_position, extra_information)


        hand_ratings_board1_summary, hand_ratings_board2_summary, AMHOT = self.set_up_fill_turn_ratings(num_list, suit_list, turn1, turn2, extra_information, AMHOF)

        action_on_turn, check_raise_hand_condition = self.analyse_turn(guy_to_right_bet_size, pot_size, my_position, num_list, suit_list, big_blind,
                                                                       hand_ratings_board1_summary, hand_ratings_board2_summary, AMHOT,
                                                                       extra_information, no_players_to_act_ahead_of_me, my_SPR,
                                                                       my_SPR_before_any_betting, has_it_been_three_bet, player_plaques,SPR_of_table,
                                                                       no_players_in_pot, total_pot_including_bets, am_i_in_position_to_bettor, AMHOF,
                                                                       SPR_of_table_not_including_me)
        breakpoint()
        assert action_on_turn == 'CALL'
        assert not check_raise_hand_condition

    # bot_run47, 15:15
    def test_bot_run_scenario5(self):
        """
        I had nut straight on the flop, and bet and was called by two players - I am most OOP.
        There are three of us in the pot.
        on the turn, I turned nut house; I should BET again but bot checks!

        ADDING:
        - If I was aggressor on flop, or even if I wasn't, and no nut house on the flop but nut house
        on the turn -> BET!!!
        Actually, if I wasn't aggressor on the flop, if I am OOP then check call.
        But if SPR <= 4 then just BET on turn and get it in on the river.

        Weird it does BET.

        Actually damn, yes in the video I said I intervened only on the river and on the turn the bot was BETTING.
        """
        guy_to_right_bet_size = 0
        pot_size = 14.4
        total_pot_including_bets = 14.4
        my_position = 3
        num_list = [12, 11, 10, 9, 5, 2]
        suit_list = ['S', 'C', 'D', 'S', 'S', 'S']
        big_blind = 0.6

        turn1, turn2 = [[13,'H'], [7, 'H'], [6,'S'], [4, 'S']], [[12,'C'], [12,'D'], [10, 'S'], [8,'H']]
        extra_information = {'i_bet_on_flop':True}
        no_players_to_act_ahead_of_me = 2
        my_SPR = 3.33
        my_SPR_before_any_betting = 3.33
        has_it_been_three_bet = False
        player_plaques = {1:'grey', 2: 'grey', 3: None, 4: 'grey', 5:None, 6: None}
        SPR_of_table = {1:0, 2: 0, 3:3.33, 4: 0, 5:5, 6: 1.3}
        no_players_in_pot = 3
        am_i_in_position_to_bettor = False
        SPR_of_table_not_including_me = {plyr: SPR_of_table[plyr] for plyr in SPR_of_table if plyr != my_position}

        # AMHOF is added just as a filler so things don't break downstream
        AMHOF = FillHandOnFlop(num_list, suit_list, [[13,'H'], [6,'S'], [4, 'S']], [[12,'C'], [10, 'S'], [8,'H']], my_position, extra_information)


        hand_ratings_board1_summary, hand_ratings_board2_summary, AMHOT = self.set_up_fill_turn_ratings(num_list, suit_list, turn1, turn2, extra_information, AMHOF)

        action_on_turn, check_raise_hand_condition = self.analyse_turn(guy_to_right_bet_size, pot_size, my_position, num_list, suit_list, big_blind,
                                                                       hand_ratings_board1_summary, hand_ratings_board2_summary, AMHOT,
                                                                       extra_information, no_players_to_act_ahead_of_me, my_SPR,
                                                                       my_SPR_before_any_betting, has_it_been_three_bet, player_plaques,SPR_of_table,
                                                                       no_players_in_pot, total_pot_including_bets, am_i_in_position_to_bettor, AMHOF,
                                                                       SPR_of_table_not_including_me)
        breakpoint()
        assert action_on_turn == 'CALL'
        assert not check_raise_hand_condition

    # bot_run47, 46:09
    def test_bot_run_scenario6(self):
        """
        Follow on scenario from the flop, where I was aggressor.

        Hard one to code as a lot going on, so I'll just code the scenario exactly as it is,
        hard to generalise is what I mean.

        On turn1, on flop1 I had nut flush draw some straight on turn.
        On turn2, on flop2 I had top set on straight made board.

        Left unchanged, it was check folding, which is not good, especially given SPR!

        ADDING:
        - I would call ANY BET.
        - If SPR <= 1 between me and opp and I was aggressor on turn, I would GET IT IN!

        If I have top set on one turn, and other turn some straight with nut flush draw.
        And I was aggressor on flop, crucially.
        """
        guy_to_right_bet_size = 0
        pot_size = 46.8
        total_pot_including_bets = 87.09
        my_position = 2
        num_list = [14, 14, 7, 7, 3, 2]
        suit_list = ['S', 'H', 'S', 'H', 'D', 'D']
        big_blind = 0.6

        turn1, turn2 = [[12, 'C'], [5, 'H'], [4, 'H'], [3, 'C']], [[14, 'D'], [7, 'C'], [6, 'D'], [4, 'S']]
        extra_information = {'i_bet_on_flop':True}
        no_players_to_act_ahead_of_me = 3
        my_SPR = 0.5
        my_SPR_before_any_betting = 0.9
        has_it_been_three_bet = False
        player_plaques = {1:'blue', 2: None, 3: 'grey', 4: 'grey', 5:None, 6: 'grey'}
        SPR_of_table = {1:1.01, 2: 0.9, 3:0, 4: 0, 5:0.2, 6: 0}
        no_players_in_pot = 3
        am_i_in_position_to_bettor = False
        SPR_of_table_not_including_me = {plyr: SPR_of_table[plyr] for plyr in SPR_of_table if plyr != my_position}

        # AMHOF is added just as a filler so things don't break downstream
        AMHOF = FillHandOnFlop(num_list, suit_list, [[5, 'H'], [4, 'H'], [3, 'C']], [[7, 'C'], [6, 'D'], [4, 'S']], my_position, extra_information)


        hand_ratings_board1_summary, hand_ratings_board2_summary, AMHOT = self.set_up_fill_turn_ratings(num_list, suit_list, turn1, turn2, extra_information, AMHOF)

        action_on_turn, check_raise_hand_condition = self.analyse_turn(guy_to_right_bet_size, pot_size, my_position, num_list, suit_list, big_blind,
                                                                       hand_ratings_board1_summary, hand_ratings_board2_summary, AMHOT,
                                                                       extra_information, no_players_to_act_ahead_of_me, my_SPR,
                                                                       my_SPR_before_any_betting, has_it_been_three_bet, player_plaques,SPR_of_table,
                                                                       no_players_in_pot, total_pot_including_bets, am_i_in_position_to_bettor, AMHOF,
                                                                       SPR_of_table_not_including_me)
        breakpoint()
        assert action_on_turn == 'BET'
        assert not check_raise_hand_condition


    # bot_run47, 49:03
    def test_bot_run_scenario7(self):
        """
        Follow on scenrio from the flop.

        I hit the nut straight on one board, but it is an open straight.

        Other board I have nut flush drawm nothing is completed, but I also have a wrap.
        N.B. second turn is K Q 6 4; and I have 8 7 5; it is definitely a nut wrap draw.

        But I think in my calculation it is not because there is a 14, 11, 10 that makes the nut wrap.
        But I WILL ADD THAT IF THE SECOND AND THIRD CARDS are far enough, then the other wrap is also nut wrap!

        I think that's why it isn't raising in this scenairo, when I expect it to.

        Ohh bot alreay calculates other nut wrap!!! Nice

        ADDING:
        - Actually it detects nut wrap and nut flush draw, I just didn't rate this!
        Yepp after adding the above to stronger_draw, it gets it in as expected!
        """
        guy_to_right_bet_size = 0
        pot_size = 3.6
        total_pot_including_bets = 3.6
        my_position = 5
        num_list = [14, 13, 8, 7, 5, 3]
        suit_list = ['H', 'C', 'H', 'D', 'C', 'C']
        big_blind = 0.6

        turn1, turn2 = [[10, 'S'],[9, 'H'], [6, 'D'], [4, 'C']], [[13, 'D'], [12, 'H'], [6, 'H'], [4, 'D']]
        extra_information = {'checked_on_flop':True}
        no_players_to_act_ahead_of_me = 4
        my_SPR = 18
        my_SPR_before_any_betting = 18
        has_it_been_three_bet = False
        player_plaques = {1:'blue', 2: 'blue', 3: 'grey', 4: 'orange', 5:None, 6: None}
        SPR_of_table = {1:20, 2: 20, 3:20, 4: 0, 5:20, 6: 20}
        no_players_in_pot = 6
        am_i_in_position_to_bettor = False
        SPR_of_table_not_including_me = {plyr: SPR_of_table[plyr] for plyr in SPR_of_table if plyr != my_position}

        # AMHOF is added just as a filler so things don't break downstream
        AMHOF = FillHandOnFlop(num_list, suit_list, [[10, 'S'], [6, 'D'], [4, 'C']], [[13, 'D'], [6, 'H'], [4, 'D']], my_position, extra_information)


        hand_ratings_board1_summary, hand_ratings_board2_summary, AMHOT = self.set_up_fill_turn_ratings(num_list, suit_list, turn1, turn2, extra_information, AMHOF)

        action_on_turn, check_raise_hand_condition = self.analyse_turn(guy_to_right_bet_size, pot_size, my_position, num_list, suit_list, big_blind,
                                                                       hand_ratings_board1_summary, hand_ratings_board2_summary, AMHOT,
                                                                       extra_information, no_players_to_act_ahead_of_me, my_SPR,
                                                                       my_SPR_before_any_betting, has_it_been_three_bet, player_plaques,SPR_of_table,
                                                                       no_players_in_pot, total_pot_including_bets, am_i_in_position_to_bettor, AMHOF,
                                                                       SPR_of_table_not_including_me)
        breakpoint()
        assert action_on_turn == 'BET'
        assert not check_raise_hand_condition

    # bot_run47, 1:00:56
    def test_bot_run_scenario8(self):
        """
        Here I had nut straight closed flop1 with some flush re-draw (J flush draw).
        And open ended straight draw on flop2.
        I bet and two callers.

        On turn1 the flush came in.
        And on turn2 I hit nut straight closed.

        I BET and everyone folded - but need to make sure that th ebot is betting too.

        It is calling at the moment, but adding BET.

        Way to code it is if I am bettor on the flop, and on the turn.
        If I have 10 higher or higher flush made and made straight closed on other board -> BET.
        (Unsure if I should add if I am in position, because someone could have nut flush).
        I think BETTING is fine, and call off a 3-bet? - since I have nut straight on other turn,
        and could be beating a similar straight without the flush draw on other turn!
        """
        guy_to_right_bet_size = 0
        pot_size = 14.4
        total_pot_including_bets = 14.4
        my_position = 4
        num_list = [11, 8, 8, 5, 4, 3]
        suit_list = ['D', 'S', 'D', 'S', 'D', 'C']
        big_blind = 0.6

        turn1, turn2 = [[14, 'D'],[9, 'D'],  [5, 'D'], [2, 'H']], [[13, 'C'],[6, 'H'],  [3, 'S'], [2, 'D']]
        extra_information = {'i_bet_on_flop':True}
        no_players_to_act_ahead_of_me = 1
        my_SPR = 3.5
        my_SPR_before_any_betting = 3.5
        has_it_been_three_bet = False
        player_plaques = {1:'grey', 2: 'grey', 3: 'blue', 4: 'grey', 5:None, 6: 'grey'}
        SPR_of_table = {1:0, 2: 0, 3:20, 4: 0, 5:20, 6: 0}
        no_players_in_pot = 3
        am_i_in_position_to_bettor = False
        SPR_of_table_not_including_me = {plyr: SPR_of_table[plyr] for plyr in SPR_of_table if plyr != my_position}

        # AMHOF is added just as a filler so things don't break downstream
        AMHOF = FillHandOnFlop(num_list, suit_list, [[14, 'D'], [5, 'D'], [2, 'H']], [[13, 'C'], [3, 'S'], [2, 'D']], my_position, extra_information)


        hand_ratings_board1_summary, hand_ratings_board2_summary, AMHOT = self.set_up_fill_turn_ratings(num_list, suit_list, turn1, turn2, extra_information, AMHOF)

        action_on_turn, check_raise_hand_condition = self.analyse_turn(guy_to_right_bet_size, pot_size, my_position, num_list, suit_list, big_blind,
                                                                       hand_ratings_board1_summary, hand_ratings_board2_summary, AMHOT,
                                                                       extra_information, no_players_to_act_ahead_of_me, my_SPR,
                                                                       my_SPR_before_any_betting, has_it_been_three_bet, player_plaques,SPR_of_table,
                                                                       no_players_in_pot, total_pot_including_bets, am_i_in_position_to_bettor, AMHOF,
                                                                       SPR_of_table_not_including_me)
        breakpoint()
        assert action_on_turn == 'BET'
        assert not check_raise_hand_condition

    # bot_run47, 1:10:07
    def test_bot_run_scenario9(self):
        """
        Tricky one to code, on the turn;
        -> if highest SPR <= 2.5 between opp and myself
        -> If I was aggressor on flop
        -> (I was going to say <= 3 players, but actually if SPR is 2.5; it's low enough such that my equity is enough
        to keep going regardless)

        On the turn I have:
        -> One turn Hit some straight which wasn't there on the flop, with flush draw above ten
        -> Other turn Set plus flush draw on straight complete or not turn; if complete make it non-obvious str8 completed


        Separate scenario;
        -> NOT SURE YET, but think, if say SPR was 10 between both myself and opp, would I call?
        """
        guy_to_right_bet_size = 0
        pot_size = 14.4
        total_pot_including_bets = 14.4
        my_position = 4
        num_list = [11, 8, 8, 5, 4, 3]
        suit_list = ['D', 'S', 'D', 'S', 'D', 'C']
        big_blind = 0.6

        turn1, turn2 = [[14, 'D'], [9, 'D'], [5, 'D'], [2, 'H']], [[13, 'C'],[6, 'H'],  [3, 'S'], [2, 'D']]
        extra_information = {'i_bet_on_flop':True}
        no_players_to_act_ahead_of_me = 1
        my_SPR = 3.5
        my_SPR_before_any_betting = 3.5
        has_it_been_three_bet = False
        player_plaques = {1:'grey', 2: 'grey', 3: 'blue', 4: 'grey', 5:None, 6: 'grey'}
        SPR_of_table = {1:0, 2: 0, 3:20, 4: 0, 5:20, 6: 0}
        no_players_in_pot = 3
        am_i_in_position_to_bettor = False
        SPR_of_table_not_including_me = {plyr: SPR_of_table[plyr] for plyr in SPR_of_table if plyr != my_position}

        # AMHOF is added just as a filler so things don't break downstream
        AMHOF = FillHandOnFlop(num_list, suit_list, [[14, 'D'], [5, 'D'], [2, 'H']], [[13, 'C'], [3, 'S'], [2, 'D']], my_position, extra_information)


        hand_ratings_board1_summary, hand_ratings_board2_summary, AMHOT = self.set_up_fill_turn_ratings(num_list, suit_list, turn1, turn2, extra_information, AMHOF)

        action_on_turn, check_raise_hand_condition = self.analyse_turn(guy_to_right_bet_size, pot_size, my_position, num_list, suit_list, big_blind,
                                                                       hand_ratings_board1_summary, hand_ratings_board2_summary, AMHOT,
                                                                       extra_information, no_players_to_act_ahead_of_me, my_SPR,
                                                                       my_SPR_before_any_betting, has_it_been_three_bet, player_plaques,SPR_of_table,
                                                                       no_players_in_pot, total_pot_including_bets, am_i_in_position_to_bettor, AMHOF,
                                                                       SPR_of_table_not_including_me)
        breakpoint()
        assert action_on_turn == 'BET'
        assert not check_raise_hand_condition

    # bot_run47, 1:13:21
    def test_bot_run_scenario10(self):
        """
        I was aggressor on flop IP.

        I had nut flush draw on one flop, and not too much on other, on other flop the flush completed,
        it was checked to me on the turn, I SHOULD BET if SPR >= 2.5.

        """
        guy_to_right_bet_size = 0
        pot_size = 6.3
        total_pot_including_bets = 6.3
        my_position = 5
        num_list = [13, 10, 9, 7, 6, 4]
        suit_list = ['S', 'C', 'S', 'H', 'C', 'S']
        big_blind = 0.6

        turn1, turn2 = [[14, 'S'], [6, 'S'], [4, 'C'], [3, 'C']], [[13, 'D'], [11, 'H'], [10, 'H'], [6, 'H']]
        extra_information = {'i_bet_on_flop':True}
        no_players_to_act_ahead_of_me = 0
        my_SPR = 6
        my_SPR_before_any_betting = 6
        has_it_been_three_bet = False
        player_plaques = {1:'grey', 2: 'grey', 3: 'grey', 4: 'blue', 5:None, 6: 'grey'}
        SPR_of_table = {1:0, 2: 0, 3:2.6, 4: 0, 5:6, 6: 0}
        no_players_in_pot = 2
        am_i_in_position_to_bettor = False
        SPR_of_table_not_including_me = {plyr: SPR_of_table[plyr] for plyr in SPR_of_table if plyr != my_position}

        # AMHOF is added just as a filler so things don't break downstream
        AMHOF = FillHandOnFlop(num_list, suit_list, [[14, 'S'], [6, 'S'], [3, 'C']], [[13, 'D'], [11, 'H'], [6, 'H']], my_position, extra_information)


        hand_ratings_board1_summary, hand_ratings_board2_summary, AMHOT = self.set_up_fill_turn_ratings(num_list, suit_list, turn1, turn2, extra_information, AMHOF)

        action_on_turn, check_raise_hand_condition = self.analyse_turn(guy_to_right_bet_size, pot_size, my_position, num_list, suit_list, big_blind,
                                                                       hand_ratings_board1_summary, hand_ratings_board2_summary, AMHOT,
                                                                       extra_information, no_players_to_act_ahead_of_me, my_SPR,
                                                                       my_SPR_before_any_betting, has_it_been_three_bet, player_plaques,SPR_of_table,
                                                                       no_players_in_pot, total_pot_including_bets, am_i_in_position_to_bettor, AMHOF,
                                                                       SPR_of_table_not_including_me)
        breakpoint()
        assert action_on_turn == 'BET'
        assert not check_raise_hand_condition

    # bot_run47, 1:21:26
    def test_bot_run_scenario11(self):
        """

        """
        guy_to_right_bet_size = 0
        pot_size = 4.5
        total_pot_including_bets = 4.5
        my_position = 1
        num_list = [12, 10, 9, 8, 4, 3]
        suit_list = ['D', 'C', 'S', 'S', 'C', 'D']
        big_blind = 0.6

        turn1, turn2 = [[12, 'S'], [10, 'D'], [7, 'C'], [2, 'D']], [[12, 'H'], [12, 'C'], [7, 'H'], [4, 'H']]
        extra_information = {'checked_on_flop':True}
        no_players_to_act_ahead_of_me = 2
        my_SPR = 18
        my_SPR_before_any_betting = 18
        has_it_been_three_bet = False
        player_plaques = {1:None, 2: None, 3: 'grey', 4: None, 5:'grey', 6: 'grey'}
        SPR_of_table = {1:18, 2: 4, 3:0, 4: 5, 5:6, 6: 0}
        no_players_in_pot = 3
        am_i_in_position_to_bettor = False
        SPR_of_table_not_including_me = {plyr: SPR_of_table[plyr] for plyr in SPR_of_table if plyr != my_position}

        # AMHOF is added just as a filler so things don't break downstream
        AMHOF = FillHandOnFlop(num_list, suit_list, [[12, 'S'], [10, 'D'], [2, 'D']], [[12, 'H'], [7, 'H'], [4, 'H']], my_position, extra_information)


        hand_ratings_board1_summary, hand_ratings_board2_summary, AMHOT = self.set_up_fill_turn_ratings(num_list, suit_list, turn1, turn2, extra_information, AMHOF)

        action_on_turn, check_raise_hand_condition = self.analyse_turn(guy_to_right_bet_size, pot_size, my_position, num_list, suit_list, big_blind,
                                                                       hand_ratings_board1_summary, hand_ratings_board2_summary, AMHOT,
                                                                       extra_information, no_players_to_act_ahead_of_me, my_SPR,
                                                                       my_SPR_before_any_betting, has_it_been_three_bet, player_plaques,SPR_of_table,
                                                                       no_players_in_pot, total_pot_including_bets, am_i_in_position_to_bettor, AMHOF,
                                                                       SPR_of_table_not_including_me)
        breakpoint()
        assert action_on_turn == 'BET'
        assert not check_raise_hand_condition

    # bot_run47, 1:26:01
    def test_bot_run_scenario12(self):
        """
        I bet on flop with top set nothing complete.
        On turn nothing changed on that flop, and it is quite dry even - no flush draw.
        Other turn is also not complete.
        But I CHECK??

        """
        guy_to_right_bet_size = 0
        pot_size = 16.8
        total_pot_including_bets = 16.8
        my_position = 3
        num_list = [14, 14, 12, 9, 3, 2]
        suit_list = ['H', 'C', 'D', 'H', 'S', 'D']
        big_blind = 0.6

        turn1, turn2 = [[14, 'D'], [10, 'C'], [7, 'H'], [4, 'S']], [[12, 'S'], [7, 'C'], [4, 'D'], [2, 'H']]
        extra_information = {'i_bet_on_flop':True}
        no_players_to_act_ahead_of_me = 3
        my_SPR = 3
        my_SPR_before_any_betting = 3
        has_it_been_three_bet = False
        player_plaques = {1:'grey', 2: 'grey', 3: None, 4: None, 5:None, 6: 'grey'}
        SPR_of_table = {1:0, 2: 0, 3:3, 4: 0.8, 5:6, 6: 0}
        no_players_in_pot = 3
        am_i_in_position_to_bettor = False
        SPR_of_table_not_including_me = {plyr: SPR_of_table[plyr] for plyr in SPR_of_table if plyr != my_position}

        # AMHOF is added just as a filler so things don't break downstream
        AMHOF = FillHandOnFlop(num_list, suit_list, [[14, 'D'], [10, 'C'], [7, 'H']], [[12, 'S'], [4, 'D'], [2, 'H']], my_position, extra_information)


        hand_ratings_board1_summary, hand_ratings_board2_summary, AMHOT = self.set_up_fill_turn_ratings(num_list, suit_list, turn1, turn2, extra_information, AMHOF)

        action_on_turn, check_raise_hand_condition = self.analyse_turn(guy_to_right_bet_size, pot_size, my_position, num_list, suit_list, big_blind,
                                                                       hand_ratings_board1_summary, hand_ratings_board2_summary, AMHOT,
                                                                       extra_information, no_players_to_act_ahead_of_me, my_SPR,
                                                                       my_SPR_before_any_betting, has_it_been_three_bet, player_plaques,SPR_of_table,
                                                                       no_players_in_pot, total_pot_including_bets, am_i_in_position_to_bettor, AMHOF,
                                                                       SPR_of_table_not_including_me)
        breakpoint()
        assert action_on_turn == 'BET'
        assert not check_raise_hand_condition