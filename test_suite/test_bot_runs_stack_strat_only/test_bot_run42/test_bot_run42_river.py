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
                      my_SPR_before_any_betting, has_it_been_three_bet, player_plaques, SPR_of_table,
                      no_players_in_pot, total_pot_including_bets, river1, river2, fold_tracker,
                      flop1, flop2, turn1, turn2, SPR_of_table_not_including_me):
        # below are not relevant to what I am testing, so 'mock' them out
        AMHOF = FillHandOnFlop(num_list, suit_list, flop1, flop2, my_position, extra_information)
        AMHOT = FillMyHandOnTurn(num_list, suit_list, turn1, turn2, extra_information)
        AMHOR = FillMyHandOnRiver(num_list, suit_list, river1, river2)
        AFD = AnalyseRiverDecision(guy_to_right_bet_size, pot_size, num_list, suit_list, river1, river2)
        action_on_flop, check_raise_hand_condition = AFD.analyse_my_hand_against_river(fold_tracker, my_position, guy_to_right_bet_size, extra_information,
                                                                                       AMHOF, AMHOT, AMHOR, no_players_to_act_ahead_of_me,
                                                                                       hand_ratings_river1, hand_ratings_river2,
                                                                                       hand_ratings_river1_summary, hand_ratings_river2_summary,
                                                                                       has_it_been_three_bet, no_players_in_pot,
                                                                                       my_SPR, my_SPR_before_any_betting, SPR_of_table_not_including_me)

        return action_on_flop, check_raise_hand_condition


class TestScenarios(TestFlopScenarios):

    # bot_run42 38:38
    def test_bot_run_scenario1(self):
        """
        I have overhouse on the river, made on previous streets, and SPR is low on the river,
        should never be folding- now it is just getting it in with the code I added,
        which is right given the small SPR left to play for.
        """
        guy_to_right_bet_size = 10
        pot_size = 130.2
        total_pot_including_bets = 185
        my_position = 5
        num_list = [13, 7, 4, 4, 3, 2]
        suit_list = ['C', 'S', 'H', 'C', 'H', 'D']
        big_blind = 0.4
        fold_tracker = {1:False, 2: True, 3: True, 4: False, 5:False, 6: True}

        flop1, flop2 = [[7,'C'], [5,'C'], [4,'S']], [[11,'D'], [8, 'C'], [6,'S']]
        turn1, turn2 = [[7,'C'], [5,'C'], [4,'S'], [2, 'H']], [[14,'C'], [11,'D'], [8, 'C'], [6,'S']]
        river1, river2 = [[7,'C'], [5,'C'], [4,'S'], [2, 'H'], [2, 'S']], [[14,'C'], [12, 'S'], [11,'D'], [8, 'C'], [6,'S']]
        extra_information = {'opp_bet_on_turn':True}
        no_players_to_act_ahead_of_me = 0
        my_SPR = 0.25
        my_SPR_before_any_betting = 0.25
        has_it_been_three_bet = True
        player_plaques = {1:'pink', 2: 'grey', 3: 'grey', 4: 'pink', 5:None, 6: 'grey'}
        SPR_of_table = {1:0, 2: 0, 3: 0, 4: 0, 5:0.25, 6: 0}
        no_players_in_pot = 3
        SPR_of_table_not_including_me = {plyr: SPR_of_table[plyr] for plyr in SPR_of_table if plyr != my_position}

        hand_ratings_river1, hand_ratings_river2, hand_ratings_river1_summary, hand_ratings_river2_summary = self.set_up_fill_river_ratings(num_list, suit_list, river1, river2, my_position, extra_information)

        action_on_river, check_raise_hand_condition = self.analyse_river(guy_to_right_bet_size, pot_size, my_position, num_list, suit_list, big_blind,
                                                                         hand_ratings_river1, hand_ratings_river2, hand_ratings_river1_summary, hand_ratings_river2_summary,
                                                                         extra_information, no_players_to_act_ahead_of_me, my_SPR,
                                                                         my_SPR_before_any_betting, has_it_been_three_bet, player_plaques,SPR_of_table,
                                                                         no_players_in_pot, total_pot_including_bets, river1, river2, fold_tracker,
                                                                         flop1, flop2, turn1, turn2, SPR_of_table_not_including_me)
        breakpoint()
        assert action_on_river == 'CALL'
        assert not check_raise_hand_condition

 # bot_run42 NOT an ACTUAL scenario in this bot_run
    def test_bot_run_scenario2(self):
        """
        Semi-bluffing;

        This is not a scenario, in this bot_run, but one similar to this one made me add this.
        It is one where we are heads up.

        Code the following:
        SPR <= 1 on the river, HEADS UP, checked to me (or even if I am OOP).
        I bet on turn and it was called.

        On the turn a straight completed on one turn (wasn't there on the flop). - not sure if it's relevant whether the straight was there on flop.
        I have set on that board or non-nut straight.
        And nothing completed on other board on the turn.

        OOP, check, call. And see what happens on river, as per below.
        You are hoping to check it

        I bet IN POSITION and opp calls, then:

        On river, nothing changes on that board with the straight:
            - if you are in position and checked to you -> BET
            - if you are OOP, check and it is BET tricky one; CALL if I have ANYTHING on the other board that completed,
            otherwise FOLD.


        Any more players and I would want to be tighter? - I think? But then again if I have nut straight and SPR is 1 on the river.
        I would want to BET, because if someone had nut straight on the turn, they would have BET?? or Raised?
        """
        guy_to_right_bet_size = 10
        pot_size = 20
        total_pot_including_bets = 20
        my_position = 6
        num_list = [6, 4, 4, 3, 3, 2]
        suit_list = ['C', 'S', 'H', 'C', 'H', 'D']
        big_blind = 0.4
        fold_tracker = {1:True, 2: True, 3: True, 4: True, 5:False, 6: False}

        flop1, flop2 = [[14, 'H'], [7,'C'], [5,'C']], [[14,'C'], [10, 'S'], [8, 'C']]
        turn1, turn2 = [[14, 'H'], [7,'C'], [5,'C'], [4,'S']], [[14,'C'], [10, 'S'], [8, 'C'], [6, 'D']]
        river1, river2 = [[14, 'H'], [7,'C'], [5,'C'], [4,'S'], [2, 'H']], [[14,'C'], [11,'D'], [10, 'S'], [8, 'C'], [6,'C']]
        extra_information = {'i_bet_on_turn':True}
        no_players_to_act_ahead_of_me = 0
        my_SPR = 1
        my_SPR_before_any_betting = 1
        has_it_been_three_bet = False
        player_plaques = {1:'grey', 2: 'grey', 3: 'grey', 4: 'grey', 5:'blue', 6: None}
        SPR_of_table = {1:0, 2: 0, 3: 0, 4: 0, 5:1, 6: 0.4}
        no_players_in_pot = 2
        SPR_of_table_not_including_me = {plyr: SPR_of_table[plyr] for plyr in SPR_of_table if plyr != my_position}

        hand_ratings_river1, hand_ratings_river2, hand_ratings_river1_summary, hand_ratings_river2_summary = self.set_up_fill_river_ratings(num_list, suit_list, river1, river2, my_position, extra_information)

        action_on_river, check_raise_hand_condition = self.analyse_river(guy_to_right_bet_size, pot_size, my_position, num_list, suit_list, big_blind,
                                                                         hand_ratings_river1, hand_ratings_river2, hand_ratings_river1_summary, hand_ratings_river2_summary,
                                                                         extra_information, no_players_to_act_ahead_of_me, my_SPR,
                                                                         my_SPR_before_any_betting, has_it_been_three_bet, player_plaques,SPR_of_table,
                                                                         no_players_in_pot, total_pot_including_bets, river1, river2, fold_tracker,
                                                                         flop1, flop2, turn1, turn2, SPR_of_table_not_including_me)
        breakpoint()
        assert action_on_river == 'CALL'
        assert not check_raise_hand_condition
