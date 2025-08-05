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

    # bot_run21_recent 13:29
    def test_detection_rec_scenario21(self):
        """
        Not really a scenario more to keep track of it going all in on the turn, then the bot erroring out.

        It errors out in my_stack on line 61, because it moves onto the next street! and then in the function
        detect_if_cards_in_hand() it errors out. When trying to check who is left in the hand for fold_tracker.
        """
        my_position = 5
        num_list = [10, 10, 7, 5, 4, 3]
        suit_list = ['H', 'C', 'S', 'D', 'C', 'S']
        big_blind = 0.2

        turn1, turn2 = [[12, 'C'], [10, 'D'], [9, 'D'], [9, 'H']], [[10, 'S'], [8, 'C'], [8, 'H'], [6, 'D']]


    # bot_run21_recent 5:48
    def test_detection_rec_scenario2(self):
        """
        It was checked on the flop, I have second nut closed straight with top set.
        Other flop/turn I have open ended straight draw/shit wrap, but drawing to the nuts with the straight draw.
        It is the AKQJ10 straight, which means I am drawing to the nut straight; usually this wouldn't be the case.

        I am last to act, ful-ring.

        On the turn someone with short stack BET and there is one caller with big stack.

        my_SPR is like 20.

        It is currently folding.
        """
        my_position = 6
        num_list = [11, 11, 10, 9, 7, 7]
        suit_list = ['S', 'C', 'S', 'H', 'H', 'D']
        big_blind = 0.2

        turn1, turn2 = [[11, 'H'], [9, 'D'], [8, 'D'], [3, 'S']], [[13, 'H'], [12, 'C'], [5, 'D'], [2, 'S']]
        biggest_bet = 3.5
        pot_size = 3.5
        is_pot_size_same_as_total_pot_size = False
        guy_to_right_bet_size = True
        has_it_been_three_bet = False
        fold_tracker = {1: False, 2: True, 3: True, 4: False, 5: True, 6: False}
        no_players_to_act_ahead_of_me = 4
        no_players_in_pot = 3
        my_SPR = 18.83
        my_SPR_before_any_betting = 18.83
        stack_tracker_start_of_street = {6: 65.9, 1: 8.9, 2: 0, 3: 48.6, 4: 70.4, 5: 16.1}
        stack_tracker_my_turn_on_turn = {6: 65.9, 1: 5.4, 2: 0, 3: 0, 4: 66.9, 5: 0}
        SPR_of_table_not_including_me = {1: 2.54, 2: 0.0, 3: 13.89, 4: 20.11, 5: 4.6}
        am_i_in_position_to_bettor = True
        extra_information = {'my_on_flop_action': 'CALL', 'i_bet_on_flop': False, 'opp_bet_on_flop': False,
                             'checked_on_flop': True, 'pos_of_bettor_on_flop': None, 'i_bet_on_turn': False,
                             'opp_bet_on_turn': True, 'checked_on_turn': False, 'pos_of_bettor_on_turn': 5}
        # action_on_turn = FOLD

        bet_tracker = {5: False, 2: False, 4: False, 1: True, 3: False}
        AMHOF = FillHandOnFlop(num_list, suit_list, [[11, 'H'], [9, 'D'], [8, 'D']], [[13, 'H'], [12, 'C'], [5, 'D']], my_position, extra_information)


        hand_ratings_board1_summary, hand_ratings_board2_summary, AMHOT = self.set_up_fill_turn_ratings(num_list, suit_list, turn1, turn2, extra_information, AMHOF)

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

    # bot_run21_recent 9:52
    def test_detection_rec_scenario3(self):
        """
        Continuation from scenario1, where I have flopped_locked_house_bcp_above_queen_gen.

        I think it's crucial that a shorter stack bet on the flop, as they generally play looser.

        On the turn, tbh it is quite awkward, because there are two guys who called behind me.
        But I still call a BET from the short stack.
        Any raises adn I fold.

        CODING:
        - Adding the equivalent of flopped_locked_house_bcp_above_queen_gen but on the turn.

        Add that if the guy betting has SPR < 1.5 and I have turned_locked_house_bcp_above_queen, then call.
        If anyone behind us raises, FOLD. Unless I have the nuts on the other turn.
        """
        my_position = 2
        num_list = [13, 11, 10, 9, 7, 3]
        suit_list = ['C', 'S', 'H', 'D', 'D', 'S']
        big_blind = 0.2

        turn1, turn2 = [[13, 'D'], [12, 'D'], [3, 'D'], [3, 'H']], [[8, 'H'], [5, 'D'], [4, 'S'], [2, 'C']]
        biggest_bet = 5
        pot_size = 5
        is_pot_size_same_as_total_pot_size = False
        guy_to_right_bet_size = True
        has_it_been_three_bet = False
        no_players_to_act_ahead_of_me = 2
        no_players_in_pot = 4
        my_SPR = 8.6
        my_SPR_before_any_betting = 16
        SPR_of_table_not_including_me = {1: 1.1, 3: 0, 4: 0, 5: 9, 6: 12}
        am_i_in_position_to_bettor = True
        extra_information = {'my_on_flop_action': 'CALL', 'i_bet_on_flop': False, 'opp_bet_on_flop': True,
                             'checked_on_flop': False, 'pos_of_bettor_on_flop': None, 'i_bet_on_turn': False,
                             'opp_bet_on_turn': True, 'checked_on_turn': False, 'pos_of_bettor_on_turn': 5}
        # action_on_turn = FOLD

        bet_tracker = {5: False, 2: False, 4: False, 1: True, 3: False}
        AMHOF = FillHandOnFlop(num_list, suit_list, [[13, 'D'], [3, 'D'], [3, 'H']], [[8, 'H'], [4, 'S'], [2, 'C']], my_position, extra_information)


        hand_ratings_board1_summary, hand_ratings_board2_summary, AMHOT = self.set_up_fill_turn_ratings(num_list, suit_list, turn1, turn2, extra_information, AMHOF)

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

    # bot_run21_recent 25:15
    def test_detection_rec_scenario4(self):
        """
        Continuation from scenario1, where on the flop I had nut flush draw with nut wrap AKQJ10,
        I am OOP full-ring.
        Other flop I have open-ended straight and second nut wrap with flush draw above ten.

        I BET and two callers.

        On the turn I have SPR around 7.5, and two others have SPR of <1 and about 2.2.

        On the turn I still have AKQJ10 wrap with nut flush draw, and I have trips on the other turn bcp.
        BECAUSE OF SPR, MUST BET AND GET IT IN.

        I am first to act.

        It is checking...

        Coding:
       - If I was aggressor on flop, and hits trips one turn, and nut flush draw nut wrap other turn.
       and SPR btw myself and opp is <= 2.5 -> BET.

       TODO: code it up on the river, if it is heads up, I reckon even if I miss everything on the turn where I have
        a monster draw, I should still call if I have trips or house on the other turn.
        """
        my_position = 1
        num_list = [13, 11, 10, 9, 6, 3]
        suit_list = ['C', 'S', 'D', 'C', 'D', 'S']
        big_blind = 0.2

        turn1, turn2 = [[12, 'S'], [10, 'S'], [10, 'C'], [2, 'D']], [[14, 'C'], [12, 'H'], [5, 'D'], [3, 'C']]
        pot_size = 12
        guy_to_right_bet_size = False
        has_it_been_three_bet = False
        no_players_to_act_ahead_of_me = 2
        no_players_in_pot = 3
        my_SPR = 7.5
        my_SPR_before_any_betting = 7.5
        SPR_of_table_not_including_me = {2:0, 3: 0.7, 4: 0, 5: 2.5, 6: 0}
        am_i_in_position_to_bettor = False
        extra_information = {'my_on_flop_action': 'BET', 'i_bet_on_flop': True, 'opp_bet_on_flop': False,
                             'checked_on_flop': False, 'pos_of_bettor_on_flop': None, 'i_bet_on_turn': False,
                             'opp_bet_on_turn': True, 'checked_on_turn': False, 'pos_of_bettor_on_turn': 2}
        # action_on_flop = CALL

        bet_tracker = {5: False, 2: False, 4: False, 1: False, 3: False}
        AMHOF = FillHandOnFlop(num_list, suit_list, [[12, 'S'], [10, 'S'], [2, 'D']], [[14, 'C'], [12, 'H'], [3, 'C']], my_position, extra_information)


        hand_ratings_board1_summary, hand_ratings_board2_summary, AMHOT = self.set_up_fill_turn_ratings(num_list, suit_list, turn1, turn2, extra_information, AMHOF)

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

