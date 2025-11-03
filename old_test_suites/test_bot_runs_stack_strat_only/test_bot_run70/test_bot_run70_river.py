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

    # bot_run70 28:19
    def test_bot_run_scenario1(self):
        """
        I was aggressor on turn; I had nut house with overhouse avail.
        If SPR on river is <= 1 between opp and myself, and I still have nut house
        with overhouse avail -> BET
        """
        my_position = 1
        num_list = [13, 9, 9, 5, 4, 2]
        suit_list = ['H', 'H', 'C', 'S', 'C', 'S']
        big_blind = 0.1

        pot_size = 3
        total_pot_including_bets = 3
        guy_to_right_bet_size = 0
        has_it_been_three_bet = False
        player_plaques = {1: 'grey', 2: 'grey', 3: 'grey', 4: 'blue', 5: 'grey', 6: 'grey'}
        no_players_to_act_ahead_of_me = 2
        no_players_in_pot = 3
        my_SPR = 8.22
        my_SPR_before_any_betting = 8.22
        stack_tracker = {1: 24.66, 2: 0, 3: 0, 4: 0.0, 5: 4.03, 6: 0}
        # N.B. Changed my SPR to 0; I've made the change in the code, it was 8.22 originally.
        # SPR_of_table_not_including_me should NOTTT include my SPR !!!!!!
        # N.B. Also changed positions 5's SPR to 0.25, which is what it is, agian I've made change in code
        # in my_SPR_calculator, see comment I left when it is checked around to calculate opp's SPR
        SPR_of_table_not_including_me = {1: 0, 2: 0.0, 3: 0.0, 4: 0.0, 5: 0.25, 6: 0.0}
        am_i_in_position_to_bettor = False
        extra_information = {'my_on_flop_action': 'CALL', 'i_bet_on_flop': False, 'opp_bet_on_flop': False,
                             'checked_on_flop': True, 'i_bet_on_turn': True, 'opp_bet_on_turn': False,
                             'checked_on_turn': False, 'my_on_river_action': 'CALL'}

        fold_tracker = {1:False, 2: True, 3: True, 4: False, 5:False, 6: True}

        flop1, flop2 = [[5, 'C'], [4, 'D'], [2, 'D']], [[12, 'S'], [11, 'C'], [7, 'C']]
        turn1, turn2 = [[5, 'C'], [4, 'D'], [4, 'S'], [2, 'D']], [[13, 'S'], [12, 'S'], [11, 'C'], [7, 'C']]
        river1, river2 =  [[5, 'C'], [4, 'D'], [4, 'S'], [2, 'D'], [2, 'C']], [[13, 'S'], [12, 'S'], [11, 'C'], [7, 'C'], [6, 'S']]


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

    # bot_run70 33:03
    def test_bot_run_scenario2(self):
        """
        Checked on the flop and the turn.
        And I hit nut straight one river and nothing on other river.
        There was no straight available on the turn where I hit nut straight on river.

        On river it was BET but not three bet, I should defo call.

        Correction; I had nut straight on the turn; so I'm adding that scenario too.
        """
        my_position = 1
        num_list = [13, 11, 9, 6, 5, 2]
        suit_list = ['C', 'D', 'S', 'D', 'S', 'C']
        big_blind = 0.1

        pot_size = 3.4
        total_pot_including_bets = 10.2
        guy_to_right_bet_size = 3.4
        has_it_been_three_bet = False
        player_plaques = {1: 'grey', 2: 'grey', 3: 'blue', 4: 'grey', 5: 'orange', 6: 'green'}
        no_players_to_act_ahead_of_me = 5
        no_players_in_pot = 5
        my_SPR = 13.685294117647059
        my_SPR_before_any_betting = 13.685294117647059
        stack_tracker = {1: 46.53, 2: 43.67, 3: 0.51, 4: 0, 5: 7.06, 6: 17.91}
        SPR_of_table_not_including_me = {1: 0, 2: 0, 3: 0.15, 4: 0, 5: 3.076470588235294, 6: 6.267647058823529}
        am_i_in_position_to_bettor = False
        extra_information = {'my_on_flop_action': 'CALL', 'i_bet_on_flop': False, 'opp_bet_on_flop': False,
                             'checked_on_flop': True, 'i_bet_on_turn': False, 'opp_bet_on_turn': False,
                             'checked_on_turn': True, 'my_on_river_action': 'FOLD'}

        fold_tracker = {1:False, 2: False, 3: False, 4: True, 5:False, 6: False}

        flop1, flop2 = [[14, 'D'], [8, 'S'], [5, 'C']], [[14, 'C'], [10, 'D'], [2, 'S']]
        turn1, turn2 =[[14, 'D'], [8, 'S'], [7, 'H'], [5, 'C']], [[14, 'C'], [10, 'D'], [10, 'H'], [2, 'S']]
        river1, river2 =  [[14, 'D'], [8, 'S'], [7, 'H'], [5, 'C'], [4, 'D']], [[14, 'C'], [10, 'D'], [10, 'H'], [3, 'H'], [2, 'S']]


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

# bot_run70 39:54
    def test_bot_run_scenario3(self):
        """
        Similar to scenario1 above actually, but this time SPR is not <= 1.

        But I hit nut house with overhouse avail one turn and other turn board paired top card.
        I was aggressor on turn and OOP.
        On river I checked, but I think should BET.

        Only thing is I don't know what to do if they raise.
        So perhaps check calling is right. OK I'm leaving it like this- where I am check calling.
        """
        my_position = 1
        num_list = [13, 11, 9, 6, 5, 2]
        suit_list = ['C', 'D', 'S', 'D', 'S', 'C']
        big_blind = 0.1

        pot_size = 3.4
        total_pot_including_bets = 10.2
        guy_to_right_bet_size = 3.4
        has_it_been_three_bet = False
        player_plaques = {1: 'grey', 2: 'grey', 3: 'blue', 4: 'grey', 5: 'orange', 6: 'green'}
        no_players_to_act_ahead_of_me = 5
        no_players_in_pot = 5
        my_SPR = 13.685294117647059
        my_SPR_before_any_betting = 13.685294117647059
        stack_tracker = {1: 46.53, 2: 43.67, 3: 0.51, 4: 0, 5: 7.06, 6: 17.91}
        SPR_of_table_not_including_me = {1: 0, 2: 0, 3: 0.15, 4: 0, 5: 3.076470588235294, 6: 6.267647058823529}
        am_i_in_position_to_bettor = False
        extra_information = {'my_on_flop_action': 'CALL', 'i_bet_on_flop': False, 'opp_bet_on_flop': False,
                             'checked_on_flop': True, 'i_bet_on_turn': False, 'opp_bet_on_turn': False,
                             'checked_on_turn': True, 'my_on_river_action': 'FOLD'}

        fold_tracker = {1:False, 2: False, 3: False, 4: True, 5:False, 6: False}

        flop1, flop2 = [[14, 'D'], [8, 'S'], [5, 'C']], [[14, 'C'], [10, 'D'], [2, 'S']]
        turn1, turn2 =[[14, 'D'], [8, 'S'], [7, 'H'], [5, 'C']], [[14, 'C'], [10, 'D'], [10, 'H'], [2, 'S']]
        river1, river2 =  [[14, 'D'], [8, 'S'], [7, 'H'], [5, 'C'], [4, 'D']], [[14, 'C'], [10, 'D'], [10, 'H'], [3, 'H'], [2, 'S']]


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