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
                      my_SPR_before_any_betting, has_it_been_three_bet,
                      no_players_in_pot, river1, river2, fold_tracker,
                      flop1, flop2, turn1, turn2, SPR_of_table_not_including_me,
                      am_i_in_position_to_bettor, pos_of_bettor_on_turn, bet_tracker):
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
                                                                                       my_SPR, my_SPR_before_any_betting, SPR_of_table_not_including_me,
                                                                                       am_i_in_position_to_bettor, pos_of_bettor_on_turn, bet_tracker)

        return action_on_flop, check_raise_hand_condition


class TestScenarios(TestFlopScenarios):

    # bot_run23_recent 11:23
    def test_detection_rec_scenario1(self):
        """
        I hit nut straight on river, where it was not an obvious straight draw on the turn.
        i.e.  8 J on turn and 9 hit on river; the obvious would be 7 or Q.

        It was checked on turn or I was aggressor on turn.

        Other river flush completed, it is checked to me and I am last to act.

        It checks, I should 100% BET.
        """
        my_position = 4
        num_list = [14, 13, 12, 10, 8, 5]
        suit_list = ['S', 'H', 'C', 'H', 'S', 'C']
        big_blind = 0.1

        biggest_bet = 0.0
        pot_size = 2.0
        is_pot_size_same_as_total_pot_size = True
        guy_to_right_bet_size = False
        has_it_been_three_bet = False
        fold_tracker = {5: True, 6: True, 1: False, 2: False, 3: True, 4: False}
        no_players_to_act_ahead_of_me = 0
        no_players_in_pot = 3
        my_SPR = 9.7
        my_SPR_before_any_betting = 9.7
        stack_tracker_start_of_street = {4: 19.4, 5: 0, 6: 0, 1: 31.7, 2: 5.9, 3: 0}
        stack_tracker_my_turn_on_river = {4: 19.4, 5: 0, 6: 0, 1: 31.7, 2: 5.9, 3: 0}
        SPR_of_table_not_including_me = {5: 0.0, 6: 0.0, 1: 15.85, 2: 2.95, 3: 0.0}
        am_i_in_position_to_bettor = False
        extra_information = {'my_on_flop_action': 'CALL', 'i_bet_on_flop': False, 'opp_bet_on_flop': False,
                             'checked_on_flop': True, 'pos_of_bettor_on_flop': None, 'i_bet_on_turn': True,
                             'opp_bet_on_turn': False, 'checked_on_turn': False, 'pos_of_bettor_on_turn': None,
                             'my_on_river_action': 'CALL'}
        # action_on_river = CALL
        bet_tracker = {3: False, 5: False, 6: False, 2: False, 1: False}

        flop1, flop2 = [[11, 'H'], [8, 'D'], [4, 'C']], [[13, 'D'], [12, 'H'], [6, 'D']]
        turn1, turn2 = [[11, 'H'], [8, 'D'], [4, 'C'], [2, 'S']], [[13, 'D'], [12, 'H'], [6, 'D'], [3, 'H']]
        river1, river2 = [[11, 'H'], [9, 'C'], [8, 'D'], [4, 'C'], [2, 'S']], [[13, 'D'], [12, 'H'], [6, 'D'], [5, 'D'], [3, 'H']]

        pos_of_bettor_on_turn = None
        hand_ratings_river1, hand_ratings_river2, hand_ratings_river1_summary, hand_ratings_river2_summary = self.set_up_fill_river_ratings(num_list, suit_list, river1, river2, my_position, extra_information)

        action_on_river, check_raise_hand_condition = self.analyse_river(guy_to_right_bet_size, pot_size, my_position, num_list, suit_list, big_blind,
                                                                         hand_ratings_river1, hand_ratings_river2, hand_ratings_river1_summary, hand_ratings_river2_summary,
                                                                         extra_information, no_players_to_act_ahead_of_me, my_SPR,
                                                                         my_SPR_before_any_betting, has_it_been_three_bet,
                                                                         no_players_in_pot, river1, river2, fold_tracker,
                                                                         flop1, flop2, turn1, turn2, SPR_of_table_not_including_me, am_i_in_position_to_bettor,
                                                                         pos_of_bettor_on_turn, bet_tracker)
        breakpoint()
        assert action_on_river == 'BET'
        assert not check_raise_hand_condition

# bot_run23_recent 20:45
    def test_detection_rec_scenario2(self):
        """
        I hit second nut straight on the river, SPR is < 1 for opp and around 1.3 for me.
        The same straight was available on turn.

        I am aggressor, I should shove river, or at least call his bet given spr...

        If he was aggressor on the turn, then it is a different story.

        We are heads up as well!
        """
        my_position = 2
        num_list = [12, 11, 10, 6, 5, 4]
        suit_list = ['S', 'D', 'C', 'C', 'D', 'H']
        big_blind = 0.1

        biggest_bet = 9.700000000000001
        pot_size = 19.44
        is_pot_size_same_as_total_pot_size = False
        guy_to_right_bet_size = True
        has_it_been_three_bet = False
        fold_tracker = {3: False, 4: True, 5: True, 6: True, 1: True, 2: False}
        no_players_to_act_ahead_of_me = 0
        no_players_in_pot = 2
        my_SPR = 1.48
        my_SPR_before_any_betting = 0.74
        stack_tracker_start_of_street = {2: 14.4, 3: 11.3, 4: 0, 5: 0, 6: 0, 1: 0}
        stack_tracker_my_turn_on_river = {2: 14.4, 3: 1.6, 4: 0, 5: 0, 6: 0, 1: 0}
        SPR_of_table_not_including_me = {3: 0.58, 4: 0.0, 5: 0.0, 6: 0.0, 1: 0.0}
        am_i_in_position_to_bettor = False
        extra_information = {'my_on_flop_action': 'BET', 'i_bet_on_flop': True, 'opp_bet_on_flop': False,
                             'checked_on_flop': False, 'pos_of_bettor_on_flop': None, 'i_bet_on_turn': False,
                             'opp_bet_on_turn': True, 'checked_on_turn': False, 'pos_of_bettor_on_turn': 3,
                             'my_on_river_action': 'FOLD'}
        # action_on_river = FOLD
        bet_tracker = {3: False, 5: True, 6: False, 2: False, 1: False}

        flop1, flop2 = [[14, 'D'], [12, 'D'], [9, 'C']], [[14, 'H'], [6, 'D'], [3, 'H']]
        turn1, turn2 = [[14, 'D'], [12, 'D'], [10, 'H'], [9, 'C']], [[14, 'H'], [6, 'D'], [4, 'C'], [3, 'H']]
        river1, river2 = [[14, 'D'], [12, 'D'], [10, 'H'], [9, 'C'], [7, 'S']], [[14, 'H'], [6, 'D'], [4, 'C'], [3, 'H'], [2, 'D']]

        pos_of_bettor_on_turn = None
        hand_ratings_river1, hand_ratings_river2, hand_ratings_river1_summary, hand_ratings_river2_summary = self.set_up_fill_river_ratings(num_list, suit_list, river1, river2, my_position, extra_information)

        action_on_river, check_raise_hand_condition = self.analyse_river(guy_to_right_bet_size, pot_size, my_position, num_list, suit_list, big_blind,
                                                                         hand_ratings_river1, hand_ratings_river2, hand_ratings_river1_summary, hand_ratings_river2_summary,
                                                                         extra_information, no_players_to_act_ahead_of_me, my_SPR,
                                                                         my_SPR_before_any_betting, has_it_been_three_bet,
                                                                         no_players_in_pot, river1, river2, fold_tracker,
                                                                         flop1, flop2, turn1, turn2, SPR_of_table_not_including_me, am_i_in_position_to_bettor,
                                                                         pos_of_bettor_on_turn, bet_tracker)
        breakpoint()
        assert action_on_river == 'BET'
        assert not check_raise_hand_condition

# bot_run23_recent 25:33
    def test_detection_rec_scenario3(self):
        """
        Continuation from scenario6 on the turn.

        I was aggressor all the way, it is heads up and I am in position and it is checked to me on the river,
        and SPR is around 0.8 for both of us.

        On the turn, I have top two pair above 10 one turn with second nut flush draw, on rivered nothing changed and nothing completed still.
        Other turn straight completed, but I do not have the straight I just had second nut flush draw.

        I should BET on the flop in all cases. And consider folding to real 3-bet. Other I am calling off. My top two pair is too strong.
        """
        my_position = 5
        num_list = [13, 12, 12, 10, 9, 8]
        suit_list = ['D', 'C', 'D', 'H', 'S', 'H']
        big_blind = 0.1

        biggest_bet = 0
        pot_size = 16.2
        guy_to_right_bet_size = False
        has_it_been_three_bet = False
        fold_tracker = {3: True, 4: True, 5: False, 6: False, 1: True, 2: True}
        no_players_to_act_ahead_of_me = 0
        no_players_in_pot = 2
        my_SPR = 0.8
        my_SPR_before_any_betting = 0.8
        SPR_of_table_not_including_me = {3:0, 4: 0.8, 6: 0.0, 1: 0.0, 2:0}
        am_i_in_position_to_bettor = False
        extra_information = {'my_on_flop_action': 'BET', 'i_bet_on_flop': True, 'opp_bet_on_flop': False,
                             'checked_on_flop': False, 'pos_of_bettor_on_flop': None, 'i_bet_on_turn': True,
                             'opp_bet_on_turn': False, 'checked_on_turn': False, 'pos_of_bettor_on_turn': None,
                             'my_on_river_action': 'CALL'}
        bet_tracker = {3: False, 5: True, 6: False, 2: False, 1: False}

        flop1, flop2 = [[13, 'H'], [10, 'D'], [8, 'S']], [[9, 'D'], [6, 'H'], [4, 'D']]
        turn1, turn2 = [[13, 'H'], [10, 'D'], [8, 'S'], [3, 'D']], [[9, 'D'], [6, 'H'], [5, 'C'], [4, 'D']]
        river1, river2 = [[13, 'H'], [10, 'D'], [8, 'S'], [3, 'D'], [2, 'S']], [[9, 'D'], [6, 'H'], [5, 'C'], [4, 'D'], [2, 'C']]

        pos_of_bettor_on_turn = None
        hand_ratings_river1, hand_ratings_river2, hand_ratings_river1_summary, hand_ratings_river2_summary = self.set_up_fill_river_ratings(num_list, suit_list, river1, river2, my_position, extra_information)

        action_on_river, check_raise_hand_condition = self.analyse_river(guy_to_right_bet_size, pot_size, my_position, num_list, suit_list, big_blind,
                                                                         hand_ratings_river1, hand_ratings_river2, hand_ratings_river1_summary, hand_ratings_river2_summary,
                                                                         extra_information, no_players_to_act_ahead_of_me, my_SPR,
                                                                         my_SPR_before_any_betting, has_it_been_three_bet,
                                                                         no_players_in_pot, river1, river2, fold_tracker,
                                                                         flop1, flop2, turn1, turn2, SPR_of_table_not_including_me, am_i_in_position_to_bettor,
                                                                         pos_of_bettor_on_turn, bet_tracker)
        breakpoint()
        assert action_on_river == 'BET'
        assert not check_raise_hand_condition


# bot_run23_recent 37:52
    def test_detection_rec_scenario4(self):
        """
        Continuation from turn scenario8;

        It is full-ring in the scenario on the river, but I want to code this for HEADS UP!

        The nuts changes on the river, board paired where I had nut straight (no flush completed though).
        And on other river I had second nut flush draw and hte flush completed.

        SPR is <= 1 for myself and/or opp.

        I should BET and get it in in all scenarios / call a bet if opp bets.

        TODO: add attribute: no flush draw completed even when board paired.
        """
        my_position = 2
        num_list = [14, 12, 9, 8, 7, 6]
        suit_list = ['H', 'S', 'H', 'S', 'D', 'C']
        big_blind = 0.1

        biggest_bet = 0
        pot_size = 16.2
        guy_to_right_bet_size = False
        has_it_been_three_bet = False
        fold_tracker = {3: True, 4: True, 5: False, 6: False, 1: True, 2: True}
        no_players_to_act_ahead_of_me = 0
        no_players_in_pot = 2
        my_SPR = 0.8
        my_SPR_before_any_betting = 0.8
        SPR_of_table_not_including_me = {3:0, 4: 0.8, 6: 0.0, 1: 0.0, 2:0}
        am_i_in_position_to_bettor = False
        extra_information = {'my_on_flop_action': 'BET', 'i_bet_on_flop': True, 'opp_bet_on_flop': False,
                             'checked_on_flop': False, 'pos_of_bettor_on_flop': None, 'i_bet_on_turn': True,
                             'opp_bet_on_turn': False, 'checked_on_turn': False, 'pos_of_bettor_on_turn': None,
                             'my_on_river_action': 'CALL'}
        bet_tracker = {3: False, 5: False, 6: False, 2: False, 1: False}

        flop1, flop2 = [[12, 'H'], [3, 'C'], [2, 'S']], [[11, 'H'], [10, 'D'], [2, 'H']]
        turn1, turn2 = [[12, 'H'], [4, 'S'], [3, 'C'], [2, 'S']], [[13, 'S'], [11, 'H'], [10, 'D'], [2, 'H']]
        river1, river2 = [[12, 'H'], [7, 'S'], [4, 'S'], [3, 'C'], [2, 'S']], [[13, 'S'], [11, 'H'], [10, 'D'], [10, 'S'], [2, 'H']]

        pos_of_bettor_on_turn = None
        hand_ratings_river1, hand_ratings_river2, hand_ratings_river1_summary, hand_ratings_river2_summary = self.set_up_fill_river_ratings(num_list, suit_list, river1, river2, my_position, extra_information)

        action_on_river, check_raise_hand_condition = self.analyse_river(guy_to_right_bet_size, pot_size, my_position, num_list, suit_list, big_blind,
                                                                         hand_ratings_river1, hand_ratings_river2, hand_ratings_river1_summary, hand_ratings_river2_summary,
                                                                         extra_information, no_players_to_act_ahead_of_me, my_SPR,
                                                                         my_SPR_before_any_betting, has_it_been_three_bet,
                                                                         no_players_in_pot, river1, river2, fold_tracker,
                                                                         flop1, flop2, turn1, turn2, SPR_of_table_not_including_me, am_i_in_position_to_bettor,
                                                                         pos_of_bettor_on_turn, bet_tracker)
        breakpoint()
        assert action_on_river == 'BET'
        assert not check_raise_hand_condition