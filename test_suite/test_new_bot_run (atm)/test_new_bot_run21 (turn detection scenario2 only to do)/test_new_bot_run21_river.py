from analyse_my_hand_on_flop_turn_river.fill_my_hand_on_flop import FillHandOnFlop
from analyse_my_hand_on_flop_turn_river.fill_my_hand_on_turn import FillMyHandOnTurn
from analyse_my_hand_on_flop_turn_river.fill_my_hand_on_river import (FillMyHandOnRiver)
from analyse_my_hand_on_flop_turn_river.analyse_my_hand_on_river import AnalyseRiverDecision


class TestFlopScenarios:

    def set_up_fill_river_ratings(self, num_list, suit_list, river1, river2, my_position, extra_information, AMHOT, AMHOF):
        AMHOR = FillMyHandOnRiver(num_list, suit_list, river1, river2, AMHOT, AMHOF)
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
        AMHOR = FillMyHandOnRiver(num_list, suit_list, river1, river2, AMHOT, AMHOF)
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

    # scenario1 15:02
    def test_bot_run_scenario1(self):
        """
        TODO: not added yet below is from another bot run.

        TODO: the time above is not right, find the scenario, it is a VERY good one.
            that I should incorporate in my play as a bluff.

        NOTHING TO ADD, but maybe. See the situation where the last guy to acts on the river
        after nuts change BETs and get's others to fold.

        Note the follow up from the turn where he wasn't the one who BET, but someone else and
        the other river where nut straight had completed on the turn didn't change, but guy
        didn't bet on river either and his SPR was around 1, surely he would if he had the nut straight.
        """
        my_position = 1
        num_list = [13, 12, 9, 8, 5, 4]
        suit_list = ['D', 'D', 'H', 'D', 'D', 'C']
        big_blind = 1

        pot_size = 18
        chips_detection = {6: False, 1: False, 2: False, 3: False, 4: False, 5: False}
        guy_to_right_bet_size = False
        has_it_been_three_bet = False
        no_players_to_act_ahead_of_me = 1
        no_players_in_pot = 2
        my_SPR_before_any_betting = 13
        SPR_of_table_not_including_me = {6:0, 2: 0.0, 3: 0.0, 4: 0.0, 5:15}
        am_i_in_position_to_bettor = False
        extra_information = {'my_on_flop_action': 'CALL', 'i_bet_on_flop': False, 'opp_bet_on_flop': True,
                             'checked_on_flop': False, 'pos_of_bettor_on_flop': 5, 'i_bet_on_turn': False,
                             'opp_bet_on_turn': False, 'checked_on_turn': False, 'pos_of_bettor_on_turn': None}


        flop1, flop2 = [[14, 'S'], [11, 'D'], [3, 'S']], [[8, 'H'], [8, 'C'], [5, 'H']]
        turn1, turn2 = [[14, 'S'], [11, 'D'], [4, 'H'], [3, 'S']], [[8, 'H'], [8, 'C'], [7, 'D'], [5, 'H']]
        river1, river2 = [[14, 'S'], [13, 'C'], [11, 'D'], [4, 'H'], [3, 'S']], [[12, 'C'], [8, 'H'], [8, 'C'], [7, 'D'], [5, 'H']]

        pos_of_bettor_on_turn = None
        AMHOF = FillHandOnFlop(num_list, suit_list, flop1, flop2, my_position, extra_information)
        AMHOT = FillMyHandOnTurn(num_list, suit_list, turn1, turn2, extra_information, AMHOF)
        hand_ratings_river1, hand_ratings_river2, hand_ratings_river1_summary, hand_ratings_river2_summary = self.set_up_fill_river_ratings(
            num_list, suit_list, river1, river2, my_position, extra_information, AMHOT, AMHOF)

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


# scenario1 34:39
    def test_bot_run_scenario2(self):
        """
        Look from turn to river then SPR.

        Heads up, think about what opp could be calling with.
        And you have double flush on river.

        CODEWISE:
        - on turn straight(s) completed on both flops, and myself or opp was aggressor.
        - and we are heads up on the river, and BOTH flushes complete,
        and I have two flushes
        - SPR <= 1.5 between myself and opp -> BET
        - We are heads up of course** or if multi-way I am LAST to act
        otherwise check (calling? - if I am closing the action)

        N.B. check that they are DIFFERENT flushes.

        ADDING ALSO, if short-handed and I am last to act, checked to me then BET, in same scenario as above.
        """
        my_position = 3
        num_list = [12, 10, 9, 7, 4, 2]
        suit_list = ['S', 'D', 'H', 'S', 'C', 'H']
        big_blind = 1.0

        pot_size = 54.0
        total_pot_incl_bets = 54.0
        biggest_bet = 0
        chips_detection = {3: False, 4: False, 5: False, 6: False, 1: False, 2: False}
        guy_to_right_bet_size = False
        has_it_been_three_bet = False
        fold_tracker = {4: True, 5: False, 6: True, 1: True, 2: True, 3: False}
        no_players_to_act_ahead_of_me = 1
        no_players_in_pot = 2
        my_SPR_before_any_betting = 1.23
        SPR_of_table_not_including_me = {4: 0.0, 5: 4.08, 6: 0.0, 1: 0.0, 2: 0.0}
        stack_tracker_start_of_street = {3: 66.5, 4: 0, 5: 220.07, 6: 0, 1: 0, 2: 0}
        stack_tracker_my_turn_on_river = {}
        am_i_in_position_to_bettor = False
        extra_information = {'my_on_flop_action': 'CALL', 'i_bet_on_flop': False, 'opp_bet_on_flop': False,
                             'checked_on_flop': True, 'pos_of_bettor_on_flop': None, 'i_bet_on_turn': True,
                             'opp_bet_on_turn': False, 'checked_on_turn': False, 'pos_of_bettor_on_turn': None,
                             'my_on_river_action': 'CALL'}

        flop1, flop2 = [[9, 'C'], [6, 'S'], [5, 'H']], [[11, 'H'], [8, 'D'], [6, 'C']]
        turn1, turn2 = [[10, 'S'], [9, 'C'], [6, 'S'], [5, 'H']], [[11, 'H'], [8, 'D'], [7, 'H'], [6, 'C']]
        river1, river2 = [[10, 'S'], [9, 'C'], [6, 'S'], [5, 'H'], [3, 'S']], [[13, 'H'], [11, 'H'], [8, 'D'], [7, 'H'], [6, 'C']]

        pos_of_bettor_on_turn = None
        AMHOF = FillHandOnFlop(num_list, suit_list, flop1, flop2, my_position, extra_information)
        AMHOT = FillMyHandOnTurn(num_list, suit_list, turn1, turn2, extra_information, AMHOF)
        hand_ratings_river1, hand_ratings_river2, hand_ratings_river1_summary, hand_ratings_river2_summary = self.set_up_fill_river_ratings(
            num_list, suit_list, river1, river2, my_position, extra_information, AMHOT, AMHOF)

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


# scenario3 1:31:10
    def test_bot_run_scenario3(self):
        """
        This is a continuation from the turn scenario5; where I was aggressor (hypothetically).
        Because in the bot run it checked on the turn but I think the pot_size was big enough where
        it would have BET on the turn if it was left to my bot.
        (I played this hand manually all the way).

        Interesting spot on the river.

        On the turn I had nut AKQJ10 straight one turn and other one I had middle set.

        On the river it pairs where I had the nut straight and other river straight completes,
        the AKQJ10 straight but I am blocking two of the K's.

        Tough one this one. If opp BET and I am OOP I'm not sure what to do.
        Even if I was in position I am not 100% if I should be calling it.

        I reckon it depends on SPR.

        I would call it off I reckon if heads up.
        Or if SPR is about 1 btw myself and opp and heads up, then BET I reckon.
        Only A K has me dead. practically anything else I am good likely on one board.
        Given I am blocking two Kings unlikely opp has K.

        N.B. importantly my SPR should be higher, if both SPR is around 1 pot could be quite big.
        For now let's just check call if SPR <= 1 and heads up in this scenario.

        TODO: COME BACK LATER? I DON'T MIND THE CHECK FOLD ACTUALLY IF SPR IS 1.
        THOSE ARE TERRIBLE RIVERS FOR ME.
        """
        my_position = 1
        num_list = [13, 13, 10, 10, 7, 6]
        suit_list = ['S', 'C', 'C', 'D', 'H', 'C']
        big_blind = 1.0

        pot_size = 45
        total_pot_incl_bets = 45
        biggest_bet = 0
        chips_detection = {3: False, 4: False, 5: False, 6: False, 1: False, 2: False}
        guy_to_right_bet_size = False
        has_it_been_three_bet = False
        fold_tracker = {4: True, 5: False, 6: True, 1: True, 2: True, 3: False}
        no_players_to_act_ahead_of_me = 1
        no_players_in_pot = 2
        my_SPR_before_any_betting = 10
        SPR_of_table_not_including_me = {4: 0.0, 5: 0, 6: 1.01, 1: 0.0, 2: 0.0}
        stack_tracker_start_of_street = {3: 0, 4: 0, 5: 0, 6: 1.01, 1: 0, 2: 0}
        stack_tracker_my_turn_on_river = {}
        am_i_in_position_to_bettor = False
        extra_information = {'my_on_flop_action': 'CALL', 'i_bet_on_flop': True, 'opp_bet_on_flop': False,
                             'checked_on_flop': False, 'pos_of_bettor_on_flop': None, 'i_bet_on_turn': True,
                             'opp_bet_on_turn': False, 'checked_on_turn': False, 'pos_of_bettor_on_turn': None,
                             }

        flop1, flop2 = [[14, 'C'], [12, 'C'], [5, 'S']], [[11, 'S'], [4, 'H'], [2, 'D']]
        turn1, turn2 = [[14, 'C'], [12, 'C'], [11, 'H'], [5, 'S']], [[11, 'S'], [10, 'H'], [4, 'H'], [2, 'D']]
        river1, river2 = [[14, 'H'], [14, 'C'], [12, 'C'], [11, 'H'], [5, 'S']], [[12, 'D'], [11, 'S'], [10, 'H'], [4, 'H'], [2, 'D']]

        pos_of_bettor_on_turn = None
        AMHOF = FillHandOnFlop(num_list, suit_list, flop1, flop2, my_position, extra_information)
        AMHOT = FillMyHandOnTurn(num_list, suit_list, turn1, turn2, extra_information, AMHOF)
        hand_ratings_river1, hand_ratings_river2, hand_ratings_river1_summary, hand_ratings_river2_summary = self.set_up_fill_river_ratings(
            num_list, suit_list, river1, river2, my_position, extra_information, AMHOT, AMHOF)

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