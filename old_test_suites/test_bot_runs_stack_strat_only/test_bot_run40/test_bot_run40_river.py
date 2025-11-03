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

    # bot_run40
    # 00:16
    def test_bot_run_scenario1(self):
        """
        This didn't happen in the scenario, but it could have easily.

        Where I call with nut straight on turn, and nothing changed on river with my nut straight.
        Should call on river if it has not been 3-bet.

        Checking here that it does indeed do that.

        It is folding at the moment.

        Ahh it's folding, like in many situations I didn't expect it to, because flush was being detected
        when no flush was on river!!! It has been fixed now :)
        """
        guy_to_right_bet_size = 4.5
        pot_size = 4.5
        total_pot_including_bets = 9
        my_position = 5
        num_list = [13, 7, 7, 6, 5, 3]
        suit_list = ['S', 'S', 'C', 'D', 'H', 'H']
        big_blind = 0.2
        fold_tracker = {1:True, 2: False, 3: True, 4: True, 5:False, 6: True}

        flop1, flop2 = [[12,'H'], [11,'C'], [9,'H']], [[11,'D'], [6,'H'], [4,'S']]
        turn1, turn2 = [[12,'H'], [11,'C'], [9,'H'], [3,'D']], [[11,'D'], [8,'H'], [6,'H'], [4,'S']]
        river1, river2 = [[12,'H'], [11,'C'], [9,'H'], [4,'D'], [3,'D']], [[11,'D'], [8,'H'], [6,'H'], [4,'S'], [2,'S']]
        extra_information = {'opp_bet_on_turn':True}
        no_players_to_act_ahead_of_me = 0
        my_SPR = 4
        my_SPR_before_any_betting = 9
        has_it_been_three_bet = False
        player_plaques = {1:'grey', 2: 'grey', 3: 'grey', 4: 'grey', 5:'blue', 6: None}
        SPR_of_table = {1:0, 2: 20, 3: 0, 4: 0, 5:9, 6: 0}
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
        assert action_on_river == 'BET'
        assert check_raise_hand_condition

    # bot_run40
    # 02:51
    def test_bot_run_scenario2(self):
        """
        Rivered nut straight one river.

        Other river straight completed on turn but no betting and I have top set!

        ADDING:
        It's not betting because I am not in position and the river where I have
        set nothing is rated, so neet to rate that.

        Also need to add if rivered a straight on river, and checked on turn, even
        if I have nothing on board, in any position I should BET, and CALL a raise.
        Or CALL a BET if it's bet before me.
        """
        guy_to_right_bet_size = 0
        pot_size = 6.3
        total_pot_including_bets = 6.3
        my_position = 2
        num_list = [12, 12, 10, 8, 5, 4]
        suit_list = ['C', 'D', 'C', 'H', 'C', 'D']
        big_blind = 0.2
        fold_tracker = {1: True, 2: False, 3: True, 4: False, 5: True, 6: True}

        flop1, flop2 = [[12, 'H'], [10, 'D'], [7, 'C']], [[14, 'D'], [8, 'C'], [3, 'S']]
        turn1, turn2 = [[12, 'H'], [11, 'C'], [10, 'D'], [7, 'C']], [[14, 'D'], [9, 'D'], [8, 'C'], [3, 'S']]
        river1, river2 = [[12, 'H'], [11, 'C'], [10, 'D'], [7, 'C'], [2, 'D']], [[14, 'D'], [9, 'D'], [8, 'C'], [3, 'S'], [2, 'S']]
        extra_information = {'checked_on_turn': True}
        no_players_to_act_ahead_of_me = 1
        my_SPR = 7
        my_SPR_before_any_betting = 7
        has_it_been_three_bet = False
        player_plaques = {1: 'grey', 2: None, 3: 'grey', 4: None, 5: 'grey', 6: 'grey'}
        SPR_of_table = {1: 0, 2: 7, 3: 0, 4: 6, 5: 0, 6: 0}
        no_players_in_pot = 2
        SPR_of_table_not_including_me = {plyr: SPR_of_table[plyr] for plyr in SPR_of_table if plyr != my_position}

        hand_ratings_river1, hand_ratings_river2, hand_ratings_river1_summary, hand_ratings_river2_summary = self.set_up_fill_river_ratings(
            num_list, suit_list, river1, river2, my_position, extra_information)

        action_on_river, check_raise_hand_condition = self.analyse_river(guy_to_right_bet_size, pot_size,
                                                                         my_position, num_list, suit_list,
                                                                         big_blind,
                                                                         hand_ratings_river1, hand_ratings_river2,
                                                                         hand_ratings_river1_summary,
                                                                         hand_ratings_river2_summary,
                                                                         extra_information,
                                                                         no_players_to_act_ahead_of_me, my_SPR,
                                                                         my_SPR_before_any_betting,
                                                                         has_it_been_three_bet, player_plaques,
                                                                         SPR_of_table,
                                                                         no_players_in_pot,
                                                                         total_pot_including_bets, river1, river2,
                                                                         fold_tracker,
                                                                         flop1, flop2, turn1, turn2,
                                                                         SPR_of_table_not_including_me)
        breakpoint()
        assert action_on_river == 'BET'
        assert check_raise_hand_condition

    # bot_run40
    # 03:59
    def test_bot_run_scenario3(self):
        """
        """
        guy_to_right_bet_size = 0
        pot_size = 54
        total_pot_including_bets = 54
        my_position = 2
        num_list = [14, 14, 13, 11, 9, 7]
        suit_list = ['C', 'D', 'S', 'S', 'C', 'D']
        big_blind = 0.2
        fold_tracker = {1: True, 2: False, 3: True, 4: True, 5: False, 6: True}

        flop1, flop2 = [[11, 'C'], [11, 'D'], [9, 'H']], [[10, 'S'], [7, 'S'], [5, 'H']]
        turn1, turn2 = [[11, 'C'], [11, 'D'], [9, 'H'], [8, 'H']], [[10, 'S'], [8, 'C'], [7, 'S'], [5, 'H']]
        river1, river2 = [[12, 'H'], [11, 'C'], [11, 'D'], [9, 'H'], [8, 'H']], [[10, 'S'], [8, 'C'], [7, 'S'], [5, 'H'], [2, 'D']]
        extra_information = {'i_bet_on_turn': True}
        no_players_to_act_ahead_of_me = 1
        my_SPR = 2
        my_SPR_before_any_betting = 2
        has_it_been_three_bet = False
        player_plaques = {1: 'grey', 2: None, 3: 'grey', 4: 'grey', 5: None, 6: 'grey'}
        SPR_of_table = {1: 0, 2: 2, 3: 0, 4: 0, 5: 2, 6: 0}
        no_players_in_pot = 2
        SPR_of_table_not_including_me = {plyr: SPR_of_table[plyr] for plyr in SPR_of_table if plyr != my_position}

        hand_ratings_river1, hand_ratings_river2, hand_ratings_river1_summary, hand_ratings_river2_summary = self.set_up_fill_river_ratings(
            num_list, suit_list, river1, river2, my_position, extra_information)

        action_on_river, check_raise_hand_condition = self.analyse_river(guy_to_right_bet_size, pot_size,
                                                                         my_position, num_list, suit_list,
                                                                         big_blind,
                                                                         hand_ratings_river1, hand_ratings_river2,
                                                                         hand_ratings_river1_summary,
                                                                         hand_ratings_river2_summary,
                                                                         extra_information,
                                                                         no_players_to_act_ahead_of_me, my_SPR,
                                                                         my_SPR_before_any_betting,
                                                                         has_it_been_three_bet, player_plaques,
                                                                         SPR_of_table,
                                                                         no_players_in_pot,
                                                                         total_pot_including_bets, river1, river2,
                                                                         fold_tracker,
                                                                         flop1, flop2, turn1, turn2,
                                                                         SPR_of_table_not_including_me)
        breakpoint()
        assert action_on_river == 'BET'
        assert check_raise_hand_condition

    # bot_run40
    # 39:33
    def test_bot_run_scenario4(self):
        """
        I have second nut straight that I hit on the river, when on the turn the straight was already completed
        and it was checked through.
        If there is a bet on the river, I should call - NOT if it's been 3-bet.

        If I am in position I should BET if checked to me.

        N.B. one scenario that is not ideal is if it is like A 3 4 K on the turn, then Q hits on the river;
        need to make sure that the same straight that completed on the turn is the one on the river that I hit.

        To avoid this scenario let's just say if 14, i.e. the Ace is not on flop, then won't ever have this double
        straight completing scenario.
        """
        guy_to_right_bet_size = 2
        pot_size = 3
        total_pot_including_bets = 3
        my_position = 5
        num_list = [13, 11, 8, 7, 3, 3]
        suit_list = ['H', 'D', 'S', 'C', 'H', 'D']
        big_blind = 0.2
        fold_tracker = {1: True, 2: True, 3: True, 4: True, 5: False, 6: False}

        flop1, flop2 = [[12, 'C'], [9, 'D'], [3, 'C']], [[14, 'H'], [12, 'D'], [7, 'S']]
        turn1, turn2 = [[13, 'S'], [12, 'C'], [9, 'D'], [3, 'C']], [[14, 'H'], [12, 'D'], [8, 'D'], [7, 'S']]
        river1, river2 = [[13, 'S'], [12, 'C'], [10, 'H'], [9, 'D'], [3, 'C']], [[14, 'H'], [12, 'D'], [12, 'H'], [8, 'D'], [7, 'S']]
        extra_information = {'checked_on_turn': True}
        no_players_to_act_ahead_of_me = 0
        my_SPR = 21
        my_SPR_before_any_betting = 30
        has_it_been_three_bet = False
        player_plaques = {1: 'grey', 2: 'grey', 3: 'grey', 4: 'grey', 5: None, 6: None}
        SPR_of_table = {1: 0, 2: 0, 3: 0, 4: 0, 5: 21, 6: 10}
        no_players_in_pot = 2
        SPR_of_table_not_including_me = {plyr: SPR_of_table[plyr] for plyr in SPR_of_table if plyr != my_position}

        hand_ratings_river1, hand_ratings_river2, hand_ratings_river1_summary, hand_ratings_river2_summary = self.set_up_fill_river_ratings(
            num_list, suit_list, river1, river2, my_position, extra_information)

        action_on_river, check_raise_hand_condition = self.analyse_river(guy_to_right_bet_size, pot_size,
                                                                         my_position, num_list, suit_list,
                                                                         big_blind,
                                                                         hand_ratings_river1, hand_ratings_river2,
                                                                         hand_ratings_river1_summary,
                                                                         hand_ratings_river2_summary,
                                                                         extra_information,
                                                                         no_players_to_act_ahead_of_me, my_SPR,
                                                                         my_SPR_before_any_betting,
                                                                         has_it_been_three_bet, player_plaques,
                                                                         SPR_of_table,
                                                                         no_players_in_pot,
                                                                         total_pot_including_bets, river1, river2,
                                                                         fold_tracker,
                                                                         flop1, flop2, turn1, turn2,
                                                                         SPR_of_table_not_including_me)
        breakpoint()
        assert action_on_river == 'CALL'
        assert not check_raise_hand_condition