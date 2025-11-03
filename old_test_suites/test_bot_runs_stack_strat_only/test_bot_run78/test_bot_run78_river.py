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

    # 12:50
    # bot_run78 scenario1
    def test_bot_run_scenario1(self):
        """
        One example where even if it was min bet, if I have nothing, FOLD.

        Because it could lead to issues like this one, where someone min bet,
        then a few callers then someone raises, then in my calculation it calculates
        that it was just a min raise and it CALLs.

        I've done lots of work and thinking about this and unless I am prepared to
        start detecting the bet amounts (which I am defo NOT), best thing to do is to fold
        if I have no thing rated, no matter how much is bet.


        Adding:
        - Even if fake bet, if I have nothing rated, then just fold it.
        """
        my_position = 2
        num_list = [13, 10, 10, 10, 9, 8]
        suit_list = ['C', 'H', 'C', 'D', 'C', 'S']
        big_blind = 0.2

        pot_size = 2.0
        total_pot_including_bets = 2.2
        guy_to_right_bet_size = 0
        has_it_been_three_bet = False
        player_plaques = {2: 'grey', 3: 'grey', 4: 'grey', 5: 'grey', 6: 'grey', 1: 'orange'}
        fold_tracker = {3: False, 4: True, 5: True, 6: False, 1: False, 2: False}
        no_players_to_act_ahead_of_me = 2
        no_players_in_pot = 4
        my_SPR = 21.604545454545452
        my_SPR_before_any_betting = 21.604545454545452
        stack_tracker = {2: 47.53, 3: 24.78, 4: 0, 5: 0, 6: 575.0, 1: 51.46}
        SPR_of_table_not_including_me = {2: 0, 3: 11.263636363636364, 4: 0.0, 5: 0.0, 6: 261.3636363636363,
                                         1: 23.39090909090909}
        am_i_in_position_to_bettor = True
        extra_information = {'my_on_flop_action': 'CALL', 'i_bet_on_flop': False, 'opp_bet_on_flop': False,
                             'checked_on_flop': True, 'i_bet_on_turn': False, 'opp_bet_on_turn': False,
                             'checked_on_turn': True, 'my_on_river_action': 'CALL'}

        flop1, flop2 = [[12, 'D'], [11, 'S'], [11, 'C']], [[8, 'C'], [5, 'D'], [3, 'S']]
        turn1, turn2 = [[12, 'D'], [12, 'H'], [11, 'S'], [11, 'C']], [[8, 'C'], [5, 'D'], [3, 'S'], [3, 'C']]
        river1, river2 = [[12, 'D'], [12, 'H'], [11, 'S'], [11, 'C'], [2, 'D']], [[13, 'S'], [8, 'C'], [5, 'D'], [3, 'S'], [3, 'C']]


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

