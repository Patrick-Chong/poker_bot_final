from analyse_my_hand_on_flop_turn_river.fill_my_hand_on_flop import FillHandOnFlop
from analyse_my_hand_on_flop_turn_river.fill_my_hand_on_turn import FillMyHandOnTurn
from analyse_my_hand_on_flop_turn_river.fill_my_hand_on_river import (FillMyHandOnRiver)
from analyse_my_hand_on_flop_turn_river.analyse_my_hand_on_river import AnalyseRiverDecision


class TestFlopScenarios:

    def set_up_fill_river_ratings(self, num_list, suit_list, river1, river2, my_position, extra_information):
        AMHOR = FillMyHandOnRiver(num_list, suit_list, river1, river2)
        (hand_ratings_river1, hand_ratings_river2, hand_ratings_river1_summary,
         hand_ratings_river2_summary) = AMHOR.my_hand_ratings_on_both_rivers()
        return hand_ratings_river1, hand_ratings_river2, hand_ratings_river1_summary, hand_ratings_river2_summary

    def analyse_river(self, guy_to_right_bet_size, pot_size, my_position, num_list, suit_list, big_blind,
                      hand_ratings_river1, hand_ratings_river2, hand_ratings_river1_summary, hand_ratings_river2_summary,
                      extra_information, no_players_to_act_ahead_of_me, my_SPR,
                      my_SPR_before_any_betting, has_it_been_three_bet, player_plaques, SPR_of_table,
                      no_players_in_pot, total_pot_including_bets, river1, river2, fold_tracker,
                      flop1, flop2, turn1, turn2, SPR_of_table_not_including_me):
        # below are not relevant to what I am testing, so 'mock' them out
        AMHOF = FillHandOnFlop(num_list, suit_list, flop1, flop2, my_position, extra_information)
        AMHOT = FillMyHandOnTurn(num_list, suit_list, turn1, turn2, extra_information, AMHOF)
        AMHOR = FillMyHandOnRiver(num_list, suit_list, river1, river2)
        AFD = AnalyseRiverDecision(guy_to_right_bet_size, pot_size, num_list, suit_list, river1, river2, AMHOF, AMHOT, AMHOR)
        action_on_flop, check_raise_hand_condition = AFD.analyse_my_hand_against_river(fold_tracker, my_position, guy_to_right_bet_size, extra_information,
                                                                                       AMHOF, AMHOT, AMHOR, no_players_to_act_ahead_of_me,
                                                                                       hand_ratings_river1, hand_ratings_river2,
                                                                                       hand_ratings_river1_summary, hand_ratings_river2_summary,
                                                                                       has_it_been_three_bet, no_players_in_pot,
                                                                                       my_SPR, my_SPR_before_any_betting, SPR_of_table_not_including_me)

        return action_on_flop, check_raise_hand_condition


class TestScenarios(TestFlopScenarios):

    # bot_run42 15:44
    def test_bot_run_scenario1(self):
        """
        Continuation from turn where I had the nut house and BET and was called by two players, on the river if
        nothing changes on that board -> BET regardless of other river.

        99% I am good on one of the rivers with the nut house otherwise opp would have raised on the turn.

        If SPR <= 1.5 and I have nut house on one flop, just BET and get it in regardless of anything.

        Okay I did have something coded already; if SPR <= 1 and shared_nuts, which is what nut house would be rated as
        then it just BETs and gets it in; I am changing it to SPR <= 1.5
        """
        guy_to_right_bet_size = 0
        pot_size = 14.4
        total_pot_including_bets = 14.4
        my_position = 3
        num_list = [12, 11, 10, 9, 5, 2]
        suit_list = ['S', 'C', 'D', 'S', 'S', 'S']
        big_blind = 0.6
        fold_tracker = {1:True, 2: True, 3: False, 4: True, 5:False, 6: False}

        flop1, flop2 = [[13,'H'], [6,'S'], [4, 'S']], [[12,'C'], [10, 'S'], [8,'H']]
        turn1, turn2 = [[13,'H'], [7, 'H'], [6,'S'], [4, 'S']], [[12,'C'], [12,'D'], [10, 'S'], [8,'H']]
        river1, river2 = [[13,'H'], [9, 'H'], [7, 'H'], [6,'S'], [4, 'S']], [[12,'C'], [12,'D'], [10, 'S'], [8,'H'], [5, 'H']]
        extra_information = {'i_bet_on_turn':True}
        no_players_to_act_ahead_of_me = 2
        my_SPR = 0.7
        my_SPR_before_any_betting = 0.7
        has_it_been_three_bet = False
        player_plaques = {1:'grey', 2: 'grey', 3: None, 4: 'grey', 5:None, 6: None}
        SPR_of_table = {1:0, 2: 0, 3: 0.7, 4: 0, 5:0.97, 6: 0.01}
        no_players_in_pot = 3
        SPR_of_table_not_including_me = {plyr: SPR_of_table[plyr] for plyr in SPR_of_table if plyr != my_position}

        hand_ratings_river1, hand_ratings_river2, hand_ratings_river1_summary, hand_ratings_river2_summary = self.set_up_fill_river_ratings(num_list, suit_list, river1, river2, my_position, extra_information)

        action_on_river, check_raise_hand_condition = self.analyse_river(guy_to_right_bet_size, pot_size, my_position, num_list, suit_list, big_blind,
                                                                         hand_ratings_river1, hand_ratings_river2, hand_ratings_river1_summary, hand_ratings_river2_summary,
                                                                         extra_information, no_players_to_act_ahead_of_me, my_SPR,
                                                                         my_SPR_before_any_betting, has_it_been_three_bet, player_plaques,SPR_of_table,
                                                                         no_players_in_pot, total_pot_including_bets, river1, river2, fold_tracker,
                                                                         flop1, flop2, turn1, turn2, SPR_of_table_not_including_me)
        breakpoint()
        assert action_on_river == 'CALL'
        assert not check_raise_hand_condition

    # bot_run42 35:55
    def test_bot_run_scenario2(self):
        """
        Tricky-ish one to code on the river.

        I bet on the turn.

        I am in position had nut straight on turn, which become some straight on river.
        Other river I had top set on turn with straight completed, and nothing changed on the river.

        ADDING:
        - way to code it I think is that if i have top/second set on one river where straight was completed on the turn.
        And other river I had nut straight on turn, which became some straight on river.
        If I am last to act and checked to me -> BET.
        If highest SPR between me and opp <= 1.5 BET.

        (R)!!! N.B.
        The main thing to code around is that if I had nut straight on one turn, and it became some straight on the river.
        And if I have something decent on the other board, if checked to me then BET.
        (Something decent as in any straight, or top/second top set)
        If I bet on the turn and <= 1 player ahead of me then BET.
        """
        guy_to_right_bet_size = 0
        pot_size = 27
        total_pot_including_bets = 27
        my_position = 2
        num_list = [14, 14, 12, 7, 7, 6]
        suit_list = ['S', 'D', 'S', 'S', 'D', 'C']
        big_blind = 0.6
        fold_tracker = {1:False, 2: False, 3: True, 4: True, 5:True, 6: True}

        flop1, flop2 = [[14,'H'], [8, 'S'], [7,'C']], [[14,'C'], [8,'H'], [5,'S']]
        turn1, turn2 = [[14,'H'], [11, 'S'], [8, 'S'], [7,'C']], [[14,'C'], [8,'H'], [5,'S'], [4, 'C']]
        river1, river2 = [[14,'H'], [11, 'S'], [8, 'S'], [7,'C'], [5, 'H']], [[14,'C'], [8,'H'], [6, 'D'], [5,'S'], [4, 'C']]
        extra_information = {'i_bet_on_turn':True}
        no_players_to_act_ahead_of_me = 0
        my_SPR = 1.4
        my_SPR_before_any_betting = 1.4
        has_it_been_three_bet = False
        player_plaques = {1:'blue', 2: None, 3: 'grey', 4: 'grey', 5:'grey', 6: 'grey'}
        SPR_of_table = {1:0.8, 2: 1.4, 3: 0, 4: 0, 5:0, 6: 0}
        no_players_in_pot = 2
        SPR_of_table_not_including_me = {plyr: SPR_of_table[plyr] for plyr in SPR_of_table if plyr != my_position}

        hand_ratings_river1, hand_ratings_river2, hand_ratings_river1_summary, hand_ratings_river2_summary = self.set_up_fill_river_ratings(num_list, suit_list, river1, river2, my_position, extra_information)

        action_on_river, check_raise_hand_condition = self.analyse_river(guy_to_right_bet_size, pot_size, my_position, num_list, suit_list, big_blind,
                                                                         hand_ratings_river1, hand_ratings_river2, hand_ratings_river1_summary, hand_ratings_river2_summary,
                                                                         extra_information, no_players_to_act_ahead_of_me, my_SPR,
                                                                         my_SPR_before_any_betting, has_it_been_three_bet, player_plaques,SPR_of_table,
                                                                         no_players_in_pot, total_pot_including_bets, river1, river2, fold_tracker,
                                                                         flop1, flop2, turn1, turn2, SPR_of_table_not_including_me)
        breakpoint()
        assert action_on_river == 'CALL'
        assert not check_raise_hand_condition

    # bot_run42 43:25
    def test_bot_run_scenario3(self):
        """
        Just sense checking that I BET and get it in on the river if I have nut flush.

        Yes it recognises nut flush and BETs.
        """
        guy_to_right_bet_size = 29.4
        pot_size = 29.4
        total_pot_including_bets = 58.8
        my_position = 2
        num_list = [14, 12, 11, 9, 6, 2]
        suit_list = ['D', 'H', 'C', 'D', 'D', 'C']
        big_blind = 0.6
        fold_tracker = {1:False, 2: False, 3: True, 4: True, 5:True, 6: True}

        flop1, flop2 = [[13, 'D'], [12, 'D'], [2, 'D']], [[11, 'S'], [7, 'S'], [7, 'C']]
        turn1, turn2 = [[14, 'H'], [13, 'D'], [12, 'D'], [2, 'D']], [[13, 'S'], [11, 'S'], [7, 'S'], [7, 'C']]
        river1, river2 = [[14, 'H'], [13, 'D'], [12, 'D'], [10, 'H'],  [2, 'D']], [[13, 'S'], [11, 'S'], [7, 'S'], [7, 'C'], [3, 'C']]
        extra_information = {'opp_bet_on_turn':True}
        no_players_to_act_ahead_of_me = 0
        my_SPR = 0.9
        my_SPR_before_any_betting = 1.3
        has_it_been_three_bet = False
        player_plaques = {1:'orange', 2: None, 3: 'grey', 4: 'grey', 5:'grey', 6: 'grey'}
        SPR_of_table = {1:2, 2: 1.3, 3: 0, 4: 0, 5:0, 6: 0}
        no_players_in_pot = 2
        SPR_of_table_not_including_me = {plyr: SPR_of_table[plyr] for plyr in SPR_of_table if plyr != my_position}

        hand_ratings_river1, hand_ratings_river2, hand_ratings_river1_summary, hand_ratings_river2_summary = self.set_up_fill_river_ratings(num_list, suit_list, river1, river2, my_position, extra_information)

        action_on_river, check_raise_hand_condition = self.analyse_river(guy_to_right_bet_size, pot_size, my_position, num_list, suit_list, big_blind,
                                                                         hand_ratings_river1, hand_ratings_river2, hand_ratings_river1_summary, hand_ratings_river2_summary,
                                                                         extra_information, no_players_to_act_ahead_of_me, my_SPR,
                                                                         my_SPR_before_any_betting, has_it_been_three_bet, player_plaques,SPR_of_table,
                                                                         no_players_in_pot, total_pot_including_bets, river1, river2, fold_tracker,
                                                                         flop1, flop2, turn1, turn2, SPR_of_table_not_including_me)
        breakpoint()
        assert action_on_river == 'CALL'
        assert not check_raise_hand_condition

    # bot_run42 1:02:00
    def test_bot_run_scenario4(self):
        """
        Bit of a tricky one to code, it involves ADDING if any obvious straights completed from turn to river.

        This will involve:
        1) Adding detection/flag if any non-obvious straights complete on either boards
        2) Who was the aggressor on turn
        3) Who is in position
        4) heads up or multiway.

        Ideas is that if non-obvious straights completed on whatever street - river in this case.
        And I have something decent on BOTH boards, then should BET if I was aggressor or call a BET.
        Bet if I am aggressor and SPR is 1-ish and I was aggressor on prev street, otherwise check call.

        Way to code it is to build it around the river where I had top set nothing compelted on turn.
        """
        guy_to_right_bet_size = 0
        pot_size = 32.4
        total_pot_including_bets = 32.4
        my_position = 1
        num_list = [14, 14, 12, 7, 7, 2]
        suit_list = ['S', 'D', 'H', 'H', 'C', 'S']
        big_blind = 0.6
        fold_tracker = {1:True, 2: False, 3: True, 4: True, 5:True, 6: False}

        flop1, flop2 = [[13, 'D'], [8, 'C'], [6, 'H']], [[14, 'H'], [8, 'D'], [3, 'S']]
        turn1, turn2 = [[13, 'D'], [11, 'S'], [8, 'C'], [6, 'H']], [[14, 'H'], [9, 'S'], [8, 'D'], [3, 'S']]
        river1, river2 = [[13, 'D'], [11, 'S'], [8, 'C'], [7, 'D'], [6, 'H']] , [[14, 'H'], [9, 'S'], [8, 'D'], [3, 'S'], [2, 'C']]
        extra_information = {'i_bet_on_turn':True}
        no_players_to_act_ahead_of_me = 1
        my_SPR = 2
        my_SPR_before_any_betting = 1.3
        has_it_been_three_bet = False
        player_plaques = {1:'grey', 2: None, 3: 'grey', 4: 'grey', 5:'grey', 6: None}
        SPR_of_table = {1:0, 2: 2, 3: 0, 4: 0, 5:0, 6: 1.3}
        no_players_in_pot = 2
        SPR_of_table_not_including_me = {plyr: SPR_of_table[plyr] for plyr in SPR_of_table if plyr != my_position}

        hand_ratings_river1, hand_ratings_river2, hand_ratings_river1_summary, hand_ratings_river2_summary = self.set_up_fill_river_ratings(num_list, suit_list, river1, river2, my_position, extra_information)

        action_on_river, check_raise_hand_condition = self.analyse_river(guy_to_right_bet_size, pot_size, my_position, num_list, suit_list, big_blind,
                                                                         hand_ratings_river1, hand_ratings_river2, hand_ratings_river1_summary, hand_ratings_river2_summary,
                                                                         extra_information, no_players_to_act_ahead_of_me, my_SPR,
                                                                         my_SPR_before_any_betting, has_it_been_three_bet, player_plaques,SPR_of_table,
                                                                         no_players_in_pot, total_pot_including_bets, river1, river2, fold_tracker,
                                                                         flop1, flop2, turn1, turn2, SPR_of_table_not_including_me)
        breakpoint()
        assert action_on_river == 'CALL'
        assert not check_raise_hand_condition

    # bot_run42 1:07:23
    def test_bot_run_scenario5(self):
        """
        Interesting spot, I have flush that i hit on the turn; it is higher than 10 flush (it was J flush).
        Checked on the turn, it is 3 ways.
        On the river nothing changed on the flush board and a non-obvious straight completed on river.
        I am second last to act (i.e. IP) -> BET!!!!!

        If I hit some straight on the other board and it has just been bet and NOT 3-bet and I am IP.
        Then CALL. Otherwise FOLD.

        An important aspect is that it is no more than 3 ways.
        Then I will BET from any position, and fold to a raise.
        """
        guy_to_right_bet_size = 0
        pot_size = 14.4
        total_pot_including_bets = 14.4
        my_position = 4
        num_list = [12, 11, 10, 9, 7, 2]
        suit_list = ['H', 'S', 'S', 'H', 'C', 'D']
        big_blind = 0.6
        fold_tracker = {1:False, 2: True, 3: True, 4: False, 5:False, 6: True}

        flop1, flop2 = [[13, 'S'], [12, 'D'], [6, 'S']], [[9, 'S'], [7, 'D'], [3, 'S']]
        turn1, turn2 = [[13, 'S'], [12, 'D'], [6, 'S'], [5, 'C']], [[9, 'S'], [7, 'D'], [4, 'S'], [3, 'S']]
        river1, river2 = [[13, 'S'], [12, 'D'], [6, 'S'], [5, 'C'], [3, 'H']] , [[9, 'S'], [7, 'D'], [4, 'S'], [3, 'S'], [2, 'S']]
        extra_information = {'checked_on_turn':True}
        no_players_to_act_ahead_of_me = 1
        my_SPR = 7
        my_SPR_before_any_betting = 7
        has_it_been_three_bet = False
        player_plaques = {1:None, 2: 'grey', 3: 'grey', 4: None, 5:None, 6: 'grey'}
        SPR_of_table = {1:0, 2: 1.3, 3: 0, 4: 7, 5:1.2, 6: 0}
        no_players_in_pot = 3
        SPR_of_table_not_including_me = {plyr: SPR_of_table[plyr] for plyr in SPR_of_table if plyr != my_position}

        hand_ratings_river1, hand_ratings_river2, hand_ratings_river1_summary, hand_ratings_river2_summary = self.set_up_fill_river_ratings(num_list, suit_list, river1, river2, my_position, extra_information)

        action_on_river, check_raise_hand_condition = self.analyse_river(guy_to_right_bet_size, pot_size, my_position, num_list, suit_list, big_blind,
                                                                         hand_ratings_river1, hand_ratings_river2, hand_ratings_river1_summary, hand_ratings_river2_summary,
                                                                         extra_information, no_players_to_act_ahead_of_me, my_SPR,
                                                                         my_SPR_before_any_betting, has_it_been_three_bet, player_plaques,SPR_of_table,
                                                                         no_players_in_pot, total_pot_including_bets, river1, river2, fold_tracker,
                                                                         flop1, flop2, turn1, turn2, SPR_of_table_not_including_me)
        breakpoint()
        assert action_on_river == 'CALL'
        assert not check_raise_hand_condition

    # bot_run42 1:20:32
    def test_bot_run_scenario6(self):
        """
        I bet on flop and turn, but check on river when I should defo bet on river.
        I have nut straight on one board all the way.
        On the river opp's SPR is 2.

        I am in position, and it is HU.

        Way to code:
        - If I bet on the turn with nut straight and still nut straight on river, I will BET.
        Can fold to a genuine raise/3-bet if I have nothing on other board.
        """
        guy_to_right_bet_size = 0
        pot_size = 13.5
        total_pot_including_bets = 13.5
        my_position = 6
        num_list = [11, 11, 10, 10, 5, 4]
        suit_list = ['S', 'D', 'S', 'C', 'H', 'H']
        big_blind = 0.6
        fold_tracker = {1:True, 2: True, 3: True, 4: True, 5:False, 6: False}

        flop1, flop2 = [[13, 'C'], [7, 'H'], [6, 'C']], [[14, 'C'], [3, 'S'], [2, 'H']]
        turn1, turn2 = [[14, 'S'], [13, 'C'], [7, 'H'], [6, 'C']], [[14, 'C'], [12, 'H'], [3, 'S'], [2, 'H']]
        river1, river2 = [[14, 'S'], [13, 'C'], [7, 'H'], [6, 'C'], [2, 'S']] , [[14, 'C'], [12, 'H'], [9, 'D'], [3, 'S'], [2, 'H']]
        extra_information = {'i_bet_on_turn':True}
        no_players_to_act_ahead_of_me = 0
        my_SPR = 5
        my_SPR_before_any_betting = 5
        has_it_been_three_bet = False
        player_plaques = {1:'grey', 2: 'grey', 3: 'grey', 4: 'grey', 5:'blue', 6: None}
        SPR_of_table = {1:0, 2: 0, 3: 0, 4: 0, 5:2, 6: 5}
        no_players_in_pot = 2
        SPR_of_table_not_including_me = {plyr: SPR_of_table[plyr] for plyr in SPR_of_table if plyr != my_position}

        hand_ratings_river1, hand_ratings_river2, hand_ratings_river1_summary, hand_ratings_river2_summary = self.set_up_fill_river_ratings(num_list, suit_list, river1, river2, my_position, extra_information)

        action_on_river, check_raise_hand_condition = self.analyse_river(guy_to_right_bet_size, pot_size, my_position, num_list, suit_list, big_blind,
                                                                         hand_ratings_river1, hand_ratings_river2, hand_ratings_river1_summary, hand_ratings_river2_summary,
                                                                         extra_information, no_players_to_act_ahead_of_me, my_SPR,
                                                                         my_SPR_before_any_betting, has_it_been_three_bet, player_plaques,SPR_of_table,
                                                                         no_players_in_pot, total_pot_including_bets, river1, river2, fold_tracker,
                                                                         flop1, flop2, turn1, turn2, SPR_of_table_not_including_me)
        breakpoint()
        assert action_on_river == 'CALL'
        assert not check_raise_hand_condition

    # bot_run42 1:28:18
    def test_bot_run_scenario7(self):
        """
        I wasn't in hand but opp's line doesn't make sense and I want to make sure that if I was in the hand
        that I would act correctly.

        There was a flush draw that completed on turn, and opp bet; other turn draw heavy nothing completed.
        On the river, the flush board pairs and non-obvious straight completed on other river.
        And I hit a non-nut house on the flush board. I should at least CALL the bet if I am in position.

        I am pretending to be the guy in position 5.

        Two things I am ADDING:
        1) If SPR <= 1 btw me and opp, and I hit any house on river which wasn't there on turn -> CALL
        2) If opp's line doesn't make sense where he BET flush on turn and then board pair and he bets again -> CALL if I am in position

        For 1), what if he had top set and was betting all the way??
        I think it's more 2) that we want to add.

        Let's just add 2) for now.

        For 1) let's say that it's as per above, but I hit something on other river like any straight that wasn't there on the
        turn; or a set on a non-obv straight completing river, or a set on non-completed board, or top two pairs nothing completed.
        Then CALL the BET or BET out myself if SPR btw myself and opp <= 1.
        """
        guy_to_right_bet_size = 12.37
        pot_size = 16.2
        total_pot_including_bets = 28.57
        my_position = 5
        num_list = [13, 11, 10, 8, 8, 2]
        suit_list = ['D', 'C', 'C', 'H', 'C', 'D']
        big_blind = 0.6
        fold_tracker = {1:True, 2: True, 3: False, 4: True, 5:False, 6: True}

        flop1, flop2 = [[13, 'H'], [11, 'H'], [7, 'S']], [[12, 'H'], [10, 'D'], [4, 'D']]
        turn1, turn2 = [[13, 'H'], [11, 'H'], [7, 'S'], [5, 'S']], [[12, 'H'], [11, 'D'], [10, 'D'], [4, 'D']]
        river1, river2 = [[13, 'H'], [11, 'H'],[8, 'D'],  [7, 'S'], [5, 'S']], [[12, 'H'], [11, 'D'], [10, 'D'], [10, 'H'],[4, 'D']]
        extra_information = {'opp_bet_on_turn':True}
        no_players_to_act_ahead_of_me = 0
        my_SPR = 1.5
        my_SPR_before_any_betting = 1.5
        has_it_been_three_bet = False
        player_plaques = {1:'grey', 2: 'grey', 3: 'orange', 4: 'grey', 5:None, 6: 'grey'}
        SPR_of_table = {1:0, 2: 0, 3: 0, 4: 0, 5:1.5, 6: 0}
        no_players_in_pot = 2
        SPR_of_table_not_including_me = {plyr: SPR_of_table[plyr] for plyr in SPR_of_table if plyr != my_position}

        hand_ratings_river1, hand_ratings_river2, hand_ratings_river1_summary, hand_ratings_river2_summary = self.set_up_fill_river_ratings(num_list, suit_list, river1, river2, my_position, extra_information)

        action_on_river, check_raise_hand_condition = self.analyse_river(guy_to_right_bet_size, pot_size, my_position, num_list, suit_list, big_blind,
                                                                         hand_ratings_river1, hand_ratings_river2, hand_ratings_river1_summary, hand_ratings_river2_summary,
                                                                         extra_information, no_players_to_act_ahead_of_me, my_SPR,
                                                                         my_SPR_before_any_betting, has_it_been_three_bet, player_plaques,SPR_of_table,
                                                                         no_players_in_pot, total_pot_including_bets, river1, river2, fold_tracker,
                                                                         flop1, flop2, turn1, turn2, SPR_of_table_not_including_me)
        breakpoint()
        assert action_on_river == 'CALL'
        assert not check_raise_hand_condition