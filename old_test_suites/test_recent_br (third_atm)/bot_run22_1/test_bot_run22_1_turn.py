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
                     extra_information, no_players_to_act_ahead_of_me, my_SPR,
                     my_SPR_before_any_betting, has_it_been_three_bet, SPR_of_table,
                     no_players_in_pot, am_i_in_position_to_bettor, AMHOF, SPR_of_table_not_including_me,
                     pos_of_bettor_on_flop, bet_tracker={}):

        ATD = AnalyseTurnDecision(guy_to_right_bet_size,pot_size, my_position, num_list, suit_list, big_blind)
        action_on_turn, check_raise_hand_condition = ATD.analyse_action_on_turn(hand_ratings_turn1_summary, hand_ratings_turn2_summary, extra_information,
                                                                                AMHOF, AMHOT, my_SPR, my_SPR_before_any_betting, no_players_to_act_ahead_of_me,
                                                                                guy_to_right_bet_size, has_it_been_three_bet, no_players_in_pot, am_i_in_position_to_bettor,
                                                                                SPR_of_table_not_including_me, pos_of_bettor_on_flop, my_position, bet_tracker)

        return action_on_turn, check_raise_hand_condition

class TestScenarios(TestTurnScenarios):

    # bot_run22_1_recent 27:25
    def test_detection_rec_scenario1(self):
        """
        This isn't an actual scenario, but a scenario like it prompted me to check this. Look at the timeslot in the vid for more details,
        but I will write the unit test like the hand I want to test of course.

        Checked on the flop, full-ring I am OOP.

        On the turn say I hit the nut straight closed one flop (there is flush draw that I don't have).
        Other turn I have bottom set, but flush draw completed on turn.

        Someone in position BET, SPR is about 3.2 for me and higher for guy who bet, two players ahead of me to act, but they checked.

        Do I CALL? Iffy one. I think I do if SPR >= 3, and fold to a real 3-bet?

        OR MAYBE I CAN JUST LOOK AT THE ANALYSIS CODE ON TURN?

        If heads up on river and SPR <= 1 -> Then I believe it bets if I still have nut straight one board, which is what I want :)

        It is folding test_new_bot_run (atm).
        """

        my_position = 1
        num_list = [12, 8, 6, 6, 5, 3]
        suit_list = ['D', 'S', 'C', 'H', 'C', 'H']
        big_blind = 0.4

        turn1, turn2 = [[14, 'S'], [13, 'S'], [9, 'S'], [6, 'D']], [[14, 'C'], [9, 'H'], [4, 'D'], [2, 'D']]
        biggest_bet = 15.8
        pot_size = 15.8
        guy_to_right_bet_size = True
        has_it_been_three_bet = False
        no_players_to_act_ahead_of_me = 2
        no_players_in_pot = 4
        my_SPR = 1.1
        my_SPR_before_any_betting = 3
        SPR_of_table_not_including_me = {5: 6, 6: 0, 2:10, 3: 0, 4: 6}
        am_i_in_position_to_bettor = False
        extra_information = {'my_on_flop_action': 'CALL', 'i_bet_on_flop': False, 'opp_bet_on_flop': False,
                             'checked_on_flop': True, 'pos_of_bettor_on_flop': None, 'i_bet_on_turn': False,
                             'opp_bet_on_turn': True, 'checked_on_turn': False, 'pos_of_bettor_on_turn': 5,
                             'my_on_river_action': 'FOLD'}
        # action_on_turn = FOLD

        bet_tracker = {5: True, 2: False, 4: False, 1: False, 3: False}
        AMHOF = FillHandOnFlop(num_list, suit_list, [[14, 'S'], [13, 'S'], [6, 'D']], [[9, 'H'], [4, 'D'], [2, 'D']],
                               my_position, extra_information)

        hand_ratings_board1_summary, hand_ratings_board2_summary, AMHOT = self.set_up_fill_turn_ratings(num_list,
                                                                                                        suit_list,
                                                                                                        turn1, turn2,
                                                                                                        extra_information,
                                                                                                        AMHOF)

        action_on_turn, check_raise_hand_condition = self.analyse_turn(guy_to_right_bet_size, pot_size, my_position,
                                                                       num_list, suit_list, big_blind,
                                                                       hand_ratings_board1_summary,
                                                                       hand_ratings_board2_summary, AMHOT,
                                                                       extra_information, no_players_to_act_ahead_of_me,
                                                                       my_SPR,
                                                                       my_SPR_before_any_betting, has_it_been_three_bet,
                                                                       SPR_of_table_not_including_me,
                                                                       no_players_in_pot, am_i_in_position_to_bettor,
                                                                       AMHOF,
                                                                       SPR_of_table_not_including_me,
                                                                       extra_information.get('pos_of_bettor_on_flop'),
                                                                       bet_tracker=bet_tracker)

        breakpoint()
        assert action_on_turn == 'BET'
        assert not check_raise_hand_condition

# bot_run22_1_recent 36:22
    def test_detection_rec_scenario2(self):
        """
        Checking that I bet on the turn in this scenario.

        Checked on flop.

        One turn nothing completed;
        other flop I hit nut straight closed draw heavy.

        Checked to me 3-ways I am in position (last to act), lowest SPR between us is around 4 for everyone.


        It is indeed betting :)
        """

        my_position = 6
        num_list = [14, 13, 10, 8, 7, 7]
        suit_list = ['D', 'D', 'D', 'D', 'S', 'D']
        big_blind = 0.4

        turn1, turn2 = [[11, 'D'], [8, 'C'], [4, 'H'], [2, 'H']], [[11, 'H'], [6, 'H'], [5, 'C'], [4, 'C']]
        biggest_bet = 0.0
        pot_size = 8.4
        is_pot_size_same_as_total_pot_size = True
        guy_to_right_bet_size = False
        has_it_been_three_bet = False
        fold_tracker = {1: False, 2: True, 3: True, 4: True, 5: False, 6: False}
        no_players_to_act_ahead_of_me = 0
        no_players_in_pot = 3
        my_SPR = 6.0
        my_SPR_before_any_betting = 6.0
        stack_tracker_start_of_street = {6: 50.4, 1: 212.2, 2: 0, 3: 0, 4: 0, 5: 57.0}
        stack_tracker_my_turn_on_turn = {6: 50.4, 1: 212.2, 2: 0, 3: 0, 4: 0, 5: 57.0}
        SPR_of_table_not_including_me = {1: 25.26, 2: 0.0, 3: 0.0, 4: 0.0, 5: 6.79}
        am_i_in_position_to_bettor = False
        extra_information = {'my_on_flop_action': 'CALL', 'i_bet_on_flop': False, 'opp_bet_on_flop': False,
                             'checked_on_flop': True, 'pos_of_bettor_on_flop': None, 'i_bet_on_turn': True,
                             'opp_bet_on_turn': False, 'checked_on_turn': False, 'pos_of_bettor_on_turn': None}
        # action_on_turn = BET

        bet_tracker = {5: False, 2: False, 4: False, 1: False, 3: False}
        AMHOF = FillHandOnFlop(num_list, suit_list, [[11, 'D'], [4, 'H'], [2, 'H']], [[11, 'H'], [6, 'H'], [4, 'C']],
                               my_position, extra_information)

        hand_ratings_board1_summary, hand_ratings_board2_summary, AMHOT = self.set_up_fill_turn_ratings(num_list,
                                                                                                        suit_list,
                                                                                                        turn1, turn2,
                                                                                                        extra_information,
                                                                                                        AMHOF)

        action_on_turn, check_raise_hand_condition = self.analyse_turn(guy_to_right_bet_size, pot_size, my_position,
                                                                       num_list, suit_list, big_blind,
                                                                       hand_ratings_board1_summary,
                                                                       hand_ratings_board2_summary, AMHOT,
                                                                       extra_information, no_players_to_act_ahead_of_me,
                                                                       my_SPR,
                                                                       my_SPR_before_any_betting, has_it_been_three_bet,
                                                                       SPR_of_table_not_including_me,
                                                                       no_players_in_pot, am_i_in_position_to_bettor,
                                                                       AMHOF,
                                                                       SPR_of_table_not_including_me,
                                                                       extra_information.get('pos_of_bettor_on_flop'),
                                                                       bet_tracker=bet_tracker)

        breakpoint()
        assert action_on_turn == 'BET'
        assert not check_raise_hand_condition
