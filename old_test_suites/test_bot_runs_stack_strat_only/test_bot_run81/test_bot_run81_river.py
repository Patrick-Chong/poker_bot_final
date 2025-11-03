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
                      my_SPR_before_any_betting, has_it_been_three_bet, player_plaques,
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

    # 1:30
    # bot_run81 scenario1
    def test_bot_run_scenario1(self):
        """
        I was aggressor on turn with nut house with overhouse avail.
        One called that is in position to me.
        I have nothing on the other board and it is paired.

        On the river I check raise???
        And other guy has overhouse on the board I have house with overhouse avail
        and wins with overpair on other river.

        I think this is a cooler, but the issue i have is that I am check raising!
        I should not. I should BET out, and FOLD to a three-bet.

        No one is three-betting unless they have something on both boards; in which case I am cooked
        like in this case!

        Yeah.. at the moment it is going all in. Ahh perhaps because of tiny SPR of opp
        YES! - if SPR was higher it folds to a 3-bet. higher as in even SPR of 3 it folds to 3-bet!

        SO NEED TO MAKE SURE I AM CALCULATING SPR OF OPP CORRECTLY!
        THAT IS, THEIR TOTAL SPR BEFORE ANY BETTING TOOK PLACE!
        """
        my_position = 2
        num_list = [14, 13, 10, 9, 9, 6]
        suit_list = ['S', 'D', 'S', 'S', 'D', 'H']
        big_blind = 0.1

        pot_size = 3
        total_pot_including_bets = 6.0
        guy_to_right_bet_size = 3
        has_it_been_three_bet = True
        player_plaques = {2: 'grey', 3: 'grey', 4: 'orange', 5: 'grey', 6: 'grey', 1: 'grey'}
        fold_tracker = {3: True, 4: False, 5: True, 6: True, 1: True, 2: False}
        no_players_to_act_ahead_of_me = 1
        no_players_in_pot = 2
        my_SPR = 6.366666666666667
        my_SPR_before_any_betting = 6.366666666666667
        stack_tracker = {2: 19.1, 3: 0, 4: 0.34, 5: 0, 6: 0, 1: 0}
        SPR_of_table_not_including_me ={3: 0, 4: 0.11333333333333334, 5: 3, 6: 0, 1: 0, 2: 0}
        am_i_in_position_to_bettor =False
        extra_information = {'my_on_flop_action': 'CALL', 'i_bet_on_flop': False, 'opp_bet_on_flop': False, 'checked_on_flop': True, 'i_bet_on_turn': True, 'opp_bet_on_turn': False, 'checked_on_turn': False, 'my_on_river_action': 'BET'}
        flop1, flop2 = [[14, 'C'], [13, 'S'], [5, 'D']], [[7, 'C'], [4, 'C'], [2, 'H']]
        turn1, turn2 = [[14, 'C'], [13, 'S'], [13, 'C'], [5, 'D']], [[7, 'C'], [4, 'C'], [4, 'S'], [2, 'H']]
        river1, river2 = [[14, 'C'], [13, 'S'], [13, 'C'], [5, 'D'], [4, 'H']], [[7, 'C'], [4, 'C'], [4, 'S'], [3, 'H'], [2, 'H']]


        hand_ratings_river1, hand_ratings_river2, hand_ratings_river1_summary, hand_ratings_river2_summary = self.set_up_fill_river_ratings(num_list, suit_list, river1, river2, my_position, extra_information)

        action_on_river, check_raise_hand_condition = self.analyse_river(guy_to_right_bet_size, pot_size, my_position, num_list, suit_list, big_blind,
                                                                         hand_ratings_river1, hand_ratings_river2, hand_ratings_river1_summary, hand_ratings_river2_summary,
                                                                         extra_information, no_players_to_act_ahead_of_me, my_SPR,
                                                                         my_SPR_before_any_betting, has_it_been_three_bet, player_plaques,
                                                                         no_players_in_pot, total_pot_including_bets, river1, river2, fold_tracker,
                                                                         flop1, flop2, turn1, turn2, SPR_of_table_not_including_me)
        breakpoint()
        assert action_on_river == 'BET'
        assert not check_raise_hand_condition

    # 11:53
    # bot_run81 scenario2
    def test_bot_run_scenario2(self):
        """
        This isn't exactly what happened in the scenario, but if I hit two houses by the
        river, and it has been bet but not three-bet I should call.
        Especially if I was aggressor on turn.
        """
        my_position = 2
        num_list = [14, 13, 10, 9, 9, 6]
        suit_list = ['S', 'D', 'S', 'S', 'D', 'H']
        big_blind = 0.1

        pot_size = 3
        total_pot_including_bets = 6.0
        guy_to_right_bet_size = 3
        has_it_been_three_bet = True
        player_plaques = {2: 'grey', 3: 'grey', 4: 'orange', 5: 'grey', 6: 'grey', 1: 'grey'}
        fold_tracker = {3: True, 4: False, 5: True, 6: True, 1: True, 2: False}
        no_players_to_act_ahead_of_me = 1
        no_players_in_pot = 2
        my_SPR = 6.366666666666667
        my_SPR_before_any_betting = 6.366666666666667
        stack_tracker = {2: 19.1, 3: 0, 4: 0.34, 5: 0, 6: 0, 1: 0}
        SPR_of_table_not_including_me ={3: 0, 4: 0.11333333333333334, 5: 3, 6: 0, 1: 0, 2: 0}
        am_i_in_position_to_bettor =False
        extra_information = {'my_on_flop_action': 'CALL', 'i_bet_on_flop': False, 'opp_bet_on_flop': False, 'checked_on_flop': True, 'i_bet_on_turn': True, 'opp_bet_on_turn': False, 'checked_on_turn': False, 'my_on_river_action': 'BET'}
        flop1, flop2 = [[14, 'C'], [13, 'S'], [5, 'D']], [[7, 'C'], [4, 'C'], [2, 'H']]
        turn1, turn2 = [[14, 'C'], [13, 'S'], [13, 'C'], [5, 'D']], [[7, 'C'], [4, 'C'], [4, 'S'], [2, 'H']]
        river1, river2 = [[14, 'C'], [13, 'S'], [13, 'C'], [5, 'D'], [4, 'H']], [[7, 'C'], [4, 'C'], [4, 'S'], [3, 'H'], [2, 'H']]


        hand_ratings_river1, hand_ratings_river2, hand_ratings_river1_summary, hand_ratings_river2_summary = self.set_up_fill_river_ratings(num_list, suit_list, river1, river2, my_position, extra_information)

        action_on_river, check_raise_hand_condition = self.analyse_river(guy_to_right_bet_size, pot_size, my_position, num_list, suit_list, big_blind,
                                                                         hand_ratings_river1, hand_ratings_river2, hand_ratings_river1_summary, hand_ratings_river2_summary,
                                                                         extra_information, no_players_to_act_ahead_of_me, my_SPR,
                                                                         my_SPR_before_any_betting, has_it_been_three_bet, player_plaques,
                                                                         no_players_in_pot, total_pot_including_bets, river1, river2, fold_tracker,
                                                                         flop1, flop2, turn1, turn2, SPR_of_table_not_including_me)
        breakpoint()
        assert action_on_river == 'BET'
        assert not check_raise_hand_condition
