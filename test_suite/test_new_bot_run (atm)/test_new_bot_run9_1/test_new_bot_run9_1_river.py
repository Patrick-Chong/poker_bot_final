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
                     extra_information, no_players_to_act_ahead_of_me,
                     my_SPR_before_any_betting, has_it_been_three_bet,
                     no_players_in_pot, river1, river2,
                     flop1, flop2, turn1, turn2, SPR_of_table_not_including_me, am_i_in_position_to_bettor,
                     pos_of_bettor_on_turn, chips_detection):
        # below are not relevant to what I am testing, so 'mock' them out
        AMHOF = FillHandOnFlop(num_list, suit_list, flop1, flop2, my_position, extra_information)
        AMHOT = FillMyHandOnTurn(num_list, suit_list, turn1, turn2, extra_information, AMHOF)
        AMHOR = FillMyHandOnRiver(num_list, suit_list, river1, river2)
        AFD = AnalyseRiverDecision(guy_to_right_bet_size, pot_size, num_list, suit_list, river1, river2, AMHOF, AMHOT, AMHOR)
        action_on_flop, check_raise_hand_condition = AFD.analyse_my_hand_against_river(my_position, guy_to_right_bet_size, extra_information,
                                                                                      AMHOF, AMHOT, AMHOR, no_players_to_act_ahead_of_me,
                                                                                      hand_ratings_river1, hand_ratings_river2,
                                                                                      hand_ratings_river1_summary, hand_ratings_river2_summary,
                                                                                      has_it_been_three_bet, no_players_in_pot,
                                                                                      my_SPR_before_any_betting, SPR_of_table_not_including_me,
                                                                                      am_i_in_position_to_bettor, pos_of_bettor_on_turn, chips_detection)

        return action_on_flop, check_raise_hand_condition


class TestScenarios(TestFlopScenarios):

    # scenario1 20:26
    def test_bot_run_scenario1(self):
        """
        I would bet out if I played this hand on the river because the SPR is not enough to check raise.
        I do check raise and it works but in general I prefer to bet for sure.

        Ahh no, it is simply betting, but it ran out of time so it checked**
        Not ideal that it ran out of time.

        TODO: come back if more instances of time out, I know on the turn it's happened once or twice
        """

    # scenario2 39:32
    def test_bot_run_scenario2(self):
        """
        Played it perfectly until the river...

        I am last to act full-ring on flop, and I bet on flop and on turn we are heads up, I bet and it is called on both streets
        by one person.

        I have bottom set on both flops, and on one flop I have nut straight closed with flush draw above 10.
        Other flop I have bottom set and I am blocking both top cards, and I have inside straight draw;
        there is a flush draw on this flop too that I don't have.

        On river, I still have nut closed straight on the one I had on the flop, i.e. nothing changed.

        On other river, on the river some weird straight completed.

        it is checked to me and my SPR is < 1. But it checked... should 1000% bet.

        CODEWISE:
        - if we are heads up and I am IP and checked to me, I was aggressor on turn and I have shared nuts on one river
        that I had on turn, and I was aggressor on turn, I should bet on river.



        Ahh shit, 4 on river misdetected as ace, but I still have nut straight on other river, and should bet just based
        on that.
        Ahh also on other river 2 misdetected as 12.

        TODO: **** V IMPORTANT ********
        Need to look at river nums detection****

        It is betting if I correct it*
        """
        my_position = 6
        num_list = [13, 12, 11, 9, 8, 8]
        suit_list = ['C', 'C', 'D', 'H', 'S', 'D']
        big_blind = 0.2

        pot_size = 22.2
        total_pot_incl_bets = 22.2
        biggest_bet = 0
        chips_detection = {6: False, 1: False, 2: False, 3: False, 4: False, 5: False}
        guy_to_right_bet_size = False
        has_it_been_three_bet = False
        fold_tracker = {1: False, 2: True, 3: True, 4: True, 5: True, 6: False}
        no_players_to_act_ahead_of_me = 0
        no_players_in_pot = 2
        my_SPR_before_any_betting = 0.81
        SPR_of_table_not_including_me = {1: 1.61, 2: 0.0, 3: 0.0, 4: 0.0, 5: 0.0}
        stack_tracker_start_of_street = {6: 17.9, 1: 35.84, 2: 0, 3: 0, 4: 0, 5: 0}
        stack_tracker_my_turn_on_river = {}
        am_i_in_position_to_bettor = False
        extra_information = {'my_on_flop_action': 'BET', 'i_bet_on_flop': True, 'opp_bet_on_flop': False,
                             'checked_on_flop': False, 'pos_of_bettor_on_flop': None, 'i_bet_on_turn': True,
                             'opp_bet_on_turn': False, 'checked_on_turn': False, 'pos_of_bettor_on_turn': None,
                             'my_on_river_action': 'CALL'}


        flop1, flop2 = [[13, 'S'], [11, 'S'], [8, 'C']], [[12, 'D'], [10, 'D'], [8, 'H']]
        turn1, turn2 = [[13, 'S'], [11, 'S'], [8, 'C'], [7, 'D']], [[12, 'D'], [10, 'D'], [8, 'H'], [6, 'S']]
        river1, river2 = [[13, 'S'], [11, 'S'], [8, 'C'], [7, 'D'], [4, 'C']], [[12, 'D'], [10, 'D'], [8, 'H'], [6, 'S'], [2, 'C']]

        pos_of_bettor_on_turn = None
        hand_ratings_river1, hand_ratings_river2, hand_ratings_river1_summary, hand_ratings_river2_summary = self.set_up_fill_river_ratings(
            num_list, suit_list, river1, river2, my_position, extra_information)

        action_on_river, check_raise_hand_condition = self.analyse_river(guy_to_right_bet_size, pot_size,
                                                                         my_position, num_list, suit_list,
                                                                         big_blind,
                                                                         hand_ratings_river1, hand_ratings_river2,
                                                                         hand_ratings_river1_summary,
                                                                         hand_ratings_river2_summary,
                                                                         extra_information,
                                                                         no_players_to_act_ahead_of_me,
                                                                         my_SPR_before_any_betting,
                                                                         has_it_been_three_bet,
                                                                         no_players_in_pot, river1, river2,
                                                                         flop1, flop2, turn1, turn2,
                                                                         SPR_of_table_not_including_me,
                                                                         am_i_in_position_to_bettor,
                                                                         pos_of_bettor_on_turn, chips_detection)
        breakpoint()
        assert action_on_river == 'BET'
        assert not check_raise_hand_condition

# scenario3 59:30
    def test_bot_run_scenario3(self):
        """
        It is full-ring on the turn and checked around, I had nut straight on turn.

        On river, someone bets (I am in position to him but I don't think it matters).
        I still have nut straight on the board I had nut straight on turn, and nothing on other board,
        I should call any bet, and fold to any raise.
        """
        my_position = 3
        num_list = [10, 8, 7, 7, 4, 2]
        suit_list = ['D', 'S', 'C', 'D', 'S', 'H']
        big_blind = 0.2

        pot_size = 1.5
        chips_detection = {3: False, 4: False, 5: False, 6: False, 1: True, 2: False}
        guy_to_right_bet_size = True
        has_it_been_three_bet = False
        fold_tracker = {4: False, 5: False, 6: False, 1: False, 2: True, 3: False}
        no_players_to_act_ahead_of_me = 3
        no_players_in_pot = 5
        my_SPR_before_any_betting = 17.57
        SPR_of_table_not_including_me = {4: 52.8, 5: 21.05, 6: 19.5, 1: 24.83, 2: 11.5}
        stack_tracker_start_of_street = {3: 26.36, 4: 79.2, 5: 31.58, 6: 29.25, 1: 37.25, 2: 17.25}
        stack_tracker_my_turn_on_river = {3: 26.36, 4: 79.2, 5: 31.58, 6: 29.25, 1: 35.75, 2: 0}
        am_i_in_position_to_bettor = True
        extra_information = {'my_on_flop_action': 'CALL', 'i_bet_on_flop': False, 'opp_bet_on_flop': False,
                             'checked_on_flop': True, 'pos_of_bettor_on_flop': None, 'i_bet_on_turn': False,
                             'opp_bet_on_turn': False, 'checked_on_turn': True, 'pos_of_bettor_on_turn': None,
                             'my_on_river_action': 'FOLD'}

        flop1, flop2 =[[5, 'H'], [3, 'C'], [2, 'D']], [[14, 'H'], [13, 'S'], [6, 'C']]
        turn1, turn2 = [[6, 'H'], [5, 'H'], [3, 'C'], [2, 'D']], [[14, 'H'], [13, 'S'], [6, 'C'], [4, 'C']]
        river1, river2 = [[10, 'C'], [6, 'H'], [5, 'H'], [3, 'C'], [2, 'D']], [[14, 'H'], [13, 'S'], [13, 'C'], [6, 'C'], [4, 'C']]

        pos_of_bettor_on_turn = None
        hand_ratings_river1, hand_ratings_river2, hand_ratings_river1_summary, hand_ratings_river2_summary = self.set_up_fill_river_ratings(
            num_list, suit_list, river1, river2, my_position, extra_information)

        action_on_river, check_raise_hand_condition = self.analyse_river(guy_to_right_bet_size, pot_size,
                                                                         my_position, num_list, suit_list,
                                                                         big_blind,
                                                                         hand_ratings_river1, hand_ratings_river2,
                                                                         hand_ratings_river1_summary,
                                                                         hand_ratings_river2_summary,
                                                                         extra_information,
                                                                         no_players_to_act_ahead_of_me,
                                                                         my_SPR_before_any_betting,
                                                                         has_it_been_three_bet,
                                                                         no_players_in_pot, river1, river2,
                                                                         flop1, flop2, turn1, turn2,
                                                                         SPR_of_table_not_including_me,
                                                                         am_i_in_position_to_bettor,
                                                                         pos_of_bettor_on_turn, chips_detection)
        breakpoint()
        assert action_on_river == 'BET'
        assert not check_raise_hand_condition