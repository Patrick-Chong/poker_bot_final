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
                     pos_of_bettor_on_flop, chips_detection, short_stack_all_in_bet):

        ATD = AnalyseTurnDecision(guy_to_right_bet_size,pot_size, my_position, num_list, suit_list, big_blind)
        action_on_turn, check_raise_hand_condition = ATD.analyse_action_on_turn(hand_ratings_turn1_summary, hand_ratings_turn2_summary, extra_information,
                                                                                AMHOF, AMHOT, my_SPR_before_any_betting, no_players_to_act_ahead_of_me,
                                                                                guy_to_right_bet_size, has_it_been_three_bet, no_players_in_pot, am_i_in_position_to_bettor,
                                                                                SPR_of_table_not_including_me, pos_of_bettor_on_flop, my_position, chips_detection,
                                                                                short_stack_all_in_bet)

        return action_on_turn, check_raise_hand_condition

class TestScenarios(TestTurnScenarios):

    # scenario1 01:50
    def test_new_bot_run_scenario1(self):
        """

        I would bet this after checked on flop and checked to me IP on turn.
        Can say on other turn I have flush draw on board paired turn above 10 and overpair.

        CODEWISE:
        - nut closed straight AKQJ10 and I have K Q Q; code up that I have two of the nums, i.e. Q Q in this case
        - Other flop bottom card paired where straight was completed on flop, or you can code just bottom card paired on flop
        - Flop was checked, and I am IP on turn and it is checked to me.
        """
        my_position = 5
        num_list = [13, 12, 12, 11, 7, 2]
        suit_list = ['H', 'S', 'D', 'H', 'S', 'C']
        big_blind = 0.2

        turn1, turn2 = [[11, 'S'], [9, 'C'], [9, 'H'], [8, 'S']], [[14, 'C'], [11, 'D'], [10, 'C'], [8, 'H']]
        pot_size = 5.4
        total_pot_incl_bets = 5.4
        biggest_bet = 0
        chips_detection = {5: False, 6: False, 1: False, 2: False, 3: False, 4: False}
        guy_to_right_bet_size = False
        has_it_been_three_bet = False
        fold_tracker = {6: False, 1: False, 2: False, 3: False, 4: False, 5: False}
        no_players_to_act_ahead_of_me = 1
        no_players_in_pot = 6
        my_SPR_before_any_betting = 5.49
        SPR_of_table_not_including_me = {6: 13.72, 1: 6.93, 2: 1.39, 3: 1.61, 4: 10.61}
        stack_tracker_start_of_street = {5: 29.67, 6: 74.07, 1: 37.41, 2: 7.48, 3: 8.7, 4: 57.27}
        stack_tracker_my_turn_on_turn = {}
        am_i_in_position_to_bettor = False
        short_stack_all_in_bet = False
        extra_information = {'my_on_flop_action': 'CALL', 'i_bet_on_flop': False, 'opp_bet_on_flop': False,
                             'checked_on_flop': True, 'pos_of_bettor_on_flop': None, 'i_bet_on_turn': False,
                             'opp_bet_on_turn': False, 'checked_on_turn': True, 'pos_of_bettor_on_turn': None}

        AMHOF = FillHandOnFlop(num_list, suit_list, [[11, 'S'], [9, 'C'], [8, 'S']], [[14, 'C'], [11, 'D'], [8, 'H']], my_position, extra_information)


        hand_ratings_turn1_summary, hand_ratings_turn2_summary, AMHOT = self.set_up_fill_turn_ratings(num_list, suit_list, turn1, turn2, extra_information, AMHOF)

        action_on_turn, check_raise_hand_condition = self.analyse_turn(
            guy_to_right_bet_size, pot_size, my_position, num_list, suit_list, big_blind,
             hand_ratings_turn1_summary, hand_ratings_turn2_summary, AMHOT,
             extra_information, no_players_to_act_ahead_of_me,
             my_SPR_before_any_betting, has_it_been_three_bet,
             no_players_in_pot, am_i_in_position_to_bettor, AMHOF, SPR_of_table_not_including_me,
             extra_information.get('pos_of_bettor_on_flop'), chips_detection, short_stack_all_in_bet)
        breakpoint()
        assert action_on_turn == 'BET'
        assert not check_raise_hand_condition

# scenario1 24:37
    def test_new_bot_run_scenario2(self):
        """
        100% should call this, when short-stack bets < 50% pot on turn, don't consider it a BET?
        Nahh I don't like changing the hard-coded value of 30%;
        I prefer changing it so that if short-stack bets it is either not considered a bet OR I call if I have anything rated.

        ADDING:
        - if my SPR > 1.5 and bet is < 0.5 of pot and they are all in, consider it a short stack bet.

        ADDED: short_stack_all_in_bet to indicate if someone bets < 0.5 pot and they are all in on the turn, and my_SPR_before_any_betting > 1.5, then
            this flag is marked as True.
        """
        my_position = 4
        num_list = [14, 12, 11, 10, 9, 5]
        suit_list = ['H', 'D', 'S', 'C', 'S', 'C']
        big_blind = 0.2

        turn1, turn2 = [[10, 'H'], [8, 'D'], [5, 'D'], [3, 'C']], [[14, 'C'], [12, 'H'], [4, 'S'], [3, 'S']]
        pot_size = 12.0
        total_pot_incl_bets = 19.48
        biggest_bet = 3.74
        chips_detection = {4: False, 5: False, 6: False, 1: True, 2: False, 3: True}
        guy_to_right_bet_size = True
        has_it_been_three_bet = False
        fold_tracker = {5: True, 6: True, 1: False, 2: True, 3: False, 4: False}
        no_players_to_act_ahead_of_me = 0
        no_players_in_pot = 3
        my_SPR_before_any_betting = 2.03
        SPR_of_table_not_including_me = {5: 0.0, 6: 0.0, 1: 0.31, 2: 0.0, 3: 5.39}
        stack_tracker_start_of_street = {4: 24.35, 5: 0, 6: 0, 1: 3.74, 2: 0, 3: 64.65}
        stack_tracker_my_turn_on_turn = {4: 24.35, 5: 0, 6: 0, 1: 24.35, 2: 0, 3: 0.0}
        am_i_in_position_to_bettor = True
        short_stack_all_in_bet = True
        extra_information = {'my_on_flop_action': 'CALL', 'i_bet_on_flop': False, 'opp_bet_on_flop': True,
                             'checked_on_flop': False, 'pos_of_bettor_on_flop': 3, 'i_bet_on_turn': False,
                             'opp_bet_on_turn': True, 'checked_on_turn': False, 'pos_of_bettor_on_turn': 3,
                             'my_on_river_action': 'FOLD'}
        # action_on_turn = FOLD

        AMHOF = FillHandOnFlop(num_list, suit_list, [[10, 'H'], [8, 'D'], [3, 'C']], [[14, 'C'], [12, 'H'], [3, 'S']], my_position, extra_information)


        hand_ratings_turn1_summary, hand_ratings_turn2_summary, AMHOT = self.set_up_fill_turn_ratings(num_list, suit_list, turn1, turn2, extra_information, AMHOF)

        action_on_turn, check_raise_hand_condition = self.analyse_turn(
            guy_to_right_bet_size, pot_size, my_position, num_list, suit_list, big_blind,
             hand_ratings_turn1_summary, hand_ratings_turn2_summary, AMHOT,
             extra_information, no_players_to_act_ahead_of_me,
             my_SPR_before_any_betting, has_it_been_three_bet,
             no_players_in_pot, am_i_in_position_to_bettor, AMHOF, SPR_of_table_not_including_me,
             extra_information.get('pos_of_bettor_on_flop'), chips_detection, short_stack_all_in_bet)
        breakpoint()
        assert action_on_turn == 'BET'
        assert not check_raise_hand_condition


# scenario3 27:41
    def test_new_bot_run_scenario3(self):
        """
        Should for sure bet.

        CODEWISE:
        - one flop I had overpair, and weird straight completed; 10 6 4 on flop and 8 hit on turn.
        - Other flop I had top set on flop, on turn top set nut flush draw nothing completed.
        - heads up, Opp's SPR is just under 2. Mine is around 3-4.

        On other turn I would say if I had anything weak or weird straight completed;
        and other turn I have top set nut flush draw or rainbow turn and nothing completed;
        then go all in if heads up and SPR between myself and opp is <= 2.

        ACTUALLY, the above is quite specific;
        - Instead I coded that if I have top set nut flush draw nothing completed;
        And other board no flush or board pair and nothing was completed on flop, and there is a BET but not 3-bet, then CALL it.

        I suppose issue is on river will I call? Because a lot of straights can complete; should get it in;
        in this case add it to 'low' SPR cases that I will code out.
        """
        my_position = 1
        num_list = [14, 12, 11, 11, 8, 7]
        suit_list = ['S', 'C', 'S', 'H', 'H', 'S']
        big_blind = 0.2

        turn1, turn2 = [[10, 'C'], [8, 'C'], [6, 'H'], [4, 'D']], [[11, 'D'], [10, 'S'], [6, 'D'], [3, 'S']]
        pot_size = 7.5
        total_pot_incl_bets = 15.0
        biggest_bet = 7.5
        chips_detection = {1: False, 2: False, 3: False, 4: False, 5: True, 6: False}
        guy_to_right_bet_size = True
        has_it_been_three_bet = False
        fold_tracker = {2: True, 3: True, 4: True, 5: False, 6: True, 1: False}
        no_players_to_act_ahead_of_me = 0
        no_players_in_pot = 2
        my_SPR_before_any_betting = 3.62
        SPR_of_table_not_including_me = {2: 0.0, 3: 0.0, 4: 0.0, 5: 1.89, 6: 0.0}
        stack_tracker_start_of_street = {1: 27.17, 2: 0, 3: 0, 4: 0, 5: 14.14, 6: 0}
        stack_tracker_my_turn_on_turn = {1: 27.17, 2: 0, 3: 0, 4: 0, 5: 6.64, 6: 0}
        am_i_in_position_to_bettor = False
        short_stack_all_in_bet = False
        extra_information = {'my_on_flop_action': 'CALL', 'i_bet_on_flop': False, 'opp_bet_on_flop': True,
                             'checked_on_flop': False, 'pos_of_bettor_on_flop': 5, 'i_bet_on_turn': False,
                             'opp_bet_on_turn': True, 'checked_on_turn': False, 'pos_of_bettor_on_turn': 5,
                             'my_on_river_action': 'FOLD'}
        # action_on_turn = FOLD

        AMHOF = FillHandOnFlop(num_list, suit_list, [[10, 'C'], [6, 'H'], [4, 'D']], [[11, 'D'], [10, 'S'], [6, 'D']], my_position, extra_information)


        hand_ratings_turn1_summary, hand_ratings_turn2_summary, AMHOT = self.set_up_fill_turn_ratings(num_list, suit_list, turn1, turn2, extra_information, AMHOF)

        action_on_turn, check_raise_hand_condition = self.analyse_turn(
            guy_to_right_bet_size, pot_size, my_position, num_list, suit_list, big_blind,
             hand_ratings_turn1_summary, hand_ratings_turn2_summary, AMHOT,
             extra_information, no_players_to_act_ahead_of_me,
             my_SPR_before_any_betting, has_it_been_three_bet,
             no_players_in_pot, am_i_in_position_to_bettor, AMHOF, SPR_of_table_not_including_me,
             extra_information.get('pos_of_bettor_on_flop'), chips_detection, short_stack_all_in_bet)
        breakpoint()
        assert action_on_turn == 'BET'
        assert not check_raise_hand_condition


# scenario4 29:51
    def test_new_bot_run_scenario4(self):
        """
        Not sure why it is betting here I defo won't do this in real life.

        I've made it tighter, it was because of new_bot_run21_scenario3, in the board_paired function
        in turn analysis; it wasn't tight enough I've tightened it;
        It says last to act but I didn't code it, but now added it; changed it to in_position.
        """
        my_position = 4
        num_list = [12, 11, 8, 7, 4, 4]
        suit_list = ['D', 'S', 'D', 'S', 'H', 'C']
        big_blind = 0.2

        turn1, turn2 = [[14, 'C'], [11, 'D'], [10, 'D'], [5, 'H']], [[12, 'S'], [10, 'H'], [10, 'S'], [5, 'S']]
        pot_size = 3.0
        total_pot_incl_bets = 3.0
        biggest_bet = 0
        chips_detection = {4: False, 5: False, 6: False, 1: False, 2: False, 3: False}
        guy_to_right_bet_size = False
        has_it_been_three_bet = False
        fold_tracker = {5: False, 6: False, 1: False, 2: False, 3: False, 4: False}
        no_players_to_act_ahead_of_me = 2
        no_players_in_pot = 6
        my_SPR_before_any_betting = 8.59
        SPR_of_table_not_including_me = {5: 26.62, 6: 11.27, 1: 2.9, 2: 6.6, 3: 6.2}
        stack_tracker_start_of_street = {4: 25.77, 5: 79.87, 6: 33.82, 1: 8.69, 2: 19.79, 3: 18.6}
        stack_tracker_my_turn_on_turn = {}
        am_i_in_position_to_bettor = False
        short_stack_all_in_bet = False
        extra_information = {'my_on_flop_action': 'CALL', 'i_bet_on_flop': False, 'opp_bet_on_flop': False,
                             'checked_on_flop': True, 'pos_of_bettor_on_flop': None, 'i_bet_on_turn': True,
                             'opp_bet_on_turn': False, 'checked_on_turn': False, 'pos_of_bettor_on_turn': None,
                             'my_on_river_action': 'FOLD'}
        # action_on_turn = BET
        AMHOF = FillHandOnFlop(num_list, suit_list, [[14, 'C'], [11, 'D'], [10, 'D']], [[12, 'S'], [10, 'H'], [5, 'S']], my_position, extra_information)


        hand_ratings_turn1_summary, hand_ratings_turn2_summary, AMHOT = self.set_up_fill_turn_ratings(num_list, suit_list, turn1, turn2, extra_information, AMHOF)

        action_on_turn, check_raise_hand_condition = self.analyse_turn(
            guy_to_right_bet_size, pot_size, my_position, num_list, suit_list, big_blind,
             hand_ratings_turn1_summary, hand_ratings_turn2_summary, AMHOT,
             extra_information, no_players_to_act_ahead_of_me,
             my_SPR_before_any_betting, has_it_been_three_bet,
             no_players_in_pot, am_i_in_position_to_bettor, AMHOF, SPR_of_table_not_including_me,
             extra_information.get('pos_of_bettor_on_flop'), chips_detection, short_stack_all_in_bet)
        breakpoint()
        assert action_on_turn == 'BET'
        assert not check_raise_hand_condition
