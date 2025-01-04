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
        AMHOF = FillHandOnFlop(num_list, suit_list, [[14,'C'], [14,'H'], [6,'D']], [[6,'S'], [4,'S'], [4,'H']], my_position, extra_information)
        AMHOT = FillMyHandOnTurn(num_list, suit_list, [[14,'C'], [14,'H'], [7,'S'], [6,'D']], [[6,'S'], [4,'S'], [4,'H'], [2,'H']])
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

    # bot_run7 - scenario1_trips_on_both_rivers
    # 13:47 -> end
    def test_bot_run_scenario1(self):
        """
        I has trips only on both boards, but for some reason raised a bet??
        I am last to act but should only call in this situation for sure.

        Not sure why it bet, I think it may have misdetected guy_to_right_bet_size
        So I am printing this out now on every street together with a few other important
        variables.
        That, or is misdetected trips somehow, I have refactored now so should be right. 
        """
        guy_to_right_bet_size = 9
        pot_size = 9
        total_pot_including_bets = 18
        my_position = 6
        num_list = [14, 13, 11, 11, 5, 4]
        suit_list = ['D', 'H', 'S', 'C', 'S', 'D']
        big_blind = 2
        fold_tracker = {1:False, 2: True, 3: True, 4: True, 5:True, 6: False}

        river1, river2 = [[14,'C'], [14,'H'], [8,'C'], [7,'S'], [6,'D']], [[9,'S'], [6,'S'], [4,'S'], [4,'H'], [2,'H']]
        extra_information = {'opp_bet_on_turn': True}
        no_players_to_act_ahead_of_me = 0
        my_SPR = 12
        my_SPR_before_any_betting = 20
        has_it_been_three_bet = False
        player_plaques = {1:'orange', 2: 'grey', 3: 'grey', 4: 'grey', 5:'grey', 6: None}
        SPR_of_table = {1:4.5, 2: 9, 3: 9, 4: 1.3, 5:10, 6: 9.3}
        no_players_in_pot = 2

        hand_ratings_river1, hand_ratings_river2, hand_ratings_river1_summary, hand_ratings_river2_summary = self.set_up_fill_river_ratings(num_list, suit_list, river1, river2, my_position, extra_information)

        action_on_flop, check_raise_hand_condition = self.analyse_river(guy_to_right_bet_size, pot_size, my_position, num_list, suit_list, big_blind,
                                                                       hand_ratings_river1, hand_ratings_river2, hand_ratings_river1_summary, hand_ratings_river2_summary,
                                                                       extra_information, no_players_to_act_ahead_of_me, my_SPR,
                                                                       my_SPR_before_any_betting, has_it_been_three_bet, player_plaques,SPR_of_table,
                                                                       no_players_in_pot, total_pot_including_bets, river1, river2, fold_tracker)
        assert action_on_flop == 'CALL'
        assert not check_raise_hand_condition