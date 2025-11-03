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
                     my_SPR_before_any_betting, has_it_been_three_bet, player_plaques, SPR_of_table,
                     no_players_in_pot, total_pot_including_bets, am_i_in_position_to_bettor, AMHOF, SPR_of_table_not_including_me):

        ATD = AnalyseTurnDecision(guy_to_right_bet_size,pot_size, my_position, num_list, suit_list, big_blind)
        action_on_turn, check_raise_hand_condition = ATD.analyse_action_on_turn(hand_ratings_turn1_summary, hand_ratings_turn2_summary, extra_information,
                                                                                AMHOF, AMHOT, my_SPR, my_SPR_before_any_betting, no_players_to_act_ahead_of_me,
                                                                                guy_to_right_bet_size, has_it_been_three_bet, no_players_in_pot, am_i_in_position_to_bettor,
                                                                                SPR_of_table_not_including_me)

        return action_on_turn, check_raise_hand_condition

class TestScenarios(TestTurnScenarios):

    # bot_run91 scenario1, 5:08
    def test_bot_run_scenario1(self):
        """
        I was wondering why I was raising when I have nut straight one board and
        some flush on other, and someone bet.

        It is because pot_size was being misdetected and it is wayyyy bigger than total_pot_incl_bet.
        And so guy_to_right_bet_size is set to 0, since it uses pot_size to calculate if
        a real bet has been made.
<<<<<<< HEAD
        But I've added something now in app_old.py if pot_size < total_pot_incl_bet -> set guy_to_right_bet_size=pot_size
||||||| e8ffbae
        But I've added something now in app.py if pot_size < total_pot_incl_bet -> set guy_to_right_bet_size=pot_size
=======
        But I've added something now in app_new.py if pot_size < total_pot_incl_bet -> set guy_to_right_bet_size=pot_size
>>>>>>> 263bd42b1f11efc33f0a503ac82d15ac77356462

        Hold on, no the above isn't the issue, because guy_to_right_bet_size=pot_size is detected!.

        Right! - the issue is that SPR gets set to 0.000001 when pot_size is misdetected as something huge!

        I'm not sure if my code change was in effect when this bot_run was run, but I think so....

        ADDING:
<<<<<<< HEAD
        - in app_old.py i've added that if pot_size > big_blind * 100 * 6, then ALERT say something and fold.
||||||| e8ffbae
        - in app.py i've added that if pot_size > big_blind * 100 * 6, then ALERT say something and fold.
=======
        - in app_new.py i've added that if pot_size > big_blind * 100 * 6, then ALERT say something and fold.
>>>>>>> 263bd42b1f11efc33f0a503ac82d15ac77356462
        # cases with something weak.
        """
        my_position = 4
        num_list = [10, 7, 6, 4, 3, 2]
        suit_list = ['S', 'S', 'D', 'H', 'S', 'C']
        big_blind = 0.1

        turn1, turn2 = [[14, 'S'], [8, 'S'], [6, 'S'], [2, 'H']], [[14, 'C'], [5, 'C'], [3, 'D'], [2, 'D']]
        pot_size = 270.0
        total_pot_including_bets = 5.4
        guy_to_right_bet_size = 270.0
        has_it_been_three_bet = False
        player_plaques = {4: 'grey', 5: 'grey', 6: 'grey', 1: 'orange', 2: 'grey', 3: 'grey'}
        fold_tracker = {5: False, 6: False, 1: False, 2: True, 3: True, 4: False}
        no_players_to_act_ahead_of_me = 2
        no_players_in_pot = 4
        my_SPR = 0.077
        my_SPR_before_any_betting = 0.077
        stack_tracker = {4: 20.79, 5: 11.54, 6: 6.26, 1: 11.8, 2: 0, 3: 0}
        SPR_of_table_not_including_me = {5: 0.04274074074074074, 6: 0.023185185185185184, 1: -0.9362962962962963, 2: 0,
                                         3: 0, 4: 0}
        am_i_in_position_to_bettor = True
        extra_information = {'my_on_flop_action': 'CALL', 'i_bet_on_flop': False, 'opp_bet_on_flop': False,
                             'checked_on_flop': True, 'i_bet_on_turn': True, 'opp_bet_on_turn': True,
                             'checked_on_turn': False}
        # action_on_flop = CALLd just as a filler so things don't break downstream
        AMHOF = FillHandOnFlop(num_list, suit_list, [[8, 'S'], [6, 'S'], [2, 'H']], [[14, 'C'], [3, 'D'], [2, 'D']], my_position, extra_information)


        hand_ratings_board1_summary, hand_ratings_board2_summary, AMHOT = self.set_up_fill_turn_ratings(num_list, suit_list, turn1, turn2, extra_information, AMHOF)

        action_on_turn, check_raise_hand_condition = self.analyse_turn(guy_to_right_bet_size, pot_size, my_position, num_list, suit_list, big_blind,
                                                                       hand_ratings_board1_summary, hand_ratings_board2_summary, AMHOT,
                                                                       extra_information, no_players_to_act_ahead_of_me, my_SPR,
                                                                       my_SPR_before_any_betting, has_it_been_three_bet, player_plaques,SPR_of_table_not_including_me,
                                                                       no_players_in_pot, total_pot_including_bets, am_i_in_position_to_bettor, AMHOF,
                                                                       SPR_of_table_not_including_me)
        breakpoint()
        assert action_on_turn == 'CALL'
        assert not check_raise_hand_condition
