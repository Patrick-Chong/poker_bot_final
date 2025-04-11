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
        AMHOT = FillMyHandOnTurn(num_list, suit_list, turn1, turn2, extra_information)
        AMHOR = FillMyHandOnRiver(num_list, suit_list, river1, river2)
        AFD = AnalyseRiverDecision(guy_to_right_bet_size, pot_size, num_list, suit_list, river1, river2)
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
        1)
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