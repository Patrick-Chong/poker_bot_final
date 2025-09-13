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
                     hand_ratings_flop1_summary, hand_ratings_flop2_summary, AMHOF,
                     extra_information, no_players_to_act_ahead_of_me,
                     my_SPR_before_any_betting, has_it_been_three_bet,
                     no_players_in_pot, SPR_of_table_not_including_me, am_i_in_position_to_bettor,
                     chips_detection):
        AFD = AnalyseFlopDecision(guy_to_right_bet_size, pot_size, my_position, num_list, suit_list, big_blind)
        action_on_flop, check_raise_hand_condition = AFD.analyse_action_on_flop(hand_ratings_flop1_summary, hand_ratings_flop2_summary,
                                                                               AMHOF, guy_to_right_bet_size, no_players_to_act_ahead_of_me,
                                                                               my_SPR_before_any_betting, extra_information, has_it_been_three_bet,
                                                                               SPR_of_table_not_including_me, my_position, chips_detection, no_players_in_pot,
                                                                               pot_size, am_i_in_position_to_bettor)

        return action_on_flop, check_raise_hand_condition


class TestScenarios(TestFlopScenarios):

    # scenario1 4:14
    def test_bot_run_scenario1(self):
        """
        Nothing to do, good play, but worth reviewing.

        Heads up play OOP.

        I check raise with nut house and under house, and guy in position calls on flop and turn after I
        check raise on flop, and I bet on river and he folds. I think I was good tbh.
        But any raise on flop or turn, I'm not sure I should continue, but maybe I should.
        Worth looking at, and heads up I like this play a lot, as opp unlikely to have something
        strong on BOTH boards.
        """

    # scenario2 14:49
    def test_bot_run_scenario2(self):
        """
        I am IP full-ring (second last to act).

        I have nut flush draw and some wrap- strong wrap; J 9 8 on A 10 7.
        (check if that's considered the nut wrap? I imagine not, because of K Q J).
        (Perhaps worth coding up something like if there are multiple wraps, then second best one should also be best?

        Other flop I have two pair with top pair, it is rainbow one-toned; Q 7 5. I should defo bet this IP.

        TODO: AN IDEA; anywhere where I have good change of turning the nuts, shared or not, and I am IP
        I should be betting, especially if I have a strong hand on the other board too.
        Because I could likewise bluff if it gets heads up and I am IP.

        Yepp; changing the following in the code;
        - If I have second nut wrap, and the difference between the first and second nums is == 4.
        - Then I'll say I have nut wrap; I would play so in real life.
        """
        my_position = 5
        num_list = [14, 11, 9, 8, 5, 3]
        suit_list = ['S', 'H', 'C', 'C', 'D', 'S']
        big_blind = 0.1

        flop1, flop2 = [[12, 'H'], [7, 'D'], [5, 'S']], [[14, 'C'], [10, 'S'], [7, 'S']]
        pot_size = 0.9
        total_pot_incl_bets = 0.9
        biggest_bet = 0
        chips_detection = {5: False, 6: False, 1: False, 2: False, 3: False, 4: False}
        guy_to_right_bet_size = False
        has_it_been_three_bet = False
        fold_tracker = {6: False, 1: False, 2: False, 3: False, 4: False, 5: False}
        no_players_to_act_ahead_of_me = 1
        no_players_in_pot = 6
        my_SPR_before_any_betting = 28.17
        SPR_of_table_not_including_me = {6: 17.9, 1: 27.19, 2: 29.72, 3: 10.94, 4: 35.32}
        am_i_in_position_to_bettor = False
        extra_information = {'my_on_flop_action': 'CALL', 'i_bet_on_flop': False, 'opp_bet_on_flop': False,
                             'checked_on_flop': True, 'pos_of_bettor_on_flop': None, 'i_bet_on_turn': False,
                             'opp_bet_on_turn': False, 'checked_on_turn': True, 'pos_of_bettor_on_turn': None,
                             'my_on_river_action': 'CALL'}

        hand_ratings_board1_summary, hand_ratings_board2_summary, AMHOF = self.set_up_fill_flop_ratings(num_list,
                                                                                                        suit_list,
                                                                                                        flop1,
                                                                                                        flop2,
                                                                                                        my_position,
                                                                                                        extra_information)

        action_on_flop, check_raise_hand_condition = self.analyse_flop(guy_to_right_bet_size, pot_size, my_position,
                                                                       num_list, suit_list, big_blind,
                                                                       hand_ratings_board1_summary,
                                                                       hand_ratings_board2_summary, AMHOF,
                                                                       extra_information,
                                                                       no_players_to_act_ahead_of_me,
                                                                       my_SPR_before_any_betting,
                                                                       has_it_been_three_bet,
                                                                       no_players_in_pot,
                                                                       SPR_of_table_not_including_me,
                                                                       am_i_in_position_to_bettor, chips_detection)
        breakpoint()
        assert action_on_flop == 'BET'
        assert not check_raise_hand_condition

# scenario3  16:56
    def test_bot_run_scenario3(self):
        """
        I have 2 nums that will give me the nut straight, but it is unconventional;
        I have K Q 9 8 7 and the flop is 10 9 5
        So the J and 5 gives me the nut straight.
        (Rainbow flop)

        Other flop I have nut straight draw with second nut flush draw.

        I am IP to bettor, it has been bet not 3-bet, SPR's are high, in this case 10ish+
        I should definitely call.

        Codewise:
        - I should add the above straight draw to nut straight draw I believe; it is disguised as well. DPME
        - Then I should add the scenario above, maybe flush draw drop it to 10 or higher flush draw.
        SPR make it >= 4.
        i.e. I have nut straight draw on both flop and one flop above 10 flush draw, someone bet and I am IP to them and not 3-bet, then CALL.

        Why am I calling?
        - Big reason is that I am drawing to nuts on BOTH flops, and if I do hit it, on the turn I am setting up
        the important situation where I have nuts one turn and strong draw on other turn if nothing completed there!
        """
        my_position = 3
        num_list = [13, 12, 9, 8, 7, 2]
        suit_list = ['S', 'D', 'S', 'S', 'D', 'H']
        big_blind = 0.1

        flop1, flop2 = [[10, 'H'], [9, 'D'], [5, 'S']], [[11, 'S'], [7, 'S'], [6, 'H']]
        pot_size = 1.75
        total_pot_incl_bets = 3.5
        biggest_bet = 1.75
        chips_detection = {3: False, 4: False, 5: False, 6: False, 1: False, 2: True}
        guy_to_right_bet_size = True
        has_it_been_three_bet = False
        fold_tracker = {4: False, 5: False, 6: False, 1: True, 2: False, 3: False}
        no_players_to_act_ahead_of_me = 3
        no_players_in_pot = 5
        my_SPR_before_any_betting = 14.48
        SPR_of_table_not_including_me = {4: 8.72, 5: 20.1, 6: 14.8, 1: 0.0, 2: 17.68}
        am_i_in_position_to_bettor = True
        extra_information = {'my_on_flop_action': 'FOLD', 'i_bet_on_flop': False, 'opp_bet_on_flop': False,
                             'checked_on_flop': False, 'pos_of_bettor_on_flop': 2, 'i_bet_on_turn': True,
                             'opp_bet_on_turn': False, 'checked_on_turn': False, 'pos_of_bettor_on_turn': None,
                             'my_on_river_action': 'CALL'}

        hand_ratings_board1_summary, hand_ratings_board2_summary, AMHOF = self.set_up_fill_flop_ratings(num_list,
                                                                                                        suit_list,
                                                                                                        flop1,
                                                                                                        flop2,
                                                                                                        my_position,
                                                                                                        extra_information)

        action_on_flop, check_raise_hand_condition = self.analyse_flop(guy_to_right_bet_size, pot_size, my_position,
                                                                       num_list, suit_list, big_blind,
                                                                       hand_ratings_board1_summary,
                                                                       hand_ratings_board2_summary, AMHOF,
                                                                       extra_information,
                                                                       no_players_to_act_ahead_of_me,
                                                                       my_SPR_before_any_betting,
                                                                       has_it_been_three_bet,
                                                                       no_players_in_pot,
                                                                       SPR_of_table_not_including_me,
                                                                       am_i_in_position_to_bettor, chips_detection)
        breakpoint()
        assert action_on_flop == 'BET'
        assert not check_raise_hand_condition

    # scenario4 17:31
    def test_bot_run_scenario4(self):
        """
        I am calling in bot I would FOLD in real life.

        I have nut straight closed on flush draw flop where I don't have flush draw.
        Other board I have baby flush (below 10) and nothing else.

        N.B. What makes my hand weak is that I have all low cards, and where I have flush draw all high cards though nothing completed.

        Also I am OOP to the bettor which is the bigger thing!

        AHH IT DIDN'T RECOGNISE A BET!!
        Yes, because it is so small and I round I believe, so play higher stakes tables, 0.1/0.2 minimum.

        It is actualyl folding so nothing to do.
        """
        my_position = 2
        num_list = [7, 6, 5, 3, 2, 2]
        suit_list = ['H', 'H', 'C', 'S', 'H', 'C']
        big_blind = 0.1

        flop1, flop2 = [[5, 'S'], [4, 'S'], [3, 'C']], [[14, 'S'], [12, 'H'], [9, 'H']]
        pot_size = 0.75
        total_pot_incl_bets = 0.75
        biggest_bet = 0
        chips_detection = {2: False, 3: False, 4: False, 5: False, 6: False, 1: False}
        guy_to_right_bet_size = False
        has_it_been_three_bet = False
        fold_tracker = {3: False, 4: False, 5: False, 6: True, 1: False, 2: False}
        no_players_to_act_ahead_of_me = 3
        no_players_in_pot = 5
        my_SPR_before_any_betting = 33.59
        SPR_of_table_not_including_me = {3: 20.15, 4: 46.69, 5: 34.33, 6: 0.0, 1: 43.24}
        am_i_in_position_to_bettor = False
        extra_information = {'my_on_flop_action': 'CALL', 'i_bet_on_flop': False, 'opp_bet_on_flop': False,
                             'checked_on_flop': True, 'pos_of_bettor_on_flop': None, 'i_bet_on_turn': True,
                             'opp_bet_on_turn': False, 'checked_on_turn': False, 'pos_of_bettor_on_turn': None,
                             'my_on_river_action': 'CALL'}
        # action_on_flop = CALL

        hand_ratings_board1_summary, hand_ratings_board2_summary, AMHOF = self.set_up_fill_flop_ratings(num_list,
                                                                                                        suit_list,
                                                                                                        flop1,
                                                                                                        flop2,
                                                                                                        my_position,
                                                                                                        extra_information)

        action_on_flop, check_raise_hand_condition = self.analyse_flop(guy_to_right_bet_size, pot_size, my_position,
                                                                       num_list, suit_list, big_blind,
                                                                       hand_ratings_board1_summary,
                                                                       hand_ratings_board2_summary, AMHOF,
                                                                       extra_information,
                                                                       no_players_to_act_ahead_of_me,
                                                                       my_SPR_before_any_betting,
                                                                       has_it_been_three_bet,
                                                                       no_players_in_pot,
                                                                       SPR_of_table_not_including_me,
                                                                       am_i_in_position_to_bettor, chips_detection)
        breakpoint()
        assert action_on_flop == 'BET'
        assert not check_raise_hand_condition


# scenario4 18:46
    def test_bot_run_scenario5(self):
        """
        Come back later;

        I have nut house on Q Q 8, but other board also completed J J 7, and I have 8 9 10, but not trips or anything else.
        Full ring, last to act on button bets, and I fold·

        I should defo be calling, and seeing what happens on turn, and if I hit some straihgt or even if not, see what opp
        wants to do.
        Q Q 8 good chance won't change nuts.
        """


# scenario4 26:48
    def test_bot_run_scenario6(self):
        """
        I have a very very strong hand, checking that I am raising, as it is heads up and opp bet.

        It's only calling... I should get this in, in ALL SCENARIOS.

        I have top set with flush draw above ten one flop; nothing completed.
        Other flop I have bottom set with open-ended straight draw.
        """
        my_position = 6
        num_list = [12, 11, 10, 10, 5, 5]
        suit_list = ['C', 'S', 'S', 'C', 'S', 'H']
        big_blind = 2

        flop1, flop2 = [[10, 'D'], [4, 'C'], [3, 'C']], [[11, 'H'], [9, 'H'], [5, 'D']]
        pot_size = 2
        chips_detection = {2: False, 3: False, 4: False, 5: True, 6: False, 1: False}
        guy_to_right_bet_size = True
        has_it_been_three_bet = False
        no_players_to_act_ahead_of_me = 0
        no_players_in_pot = 2
        my_SPR_before_any_betting = 20
        SPR_of_table_not_including_me = {3: 0, 4: 0, 5: 20, 1: 0}
        am_i_in_position_to_bettor = False
        extra_information = {'my_on_flop_action': 'CALL', 'i_bet_on_flop': False, 'opp_bet_on_flop': False,
                             'checked_on_flop': True, 'pos_of_bettor_on_flop': None, 'i_bet_on_turn': True,
                             'opp_bet_on_turn': False, 'checked_on_turn': False, 'pos_of_bettor_on_turn': None,
                             'my_on_river_action': 'CALL'}

        hand_ratings_board1_summary, hand_ratings_board2_summary, AMHOF = self.set_up_fill_flop_ratings(num_list,
                                                                                                        suit_list,
                                                                                                        flop1,
                                                                                                        flop2,
                                                                                                        my_position,
                                                                                                        extra_information)

        action_on_flop, check_raise_hand_condition = self.analyse_flop(guy_to_right_bet_size, pot_size, my_position,
                                                                       num_list, suit_list, big_blind,
                                                                       hand_ratings_board1_summary,
                                                                       hand_ratings_board2_summary, AMHOF,
                                                                       extra_information,
                                                                       no_players_to_act_ahead_of_me,
                                                                       my_SPR_before_any_betting,
                                                                       has_it_been_three_bet,
                                                                       no_players_in_pot,
                                                                       SPR_of_table_not_including_me,
                                                                       am_i_in_position_to_bettor, chips_detection)
        breakpoint()
        assert action_on_flop == 'BET'
        assert not check_raise_hand_condition