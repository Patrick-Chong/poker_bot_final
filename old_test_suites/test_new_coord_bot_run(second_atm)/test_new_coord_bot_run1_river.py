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
                     pos_of_bettor_on_turn, bet_tracker, chips_detection):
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

    # new_coord_bot_run1_river_scenario1
    def test_new_coord_bot_run1_scenario1(self):
        """
        Continuation from scenario 1 on the flop and then scenario 2/3/4 on the turn.

        Here I'll cover the river scenario where;
        straight completed on one flop with flush draw, say nothing changed on it on turn and river (I do not have anything on that board).
        On other board I have top two pair above ten with nut wrap on rainbow or I have nut flush draw on flop and turn.

        Here I'll cover river scenario where;
            - nothing changed on either board (straight still good from flop and I still have two pair on other board)
            (see notes at bottom of this function; all cards complete a straight).
            - flush completed on river on straight board (checked to me vs. bet into me), and my top two pair still good.


            - (No need to cover scenario where I hit nut flush or straight on river, because I'm 99% sure I'll call
            any bet if it is bet or BET myself if checked to me)

        In this unit test I'll cover nothing changing on either boards


        Interesting... on my board where I have top two pairs, literally all card complete a straight lol.

        SO, let's say weird straight completed. i.e. 2 3 7 8; I would say completed weird straights?
        Main thing here is that I BET if checked to me in this scenario. If BET into me, I don't mind a fold.

        Right it's of course checking on the river, but I'll BET if checked to me last to act heads up.

        TODO: actually initially I was thinking of coding out weird straight completing, but actually,
        what is better is if nothing changed on the completed straight board.
        And on the board where I have top two pair, if some straight draw completed, and it is checked to me,
        heads up and I am IP and I bet on turn -> BET on river.
        """
        my_position = 5
        num_list = [14, 13, 12, 11, 10, 4]
        suit_list = ['H', 'C', 'C', 'H', 'D', 'C']
        big_blind = 0.2

        pot_size = 3.5
        guy_to_right_bet_size = False
        has_it_been_three_bet = False
        no_players_to_act_ahead_of_me = 0
        no_players_in_pot = 2
        my_SPR_before_any_betting = 14.66
        SPR_of_table_not_including_me = {6: 7.0, 1: 18.94, 2: 0.0, 3: 18.66, 4: 10.49}
        am_i_in_position_to_bettor = True
        chips_detection = {1: False, 2: False, 3: False, 4: False, 5: False, 6: False}
        extra_information = {'my_on_flop_action': 'BET', 'i_bet_on_flop': True, 'opp_bet_on_flop': False,
                             'checked_on_flop': False, 'pos_of_bettor_on_flop': None, 'i_bet_on_turn': False,
                             'opp_bet_on_turn': True, 'checked_on_turn': False, 'pos_of_bettor_on_turn': 4}
        # action_on_river = CALL
        bet_tracker = {3: False, 5: False, 6: False, 2: False, 1: False}

        flop1, flop2 = [[7, 'S'], [4, 'S'], [3, 'H']], [[13, 'H'], [11, 'C'], [5, 'S']]
        turn1, turn2 = [[8, 'C'], [7, 'S'], [4, 'S'], [3, 'H']], [[13, 'H'], [11, 'C'], [6, 'H'], [5, 'S']]
        river1, river2 = [[14, 'C'], [8, 'C'], [7, 'S'], [4, 'S'], [3, 'H']], [[13, 'H'], [11, 'C'], [6, 'H'], [5, 'S'], [3, 'C']]

        pos_of_bettor_on_turn = None
        hand_ratings_river1, hand_ratings_river2, hand_ratings_river1_summary, hand_ratings_river2_summary = self.set_up_fill_river_ratings(num_list, suit_list, river1, river2, my_position, extra_information)

        action_on_river, check_raise_hand_condition = self.analyse_river(guy_to_right_bet_size, pot_size, my_position, num_list, suit_list, big_blind,
                                                                         hand_ratings_river1, hand_ratings_river2, hand_ratings_river1_summary, hand_ratings_river2_summary,
                                                                         extra_information, no_players_to_act_ahead_of_me,
                                                                         my_SPR_before_any_betting, has_it_been_three_bet,
                                                                         no_players_in_pot, river1, river2,
                                                                         flop1, flop2, turn1, turn2, SPR_of_table_not_including_me, am_i_in_position_to_bettor,
                                                                         pos_of_bettor_on_turn, bet_tracker, chips_detection)
        breakpoint()
        assert action_on_river == 'BET'
        assert not check_raise_hand_condition
