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
        SHOULD BET heads up as a bluff if you look a his hand and how it was played, and the flushes completing.

        If he had a flush I really don't think he would check!
        This is quite a rare situation, so I would want lots of diamonds (or the flush card on the boards; let's say at least 5).

        I bet on the turn.

        *******
        THIS IS THE REASON BEHIND BETTING
        N.B. on the turn straight completed; often when people have nut straight OOP they call bets.
        So when nuts change and it is checked to you, and SPR permits, you should BET if you don't have much.
        ********


        CODEWISE:
        - Heads up, I bet on turn (or opponent bet on turn?)
        - straights were completed on turn.
        - On river BOTH flush draws (same one) completed on the river.
        Checked to me, SPR in this case is around 2 for me and more for opp, I would say SPR >= 1 pot it? YES.

        Can consider checking if I have straight for example? Or still just bet, I have top two one river
        no straights completed, other one I have non-nut straight.
        Of course both same flushes completed, crucially with Ace of D on river, and K of D was on flop.
        (On second thought not so sure if it is crucial for A or K of the flush to have hit), if you
        look at the reason I am betting.

        """
        my_position = 5
        num_list = [14, 13, 9, 8, 7, 5]
        suit_list = ['S', 'S', 'D', 'H', 'C', 'H']
        big_blind = 1.0

        pot_size = 84
        chips_detection = {6: False, 1: False, 2: False, 3: False, 4: False, 5: False}
        guy_to_right_bet_size = False
        has_it_been_three_bet = False
        no_players_to_act_ahead_of_me = 0
        no_players_in_pot = 2
        my_SPR_before_any_betting = 2
        SPR_of_table_not_including_me = {6:0, 2: 0.0, 3: 0.0, 4: 5}
        am_i_in_position_to_bettor = False
        extra_information = {'my_on_flop_action': 'CALL', 'i_bet_on_flop': True, 'opp_bet_on_flop': False,
                             'checked_on_flop': False, 'pos_of_bettor_on_flop': 5, 'i_bet_on_turn': True,
                             'opp_bet_on_turn': False, 'checked_on_turn': False, 'pos_of_bettor_on_turn': 5}


        flop1, flop2 = [[12, 'S'], [10, 'D'], [6, 'D']], [[13, 'D'], [7, 'S'], [6, 'S']]
        turn1, turn2 = [[12, 'S'], [10, 'D'], [9, 'H'], [6, 'D']], [[13, 'D'], [7, 'S'], [6, 'S'], [2, 'D']]
        river1, river2 = [[12, 'S'], [10, 'D'], [9, 'H'], [7, 'D'], [6, 'D']], [[14, 'D'], [13, 'D'], [7, 'S'], [6, 'S'], [2, 'D']]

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
