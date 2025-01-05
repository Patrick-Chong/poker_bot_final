from poker_bot_final.analyse_my_hand_on_flop_turn_river.fill_my_hand_on_flop import FillHandOnFlop
from poker_bot_final.analyse_my_hand_on_flop_turn_river.fill_my_hand_on_turn import FillMyHandOnTurn
from poker_bot_final.analyse_my_hand_on_flop_turn_river.fill_my_hand_on_river import (FillMyHandOnRiver)
from poker_bot_final.analyse_my_hand_on_flop_turn_river.analyse_my_hand_on_river import AnalyseRiverDecision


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
                      no_players_in_pot, total_pot_including_bets, river1, river2, fold_tracker):
        # I don't think any of the made or draw variables actually are used, so set them to empty dicts
        my_hand_rating_made_on_flop1, my_hand_rating_made_on_flop2 = {}, {}
        my_hand_rating_draw_on_flop1, my_hand_rating_draw_on_flop2 = {}, {}
        # below are not relevant to what I am testing, so 'mock' them out
        AMHOF = FillHandOnFlop(num_list, suit_list, [[10,'D'], [6,'C'], [3,'C']], [[12,'C'], [9,'S'], [4,'C']], my_position, extra_information)
        AMHOT = FillMyHandOnTurn(num_list, suit_list, [[12,'D'], [10,'D'], [6,'C'], [3,'C']], [[12,'C'], [9,'S'], [4,'C'], [2,'S']])
        AMHOR = FillMyHandOnRiver(num_list, suit_list, river1, river2)
        AFD = AnalyseRiverDecision(guy_to_right_bet_size, pot_size, num_list, suit_list, river1, river2)
        action_on_flop, check_raise_hand_condition = AFD.analyse_my_hand_against_river(fold_tracker, my_position, guy_to_right_bet_size, extra_information,
                                                                                       AMHOF, AMHOT, AMHOR, no_players_to_act_ahead_of_me,
                                                                                       hand_ratings_river1, hand_ratings_river2,
                                                                                       hand_ratings_river1_summary, hand_ratings_river2_summary,
                                                                                       has_it_been_three_bet, no_players_in_pot,
                                                                                       my_SPR, my_SPR_before_any_betting)

        return action_on_flop, check_raise_hand_condition


class TestScenarios(TestFlopScenarios):

    # bot_run8 - scenario1_nut_flush_on_river
    # 00:00 -> 00:25
    def test_bot_run_scenario1(self):
        """
        Did not detect that I had nut flush on river, and it checked.

        Nothing to do- logs say to fold on flop.

        From this I will log flop turn river to see that nothing is being misdetected.
        """
        guy_to_right_bet_size = 0
        pot_size = 0.9
        total_pot_including_bets = 0.9
        my_position = 5
        num_list = [14, 13, 12, 8, 7, 2]
        suit_list = ['S', 'S', 'H', 'D', 'C', 'H']
        big_blind = 2
        fold_tracker = {1:False, 2: False, 3: False, 4: False, 5:False, 6: False}

        river1, river2 = [[12,'D'], [10,'D'], [9,'C'], [6,'C'], [3,'C']], [[12,'C'], [9,'S'], [8,'S'], [4,'C'], [2,'S']]
        extra_information = {}
        no_players_to_act_ahead_of_me = 1
        my_SPR = 20
        my_SPR_before_any_betting = 20
        has_it_been_three_bet = False
        player_plaques = {1:'blue', 2: 'blue', 3: 'blue', 4: 'blue', 5:None, 6: None}
        SPR_of_table = {1:4.5, 2: 9, 3: 9, 4: 1.3, 5:10, 6: 9.3}
        no_players_in_pot = 6

        hand_ratings_river1, hand_ratings_river2, hand_ratings_river1_summary, hand_ratings_river2_summary = self.set_up_fill_river_ratings(num_list, suit_list, river1, river2, my_position, extra_information)

        action_on_flop, check_raise_hand_condition = self.analyse_river(guy_to_right_bet_size, pot_size, my_position, num_list, suit_list, big_blind,
                                                                       hand_ratings_river1, hand_ratings_river2, hand_ratings_river1_summary, hand_ratings_river2_summary,
                                                                       extra_information, no_players_to_act_ahead_of_me, my_SPR,
                                                                       my_SPR_before_any_betting, has_it_been_three_bet, player_plaques,SPR_of_table,
                                                                       no_players_in_pot, total_pot_including_bets, river1, river2, fold_tracker)
        assert action_on_flop == 'BET'
        assert check_raise_hand_condition