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

    # dr2_turn scenario1 8:25
    def test_detection_rec_scenario1(self):
        """
        Someone fake bet (i.e. no bet), and I real BET with bottom set one turn and
        other turn baby flush.
        I am last to act and it's BETTING; I do take it down. But not sure about the bet.

        When I run it now, it checks.

        Because there are 4 of us in the pot that's why not such a big fan of betting.
        But the check on the flop as well, I don't hate it.
        """
        my_position = 6
        num_list = [10, 9, 7, 4, 2, 2]
        suit_list = ['C', 'D', 'H', 'H', 'S', 'D']
        big_blind = 0.2

        turn1, turn2 = [[14, 'H'], [13, 'H'], [10, 'H'], [5, 'D']], [[12, 'C'], [8, 'C'], [3, 'D'], [2, 'H']]
        pot_size = 4.2
        is_pot_size_same_as_total_pot_size = False
        guy_to_right_bet_size = False
        has_it_been_three_bet = False
        fold_tracker = {1: False, 2: False, 3: False, 4: True, 5: True, 6: False}
        no_players_to_act_ahead_of_me = 4
        no_players_in_pot = 4
        my_SPR = 0.0
        my_SPR_before_any_betting = 0.0

        stack_tracker_start_of_street = {6: 0.0, 1: 36.9, 2: 50.7, 3: 31.8, 4: 25.9, 5: 39.0}
        stack_tracker_my_turn_on_turn = {6: 46.2, 1: 36.9, 2: 50.7, 3: 30.8, 4: 0, 5: 0}
        SPR_of_table_not_including_me = {6: 0, 1: 36.9, 2: 50.7, 3: 31.8, 4: 25.9, 5: 39.0}
        am_i_in_position_to_bettor = True
        extra_information = {'my_on_flop_action': 'CALL', 'i_bet_on_flop': False, 'opp_bet_on_flop': False,
                             'checked_on_flop': True, 'pos_of_bettor_on_flop': None, 'i_bet_on_turn': True,
                             'opp_bet_on_turn': True, 'checked_on_turn': False, 'pos_of_bettor_on_turn': 5,
                             'my_on_river_action': 'FOLD'}
        AMHOF = FillHandOnFlop(num_list, suit_list, [[14, 'H'], [13, 'H'], [5, 'D']], [[12, 'C'], [8, 'C'], [3, 'D']], my_position, extra_information)


        hand_ratings_board1_summary, hand_ratings_board2_summary, AMHOT = self.set_up_fill_turn_ratings(num_list, suit_list, turn1, turn2, extra_information, AMHOF)

        action_on_turn, check_raise_hand_condition = self.analyse_turn(guy_to_right_bet_size, pot_size, my_position, num_list, suit_list, big_blind,
                                                                       hand_ratings_board1_summary, hand_ratings_board2_summary, AMHOT,
                                                                       extra_information, no_players_to_act_ahead_of_me, my_SPR,
                                                                       my_SPR_before_any_betting, has_it_been_three_bet,SPR_of_table_not_including_me,
                                                                       no_players_in_pot, am_i_in_position_to_bettor, AMHOF,
                                                                       SPR_of_table_not_including_me, extra_information.get('pos_of_bettor_on_flop'))
        breakpoint()
        assert action_on_turn == 'CALL'
        assert not check_raise_hand_condition
