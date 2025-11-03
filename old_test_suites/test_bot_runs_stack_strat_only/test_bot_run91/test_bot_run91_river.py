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

    # 1:40
    # bot_run91 scenario1
    def test_bot_run_scenario1(self):
        """
        In the scenario it never got to the river because everyone folded.
        It got to the turn where I bet last to act and everyone folded.

        But I want to play it out depending on difference scenarios.

        I'll pretend one person called in terms of the pot.

        Scenarios I'll cover, on turn I had top set nothing completed one turn
        other run I have second nut straight with second nut flush draw.
        Checked to me on the turn.
        Scenario1:
            - Weird straight completed on river1 (see below what weird straight I am adding)
             nothing changed on river2 where I have second nut straight
             (Currently bets if checked to on the river and calls a bet!
              Calls a 3-bet??- yes if <=3 players in pot otherwise it FOLDs)
        Scenario2:
            - Flush completed on river2 and some straight completed on river1
        Scenario3:
            - Straight changes on river2 and straight completes on river1

        THe SPR is shallow in the scenario, but I'm going to change it to make it not
        so shallow.

        Regardless, if opp checks I am betting.

        How do I respond if opp bets into me on river.
        (On river1, the only straights I would consider normal straight is if 9 or A hit.

        Adding:
            - if two straight draws avail, and the smaller one has three gaps.
              and it completes, then that is an non-obv straight completing.
            - if the bigger one completes, and there is no gaps, K Q, and a J or 10 hits.
        """
        my_position = 6
        num_list = [13, 13, 10, 10, 6, 4]
        suit_list = ['H', 'C', 'H', 'D', 'H', 'D']
        big_blind = 0.1

        pot_size = 7.5
        total_pot_including_bets = 7.5
        guy_to_right_bet_size = 10
        has_it_been_three_bet = True
        player_plaques = {5: 'grey', 6: None, 1: 'blue', 2: 'grey', 3: 'grey', 4: 'grey'}
        fold_tracker = {6: False, 1: False, 2: True, 3: True, 4: True, 5: True}
        no_players_to_act_ahead_of_me = 0
        no_players_in_pot = 2
        my_SPR = 3.3
        my_SPR_before_any_betting = 3.3
        stack_tracker = {5: 0, 6: 8.45, 1: 0, 2: 0, 3: 0, 4: 0}
        SPR_of_table_not_including_me ={5: 0, 6: 3.1, 1: 0.0, 2: 0.0, 3: 0.0, 4: 0}
        am_i_in_position_to_bettor =False
        extra_information = {'my_on_flop_action': 'CALL', 'i_bet_on_flop': False, 'opp_bet_on_flop': False, 'checked_on_flop': True, 'i_bet_on_turn': True, 'opp_bet_on_turn': False, 'checked_on_turn': False, 'my_on_river_action': 'BET'}

        flop1, flop2 = [[12, 'C'], [7, 'D'], [3, 'H']], [[9, 'H'], [7, 'H'], [5, 'S']]
        turn1, turn2 = [[13, 'S'], [12, 'C'], [7, 'D'], [3, 'H']], [[9, 'H'], [8, 'C'],  [7, 'H'], [5, 'S']]
        # Scenario1
        river1, river2 = [[13, 'S'], [12, 'C'], [7, 'D'], [4, 'D'], [3, 'H']], [[9, 'H'], [8, 'C'],  [7, 'H'], [5, 'S'], [4, 'C']]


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

    # 1:40
    # bot_run91 scenario2
    def test_bot_run_scenario2(self):
        """
        Scenario2:
            - Flush completed on river2 and an obvious straight completed on river1
                (see below what I count as obvious)
                (I am Check folding, when I should be BET calling).
                (ADDING:
                    - if I hit second nut flush which wasn't there on the turn
                    and I have some set on a straight completing board on the other river, then call.
                    FOLD to a 3-bet.
                    BET if checked to me.)
        """
        my_position = 6
        num_list = [13, 13, 10, 10, 6, 4]
        suit_list = ['H', 'C', 'H', 'D', 'H', 'D']
        big_blind = 0.1

        pot_size = 7.5
        total_pot_including_bets = 7.5
        guy_to_right_bet_size = 0
        has_it_been_three_bet = False
        player_plaques = {5: 'grey', 6: None, 1: 'blue', 2: 'grey', 3: 'grey', 4: 'grey'}
        fold_tracker = {6: False, 1: False, 2: True, 3: True, 4: True, 5: True}
        no_players_to_act_ahead_of_me = 0
        no_players_in_pot = 2
        my_SPR = 3.3
        my_SPR_before_any_betting = 3.3
        stack_tracker = {5: 0, 6: 8.45, 1: 0, 2: 0, 3: 0, 4: 0}
        SPR_of_table_not_including_me ={5: 0, 6: 3.1, 1: 0.0, 2: 0.0, 3: 0.0, 4: 0}
        am_i_in_position_to_bettor =False
        extra_information = {'my_on_flop_action': 'CALL', 'i_bet_on_flop': False, 'opp_bet_on_flop': False, 'checked_on_flop': True, 'i_bet_on_turn': True, 'opp_bet_on_turn': False, 'checked_on_turn': False, 'my_on_river_action': 'BET'}

        flop1, flop2 = [[12, 'C'], [7, 'D'], [3, 'H']], [[9, 'H'], [7, 'H'], [5, 'S']]
        turn1, turn2 = [[13, 'S'], [12, 'C'], [7, 'D'], [3, 'H']], [[9, 'H'], [8, 'C'],  [7, 'H'], [5, 'S']]
        # Scenario2
        river1, river2 = [[14, 'C'], [13, 'S'], [12, 'C'], [7, 'D'], [3, 'H']], [[9, 'H'], [8, 'C'], [7, 'H'], [5, 'S'], [4, 'H']]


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

# 1:40
    # bot_run91 scenario3
    def test_bot_run_scenario3(self):
        """
        Scenario3:
            - Straight changes on river2 and straight completes on river1

        If I have second nut straight on turn and river and I was aggressor, I should call regardless of
        what the other river is.
        This is what I'll check here.

        Perfect, it is already Betting if checked to me and calling a bet and folding to three bet,
        which is what I'd do.
        """
        my_position = 6
        num_list = [13, 13, 10, 10, 6, 4]
        suit_list = ['H', 'C', 'H', 'D', 'H', 'D']
        big_blind = 0.1

        pot_size = 7.5
        total_pot_including_bets = 7.5
        guy_to_right_bet_size = 10
        has_it_been_three_bet = False
        player_plaques = {5: 'grey', 6: None, 1: 'blue', 2: 'grey', 3: 'grey', 4: 'grey'}
        fold_tracker = {6: False, 1: False, 2: True, 3: True, 4: True, 5: True}
        no_players_to_act_ahead_of_me = 0
        no_players_in_pot = 2
        my_SPR = 3.3
        my_SPR_before_any_betting = 3.3
        stack_tracker = {5: 0, 6: 8.45, 1: 0, 2: 0, 3: 0, 4: 0}
        SPR_of_table_not_including_me ={5: 0, 6: 3.1, 1: 0.0, 2: 0.0, 3: 0.0, 4: 0}
        am_i_in_position_to_bettor =False
        extra_information = {'my_on_flop_action': 'CALL', 'i_bet_on_flop': False, 'opp_bet_on_flop': False, 'checked_on_flop': True, 'i_bet_on_turn': True, 'opp_bet_on_turn': False, 'checked_on_turn': False, 'my_on_river_action': 'BET'}

        flop1, flop2 = [[12, 'C'], [7, 'D'], [3, 'H']], [[9, 'H'], [7, 'H'], [5, 'S']]
        turn1, turn2 = [[13, 'S'], [12, 'C'], [7, 'D'], [3, 'H']], [[9, 'H'], [8, 'C'],  [7, 'H'], [5, 'S']]
        # Scenario3
        river1, river2 = [[14, 'C'], [13, 'S'], [12, 'C'], [7, 'D'], [3, 'H']], [[9, 'H'], [8, 'C'], [7, 'H'], [5, 'S'], [4, 'H']]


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

    # 7:42
    # bot_run91 scenario4
    def test_bot_run_scenario4(self):
        """
        If I hit some house on turn and it was checked around, on river if I am last or second
        last to act, and it was just BET and not three-bet, then CALL.

        Need to sort out no_players_to_act_ahead_of_me.
        On the river it is detected as 4... when it is actually 0 in game.

        At the moment it is just counting number of players between me and the button going clockwise.
        """
        my_position = 2
        num_list = [13, 8, 7, 5, 3, 2]
        suit_list = ['D', 'S', 'H', 'H', 'H', 'S']
        big_blind = 0.1

        pot_size = 0.72
        total_pot_including_bets = 0.72
        guy_to_right_bet_size = 10
        has_it_been_three_bet = False
        player_plaques = {2: 'grey', 3: 'grey', 4: 'grey', 5: 'grey', 6: 'grey', 1: 'grey'}
        fold_tracker = {3: False, 4: False, 5: False, 6: False, 1: False, 2: False}
        no_players_to_act_ahead_of_me = 0
        no_players_in_pot = 6
        my_SPR = 27.61111111111111
        my_SPR_before_any_betting = 27.61111111111111
        stack_tracker = {2: 19.88, 3: 12.74, 4: 9.77, 5: 18.59, 6: 13.98, 1: 12.8}
        SPR_of_table_not_including_me = {2: 0, 3: 17.694444444444446, 4: 13.569444444444445, 5: 25.819444444444446,
                                         6: 19.416666666666668, 1: 17.77777777777778}
        am_i_in_position_to_bettor = False
        extra_information = {'my_on_flop_action': 'CALL', 'i_bet_on_flop': False, 'opp_bet_on_flop': False,
                             'checked_on_flop': True, 'i_bet_on_turn': False, 'opp_bet_on_turn': False,
                             'checked_on_turn': True, 'my_on_river_action': 'CALL'}

        flop1, flop2 = [[11, 'S'], [11, 'D'], [6, 'H']], [[11, 'C'], [5, 'D'], [3, 'D']]
        turn1, turn2 = [[11, 'S'], [11, 'D'], [6, 'H'], [4, 'H']], [[11, 'C'], [5, 'D'], [5, 'S'], [3, 'D']]
        river1, river2 = [[11, 'S'], [11, 'D'], [6, 'H'], [4, 'H'], [3, 'C']], [[11, 'C'], [6, 'S'], [5, 'D'], [5, 'S'], [3, 'D']]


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