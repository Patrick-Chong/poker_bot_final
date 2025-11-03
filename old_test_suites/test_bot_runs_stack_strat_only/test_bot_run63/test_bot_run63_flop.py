from analyse_my_hand_on_flop_turn_river.fill_my_hand_on_flop import FillHandOnFlop
from analyse_my_hand_on_flop_turn_river.analyse_my_hand_on_flop import AnalyseFlopDecision


class TestFlopScenarios:

    def set_up_fill_flop_ratings(self, num_list, suit_list, flop1, flop2, my_position, extra_information):
        AMHOF = FillHandOnFlop(num_list, suit_list, flop1, flop2, my_position, extra_information)
        my_hand_rating_made_on_board1, my_hand_rating_made_on_board2, \
        my_hand_rating_draw_on_board1, my_hand_rating_draw_on_board2,\
        hand_ratings_board1_summary, hand_ratings_board2_summary = AMHOF.my_hand_ratings_on_both_flops(extra_information)
        return hand_ratings_board1_summary, hand_ratings_board2_summary, AMHOF

    def analyse_flop(self, guy_to_right_bet_size, pot_size, my_position, num_list, suit_list, big_blind,
                     hand_ratings_board1_summary, hand_ratings_board2_summary, AMHOF,
                     extra_information, no_players_to_act_ahead_of_me, my_SPR,
                     my_SPR_before_any_betting, has_it_been_three_bet, player_plaques,
                     no_players_in_pot, total_pot_including_bets, SPR_of_table_not_including_me, am_i_in_position_to_bettor):
        AFD = AnalyseFlopDecision(guy_to_right_bet_size, pot_size, my_position, num_list, suit_list, big_blind)
        action_on_flop, check_raise_hand_condition = AFD.analyse_action_on_flop(hand_ratings_board1_summary, hand_ratings_board2_summary,
                                                                                AMHOF, guy_to_right_bet_size, no_players_to_act_ahead_of_me,
                                                                                my_SPR, my_SPR_before_any_betting, extra_information, has_it_been_three_bet,
                                                                                SPR_of_table_not_including_me, my_position, player_plaques, no_players_in_pot,
                                                                                pot_size, total_pot_including_bets, am_i_in_position_to_bettor)

        return action_on_flop, check_raise_hand_condition


class TestScenarios(TestFlopScenarios):

    # bot_run63 02:25
    def test_bot_run_scenario1(self):
        """

        """
        my_position = 5
        num_list = [12, 10, 9, 7, 7, 6]
        suit_list = ['S', 'C', 'H', 'S', 'D', 'S']
        big_blind = 0.2

        flop1, flop2 = [[12, 'D'], [10, 'S'], [7, 'H']], [[8, 'H'], [6, 'D'], [5, 'D']]
        pot_size = 2.0
        total_pot_including_bets = 2.0
        guy_to_right_bet_size = 10
        has_it_been_three_bet = False
        player_plaques = {5: 'grey', 6: 'grey', 1: 'blue', 2: 'grey', 3: 'grey', 4: 'grey'}
        chips_detection = {5: False, 6: False, 1: False, 2: False, 3: False, 4: False}
        no_players_to_act_ahead_of_me = 1
        no_players_in_pot = 5
        my_SPR = 19.8
        my_SPR_before_any_betting = 19.8
        SPR_of_table_not_including_me = {5: 19.8, 6: 21.115, 1: 7.255, 2: 0.0, 3: 5.58, 4: 22.01}
        am_i_in_position_to_bettor = False
        extra_information = {'my_on_flop_action': 'BET', 'i_bet_on_flop': True, 'opp_bet_on_flop': False,
                             'checked_on_flop': False}

        hand_ratings_board1_summary, hand_ratings_board2_summary, AMHOF = self.set_up_fill_flop_ratings(num_list, suit_list, flop1, flop2, my_position, extra_information)

        action_on_flop, check_raise_hand_condition = self.analyse_flop(guy_to_right_bet_size, pot_size, my_position, num_list, suit_list, big_blind,
                                                                       hand_ratings_board1_summary, hand_ratings_board2_summary, AMHOF,
                                                                       extra_information, no_players_to_act_ahead_of_me, my_SPR,
                                                                       my_SPR_before_any_betting, has_it_been_three_bet, player_plaques,
                                                                       no_players_in_pot, total_pot_including_bets, SPR_of_table_not_including_me,
                                                                       am_i_in_position_to_bettor)
        breakpoint()
        assert action_on_flop == 'BET'
        assert not check_raise_hand_condition

    # bot_run63 08:01
    def test_bot_run_scenario2(self):
        """
        I have nut house one flop and the non-paired card on the flop one of them is on the other flop.

        I should BET if no one bet before me.

        If someone raises or something, I should consider other board.
        TODO: LATER consider other board if I have nut house and raised, and in particular if other board is paired.

        But for now, if I have nut house; let's also add that nut house where paired card is 10 or above,
        and non-paired card is 9 or above.
        THEN BET.

        Actually forget the non-paired card being on other board, I think I prefer
        coding up the above where the nut house is quite 'locked', i.e. it is unlikely to change.
        """
        my_position = 1
        num_list = [14, 13, 10, 9, 8, 6]
        suit_list = ['S', 'C', 'H', 'H', 'D', 'S']
        big_blind = 0.2

        flop1, flop2 = [[13, 'H'], [13, 'S'], [9, 'S']], [[11, 'H'], [11, 'D'], [9, 'D']]
        pot_size = 4.0
        total_pot_including_bets = 4.0
        guy_to_right_bet_size = 0
        has_it_been_three_bet = False
        player_plaques = {1: 'grey', 2: 'grey', 3: 'grey', 4: 'grey', 5: 'grey', 6: 'grey'}
        chips_detection = {1: False, 2: False, 3: False, 4: False, 5: False, 6: False}
        no_players_to_act_ahead_of_me = 4
        no_players_in_pot = 5
        my_SPR = 10.0425
        my_SPR_before_any_betting = 10.0425
        SPR_of_table_not_including_me = {1: 10.0425, 2: 14.785, 3: 18.5375, 4: 14.1175, 5: 0.0, 6: 5.6025}
        am_i_in_position_to_bettor = False
        extra_information = {'my_on_flop_action': 'CALL', 'i_bet_on_flop': False, 'opp_bet_on_flop': False,
                             'checked_on_flop': True, 'i_bet_on_turn': False, 'opp_bet_on_turn': True,
                             'checked_on_turn': False, 'my_on_river_action': 'BET'}

        hand_ratings_board1_summary, hand_ratings_board2_summary, AMHOF = self.set_up_fill_flop_ratings(num_list, suit_list, flop1, flop2, my_position, extra_information)

        action_on_flop, check_raise_hand_condition = self.analyse_flop(guy_to_right_bet_size, pot_size, my_position, num_list, suit_list, big_blind,
                                                                       hand_ratings_board1_summary, hand_ratings_board2_summary, AMHOF,
                                                                       extra_information, no_players_to_act_ahead_of_me, my_SPR,
                                                                       my_SPR_before_any_betting, has_it_been_three_bet, player_plaques,
                                                                       no_players_in_pot, total_pot_including_bets, SPR_of_table_not_including_me,
                                                                       am_i_in_position_to_bettor)
        breakpoint()
        assert action_on_flop == 'BET'
        assert not check_raise_hand_condition

    # bot_run63 09:37
    def test_bot_run_scenario3(self):
        """
        I am last to act, and have middle set (rated top set since I have top card in my hand).

        Other board is paired low board.
        THere is a very similar scenario but where instead of middle/top set, I have monster draw
        and IP, then I BET.

        ADDING:
        - So here I am adding to the monster draw basically, so that if I have top or middle set and
        last to act and checked to me then I BET as SEMI-bluff.
        """
        my_position = 6
        num_list = [14, 13, 10, 9, 4, 4]
        suit_list = ['S', 'C', 'H', 'D', 'S', 'H']
        big_blind = 0.2

        flop1, flop2 = [[10, 'D'], [4, 'D'], [2, 'S']], [[11, 'H'], [6, 'S'], [6, 'C']]
        pot_size = 5.0
        total_pot_including_bets = 5.0
        guy_to_right_bet_size = 0
        has_it_been_three_bet = False
        player_plaques = {6: 'grey', 1: 'grey', 2: 'blue', 3: 'blue', 4: 'grey', 5: 'grey'}
        chips_detection = {6: False, 1: False, 2: False, 3: False, 4: False, 5: False}
        no_players_to_act_ahead_of_me = 0
        no_players_in_pot = 5
        my_SPR = 7.8340000000000005
        my_SPR_before_any_betting = 7.8340000000000005
        SPR_of_table_not_including_me = {6: 7.8340000000000005, 1: 12.847999999999999, 2: 14.63, 3: 10.562000000000001,
                                         4: 0.0, 5: 4.282}
        am_i_in_position_to_bettor = True
        extra_information = {'my_on_flop_action': 'CALL', 'i_bet_on_flop': False, 'opp_bet_on_flop': False,
                             'checked_on_flop': True, 'i_bet_on_turn': False, 'opp_bet_on_turn': True,
                             'checked_on_turn': False, 'my_on_river_action': 'BET'}

        hand_ratings_board1_summary, hand_ratings_board2_summary, AMHOF = self.set_up_fill_flop_ratings(num_list, suit_list, flop1, flop2, my_position, extra_information)

        action_on_flop, check_raise_hand_condition = self.analyse_flop(guy_to_right_bet_size, pot_size, my_position, num_list, suit_list, big_blind,
                                                                       hand_ratings_board1_summary, hand_ratings_board2_summary, AMHOF,
                                                                       extra_information, no_players_to_act_ahead_of_me, my_SPR,
                                                                       my_SPR_before_any_betting, has_it_been_three_bet, player_plaques,
                                                                       no_players_in_pot, total_pot_including_bets, SPR_of_table_not_including_me,
                                                                       am_i_in_position_to_bettor)
        breakpoint()
        assert action_on_flop == 'BET'
        assert not check_raise_hand_condition

    # bot_run63 13:49
    def test_bot_run_scenario4(self):
        """
        Here I have nut flush draw and top two pair (three pairs actually) on one flop and other one nothing is completed.

        I have a similar scenario where if there is a BET and someone called then my turn to act with nut flush draw
        then I call.
        But similar case should be made if there are lots of players to act ahead of me,
        i.e. if no_players_to_act_ahead_of_me >= 3

        ADDING:
        - no_players_to_act_ahead_of_me is actually not calculated correctly if there is a BET!
        At the mo it just calculated the number of players not folded between me and button.
        But if there is a BET, then those who checked after the button but before the bettor are yet to act too!
        So I am adding this consideration into it.

        - With the above this should be a CALL.

        - ALso adding that if player plaque is orange but no chips detected in front of them,
        then setting player plaque to blue and saying something out loud to let me know of this.
        """
        my_position = 4
        num_list = [14, 13, 8, 6, 5, 4]
        suit_list = ['D', 'C', 'C', 'S', 'S', 'D']
        big_blind = 0.2

        flop1, flop2 = [[13, 'D'], [8, 'D'], [5, 'H']], [[11, 'H'], [10, 'D'], [4, 'C']]
        pot_size = 5.4
        total_pot_including_bets = 10.8
        guy_to_right_bet_size = 5.4
        has_it_been_three_bet = False
        player_plaques = {4: 'grey', 5: 'grey', 6: 'grey', 1: 'blue', 2: 'grey', 3: 'orange'}
        chips_detection = {4: False, 5: False, 6: False, 1: False, 2: False, 3: True}
        no_players_to_act_ahead_of_me = 3  # I manually changed this from 2 to 3, it should be even more after my changes to no_players_to_act_ahead_of_me
        no_players_in_pot = 6
        my_SPR = 7.901851851851852
        my_SPR_before_any_betting = 7.901851851851852
        SPR_of_table_not_including_me = {4: 0, 5: 0, 6: 0, 1: 5.894444444444444, 2: 0, 3: 3.548148148148148}
        am_i_in_position_to_bettor = True
        extra_information = {'my_on_flop_action': 'FOLD', 'i_bet_on_flop': False, 'opp_bet_on_flop': False,
                             'checked_on_flop': False, 'i_bet_on_turn': False, 'opp_bet_on_turn': True,
                             'checked_on_turn': False, 'my_on_river_action': 'CALL'}

        hand_ratings_board1_summary, hand_ratings_board2_summary, AMHOF = self.set_up_fill_flop_ratings(num_list,
                                                                                                        suit_list,
                                                                                                        flop1, flop2,
                                                                                                        my_position,
                                                                                                        extra_information)

        action_on_flop, check_raise_hand_condition = self.analyse_flop(guy_to_right_bet_size, pot_size, my_position,
                                                                       num_list, suit_list, big_blind,
                                                                       hand_ratings_board1_summary,
                                                                       hand_ratings_board2_summary, AMHOF,
                                                                       extra_information, no_players_to_act_ahead_of_me,
                                                                       my_SPR,
                                                                       my_SPR_before_any_betting, has_it_been_three_bet,
                                                                       player_plaques,
                                                                       no_players_in_pot, total_pot_including_bets,
                                                                       SPR_of_table_not_including_me,
                                                                       am_i_in_position_to_bettor)
        breakpoint()
        assert action_on_flop == 'CALL'
        assert not check_raise_hand_condition

    # bot_run63 14:43
    def test_bot_run_scenario5(self):
        """
        Right, it is CALLING because guy_to_right_bet_size = 0
        And that is because pot_size was detected as 210.0 instead of 2.10.

        ADDING:
        - So should adding chips_detection to guy_to_right_bet_size.
        - And also check that pot_size <= total_pot_incl_bets
        And if pot_size is bigger and no one has BET (by checking chips_detection, then set it to total_pot_incl_bets)

        Issue with the second of the above is that pot_size is used in total_pot_incl_bets.
        So instead of the second part above, I will just say that if pot_size >= 100X big_blind X6, then divide pot_size by 100.
        Since it has misdetected the decimal place in the wrong place.
        """
        my_position = 2
        num_list = [12, 11, 8, 4, 2, 2]
        suit_list = ['D', 'D', 'S', 'C', 'C', 'D']
        big_blind = 0.2

        flop1, flop2 = [[13, 'C'], [7, 'C'], [5, 'H']], [[14, 'D'], [11, 'C'], [4, 'D']]
        pot_size = 210.0
        total_pot_including_bets = 4.2
        guy_to_right_bet_size = 0
        has_it_been_three_bet = False
        player_plaques = {2: 'grey', 3: 'grey', 4: 'grey', 5: 'grey', 6: 'grey', 1: 'orange'}
        chips_detection = {2: False, 3: False, 4: False, 5: False, 6: False, 1: True}
        no_players_to_act_ahead_of_me = 4
        no_players_in_pot = 6
        my_SPR = 10.114285714285714
        my_SPR_before_any_betting = 10.114285714285714
        SPR_of_table_not_including_me = {2: 10.114285714285714, 3: 2.4619047619047616, 4: 16.816666666666666,
                                         5: 7.3999999999999995, 6: 10.164285714285713, 1: 5.642857142857142}
        am_i_in_position_to_bettor = True
        extra_information = {'my_on_flop_action': 'CALL', 'i_bet_on_flop': False, 'opp_bet_on_flop': False,
                             'checked_on_flop': True, 'i_bet_on_turn': False, 'opp_bet_on_turn': False,
                             'checked_on_turn': True, 'my_on_river_action': 'CALL'}

        hand_ratings_board1_summary, hand_ratings_board2_summary, AMHOF = self.set_up_fill_flop_ratings(num_list,
                                                                                                        suit_list,
                                                                                                        flop1, flop2,
                                                                                                        my_position,
                                                                                                        extra_information)

        action_on_flop, check_raise_hand_condition = self.analyse_flop(guy_to_right_bet_size, pot_size, my_position,
                                                                       num_list, suit_list, big_blind,
                                                                       hand_ratings_board1_summary,
                                                                       hand_ratings_board2_summary, AMHOF,
                                                                       extra_information, no_players_to_act_ahead_of_me,
                                                                       my_SPR,
                                                                       my_SPR_before_any_betting, has_it_been_three_bet,
                                                                       player_plaques,
                                                                       no_players_in_pot, total_pot_including_bets,
                                                                       SPR_of_table_not_including_me,
                                                                       am_i_in_position_to_bettor)
        breakpoint()
        assert action_on_flop == 'CALL'
        assert not check_raise_hand_condition

# bot_run63 19:45
    def test_bot_run_scenario6(self):
        """
        I am last to act with second nut flush.

        I semi-bluff without the flush and something on other board.
        I think I should bet for value with second_nut flush draw - I can always fold to resistance.
        """
        my_position = 6
        num_list = [14, 13, 10, 9, 5, 3]
        suit_list = ['S', 'H', 'H', 'D', 'D', 'D']
        big_blind = 0.2

        flop1, flop2 = [[9, 'H'], [6, 'H'], [3, 'H']], [[8, 'D'], [5, 'C'], [4, 'D']]
        pot_size = 1.0
        total_pot_including_bets = 1.0
        guy_to_right_bet_size = 0
        has_it_been_three_bet = False
        player_plaques = {6: 'grey', 1: 'grey', 2: 'grey', 3: 'blue', 4: 'grey', 5: 'grey'}
        chips_detection = {6: False, 1: False, 2: False, 3: False, 4: False, 5: False}
        no_players_to_act_ahead_of_me = 0
        no_players_in_pot = 5
        my_SPR = 43.5
        my_SPR_before_any_betting = 43.5
        SPR_of_table_not_including_me = {6: 43.5, 1: 9.39, 2: 0.0, 3: 5.35, 4: 41.94, 5: 49.03}
        am_i_in_position_to_bettor = True
        extra_information = {'my_on_flop_action': 'CALL', 'i_bet_on_flop': False, 'opp_bet_on_flop': False,
                             'checked_on_flop': True, 'i_bet_on_turn': False, 'opp_bet_on_turn': True,
                             'checked_on_turn': False, 'my_on_river_action': 'FOLD'}

        hand_ratings_board1_summary, hand_ratings_board2_summary, AMHOF = self.set_up_fill_flop_ratings(num_list,
                                                                                                        suit_list,
                                                                                                        flop1, flop2,
                                                                                                        my_position,
                                                                                                        extra_information)

        action_on_flop, check_raise_hand_condition = self.analyse_flop(guy_to_right_bet_size, pot_size, my_position,
                                                                       num_list, suit_list, big_blind,
                                                                       hand_ratings_board1_summary,
                                                                       hand_ratings_board2_summary, AMHOF,
                                                                       extra_information, no_players_to_act_ahead_of_me,
                                                                       my_SPR,
                                                                       my_SPR_before_any_betting, has_it_been_three_bet,
                                                                       player_plaques,
                                                                       no_players_in_pot, total_pot_including_bets,
                                                                       SPR_of_table_not_including_me,
                                                                       am_i_in_position_to_bettor)
        breakpoint()
        assert action_on_flop == 'BET'
        assert not check_raise_hand_condition

    # bot_run63 26:09
    def test_bot_run_scenario7(self):
        """
        I have nut flush one flop and other flop paired, I am adding general logic - as it is missing-
        such that if not one before me BET, regardless of my position, I will BET.

        Later on I will add more logic if resistance is faced, for now just bet and see where it goes.

        """
        my_position = 4
        num_list = [13, 11, 8, 6, 5, 4]
        suit_list = ['S', 'D', 'H', 'D', 'H', 'S']
        big_blind = 0.2

        flop1, flop2 = [[14, 'S'], [11, 'S'], [10, 'S']], [[10, 'D'], [10, 'H'], [5, 'D']]
        pot_size = 1.0
        total_pot_including_bets = 1.0
        guy_to_right_bet_size = 0
        has_it_been_three_bet = False
        player_plaques = {4: 'grey', 5: 'grey', 6: 'grey', 1: 'blue', 2: 'grey', 3: 'grey'}
        chips_detection = {4: False, 5: False, 6: False, 1: False, 2: False, 3: False}
        no_players_to_act_ahead_of_me = 1
        no_players_in_pot = 4
        my_SPR = 40.46
        my_SPR_before_any_betting = 40.46
        SPR_of_table_not_including_me = {4: 40.46, 5: 13.21, 6: 0.0, 1: 4.22, 2: 47.9, 3: 0.0}
        am_i_in_position_to_bettor = False
        extra_information = {'my_on_flop_action': 'CALL', 'i_bet_on_flop': False, 'opp_bet_on_flop': False,
                             'checked_on_flop': True, 'i_bet_on_turn': True, 'opp_bet_on_turn': False,
                             'checked_on_turn': False, 'my_on_river_action': 'CALL'}

        hand_ratings_board1_summary, hand_ratings_board2_summary, AMHOF = self.set_up_fill_flop_ratings(num_list,
                                                                                                        suit_list,
                                                                                                        flop1, flop2,
                                                                                                        my_position,
                                                                                                        extra_information)

        action_on_flop, check_raise_hand_condition = self.analyse_flop(guy_to_right_bet_size, pot_size, my_position,
                                                                       num_list, suit_list, big_blind,
                                                                       hand_ratings_board1_summary,
                                                                       hand_ratings_board2_summary, AMHOF,
                                                                       extra_information, no_players_to_act_ahead_of_me,
                                                                       my_SPR,
                                                                       my_SPR_before_any_betting, has_it_been_three_bet,
                                                                       player_plaques,
                                                                       no_players_in_pot, total_pot_including_bets,
                                                                       SPR_of_table_not_including_me,
                                                                       am_i_in_position_to_bettor)
        breakpoint()
        assert action_on_flop == 'BET'
        assert not check_raise_hand_condition

    # bot_run63 29:20
    def test_bot_run_scenario8(self):
        """
        I am last to act, with:
        - Nut flush draw on board where straight completed, I have inside straight draw to the non-nuts if I hit that straight
        draw another higher straight completes.
        - On other board it is one-toned flush draw and I have top two pair.

        Checked to me on the flop, I should definitely BET.

        I am thinking of the minimum I would bet with, I think it would be top two pair one flop that is one-toned.
        And nut flush draw on a non-completed or straight completed board. <---- code around this, as this is drawing to the nuts.
        """
        my_position = 6
        num_list = [14, 10, 8, 6, 4, 3]
        suit_list = ['S', 'C', 'D', 'S', 'C', 'S']
        big_blind = 0.2

        flop1, flop2 = [[14, 'D'], [10, 'D'], [2, 'H']], [[11, 'H'], [10, 'S'], [7, 'S']]
        pot_size = 4.5
        total_pot_including_bets = 4.5
        guy_to_right_bet_size = 0
        has_it_been_three_bet = False
        player_plaques = {6: 'grey', 1: 'grey', 2: 'blue', 3: 'blue', 4: 'grey', 5: 'grey'}
        chips_detection = {6: False, 1: False, 2: False, 3: False, 4: False, 5: False}
        no_players_to_act_ahead_of_me = 0
        no_players_in_pot = 5
        my_SPR = 8.68888888888889
        my_SPR_before_any_betting = 8.68888888888889
        SPR_of_table_not_including_me = {6: 8.68888888888889, 1: 2.408888888888889, 2: 3.8666666666666663,
                                         3: 0.7422222222222222, 4: 17.695555555555554, 5: 0.0}
        am_i_in_position_to_bettor = True
        extra_information = {'my_on_flop_action': 'CALL', 'i_bet_on_flop': False, 'opp_bet_on_flop': False,
                             'checked_on_flop': True, 'i_bet_on_turn': False, 'opp_bet_on_turn': False,
                             'checked_on_turn': True, 'my_on_river_action': 'CALL'}

        hand_ratings_board1_summary, hand_ratings_board2_summary, AMHOF = self.set_up_fill_flop_ratings(num_list,
                                                                                                        suit_list,
                                                                                                        flop1, flop2,
                                                                                                        my_position,
                                                                                                        extra_information)

        action_on_flop, check_raise_hand_condition = self.analyse_flop(guy_to_right_bet_size, pot_size, my_position,
                                                                       num_list, suit_list, big_blind,
                                                                       hand_ratings_board1_summary,
                                                                       hand_ratings_board2_summary, AMHOF,
                                                                       extra_information, no_players_to_act_ahead_of_me,
                                                                       my_SPR,
                                                                       my_SPR_before_any_betting, has_it_been_three_bet,
                                                                       player_plaques,
                                                                       no_players_in_pot, total_pot_including_bets,
                                                                       SPR_of_table_not_including_me,
                                                                       am_i_in_position_to_bettor)
        breakpoint()
        assert action_on_flop == 'BET'
        assert not check_raise_hand_condition

    # bot_run63 30:34
    def test_bot_run_scenario9(self):
        """
        I had top two pair one flop and other was paired 'low' card.
        Checked to me and I am second last to act (IP), and I BET.

        I am semi-bluffing because it is rated as made_hand_but_pot_dominated; I've removed this now.
        As it is not drawing to the nuts.

        Someone raises properly and I call it, because:

        'I called or bet, and a small raise was detected so I am treating it as a calland calling it myself'

        The raise detection is not treating it as a proper raise.

        I've made the logic change it will treat it as a proper BET (or 3-bet in this case) now.
        """
        my_position = 5
        num_list = [14, 11, 9, 6, 4, 2]
        suit_list = ['C', 'C', 'S', 'C', 'S', 'H']
        big_blind = 0.2

        flop1, flop2 = [[7, 'D'], [5, 'D'], [5, 'H']], [[14, 'D'], [6, 'H'], [3, 'C']]
        pot_size = 2.5
        total_pot_including_bets = 2.5
        guy_to_right_bet_size = 0
        has_it_been_three_bet = False
        player_plaques = {5: 'grey', 6: 'grey', 1: 'blue', 2: 'blue', 3: 'grey', 4: 'grey'}
        chips_detection = {5: False, 6: False, 1: False, 2: False, 3: False, 4: False}
        no_players_to_act_ahead_of_me = 1
        no_players_in_pot = 5
        my_SPR = 15.8
        my_SPR_before_any_betting = 15.8
        SPR_of_table_not_including_me = {5: 15.8, 6: 4.136, 1: 8.452, 2: 1.136, 3: 31.651999999999997, 4: 0.0}
        am_i_in_position_to_bettor = False
        extra_information = {'my_on_flop_action': 'BET', 'i_bet_on_flop': True, 'opp_bet_on_flop': False,
                             'checked_on_flop': False, 'i_bet_on_turn': False, 'opp_bet_on_turn': True,
                             'checked_on_turn': False, 'my_on_river_action': 'CALL'}

        hand_ratings_board1_summary, hand_ratings_board2_summary, AMHOF = self.set_up_fill_flop_ratings(num_list,
                                                                                                        suit_list,
                                                                                                        flop1, flop2,
                                                                                                        my_position,
                                                                                                        extra_information)

        action_on_flop, check_raise_hand_condition = self.analyse_flop(guy_to_right_bet_size, pot_size, my_position,
                                                                       num_list, suit_list, big_blind,
                                                                       hand_ratings_board1_summary,
                                                                       hand_ratings_board2_summary, AMHOF,
                                                                       extra_information, no_players_to_act_ahead_of_me,
                                                                       my_SPR,
                                                                       my_SPR_before_any_betting, has_it_been_three_bet,
                                                                       player_plaques,
                                                                       no_players_in_pot, total_pot_including_bets,
                                                                       SPR_of_table_not_including_me,
                                                                       am_i_in_position_to_bettor)
        breakpoint()
        assert action_on_flop == 'BET'
        assert not check_raise_hand_condition