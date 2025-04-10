from analyse_my_hand_on_flop_turn_river.fill_my_hand_on_flop import FillHandOnFlop
from analyse_my_hand_on_flop_turn_river.fill_my_hand_on_turn import FillMyHandOnTurn
from analyse_my_hand_on_flop_turn_river.analyse_my_hand_on_turn import AnalyseTurnDecision

class TestTurnScenarios:

    def set_up_fill_turn_ratings(self, num_list, suit_list, turn1, turn2, extra_information):
        AMHOT = FillMyHandOnTurn(num_list, suit_list, turn1, turn2, extra_information)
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


        hand_ratings_board1_summary, hand_ratings_board2_summary, AMHOT = self.set_up_fill_turn_ratings(num_list, suit_list, turn1, turn2, extra_information)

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


        hand_ratings_board1_summary, hand_ratings_board2_summary, AMHOT = self.set_up_fill_turn_ratings(num_list, suit_list, turn1, turn2, extra_information)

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


        hand_ratings_board1_summary, hand_ratings_board2_summary, AMHOT = self.set_up_fill_turn_ratings(num_list, suit_list, turn1, turn2, extra_information)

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


        hand_ratings_board1_summary, hand_ratings_board2_summary, AMHOT = self.set_up_fill_turn_ratings(num_list, suit_list, turn1, turn2, extra_information)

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


        hand_ratings_board1_summary, hand_ratings_board2_summary, AMHOT = self.set_up_fill_turn_ratings(num_list, suit_list, turn1, turn2, extra_information)

        action_on_turn, check_raise_hand_condition = self.analyse_turn(guy_to_right_bet_size, pot_size, my_position, num_list, suit_list, big_blind,
                                                                       hand_ratings_board1_summary, hand_ratings_board2_summary, AMHOT,
                                                                       extra_information, no_players_to_act_ahead_of_me, my_SPR,
                                                                       my_SPR_before_any_betting, has_it_been_three_bet, player_plaques,SPR_of_table,
                                                                       no_players_in_pot, total_pot_including_bets, am_i_in_position_to_bettor, AMHOF,
                                                                       SPR_of_table_not_including_me)
        breakpoint()
        assert action_on_turn == 'CALL'
        assert not check_raise_hand_condition