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

    # scenario1 6:16
    def test_new_bot_run_scenario1(self):
        """
        TODO:haven't changed below

        Check why it is betting, I do like the BET, but understand why.
        I believe it is semi-bluffing IP, if so then perfect.
        Check if someone raises that it fold? - im 99% sure it does

        """
        my_position = 2
        num_list = [13, 12, 11, 11, 9, 5]
        suit_list = ['S', 'D', 'H', 'D', 'C', 'H']
        big_blind = 1.0

        turn1, turn2 = [[12, 'C'], [11, 'C'], [7, 'H'], [4, 'C']], [[13, 'H'], [13, 'D'], [10, 'S'], [6, 'C']]
        pot_size = 25.0
        total_pot_incl_bets = 25.0
        biggest_bet = 0
        chips_detection = {2: False, 3: False, 4: False, 5: False, 6: False, 1: False}
        guy_to_right_bet_size = False
        has_it_been_three_bet = False
        fold_tracker = {3: True, 4: False, 5: True, 6: True, 1: False, 2: False}
        no_players_to_act_ahead_of_me = 1
        no_players_in_pot = 3
        my_SPR_before_any_betting = 2.9
        SPR_of_table_not_including_me = {3: 0.0, 4: 5.83, 5: 0.0, 6: 0.0, 1: 7.0}
        stack_tracker_start_of_street = {2: 72.5, 3: 0, 4: 145.82, 5: 0, 6: 0, 1: 174.88}
        stack_tracker_my_turn_on_turn = {}
        am_i_in_position_to_bettor = False
        extra_information = {'my_on_flop_action': 'BET', 'i_bet_on_flop': True, 'opp_bet_on_flop': False,
                             'checked_on_flop': False, 'pos_of_bettor_on_flop': None, 'i_bet_on_turn': True,
                             'opp_bet_on_turn': False, 'checked_on_turn': False, 'pos_of_bettor_on_turn': None}
        # action_on_turn = BET
        AMHOF = FillHandOnFlop(num_list, suit_list, [[11, 'C'], [7, 'H'], [4, 'C']], [[13, 'H'], [13, 'D'], [10, 'S']], my_position, extra_information)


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


# scenario2 18:37
    def test_new_bot_run_scenario2(self):
        """
        TODO:haven't changed below

        If SPR is <= 1.5 btw myself and opp check that I am calling this off.
        Or BETTING it myself?
        """
        my_position = 2
        num_list = [13, 12, 11, 11, 9, 5]
        suit_list = ['S', 'D', 'H', 'D', 'C', 'H']
        big_blind = 1.0

        turn1, turn2 = [[12, 'C'], [11, 'C'], [7, 'H'], [4, 'C']], [[13, 'H'], [13, 'D'], [10, 'S'], [6, 'C']]
        pot_size = 25.0
        total_pot_incl_bets = 25.0
        biggest_bet = 0
        chips_detection = {2: False, 3: False, 4: False, 5: False, 6: False, 1: False}
        guy_to_right_bet_size = False
        has_it_been_three_bet = False
        fold_tracker = {3: True, 4: False, 5: True, 6: True, 1: False, 2: False}
        no_players_to_act_ahead_of_me = 1
        no_players_in_pot = 3
        my_SPR_before_any_betting = 2.9
        SPR_of_table_not_including_me = {3: 0.0, 4: 5.83, 5: 0.0, 6: 0.0, 1: 7.0}
        stack_tracker_start_of_street = {2: 72.5, 3: 0, 4: 145.82, 5: 0, 6: 0, 1: 174.88}
        stack_tracker_my_turn_on_turn = {}
        am_i_in_position_to_bettor = False
        extra_information = {'my_on_flop_action': 'BET', 'i_bet_on_flop': True, 'opp_bet_on_flop': False,
                             'checked_on_flop': False, 'pos_of_bettor_on_flop': None, 'i_bet_on_turn': True,
                             'opp_bet_on_turn': False, 'checked_on_turn': False, 'pos_of_bettor_on_turn': None}
        # action_on_turn = BET
        AMHOF = FillHandOnFlop(num_list, suit_list, [[11, 'C'], [7, 'H'], [4, 'C']], [[13, 'H'], [13, 'D'], [10, 'S']], my_position, extra_information)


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

# scenario3 24:04
    def test_new_bot_run_scenario3(self):
        """
        TODO:haven't changed below

        I would bet this in real life for sure after it has been checked on the flop.
        One important part is that 2 of the nut straight cards for 4 2 3 are accounted for.
        And it was checked on the flop.
        Any raises, you fold.
        """
        my_position = 2
        num_list = [13, 12, 11, 11, 9, 5]
        suit_list = ['S', 'D', 'H', 'D', 'C', 'H']
        big_blind = 1.0

        turn1, turn2 = [[12, 'C'], [11, 'C'], [7, 'H'], [4, 'C']], [[13, 'H'], [13, 'D'], [10, 'S'], [6, 'C']]
        pot_size = 25.0
        total_pot_incl_bets = 25.0
        biggest_bet = 0
        chips_detection = {2: False, 3: False, 4: False, 5: False, 6: False, 1: False}
        guy_to_right_bet_size = False
        has_it_been_three_bet = False
        fold_tracker = {3: True, 4: False, 5: True, 6: True, 1: False, 2: False}
        no_players_to_act_ahead_of_me = 1
        no_players_in_pot = 3
        my_SPR_before_any_betting = 2.9
        SPR_of_table_not_including_me = {3: 0.0, 4: 5.83, 5: 0.0, 6: 0.0, 1: 7.0}
        stack_tracker_start_of_street = {2: 72.5, 3: 0, 4: 145.82, 5: 0, 6: 0, 1: 174.88}
        stack_tracker_my_turn_on_turn = {}
        am_i_in_position_to_bettor = False
        extra_information = {'my_on_flop_action': 'BET', 'i_bet_on_flop': True, 'opp_bet_on_flop': False,
                             'checked_on_flop': False, 'pos_of_bettor_on_flop': None, 'i_bet_on_turn': True,
                             'opp_bet_on_turn': False, 'checked_on_turn': False, 'pos_of_bettor_on_turn': None}
        # action_on_turn = BET
        AMHOF = FillHandOnFlop(num_list, suit_list, [[11, 'C'], [7, 'H'], [4, 'C']], [[13, 'H'], [13, 'D'], [10, 'S']], my_position, extra_information)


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


# scenario4 50:01
    def test_new_bot_run_scenario4(self):
        """
        TODO:haven't changed below

        I should be betting this 100%.
        EVen without the straight if checked on the flop, and on turn I have second nut flush.
        If other board not completed or straight completed (maybe not if straight completed).
        But if not completed should defo bet, and if I have nut straight 10000% I should BET.

        Look on the river, I should RAISE.
        """
        my_position = 2
        num_list = [13, 12, 11, 11, 9, 5]
        suit_list = ['S', 'D', 'H', 'D', 'C', 'H']
        big_blind = 1.0

        turn1, turn2 = [[12, 'C'], [11, 'C'], [7, 'H'], [4, 'C']], [[13, 'H'], [13, 'D'], [10, 'S'], [6, 'C']]
        pot_size = 25.0
        total_pot_incl_bets = 25.0
        biggest_bet = 0
        chips_detection = {2: False, 3: False, 4: False, 5: False, 6: False, 1: False}
        guy_to_right_bet_size = False
        has_it_been_three_bet = False
        fold_tracker = {3: True, 4: False, 5: True, 6: True, 1: False, 2: False}
        no_players_to_act_ahead_of_me = 1
        no_players_in_pot = 3
        my_SPR_before_any_betting = 2.9
        SPR_of_table_not_including_me = {3: 0.0, 4: 5.83, 5: 0.0, 6: 0.0, 1: 7.0}
        stack_tracker_start_of_street = {2: 72.5, 3: 0, 4: 145.82, 5: 0, 6: 0, 1: 174.88}
        stack_tracker_my_turn_on_turn = {}
        am_i_in_position_to_bettor = False
        extra_information = {'my_on_flop_action': 'BET', 'i_bet_on_flop': True, 'opp_bet_on_flop': False,
                             'checked_on_flop': False, 'pos_of_bettor_on_flop': None, 'i_bet_on_turn': True,
                             'opp_bet_on_turn': False, 'checked_on_turn': False, 'pos_of_bettor_on_turn': None}
        # action_on_turn = BET
        AMHOF = FillHandOnFlop(num_list, suit_list, [[11, 'C'], [7, 'H'], [4, 'C']], [[13, 'H'], [13, 'D'], [10, 'S']], my_position, extra_information)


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


# scenario5 1:17:33
    def test_new_bot_run_scenario5(self):
        """
        TODO:haven't changed below

        I like a BET here for sure, heads up.
        What did opp bet on flop? defo straight, and good change he will continue.

        Then check on the river I BET with the nut house where it is double paired- very hard to have nut house.
        """
        my_position = 2
        num_list = [13, 12, 11, 11, 9, 5]
        suit_list = ['S', 'D', 'H', 'D', 'C', 'H']
        big_blind = 1.0

        turn1, turn2 = [[12, 'C'], [11, 'C'], [7, 'H'], [4, 'C']], [[13, 'H'], [13, 'D'], [10, 'S'], [6, 'C']]
        pot_size = 25.0
        total_pot_incl_bets = 25.0
        biggest_bet = 0
        chips_detection = {2: False, 3: False, 4: False, 5: False, 6: False, 1: False}
        guy_to_right_bet_size = False
        has_it_been_three_bet = False
        fold_tracker = {3: True, 4: False, 5: True, 6: True, 1: False, 2: False}
        no_players_to_act_ahead_of_me = 1
        no_players_in_pot = 3
        my_SPR_before_any_betting = 2.9
        SPR_of_table_not_including_me = {3: 0.0, 4: 5.83, 5: 0.0, 6: 0.0, 1: 7.0}
        stack_tracker_start_of_street = {2: 72.5, 3: 0, 4: 145.82, 5: 0, 6: 0, 1: 174.88}
        stack_tracker_my_turn_on_turn = {}
        am_i_in_position_to_bettor = False
        extra_information = {'my_on_flop_action': 'BET', 'i_bet_on_flop': True, 'opp_bet_on_flop': False,
                             'checked_on_flop': False, 'pos_of_bettor_on_flop': None, 'i_bet_on_turn': True,
                             'opp_bet_on_turn': False, 'checked_on_turn': False, 'pos_of_bettor_on_turn': None}
        # action_on_turn = BET
        AMHOF = FillHandOnFlop(num_list, suit_list, [[11, 'C'], [7, 'H'], [4, 'C']], [[13, 'H'], [13, 'D'], [10, 'S']], my_position, extra_information)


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


# scenario6 1:29:33
    def test_new_bot_run_scenario6(self):
        """
        TODO:haven't changed below

        Check that I am BETTING after it was checked round on the flop.
        For sure should bet, and fold to raise. and check call if heads up on river and someone bets.
        """
        my_position = 2
        num_list = [13, 12, 11, 11, 9, 5]
        suit_list = ['S', 'D', 'H', 'D', 'C', 'H']
        big_blind = 1.0

        turn1, turn2 = [[12, 'C'], [11, 'C'], [7, 'H'], [4, 'C']], [[13, 'H'], [13, 'D'], [10, 'S'], [6, 'C']]
        pot_size = 25.0
        total_pot_incl_bets = 25.0
        biggest_bet = 0
        chips_detection = {2: False, 3: False, 4: False, 5: False, 6: False, 1: False}
        guy_to_right_bet_size = False
        has_it_been_three_bet = False
        fold_tracker = {3: True, 4: False, 5: True, 6: True, 1: False, 2: False}
        no_players_to_act_ahead_of_me = 1
        no_players_in_pot = 3
        my_SPR_before_any_betting = 2.9
        SPR_of_table_not_including_me = {3: 0.0, 4: 5.83, 5: 0.0, 6: 0.0, 1: 7.0}
        stack_tracker_start_of_street = {2: 72.5, 3: 0, 4: 145.82, 5: 0, 6: 0, 1: 174.88}
        stack_tracker_my_turn_on_turn = {}
        am_i_in_position_to_bettor = False
        extra_information = {'my_on_flop_action': 'BET', 'i_bet_on_flop': True, 'opp_bet_on_flop': False,
                             'checked_on_flop': False, 'pos_of_bettor_on_flop': None, 'i_bet_on_turn': True,
                             'opp_bet_on_turn': False, 'checked_on_turn': False, 'pos_of_bettor_on_turn': None}
        # action_on_turn = BET
        AMHOF = FillHandOnFlop(num_list, suit_list, [[11, 'C'], [7, 'H'], [4, 'C']], [[13, 'H'], [13, 'D'], [10, 'S']], my_position, extra_information)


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


# scenario7 continuation flop scenario7
    def test_new_bot_run_scenario7(self):
        """
        Continuation from flop scenario3;
        On the turn I have AKQJ10 straight with a flush draw on turn which I don't have (nothing compelted on flop)
        other turn I have two pair with nut flush draw.

        hmmm it's folding...
        So let's correct it.

        CRUCIAL THING HERE IS THAT THE AKQJ10 STRAIGHT WAS NOT THERE ON THE FLOP!
        TODO: consider adding that someone, including myself BET, but don't think I would play it differently if someone didn't bet.
        """
        my_position = 6
        num_list = [14, 13, 7, 4, 2, 2]
        suit_list = ['D', 'H', 'C', 'S', 'S', 'D']
        big_blind = 0.6

        turn1, turn2 = [[12, 'H'], [11, 'H'], [10, 'C'], [4, 'C']], [[8, 'S'], [7, 'H'], [4, 'D'], [3, 'D']]
        pot_size = 25.0
        total_pot_incl_bets = 25.0
        biggest_bet = 0
        chips_detection = {2: False, 3: True, 4: False, 5: False, 6: False, 1: False}
        guy_to_right_bet_size = True
        has_it_been_three_bet = False
        fold_tracker = {3: True, 4: False, 5: True, 6: True, 1: False, 2: False}
        no_players_to_act_ahead_of_me = 1
        no_players_in_pot = 3
        my_SPR_before_any_betting = 2.9
        SPR_of_table_not_including_me = {3: 0.0, 4: 5.83, 5: 0.0, 6: 0.0, 1: 7.0}
        stack_tracker_start_of_street = {2: 72.5, 3: 0, 4: 145.82, 5: 0, 6: 0, 1: 174.88}
        stack_tracker_my_turn_on_turn = {}
        am_i_in_position_to_bettor = False
        extra_information = {'my_on_flop_action': 'CALL', 'i_bet_on_flop': False, 'opp_bet_on_flop': True,
                             'checked_on_flop': False, 'pos_of_bettor_on_flop': None}
        # action_on_turn = BET
        AMHOF = FillHandOnFlop(num_list, suit_list, [[11, 'H'], [10, 'C'], [4, 'C']], [[7, 'H'], [4, 'D'], [3, 'D']], my_position, extra_information)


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