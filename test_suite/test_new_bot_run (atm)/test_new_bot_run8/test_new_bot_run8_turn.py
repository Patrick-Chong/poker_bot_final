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

    # scenario1 30:23
    def test_detection_rec_scenario1(self):
        """
        Follow on from flop, not a scenario in the flop unit test.
        But changing the way the turn is played from the flop. I like the flop.

        I had trips btc, but the fourth of the trips was on the other flop.

        I BET IP (one person to act ahead of me). I bet and they were the only one that called.
        So I am HU OOP on the turn.

        SPR is just over 3, say 3.5ish; I don't have a house on the turn, and i have nothing on the other turn
        where straight completed; I should for SURE bet 1 more time.

        Then give up on the river if I don't hit a house, or just give up because odds are they have overhouse.
        But consider calling or betting myself on the river if hit a house.

        On the turn it is a semi-bluff.

        TODO: turn analysis took so long it didn't even register the first round of acting, it CHECKED cos I ran
        out of time; I think it's because I was downloading stuff in the backgroun, 99% sure.
        Before when I didn't upload/download stuff this never happens, so can leave it for now.
        """
        my_position = 5
        num_list = [13, 11, 10, 9, 6, 3]
        suit_list = ['H', 'C', 'S', 'D', 'D', 'S']
        big_blind = 0.6

        turn1, turn2 = [[8, 'C'], [7, 'C'], [3, 'C'], [3, 'H']], [[12, 'S'], [4, 'H'], [3, 'D'], [2, 'D']]
        pot_size = 21.6
        total_pot_incl_bets = 43.2
        biggest_bet = 43.2
        chips_detection = {5: False, 6: False, 1: False, 2: False, 3: False, 4: False}
        guy_to_right_bet_size = False
        has_it_been_three_bet = False
        fold_tracker = {6: False, 1: True, 2: True, 3: True, 4: True, 5: False}
        no_players_to_act_ahead_of_me = 0
        no_players_in_pot = 2
        my_SPR_before_any_betting = 3.6
        SPR_of_table_not_including_me = {6: 3.25, 1: 0.0, 2: 0.0, 3: 0.0, 4: 0.0}
        stack_tracker_start_of_street = {5: 77.84, 6: 70.25, 1: 0, 2: 0, 3: 0, 4: 0}
        stack_tracker_my_turn_on_turn = {5: 77.84, 6: 48.65, 1: 0, 2: 0, 3: 0, 4: 0}
        am_i_in_position_to_bettor = False
        extra_information = {'my_on_flop_action': 'BET', 'i_bet_on_flop': True, 'opp_bet_on_flop': False,
                             'checked_on_flop': False, 'pos_of_bettor_on_flop': None, 'i_bet_on_turn': False,
                             'opp_bet_on_turn': True, 'checked_on_turn': False, 'pos_of_bettor_on_turn': 6}
        # action_on_turn = FOLD

        AMHOF = FillHandOnFlop(num_list, suit_list, [[8, 'C'], [3, 'C'], [3, 'H']], [[12, 'S'], [3, 'D'], [2, 'D']], my_position, extra_information)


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


    # scenario2
    def test_detection_rec_scenario2(self):
        """
        Continuation from flop scenario2.

        On the flop straight completed on one flop, and I have flush draw above ten and middle set.
        On other flop I have 'top' set.
        I was aggressor.

        Nothing changed on flop1 on the turn, but on flop2 some weird straight completed, and I have flush draw above
        ten and set too.

        Codewise:
        - If I was aggressor on the flop, I want to bet again if the flop where straight completed doesn't change,
        and I have lots of equity on other turn too. e.g. set + flush draw.
        OR if set and nothing completed on other turn, BET and get it in if other want to get it in.

        N.B. Happy to get it in with this hand on the turn.

        I will adjust the scenario slightly to pretend that I BET on flop, which I would now do.
        Let's say one guy called, but I would play the exact same if more than one guy called.

        N.B. GET THIS IN, because likely you are free rolling other person since they are unlikely to have
        straight on BOTH boards, and even if they did you have equity.
        """
        my_position = 2
        num_list = [12, 11, 8, 7, 7, 6]
        suit_list = ['S', 'D', 'D', 'S', 'H', 'C']
        big_blind = 0.6

        turn1, turn2 = [[12, 'D'], [9, 'S'], [7, 'C'], [6, 'S']], [[11, 'C'], [7, 'D'], [5, 'S'], [3, 'S']]
        pot_size = 19
        total_pot_incl_bets = 19
        chips_detection = {2: False, 3: False, 4: False, 5: False, 6: False, 1: False}
        guy_to_right_bet_size = False
        has_it_been_three_bet = False
        no_players_to_act_ahead_of_me = 1
        no_players_in_pot = 2
        my_SPR_before_any_betting = 2.6
        SPR_of_table_not_including_me = {3: 4, 4: 0, 5: 0, 6: 0, 1: 0}
        am_i_in_position_to_bettor = False
        extra_information = {'my_on_flop_action': 'BET', 'i_bet_on_flop': True, 'opp_bet_on_flop': False,
                             'checked_on_flop': False, 'pos_of_bettor_on_flop': None, 'i_bet_on_turn': False,
                             'opp_bet_on_turn': False, 'checked_on_turn': True, 'pos_of_bettor_on_turn': None}

        AMHOF = FillHandOnFlop(num_list, suit_list, [[9, 'S'], [7, 'C'], [6, 'S']], [[11, 'C'], [7, 'D'], [3, 'S']], my_position, extra_information)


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


# scenario3 1:00:38
    def test_detection_rec_scenario3(self):
        """
        Checked on the flop and I am IP on the turn,
        on one turn I have nut wrap one turn and other I have open ended straight draw with flush draw above turn.
        It's actually second nut wrap?; can code either.

        Last to act or IP I should defo BET since it was checked on the flop and the turn.
        """
        my_position = 6
        num_list = [13, 12, 12, 12, 10, 9]
        suit_list = ['C', 'S', 'H', 'D', 'H', 'S']
        big_blind = 0.6

        turn1, turn2 = [[13, 'S'], [11, 'H'], [4, 'C'], [3, 'H']], [[11, 'C'], [8, 'D'], [3, 'C'], [2, 'S']]
        pot_size = 13.5
        total_pot_incl_bets = 13.5
        chips_detection = {6: False, 1: False, 2: False, 3: False, 4: False, 5: False}
        guy_to_right_bet_size = False
        has_it_been_three_bet = False
        fold_tracker = {1: False, 2: False, 3: False, 4: True, 5: False, 6: False}
        no_players_to_act_ahead_of_me = 0
        no_players_in_pot = 5
        my_SPR_before_any_betting = 5.76
        SPR_of_table_not_including_me = {1: 13.11, 2: 5.83, 3: 7.43, 4: 0.0, 5: 2.1}
        stack_tracker_start_of_street = {6: 77.8, 1: 176.98, 2: 78.65, 3: 100.28, 4: 0, 5: 28.41}
        stack_tracker_my_turn_on_turn = {}
        am_i_in_position_to_bettor = False
        extra_information = {'my_on_flop_action': 'CALL', 'i_bet_on_flop': False, 'opp_bet_on_flop': False,
                             'checked_on_flop': True, 'pos_of_bettor_on_flop': None, 'i_bet_on_turn': False,
                             'opp_bet_on_turn': False, 'checked_on_turn': True, 'pos_of_bettor_on_turn': None}
        # action_on_turn = CALL

        AMHOF = FillHandOnFlop(num_list, suit_list, [[13, 'S'], [11, 'H'], [3, 'H']], [[8, 'D'], [3, 'C'], [2, 'S']], my_position, extra_information)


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


# scenario3 1:12:22
    def test_detection_rec_scenario4(self):
        """
        This is almost pure bluffing but not quite.

        K 7 7 6
        K Q Q K

        I have 7 and A A in my hand.

        Full-ring it was checked on the flop and I and last to act and it is checked to me on the turn.
        I should 100% BET.

        CODEWISE:
        I think the best way to code it is to say, if checked on the flop and turn, and I am IP.
        non-top card paired on one turn, and I have trips on that turn.
        And the non-paired card, two of them are on the other turn.
        Then BET.

        TODO: Consider adding that I have overpair on other board? Because then even if someone has me beat
        on that board where I have trips, I am likely good on the other board.
        """
        my_position = 6
        num_list = [14, 14, 8, 7, 5, 3]
        suit_list = ['S', 'H', 'S', 'D', 'H', 'C']
        big_blind = 0.6

        turn1, turn2 = [[13, 'H'], [7, 'H'], [7, 'S'], [6, 'S']], [[13, 'C'], [13, 'S'], [12, 'D'], [12, 'H']]
        pot_size = 4.5
        total_pot_incl_bets = 4.5
        chips_detection = {6: False, 1: False, 2: False, 3: False, 4: False, 5: False}
        guy_to_right_bet_size = False
        has_it_been_three_bet = False
        fold_tracker = {1: False, 2: False, 3: False, 4: True, 5: False, 6: False}
        no_players_to_act_ahead_of_me = 0
        no_players_in_pot = 5
        my_SPR_before_any_betting = 15.65
        SPR_of_table_not_including_me = {1: 39.67, 2: 22.75, 3: 0.0, 4: 0.0, 5: 10.24}
        stack_tracker_start_of_street = {6: 70.42, 1: 178.5, 2: 102.38, 3: 0, 4: 0, 5: 46.1}
        stack_tracker_my_turn_on_turn = {}
        am_i_in_position_to_bettor = False
        extra_information = {'my_on_flop_action': 'CALL', 'i_bet_on_flop': False, 'opp_bet_on_flop': False,
                             'checked_on_flop': True, 'pos_of_bettor_on_flop': None, 'i_bet_on_turn': False,
                             'opp_bet_on_turn': False, 'checked_on_turn': True, 'pos_of_bettor_on_turn': None,
                             'my_on_river_action': 'FOLD'}
        # action_on_turn = CALL

        AMHOF = FillHandOnFlop(num_list, suit_list, [[13, 'H'], [7, 'H'], [6, 'S']], [[13, 'C'], [12, 'D'], [12, 'H']], my_position, extra_information)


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