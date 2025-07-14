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

    # dr4_turn scenario1 02:08
    def test_detection_rec_scenario1(self):
        """
        Follow on scenario from the flop.

        Nice it is calling even if 3-bet, it is because my SPR is low, I should get this in regardless of my SPR,
        or at least call any BET.
        """
        my_position = 5
        num_list = [12, 12, 11, 10, 9, 8]
        suit_list = ['S', 'D', 'S', 'S', 'H', 'C']
        big_blind = 0.1

        turn1, turn2 = [[12, 'H'], [6, 'S'], [4, 'S'], [2, 'H']], [[13, 'S'], [9, 'C'], [7, 'D'], [2, 'S']]
        biggest_bet = 5.43
        pot_size = 12
        guy_to_right_bet_size = True
        has_it_been_three_bet = True
        no_players_to_act_ahead_of_me = 0
        no_players_in_pot = 3
        my_SPR = 0.8
        my_SPR_before_any_betting = 1.3
        SPR_of_table_not_including_me = {4: 7, 6: 0, 1: 0, 2: 0, 3: 0.6}
        am_i_in_position_to_bettor = False
        extra_information = {'my_on_flop_action': 'CALL', 'i_bet_on_flop': False, 'opp_bet_on_flop': True,
                             'checked_on_flop': True, 'pos_of_bettor_on_flop': 3, 'i_bet_on_turn': False,
                             'opp_bet_on_turn': False, 'checked_on_turn': True, 'pos_of_bettor_on_turn': None}
        bet_tracker = {6: False, 2: False, 4: True, 1: False, 3: True}
        AMHOF = FillHandOnFlop(num_list, suit_list, [[12, 'H'], [4, 'S'], [2, 'H']], [[13, 'S'], [7, 'D'], [2, 'S']], my_position, extra_information)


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
        assert action_on_turn == 'CALL'
        assert not check_raise_hand_condition


# dr4_turn scenario2 exact same scenario as above scenario1
    def test_detection_rec_scenario2(self):
        """
        It is the exact same scenario as in scenario1 above, but I am increasing the SPR.

        I need to call this off no matter what given my hand; need to figure out what to code.

        Right, it is calling a bet at least, ahh it is calling 3-bet as well.
        It is only continuing if more than one player in pot, which I don't hate, but I want it to
        CALL at least even if one other person in hand.

        What makes this different is that I have super mega wrap on non-completed turn2. I have second nut flush draw as well, which wasn't good tbh.
        As someone did have nut flush draw.
        And turn1 where I have top set and second nut flush draw, the straight completed, but it was a low straight.

        Code up super wrap?
        In this case K 9 7 2 on the turn, and I have Q J 10 8
        Any Q J 10 8 6 gives me the nut straight; ignoring any flush draws that's 30%, with a flush draw it's 50% at least if my flush draw is good.

        TODO: come back to this scenario
        """
        my_position = 5
        num_list = [12, 12, 11, 10, 9, 8]
        suit_list = ['S', 'D', 'S', 'S', 'H', 'C']
        big_blind = 0.1

        turn1, turn2 = [[12, 'H'], [6, 'S'], [4, 'S'], [2, 'H']], [[13, 'S'], [9, 'C'], [7, 'D'], [2, 'S']]
        biggest_bet = 5.43
        pot_size = 12
        guy_to_right_bet_size = True
        has_it_been_three_bet = True
        no_players_to_act_ahead_of_me = 0
        no_players_in_pot = 3
        my_SPR = 3
        my_SPR_before_any_betting = 7
        SPR_of_table_not_including_me = {4: 7, 6: 0, 1: 0, 2: 0, 3: 0.6}
        am_i_in_position_to_bettor = False
        extra_information = {'my_on_flop_action': 'CALL', 'i_bet_on_flop': False, 'opp_bet_on_flop': True,
                             'checked_on_flop': True, 'pos_of_bettor_on_flop': 3, 'i_bet_on_turn': False,
                             'opp_bet_on_turn': False, 'checked_on_turn': True, 'pos_of_bettor_on_turn': None}
        bet_tracker = {6: False, 2: False, 4: True, 1: False, 3: True}
        AMHOF = FillHandOnFlop(num_list, suit_list, [[12, 'H'], [4, 'S'], [2, 'H']], [[13, 'S'], [7, 'D'], [2, 'S']], my_position, extra_information)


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
        assert action_on_turn == 'CALL'
        assert not check_raise_hand_condition