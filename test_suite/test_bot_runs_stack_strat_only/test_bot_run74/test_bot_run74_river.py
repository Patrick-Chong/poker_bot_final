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

    # 7:36
    # bot_run74 scenario1
    def test_bot_run_scenario1(self):
        """
        NOT ADDING THE BELOW - COME BACK LATER MAYBE.

        Weird one, I am OOP HEADS UP, I BET on the flop and turn with top two pair on the turn.
        TWO weird straights complete on the river, and I check fold.

        I should call I reckon if it is heads up, and I Have something made on both turns,
        and weird straights complete on both flops.

        I THINK WHAT TO ADD IS IF BOTH STRAIGHTS COMPLETE ON THE RIVER, AND AT LEAST ONE OF THEM
        IS NON-OBVIOUS, THEN CALL.
        YEPP that's what Im adding.
        """
        my_position = 3
        num_list = [13, 12, 10, 6, 5, 5]
        suit_list = ['D', 'D', 'D', 'C', 'S', 'C']
        big_blind = 0.6

        pot_size = 32.4
        total_pot_including_bets = 54.0
        guy_to_right_bet_size = 32.4
        has_it_been_three_bet = False
        player_plaques = {3: 'grey', 4: 'grey', 5: 'grey', 6: 'orange', 1: 'grey', 2: 'grey'}
        fold_tracker = {4: True, 5: True, 6: False, 1: True, 2: True, 3: False}
        no_players_to_act_ahead_of_me = 1
        no_players_in_pot = 2
        my_SPR = 1.2037037037037037
        my_SPR_before_any_betting = 1.2037037037037037
        stack_tracker = {3: 39.0, 4: 0, 5: 0, 6: 45.01, 1: 0, 2: 0}
        SPR_of_table_not_including_me = {4: 0, 5: 0, 6: 1.0558641975308642, 1: 0, 2: 0, 3: 0}
        am_i_in_position_to_bettor = False
        extra_information = {'my_on_flop_action': 'BET', 'i_bet_on_flop': True, 'opp_bet_on_flop': False,
                             'checked_on_flop': False, 'i_bet_on_turn': True, 'opp_bet_on_turn': False,
                             'checked_on_turn': False, 'my_on_river_action': 'FOLD'}

        flop1, flop2 = [[13, 'H'], [10, 'S'], [3, 'D']], [[10, 'H'], [6, 'S'], [4, 'C']]
        turn1, turn2 = [[13, 'H'], [10, 'S'], [7, 'D'], [3, 'D']], [[12, 'S'], [10, 'H'], [6, 'S'], [4, 'C']]
        river1, river2 =  [[13, 'H'], [11, 'C'], [10, 'S'], [7, 'D'], [3, 'D']], [[12, 'S'], [10, 'H'], [9, 'C'], [6, 'S'], [4, 'C']]


        hand_ratings_river1, hand_ratings_river2, hand_ratings_river1_summary, hand_ratings_river2_summary = self.set_up_fill_river_ratings(num_list, suit_list, river1, river2, my_position, extra_information)

        action_on_river, check_raise_hand_condition = self.analyse_river(guy_to_right_bet_size, pot_size, my_position, num_list, suit_list, big_blind,
                                                                         hand_ratings_river1, hand_ratings_river2, hand_ratings_river1_summary, hand_ratings_river2_summary,
                                                                         extra_information, no_players_to_act_ahead_of_me, my_SPR,
                                                                         my_SPR_before_any_betting, has_it_been_three_bet, player_plaques,
                                                                         no_players_in_pot, total_pot_including_bets, river1, river2, fold_tracker,
                                                                         flop1, flop2, turn1, turn2, SPR_of_table_not_including_me)
        breakpoint()
        assert action_on_river == 'CALL'
        assert not check_raise_hand_condition
