from analyse_my_hand_on_flop_turn_river.fill_my_hand_on_flop import FillHandOnFlop
from analyse_my_hand_on_flop_turn_river.fill_my_hand_on_turn import FillMyHandOnTurn
from analyse_my_hand_on_flop_turn_river.analyse_my_hand_on_turn import AnalyseTurnDecision

class TestTurnScenarios:

    def set_up_fill_turn_ratings(self, num_list, suit_list, turn1, turn2, extra_information, AMHOF):
        AMHOT = FillMyHandOnTurn(num_list, suit_list, turn1, turn2, extra_information, AMHOF)
        my_hand_rating_made_on_board1, my_hand_rating_made_on_board2, \
        my_hand_rating_draw_on_board1, my_hand_rating_draw_on_board2,\
        hand_ratings_board1_summary, hand_ratings_board2_summary = AMHOT.my_hand_ratings_on_both_turns()
        return hand_ratings_board1_summary, hand_ratings_board2_summary, AMHOT

    def analyse_turn(self, guy_to_right_bet_size, pot_size, my_position, num_list, suit_list, big_blind,
                     hand_ratings_turn1_summary, hand_ratings_turn2_summary, AMHOT,
                     extra_information, no_players_to_act_ahead_of_me,
                     my_SPR_before_any_betting, has_it_been_three_bet,
                     no_players_in_pot, am_i_in_position_to_bettor, AMHOF, SPR_of_table_not_including_me,
                     pos_of_bettor_on_flop, chips_detection):

        ATD = AnalyseTurnDecision(guy_to_right_bet_size,pot_size, my_position, num_list, suit_list, big_blind)
        action_on_turn, check_raise_hand_condition = ATD.analyse_action_on_turn(hand_ratings_turn1_summary, hand_ratings_turn2_summary, extra_information,
                                                                               AMHOF, AMHOT, my_SPR_before_any_betting, no_players_to_act_ahead_of_me,
                                                                               guy_to_right_bet_size, has_it_been_three_bet, no_players_in_pot, am_i_in_position_to_bettor,
                                                                               SPR_of_table_not_including_me, pos_of_bettor_on_flop, my_position, chips_detection)

        return action_on_turn, check_raise_hand_condition

class TestScenarios(TestTurnScenarios):

    # scenario1 1:37:01
    def test_new_bot_run_scenario1(self):
        """
        Not sure why I am betting here, SPR isn't super low and I don't have much.

        Logic error in and + or's, corrected now.

        DONE- this scenario has been added and fixed.
        """
        my_position = 5
        num_list = [14, 12, 12, 8, 7, 6]
        suit_list = ['D', 'H', 'C', 'D', 'C', 'C']
        big_blind = 0.2

        turn1, turn2 = [[13, 'S'], [11, 'D'], [9, 'S'], [9, 'D']], [[13, 'C'], [5, 'D'], [4, 'D'], [4, 'C']]
        pot_size = 12.8
        total_pot_incl_bets = 12.8
        biggest_bet = 0
        chips_detection = {5: False, 6: False, 1: False, 2: False, 3: False, 4: False}
        guy_to_right_bet_size = False
        has_it_been_three_bet = False
        fold_tracker = {6: False, 1: False, 2: False, 3: True, 4: True, 5: False}
        no_players_to_act_ahead_of_me = 1
        no_players_in_pot = 4
        my_SPR_before_any_betting = 2.91
        SPR_of_table_not_including_me = {6: 1.04, 1: 9.13, 2: 1.21, 3: 0.0, 4: 0.0}
        stack_tracker_start_of_street = {5: 37.3, 6: 13.3, 1: 116.92, 2: 15.47, 3: 0, 4: 0}
        stack_tracker_my_turn_on_turn = {}
        am_i_in_position_to_bettor = False
        extra_information = {'my_on_flop_action': 'CALL', 'i_bet_on_flop': False, 'opp_bet_on_flop': False,
                             'checked_on_flop': True, 'pos_of_bettor_on_flop': None, 'i_bet_on_turn': True,
                             'opp_bet_on_turn': False, 'checked_on_turn': False, 'pos_of_bettor_on_turn': None,
                             'my_on_river_action': 'FOLD'}
        # action_on_turn = BET

        AMHOF = FillHandOnFlop(num_list, suit_list, [[11, 'D'], [9, 'S'], [9, 'D']], [[13, 'C'], [4, 'D'], [4, 'C']], my_position, extra_information)


        hand_ratings_turn1_summary, hand_ratings_turn2_summary, AMHOT = self.set_up_fill_turn_ratings(num_list, suit_list, turn1, turn2, extra_information, AMHOF)

        action_on_turn, check_raise_hand_condition = self.analyse_turn(
            guy_to_right_bet_size, pot_size, my_position, num_list, suit_list, big_blind,
             hand_ratings_turn1_summary, hand_ratings_turn2_summary, AMHOT,
             extra_information, no_players_to_act_ahead_of_me,
             my_SPR_before_any_betting, has_it_been_three_bet,
             no_players_in_pot, am_i_in_position_to_bettor, AMHOF, SPR_of_table_not_including_me,
             extra_information.get('pos_of_bettor_on_flop'), chips_detection)
        breakpoint()
        assert action_on_turn == 'BET'
        assert not check_raise_hand_condition


# scenario2 1:10:24
    def test_new_bot_run_scenario2(self):
        """
        I thought I had nut straight on both turns, but I don't only one.

        It was checked on the flop.

        Someone bet, who I am IP to, and SPRs are high.

        I think I should raise;
        - second nut flush draw on BOTH turns
        - Nut straight with higher straight redraw one turn
        - Other turn I have second nut flush draw and inside straight draw to nut straight.

        N.B.
        TODO: on second thought calling isn't a bad option;
            in this case the same cards completed both nut straights; we have
            5 3 2 where I Have 6 4
            6 3 2 I DO NOT have 4 5;

            YES, IF IT WASN'T FOR THIS I WOULD RAISE AND BE WILLING TO GET IT IN
            BUT BECAUSE THE NUT STRAIGHTS SHARE ONE NUMS IT IS MUCH EASIER
            FOR SOMEONE TO HAVE NUT STRAIGHT ON BOTH TURNS.

        ADDED the above check, see attribute:
        *** nut_straight_nums_made_up_of_all_different_nums_gen ***
        is not true, as both nut straights has 4 in it.

        So let's just call, if both nut straights made up of different cards,
        then I would get it in; I like to have something 'made' on the other
        turn where I just have a draw; like any two pair or overpair.

        CODEWISE:
        - Adding a general 'catch' all based on the above having nut closed straight, and
        something on other turn, with SPR quite high.

        N.B. I am adding below to scenario2_5
        - Also will add this scenario, but where the two nut straights are made up of different nums.
        Then I would raise it.
        If 3-bet can reconsider, leave a note there to reconsider, if someone pushes after my
        3-bet and there is a lto behind can just CALL.

        """
        my_position = 5
        num_list = [13, 11, 8, 7, 6, 4]
        suit_list = ['S', 'S', 'C', 'C', 'D', 'S']
        big_blind = 0.2

        turn1, turn2 = [[11, 'D'], [5, 'C'], [3, 'S'], [2, 'S']], [[12, 'S'], [6, 'S'], [3, 'D'], [2, 'H']]
        pot_size = 2.4
        total_pot_incl_bets = 4.8
        biggest_bet = 2.4
        chips_detection = {5: False, 6: False, 1: False, 2: False, 3: False, 4: True}
        guy_to_right_bet_size = True
        has_it_been_three_bet = False
        fold_tracker = {6: False, 1: False, 2: False, 3: False, 4: False, 5: False}
        no_players_to_act_ahead_of_me = 4
        no_players_in_pot = 6
        my_SPR_before_any_betting = 19.38
        SPR_of_table_not_including_me = {6: 16.35, 1: 10.33, 2: 4.53, 3: 8.73, 4: 16.5}
        stack_tracker_start_of_street = {5: 46.5, 6: 39.23, 1: 24.78, 2: 10.86, 3: 20.96, 4: 39.6}
        stack_tracker_my_turn_on_turn = {5: 46.5, 6: 39.23, 1: 24.78, 2: 10.86, 3: 20.96, 4: 37.2}
        am_i_in_position_to_bettor = True
        extra_information = {'my_on_flop_action': 'CALL', 'i_bet_on_flop': False, 'opp_bet_on_flop': False,
                             'checked_on_flop': True, 'pos_of_bettor_on_flop': None, 'i_bet_on_turn': False,
                             'opp_bet_on_turn': True, 'checked_on_turn': False, 'pos_of_bettor_on_turn': 4,
                             'my_on_river_action': 'FOLD'}
        # action_on_turn = FOLD

        AMHOF = FillHandOnFlop(num_list, suit_list, [[11, 'D'], [3, 'S'], [2, 'S']], [[12, 'S'], [3, 'D'], [2, 'H']], my_position, extra_information)


        hand_ratings_turn1_summary, hand_ratings_turn2_summary, AMHOT = self.set_up_fill_turn_ratings(num_list, suit_list, turn1, turn2, extra_information, AMHOF)

        action_on_turn, check_raise_hand_condition = self.analyse_turn(
            guy_to_right_bet_size, pot_size, my_position, num_list, suit_list, big_blind,
             hand_ratings_turn1_summary, hand_ratings_turn2_summary, AMHOT,
             extra_information, no_players_to_act_ahead_of_me,
             my_SPR_before_any_betting, has_it_been_three_bet,
             no_players_in_pot, am_i_in_position_to_bettor, AMHOF, SPR_of_table_not_including_me,
             extra_information.get('pos_of_bettor_on_flop'), chips_detection)
        breakpoint()
        assert action_on_turn == 'BET'
        assert not check_raise_hand_condition

    def test_new_bot_run_scenario2_5(self):
        """
        Same as scenario above but the nut straights are completed by different nums completely
        on both turns.

        So in this instance 3 6 completes nut straight on one turn and 4 5 completes it on the other.

        I only have one of the nut straights.

        CODEWISE:
        This is stronger than the above scenario, because less likely someone has nut straight on both turns.
        - If I have something decent made on other turn as well as second nut flush draw and inside straight draw;
        or something decent and flush draw above ten, like two pair/set/overpair

        Then raise.
        Nice, it is already doing just that!
        But the place where it is doing it isn't looking that other straight is not completed by same nums.
        I will add it.
        """
        my_position = 5
        num_list = [13, 11, 8, 7, 5, 4]
        suit_list = ['S', 'S', 'C', 'C', 'D', 'S']
        big_blind = 0.2

        turn1, turn2 = [[11, 'D'], [5, 'C'], [4, 'S'], [2, 'S']], [[12, 'S'], [6, 'S'], [3, 'D'], [2, 'H']]
        pot_size = 2.4
        total_pot_incl_bets = 4.8
        biggest_bet = 2.4
        chips_detection = {5: False, 6: False, 1: False, 2: False, 3: False, 4: True}
        guy_to_right_bet_size = True
        has_it_been_three_bet = False
        fold_tracker = {6: False, 1: False, 2: False, 3: False, 4: False, 5: False}
        no_players_to_act_ahead_of_me = 4
        no_players_in_pot = 6
        my_SPR_before_any_betting = 19.38
        SPR_of_table_not_including_me = {6: 16.35, 1: 10.33, 2: 4.53, 3: 8.73, 4: 16.5}
        stack_tracker_start_of_street = {5: 46.5, 6: 39.23, 1: 24.78, 2: 10.86, 3: 20.96, 4: 39.6}
        stack_tracker_my_turn_on_turn = {5: 46.5, 6: 39.23, 1: 24.78, 2: 10.86, 3: 20.96, 4: 37.2}
        am_i_in_position_to_bettor = True
        extra_information = {'my_on_flop_action': 'CALL', 'i_bet_on_flop': False, 'opp_bet_on_flop': False,
                             'checked_on_flop': True, 'pos_of_bettor_on_flop': None, 'i_bet_on_turn': False,
                             'opp_bet_on_turn': True, 'checked_on_turn': False, 'pos_of_bettor_on_turn': 4,
                             'my_on_river_action': 'FOLD'}
        # action_on_turn = FOLD

        AMHOF = FillHandOnFlop(num_list, suit_list, [[11, 'D'], [3, 'S'], [2, 'S']], [[12, 'S'], [3, 'D'], [2, 'H']],
                               my_position, extra_information)

        hand_ratings_turn1_summary, hand_ratings_turn2_summary, AMHOT = self.set_up_fill_turn_ratings(num_list,
                                                                                                      suit_list, turn1,
                                                                                                      turn2,
                                                                                                      extra_information,
                                                                                                      AMHOF)

        action_on_turn, check_raise_hand_condition = self.analyse_turn(
            guy_to_right_bet_size, pot_size, my_position, num_list, suit_list, big_blind,
            hand_ratings_turn1_summary, hand_ratings_turn2_summary, AMHOT,
            extra_information, no_players_to_act_ahead_of_me,
            my_SPR_before_any_betting, has_it_been_three_bet,
            no_players_in_pot, am_i_in_position_to_bettor, AMHOF, SPR_of_table_not_including_me,
            extra_information.get('pos_of_bettor_on_flop'), chips_detection)
        breakpoint()
        assert action_on_turn == 'BET'
        assert not check_raise_hand_condition

# scenario3 1:23:00
    def test_new_bot_run_scenario3(self):
        """
        I have house with overhouse available one turn; where board was
        not paired on the flop.

        Other turn I have nut straight closed**
        With second nut flush draw.

        flush draw doesn't matter so much; I should be willing to get this ALL IN.

        It was checked on the flop, and SPR's are high.

        It is calling, i would want it to raise for sure if I was aggressor on flop or if it was checked on the flop.
        """
        my_position = 4
        num_list = [13, 11, 10, 7, 5, 4]
        suit_list = ['S', 'C', 'C', 'C', 'S', 'S']
        big_blind = 0.2

        turn1, turn2 = [[11, 'S'], [10, 'H'], [10, 'D'], [2, 'S']], [[13, 'H'], [9, 'D'], [8, 'S'], [7, 'S']]
        pot_size = 1.0
        total_pot_incl_bets = 1.8
        biggest_bet = 0.4
        chips_detection = {4: False, 5: True, 6: False, 1: False, 2: True, 3: False}
        guy_to_right_bet_size = True
        has_it_been_three_bet = False
        fold_tracker = {5: False, 6: True, 1: True, 2: False, 3: True, 4: False}
        no_players_to_act_ahead_of_me = 0
        no_players_in_pot = 3
        my_SPR_before_any_betting = 42.64
        SPR_of_table_not_including_me = {5: 17.8, 6: 121.91, 1: 0.0, 2: 34.55, 3: 45.91}
        stack_tracker_start_of_street = {4: 42.64, 5: 17.8, 6: 121.91, 1: 0, 2: 34.55, 3: 45.91}
        stack_tracker_my_turn_on_turn = {4: 42.64, 5: 17.4, 6: 0, 1: 0, 2: 34.15, 3: 0}
        am_i_in_position_to_bettor = True
        extra_information = {'my_on_flop_action': 'CALL', 'i_bet_on_flop': False, 'opp_bet_on_flop': False,
                             'checked_on_flop': True, 'pos_of_bettor_on_flop': None, 'i_bet_on_turn': False,
                             'opp_bet_on_turn': True, 'checked_on_turn': False, 'pos_of_bettor_on_turn': 2,
                             'my_on_river_action': 'FOLD'}
        # action_on_turn = CALL

        AMHOF = FillHandOnFlop(num_list, suit_list, [[11, 'S'], [10, 'H'], [2, 'S']], [[13, 'H'], [8, 'S'], [7, 'S']], my_position, extra_information)


        hand_ratings_turn1_summary, hand_ratings_turn2_summary, AMHOT = self.set_up_fill_turn_ratings(num_list, suit_list, turn1, turn2, extra_information, AMHOF)

        action_on_turn, check_raise_hand_condition = self.analyse_turn(
            guy_to_right_bet_size, pot_size, my_position, num_list, suit_list, big_blind,
             hand_ratings_turn1_summary, hand_ratings_turn2_summary, AMHOT,
             extra_information, no_players_to_act_ahead_of_me,
             my_SPR_before_any_betting, has_it_been_three_bet,
             no_players_in_pot, am_i_in_position_to_bettor, AMHOF, SPR_of_table_not_including_me,
             extra_information.get('pos_of_bettor_on_flop'), chips_detection)
        breakpoint()
        assert action_on_turn == 'BET'
        assert not check_raise_hand_condition


# scenario4 1:27:24
    def test_new_bot_run_scenario4(self):
        """
        Not sure actually, I think first instinct is to CALL. im sure in real life I would call.
        Yeah, looking at it again, I reckon if I have SPR of >= 4, CALL leaves perfect SPR for river.

        I have top set nothing completed on one turn.

        I am last to act short-handed.

        SPR of ALL of us is >= 3 on the turn OR my_SPR >= 4 then continue.

        Other board is paired low card paired and I don't have anything.

        ONLY call if more than one player in the pot and SPR >= 3 of everyone, or at least two other players than me.
        Because it needs to be worth it if you clip the river.

        N.B. Also worth coding up that paired board unpaired card is not like A or K?
        Because then this helps if A or K hits, and checked to you on the river.
        TODO: consider this last point, I am NOT including it for now; so just coding where I have top set nothing completed
             on one turn.

        CODEWISE:
        - Just code the turn that is not completed where I have top set.
        """
        my_position = 6
        num_list = [12, 12, 11, 3, 2, 2]
        suit_list = ['H', 'D', 'S', 'C', 'H', 'D']
        big_blind = 0.2

        turn1, turn2 = [[9, 'C'], [8, 'H'], [4, 'D'], [4, 'S']], [[12, 'S'], [9, 'H'], [6, 'D'], [3, 'D']]
        pot_size = 8.4
        total_pot_incl_bets = 25.2
        biggest_bet = 8.399999999999999
        chips_detection = {6: False, 1: False, 2: False, 3: False, 4: True, 5: True}
        guy_to_right_bet_size = True
        has_it_been_three_bet = False
        fold_tracker = {1: True, 2: True, 3: True, 4: False, 5: False, 6: False}
        no_players_to_act_ahead_of_me = 0
        no_players_in_pot = 3
        my_SPR_before_any_betting = 5.2
        SPR_of_table_not_including_me = {1: 0.0, 2: 0.0, 3: 0.0, 4: 3.56, 5: 5.17}
        stack_tracker_start_of_street = {6: 43.65, 1: 0, 2: 0, 3: 0, 4: 29.9, 5: 43.41}
        stack_tracker_my_turn_on_turn = {6: 43.65, 1: 0, 2: 0, 3: 0, 4: 21.5, 5: 35.01}
        am_i_in_position_to_bettor = True
        extra_information = {'my_on_flop_action': 'CALL', 'i_bet_on_flop': False, 'opp_bet_on_flop': True,
                             'checked_on_flop': False, 'pos_of_bettor_on_flop': 5, 'i_bet_on_turn': False,
                             'opp_bet_on_turn': True, 'checked_on_turn': False, 'pos_of_bettor_on_turn': 5,
                             'my_on_river_action': 'CALL'}
        # action_on_turn = FOLD

        AMHOF = FillHandOnFlop(num_list, suit_list, [[9, 'C'], [4, 'D'], [4, 'S']], [[12, 'S'], [6, 'D'], [3, 'D']], my_position, extra_information)


        hand_ratings_turn1_summary, hand_ratings_turn2_summary, AMHOT = self.set_up_fill_turn_ratings(num_list, suit_list, turn1, turn2, extra_information, AMHOF)

        action_on_turn, check_raise_hand_condition = self.analyse_turn(
            guy_to_right_bet_size, pot_size, my_position, num_list, suit_list, big_blind,
             hand_ratings_turn1_summary, hand_ratings_turn2_summary, AMHOT,
             extra_information, no_players_to_act_ahead_of_me,
             my_SPR_before_any_betting, has_it_been_three_bet,
             no_players_in_pot, am_i_in_position_to_bettor, AMHOF, SPR_of_table_not_including_me,
             extra_information.get('pos_of_bettor_on_flop'), chips_detection)
        breakpoint()
        assert action_on_turn == 'BET'
        assert not check_raise_hand_condition



# scenario5 1:32:56
    def test_new_bot_run_scenario5(self):
        """
        Everyone has high SPR (i.e, pot is not that big), it has been bet,
        I have nut wrap one turn, other turn any
         two pairs and inside straight draw; or just two pairs with top pair

        N.B. Q 10 5 2 and I have 3 4 6; worth coding this up, a few times now come across this scenario.

        Important that you are pulling to the nuts, especially multi-way.

        CODEWISE:
        - Adding that if second and third card is not close, like in this case
        Q 10 5 2; 10 and 5 in this case if they are sufficiently far enough then mark me as having nut wrap
        NOTE: I DID NOT HAVE TO ADD IT, IT WAS ALREADY THERE
        if I have 3 4 6.
        - SPR wise let's say in this case 8+ SPR then CALL a bet.

        - IMPORTANT (I THINK) - if I am OOP to bettor I don't love the call unless 2 or more players in
        pot already and it has NOT been 3-bet.
        If I am IP it still folds.
        """
        my_position = 2
        num_list = [10, 9, 7, 6, 4, 3]
        suit_list = ['S', 'C', 'C', 'D', 'D', 'H']
        big_blind = 0.2

        turn1, turn2 = [[12, 'H'], [10, 'C'], [5, 'H'], [2, 'D']], [[12, 'D'], [10, 'H'], [3, 'C'], [2, 'S']]
        pot_size = 3.2
        total_pot_incl_bets = 6.6
        biggest_bet = 1.6999999999999997
        chips_detection = {2: False, 3: True, 4: True, 5: False, 6: False, 1: False}
        guy_to_right_bet_size = True
        has_it_been_three_bet = False
        fold_tracker = {3: False, 4: False, 5: True, 6: True, 1: True, 2: False}
        no_players_to_act_ahead_of_me = 0
        no_players_in_pot = 3
        my_SPR_before_any_betting = 12.86
        SPR_of_table_not_including_me = {3: 4.53, 4: 36.91, 5: 6.15, 6: 0.0, 1: 0.0}
        stack_tracker_start_of_street = {2: 41.15, 3: 14.5, 4: 118.12, 5: 19.67, 6: 0, 1: 0}
        stack_tracker_my_turn_on_turn = {2: 41.15, 3: 12.8, 4: 116.42, 5: 0, 6: 0, 1: 0}
        am_i_in_position_to_bettor = False
        extra_information = {'my_on_flop_action': 'CALL', 'i_bet_on_flop': False, 'opp_bet_on_flop': False,
                             'checked_on_flop': True, 'pos_of_bettor_on_flop': None, 'i_bet_on_turn': False,
                             'opp_bet_on_turn': True, 'checked_on_turn': False, 'pos_of_bettor_on_turn': 4,
                             'my_on_river_action': 'FOLD'}
        # action_on_turn = FOLD

        AMHOF = FillHandOnFlop(num_list, suit_list, [[12, 'H'], [10, 'C'], [5, 'H']], [[10, 'H'], [3, 'C'], [2, 'S']], my_position, extra_information)


        hand_ratings_turn1_summary, hand_ratings_turn2_summary, AMHOT = self.set_up_fill_turn_ratings(num_list, suit_list, turn1, turn2, extra_information, AMHOF)

        action_on_turn, check_raise_hand_condition = self.analyse_turn(
            guy_to_right_bet_size, pot_size, my_position, num_list, suit_list, big_blind,
             hand_ratings_turn1_summary, hand_ratings_turn2_summary, AMHOT,
             extra_information, no_players_to_act_ahead_of_me,
             my_SPR_before_any_betting, has_it_been_three_bet,
             no_players_in_pot, am_i_in_position_to_bettor, AMHOF, SPR_of_table_not_including_me,
             extra_information.get('pos_of_bettor_on_flop'), chips_detection)
        breakpoint()
        assert action_on_turn == 'BET'
        assert not check_raise_hand_condition