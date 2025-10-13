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



# scenario1 00:19
    def test_bot_run_scenario1(self):
        """
        TODO: haven't changed below

        I like the idea of a bet here IP;
        blocking one of the 4's and drawing to inside straight with the nut flush draw.
        """
        my_position = 5
        num_list = [14, 11, 10, 10, 4, 4]
        suit_list = ['D', 'C', 'S', 'C', 'S', 'D']
        big_blind = 1.0

        flop1, flop2 = [[13, 'D'], [12, 'S'], [3, 'C']], [[11, 'S'], [10, 'H'], [8, 'D']]
        pot_size = 21.0
        total_pot_incl_bets = 42.0
        biggest_bet = 42.0
        chips_detection = {5: False, 6: False, 1: False, 2: True, 3: False, 4: False}
        guy_to_right_bet_size = True
        has_it_been_three_bet = False
        fold_tracker = {6: False, 1: False, 2: False, 3: True, 4: True, 5: False}
        no_players_to_act_ahead_of_me = 2
        no_players_in_pot = 4
        my_SPR_before_any_betting = 3.64
        SPR_of_table_not_including_me = {6: 1.66, 1: 7.83, 2: 10.68, 3: 9.75, 4: 4.9}
        am_i_in_position_to_bettor = True
        extra_information = {'my_on_flop_action': 'FOLD', 'i_bet_on_flop': False, 'opp_bet_on_flop': False,
                             'checked_on_flop': False, 'pos_of_bettor_on_flop': 2, 'i_bet_on_turn': False,
                             'opp_bet_on_turn': True, 'checked_on_turn': False, 'pos_of_bettor_on_turn': 6}
        # action_on_flop = FOLD

        hand_ratings_board1_summary, hand_ratings_board2_summary, AMHOF = self.set_up_fill_flop_ratings(num_list, suit_list,
                                                                                                        flop1, flop2,
                                                                                                        my_position,
                                                                                                        extra_information)

        action_on_flop, check_raise_hand_condition = self.analyse_flop(guy_to_right_bet_size, pot_size, my_position,
                                                                       num_list, suit_list, big_blind,
                                                                       hand_ratings_board1_summary,
                                                                       hand_ratings_board2_summary, AMHOF,
                                                                       extra_information, no_players_to_act_ahead_of_me,
                                                                       my_SPR_before_any_betting, has_it_been_three_bet,
                                                                       no_players_in_pot, SPR_of_table_not_including_me,
                                                                       am_i_in_position_to_bettor, chips_detection)
        breakpoint()
        assert action_on_flop == 'BET'
        assert not check_raise_hand_condition


# scenario2 11:49
    def test_bot_run_scenario2(self):
        """
        TODO: haven't changed below

        Similar to a scenario in bot_run25, where guy with short stack jams all in, I should raise if I have something
        made strong, like house with overhouse avail, and no one 'BET' it before me.
        """
        my_position = 5
        num_list = [14, 11, 10, 10, 4, 4]
        suit_list = ['D', 'C', 'S', 'C', 'S', 'D']
        big_blind = 1.0

        flop1, flop2 = [[13, 'D'], [12, 'S'], [3, 'C']], [[11, 'S'], [10, 'H'], [8, 'D']]
        pot_size = 21.0
        total_pot_incl_bets = 42.0
        biggest_bet = 42.0
        chips_detection = {5: False, 6: False, 1: False, 2: True, 3: False, 4: False}
        guy_to_right_bet_size = True
        has_it_been_three_bet = False
        fold_tracker = {6: False, 1: False, 2: False, 3: True, 4: True, 5: False}
        no_players_to_act_ahead_of_me = 2
        no_players_in_pot = 4
        my_SPR_before_any_betting = 3.64
        SPR_of_table_not_including_me = {6: 1.66, 1: 7.83, 2: 10.68, 3: 9.75, 4: 4.9}
        am_i_in_position_to_bettor = True
        extra_information = {'my_on_flop_action': 'FOLD', 'i_bet_on_flop': False, 'opp_bet_on_flop': False,
                             'checked_on_flop': False, 'pos_of_bettor_on_flop': 2, 'i_bet_on_turn': False,
                             'opp_bet_on_turn': True, 'checked_on_turn': False, 'pos_of_bettor_on_turn': 6}
        # action_on_flop = FOLD

        hand_ratings_board1_summary, hand_ratings_board2_summary, AMHOF = self.set_up_fill_flop_ratings(num_list, suit_list,
                                                                                                        flop1, flop2,
                                                                                                        my_position,
                                                                                                        extra_information)

        action_on_flop, check_raise_hand_condition = self.analyse_flop(guy_to_right_bet_size, pot_size, my_position,
                                                                       num_list, suit_list, big_blind,
                                                                       hand_ratings_board1_summary,
                                                                       hand_ratings_board2_summary, AMHOF,
                                                                       extra_information, no_players_to_act_ahead_of_me,
                                                                       my_SPR_before_any_betting, has_it_been_three_bet,
                                                                       no_players_in_pot, SPR_of_table_not_including_me,
                                                                       am_i_in_position_to_bettor, chips_detection)
        breakpoint()
        assert action_on_flop == 'BET'
        assert not check_raise_hand_condition


# scenario2 24:38
def test_bot_run_scenario2(self):
    """
    TODO: haven't changed below

    Looks at the exploit and boards; I should BET this too if I am ever last to act like this.
    Where one board is made J J A, and J on other board, is completed with higher draw.
    J 9 7 with two diamonds. It is scary with anyone with 10 8 .
    """
    my_position = 5
    num_list = [14, 11, 10, 10, 4, 4]
    suit_list = ['D', 'C', 'S', 'C', 'S', 'D']
    big_blind = 1.0

    flop1, flop2 = [[13, 'D'], [12, 'S'], [3, 'C']], [[11, 'S'], [10, 'H'], [8, 'D']]
    pot_size = 21.0
    total_pot_incl_bets = 42.0
    biggest_bet = 42.0
    chips_detection = {5: False, 6: False, 1: False, 2: True, 3: False, 4: False}
    guy_to_right_bet_size = True
    has_it_been_three_bet = False
    fold_tracker = {6: False, 1: False, 2: False, 3: True, 4: True, 5: False}
    no_players_to_act_ahead_of_me = 2
    no_players_in_pot = 4
    my_SPR_before_any_betting = 3.64
    SPR_of_table_not_including_me = {6: 1.66, 1: 7.83, 2: 10.68, 3: 9.75, 4: 4.9}
    am_i_in_position_to_bettor = True
    extra_information = {'my_on_flop_action': 'FOLD', 'i_bet_on_flop': False, 'opp_bet_on_flop': False,
                         'checked_on_flop': False, 'pos_of_bettor_on_flop': 2, 'i_bet_on_turn': False,
                         'opp_bet_on_turn': True, 'checked_on_turn': False, 'pos_of_bettor_on_turn': 6}
    # action_on_flop = FOLD

    hand_ratings_board1_summary, hand_ratings_board2_summary, AMHOF = self.set_up_fill_flop_ratings(num_list, suit_list,
                                                                                                    flop1, flop2,
                                                                                                    my_position,
                                                                                                    extra_information)

    action_on_flop, check_raise_hand_condition = self.analyse_flop(guy_to_right_bet_size, pot_size, my_position,
                                                                   num_list, suit_list, big_blind,
                                                                   hand_ratings_board1_summary,
                                                                   hand_ratings_board2_summary, AMHOF,
                                                                   extra_information, no_players_to_act_ahead_of_me,
                                                                   my_SPR_before_any_betting, has_it_been_three_bet,
                                                                   no_players_in_pot, SPR_of_table_not_including_me,
                                                                   am_i_in_position_to_bettor, chips_detection)
    breakpoint()
    assert action_on_flop == 'BET'
    assert not check_raise_hand_condition


# scenario3 44:36
def test_bot_run_scenario3(self):
    """
    TODO: haven't changed below

    Should raise it here for sure. I would in real life.
    """
    my_position = 5
    num_list = [14, 11, 10, 10, 4, 4]
    suit_list = ['D', 'C', 'S', 'C', 'S', 'D']
    big_blind = 1.0

    flop1, flop2 = [[13, 'D'], [12, 'S'], [3, 'C']], [[11, 'S'], [10, 'H'], [8, 'D']]
    pot_size = 21.0
    total_pot_incl_bets = 42.0
    biggest_bet = 42.0
    chips_detection = {5: False, 6: False, 1: False, 2: True, 3: False, 4: False}
    guy_to_right_bet_size = True
    has_it_been_three_bet = False
    fold_tracker = {6: False, 1: False, 2: False, 3: True, 4: True, 5: False}
    no_players_to_act_ahead_of_me = 2
    no_players_in_pot = 4
    my_SPR_before_any_betting = 3.64
    SPR_of_table_not_including_me = {6: 1.66, 1: 7.83, 2: 10.68, 3: 9.75, 4: 4.9}
    am_i_in_position_to_bettor = True
    extra_information = {'my_on_flop_action': 'FOLD', 'i_bet_on_flop': False, 'opp_bet_on_flop': False,
                         'checked_on_flop': False, 'pos_of_bettor_on_flop': 2, 'i_bet_on_turn': False,
                         'opp_bet_on_turn': True, 'checked_on_turn': False, 'pos_of_bettor_on_turn': 6}
    # action_on_flop = FOLD

    hand_ratings_board1_summary, hand_ratings_board2_summary, AMHOF = self.set_up_fill_flop_ratings(num_list, suit_list,
                                                                                                    flop1, flop2,
                                                                                                    my_position,
                                                                                                    extra_information)

    action_on_flop, check_raise_hand_condition = self.analyse_flop(guy_to_right_bet_size, pot_size, my_position,
                                                                   num_list, suit_list, big_blind,
                                                                   hand_ratings_board1_summary,
                                                                   hand_ratings_board2_summary, AMHOF,
                                                                   extra_information, no_players_to_act_ahead_of_me,
                                                                   my_SPR_before_any_betting, has_it_been_three_bet,
                                                                   no_players_in_pot, SPR_of_table_not_including_me,
                                                                   am_i_in_position_to_bettor, chips_detection)
    breakpoint()
    assert action_on_flop == 'BET'
    assert not check_raise_hand_condition


# scenario4 47:50
def test_bot_run_scenario4(self):
    """
    TODO: haven't changed below

    I would call for sure in real life.

    See the turn, and the guy who BET, I think I would/should fold (I think***)
    """
    my_position = 5
    num_list = [14, 11, 10, 10, 4, 4]
    suit_list = ['D', 'C', 'S', 'C', 'S', 'D']
    big_blind = 1.0

    flop1, flop2 = [[13, 'D'], [12, 'S'], [3, 'C']], [[11, 'S'], [10, 'H'], [8, 'D']]
    pot_size = 21.0
    total_pot_incl_bets = 42.0
    biggest_bet = 42.0
    chips_detection = {5: False, 6: False, 1: False, 2: True, 3: False, 4: False}
    guy_to_right_bet_size = True
    has_it_been_three_bet = False
    fold_tracker = {6: False, 1: False, 2: False, 3: True, 4: True, 5: False}
    no_players_to_act_ahead_of_me = 2
    no_players_in_pot = 4
    my_SPR_before_any_betting = 3.64
    SPR_of_table_not_including_me = {6: 1.66, 1: 7.83, 2: 10.68, 3: 9.75, 4: 4.9}
    am_i_in_position_to_bettor = True
    extra_information = {'my_on_flop_action': 'FOLD', 'i_bet_on_flop': False, 'opp_bet_on_flop': False,
                         'checked_on_flop': False, 'pos_of_bettor_on_flop': 2, 'i_bet_on_turn': False,
                         'opp_bet_on_turn': True, 'checked_on_turn': False, 'pos_of_bettor_on_turn': 6}
    # action_on_flop = FOLD

    hand_ratings_board1_summary, hand_ratings_board2_summary, AMHOF = self.set_up_fill_flop_ratings(num_list, suit_list,
                                                                                                    flop1, flop2,
                                                                                                    my_position,
                                                                                                    extra_information)

    action_on_flop, check_raise_hand_condition = self.analyse_flop(guy_to_right_bet_size, pot_size, my_position,
                                                                   num_list, suit_list, big_blind,
                                                                   hand_ratings_board1_summary,
                                                                   hand_ratings_board2_summary, AMHOF,
                                                                   extra_information, no_players_to_act_ahead_of_me,
                                                                   my_SPR_before_any_betting, has_it_been_three_bet,
                                                                   no_players_in_pot, SPR_of_table_not_including_me,
                                                                   am_i_in_position_to_bettor, chips_detection)
    breakpoint()
    assert action_on_flop == 'BET'
    assert not check_raise_hand_condition


# scenario5 1:03:14
def test_bot_run_scenario5(self):
    """
    TODO: haven't changed below

    emergency - why am i calling??
    """
    my_position = 5
    num_list = [14, 11, 10, 10, 4, 4]
    suit_list = ['D', 'C', 'S', 'C', 'S', 'D']
    big_blind = 1.0

    flop1, flop2 = [[13, 'D'], [12, 'S'], [3, 'C']], [[11, 'S'], [10, 'H'], [8, 'D']]
    pot_size = 21.0
    total_pot_incl_bets = 42.0
    biggest_bet = 42.0
    chips_detection = {5: False, 6: False, 1: False, 2: True, 3: False, 4: False}
    guy_to_right_bet_size = True
    has_it_been_three_bet = False
    fold_tracker = {6: False, 1: False, 2: False, 3: True, 4: True, 5: False}
    no_players_to_act_ahead_of_me = 2
    no_players_in_pot = 4
    my_SPR_before_any_betting = 3.64
    SPR_of_table_not_including_me = {6: 1.66, 1: 7.83, 2: 10.68, 3: 9.75, 4: 4.9}
    am_i_in_position_to_bettor = True
    extra_information = {'my_on_flop_action': 'FOLD', 'i_bet_on_flop': False, 'opp_bet_on_flop': False,
                         'checked_on_flop': False, 'pos_of_bettor_on_flop': 2, 'i_bet_on_turn': False,
                         'opp_bet_on_turn': True, 'checked_on_turn': False, 'pos_of_bettor_on_turn': 6}
    # action_on_flop = FOLD

    hand_ratings_board1_summary, hand_ratings_board2_summary, AMHOF = self.set_up_fill_flop_ratings(num_list, suit_list,
                                                                                                    flop1, flop2,
                                                                                                    my_position,
                                                                                                    extra_information)

    action_on_flop, check_raise_hand_condition = self.analyse_flop(guy_to_right_bet_size, pot_size, my_position,
                                                                   num_list, suit_list, big_blind,
                                                                   hand_ratings_board1_summary,
                                                                   hand_ratings_board2_summary, AMHOF,
                                                                   extra_information, no_players_to_act_ahead_of_me,
                                                                   my_SPR_before_any_betting, has_it_been_three_bet,
                                                                   no_players_in_pot, SPR_of_table_not_including_me,
                                                                   am_i_in_position_to_bettor, chips_detection)
    breakpoint()
    assert action_on_flop == 'BET'
    assert not check_raise_hand_condition


# scenario5 1:13:20
def test_bot_run_scenario6(self):
    """
    TODO: haven't changed below

    It is exactly a real BET, I should call this for sure.
    """
    my_position = 5
    num_list = [14, 11, 10, 10, 4, 4]
    suit_list = ['D', 'C', 'S', 'C', 'S', 'D']
    big_blind = 1.0

    flop1, flop2 = [[13, 'D'], [12, 'S'], [3, 'C']], [[11, 'S'], [10, 'H'], [8, 'D']]
    pot_size = 21.0
    total_pot_incl_bets = 42.0
    biggest_bet = 42.0
    chips_detection = {5: False, 6: False, 1: False, 2: True, 3: False, 4: False}
    guy_to_right_bet_size = True
    has_it_been_three_bet = False
    fold_tracker = {6: False, 1: False, 2: False, 3: True, 4: True, 5: False}
    no_players_to_act_ahead_of_me = 2
    no_players_in_pot = 4
    my_SPR_before_any_betting = 3.64
    SPR_of_table_not_including_me = {6: 1.66, 1: 7.83, 2: 10.68, 3: 9.75, 4: 4.9}
    am_i_in_position_to_bettor = True
    extra_information = {'my_on_flop_action': 'FOLD', 'i_bet_on_flop': False, 'opp_bet_on_flop': False,
                         'checked_on_flop': False, 'pos_of_bettor_on_flop': 2, 'i_bet_on_turn': False,
                         'opp_bet_on_turn': True, 'checked_on_turn': False, 'pos_of_bettor_on_turn': 6}
    # action_on_flop = FOLD

    hand_ratings_board1_summary, hand_ratings_board2_summary, AMHOF = self.set_up_fill_flop_ratings(num_list, suit_list,
                                                                                                    flop1, flop2,
                                                                                                    my_position,
                                                                                                    extra_information)

    action_on_flop, check_raise_hand_condition = self.analyse_flop(guy_to_right_bet_size, pot_size, my_position,
                                                                   num_list, suit_list, big_blind,
                                                                   hand_ratings_board1_summary,
                                                                   hand_ratings_board2_summary, AMHOF,
                                                                   extra_information, no_players_to_act_ahead_of_me,
                                                                   my_SPR_before_any_betting, has_it_been_three_bet,
                                                                   no_players_in_pot, SPR_of_table_not_including_me,
                                                                   am_i_in_position_to_bettor, chips_detection)
    breakpoint()
    assert action_on_flop == 'BET'
    assert not check_raise_hand_condition


# scenario7 1:19:15
def test_bot_run_scenario7(self):
    """
    TODO: haven't changed below

    I would for sure call this in person.
    """
    my_position = 5
    num_list = [14, 11, 10, 10, 4, 4]
    suit_list = ['D', 'C', 'S', 'C', 'S', 'D']
    big_blind = 1.0

    flop1, flop2 = [[13, 'D'], [12, 'S'], [3, 'C']], [[11, 'S'], [10, 'H'], [8, 'D']]
    pot_size = 21.0
    total_pot_incl_bets = 42.0
    biggest_bet = 42.0
    chips_detection = {5: False, 6: False, 1: False, 2: True, 3: False, 4: False}
    guy_to_right_bet_size = True
    has_it_been_three_bet = False
    fold_tracker = {6: False, 1: False, 2: False, 3: True, 4: True, 5: False}
    no_players_to_act_ahead_of_me = 2
    no_players_in_pot = 4
    my_SPR_before_any_betting = 3.64
    SPR_of_table_not_including_me = {6: 1.66, 1: 7.83, 2: 10.68, 3: 9.75, 4: 4.9}
    am_i_in_position_to_bettor = True
    extra_information = {'my_on_flop_action': 'FOLD', 'i_bet_on_flop': False, 'opp_bet_on_flop': False,
                         'checked_on_flop': False, 'pos_of_bettor_on_flop': 2, 'i_bet_on_turn': False,
                         'opp_bet_on_turn': True, 'checked_on_turn': False, 'pos_of_bettor_on_turn': 6}
    # action_on_flop = FOLD

    hand_ratings_board1_summary, hand_ratings_board2_summary, AMHOF = self.set_up_fill_flop_ratings(num_list, suit_list,
                                                                                                    flop1, flop2,
                                                                                                    my_position,
                                                                                                    extra_information)

    action_on_flop, check_raise_hand_condition = self.analyse_flop(guy_to_right_bet_size, pot_size, my_position,
                                                                   num_list, suit_list, big_blind,
                                                                   hand_ratings_board1_summary,
                                                                   hand_ratings_board2_summary, AMHOF,
                                                                   extra_information, no_players_to_act_ahead_of_me,
                                                                   my_SPR_before_any_betting, has_it_been_three_bet,
                                                                   no_players_in_pot, SPR_of_table_not_including_me,
                                                                   am_i_in_position_to_bettor, chips_detection)
    breakpoint()
    assert action_on_flop == 'BET'
    assert not check_raise_hand_condition


# scenario8 1:43:07
def test_bot_run_scenario8(self):
    """
    TODO: haven't changed below

    I don't hate the fold but I reckon I would call once in real life.
    """
    my_position = 5
    num_list = [14, 11, 10, 10, 4, 4]
    suit_list = ['D', 'C', 'S', 'C', 'S', 'D']
    big_blind = 1.0

    flop1, flop2 = [[13, 'D'], [12, 'S'], [3, 'C']], [[11, 'S'], [10, 'H'], [8, 'D']]
    pot_size = 21.0
    total_pot_incl_bets = 42.0
    biggest_bet = 42.0
    chips_detection = {5: False, 6: False, 1: False, 2: True, 3: False, 4: False}
    guy_to_right_bet_size = True
    has_it_been_three_bet = False
    fold_tracker = {6: False, 1: False, 2: False, 3: True, 4: True, 5: False}
    no_players_to_act_ahead_of_me = 2
    no_players_in_pot = 4
    my_SPR_before_any_betting = 3.64
    SPR_of_table_not_including_me = {6: 1.66, 1: 7.83, 2: 10.68, 3: 9.75, 4: 4.9}
    am_i_in_position_to_bettor = True
    extra_information = {'my_on_flop_action': 'FOLD', 'i_bet_on_flop': False, 'opp_bet_on_flop': False,
                         'checked_on_flop': False, 'pos_of_bettor_on_flop': 2, 'i_bet_on_turn': False,
                         'opp_bet_on_turn': True, 'checked_on_turn': False, 'pos_of_bettor_on_turn': 6}
    # action_on_flop = FOLD

    hand_ratings_board1_summary, hand_ratings_board2_summary, AMHOF = self.set_up_fill_flop_ratings(num_list, suit_list,
                                                                                                    flop1, flop2,
                                                                                                    my_position,
                                                                                                    extra_information)

    action_on_flop, check_raise_hand_condition = self.analyse_flop(guy_to_right_bet_size, pot_size, my_position,
                                                                   num_list, suit_list, big_blind,
                                                                   hand_ratings_board1_summary,
                                                                   hand_ratings_board2_summary, AMHOF,
                                                                   extra_information, no_players_to_act_ahead_of_me,
                                                                   my_SPR_before_any_betting, has_it_been_three_bet,
                                                                   no_players_in_pot, SPR_of_table_not_including_me,
                                                                   am_i_in_position_to_bettor, chips_detection)
    breakpoint()
    assert action_on_flop == 'BET'
    assert not check_raise_hand_condition


# scenario9 1:44:29
def test_bot_run_scenario9(self):
    """
    TODO: haven't changed below

    No way should it be folding.

    Look on turn make sure I am playing it that way in bot given SPRs.
    """
    my_position = 5
    num_list = [14, 11, 10, 10, 4, 4]
    suit_list = ['D', 'C', 'S', 'C', 'S', 'D']
    big_blind = 1.0

    flop1, flop2 = [[13, 'D'], [12, 'S'], [3, 'C']], [[11, 'S'], [10, 'H'], [8, 'D']]
    pot_size = 21.0
    total_pot_incl_bets = 42.0
    biggest_bet = 42.0
    chips_detection = {5: False, 6: False, 1: False, 2: True, 3: False, 4: False}
    guy_to_right_bet_size = True
    has_it_been_three_bet = False
    fold_tracker = {6: False, 1: False, 2: False, 3: True, 4: True, 5: False}
    no_players_to_act_ahead_of_me = 2
    no_players_in_pot = 4
    my_SPR_before_any_betting = 3.64
    SPR_of_table_not_including_me = {6: 1.66, 1: 7.83, 2: 10.68, 3: 9.75, 4: 4.9}
    am_i_in_position_to_bettor = True
    extra_information = {'my_on_flop_action': 'FOLD', 'i_bet_on_flop': False, 'opp_bet_on_flop': False,
                         'checked_on_flop': False, 'pos_of_bettor_on_flop': 2, 'i_bet_on_turn': False,
                         'opp_bet_on_turn': True, 'checked_on_turn': False, 'pos_of_bettor_on_turn': 6}
    # action_on_flop = FOLD

    hand_ratings_board1_summary, hand_ratings_board2_summary, AMHOF = self.set_up_fill_flop_ratings(num_list, suit_list,
                                                                                                    flop1, flop2,
                                                                                                    my_position,
                                                                                                    extra_information)

    action_on_flop, check_raise_hand_condition = self.analyse_flop(guy_to_right_bet_size, pot_size, my_position,
                                                                   num_list, suit_list, big_blind,
                                                                   hand_ratings_board1_summary,
                                                                   hand_ratings_board2_summary, AMHOF,
                                                                   extra_information, no_players_to_act_ahead_of_me,
                                                                   my_SPR_before_any_betting, has_it_been_three_bet,
                                                                   no_players_in_pot, SPR_of_table_not_including_me,
                                                                   am_i_in_position_to_bettor, chips_detection)
    breakpoint()
    assert action_on_flop == 'BET'
    assert not check_raise_hand_condition


# scenario10 1:46:25
def test_bot_run_scenario10(self):
    """
    TODO: haven't changed below

    Should defo be calling.
    """
    my_position = 5
    num_list = [14, 11, 10, 10, 4, 4]
    suit_list = ['D', 'C', 'S', 'C', 'S', 'D']
    big_blind = 1.0

    flop1, flop2 = [[13, 'D'], [12, 'S'], [3, 'C']], [[11, 'S'], [10, 'H'], [8, 'D']]
    pot_size = 21.0
    total_pot_incl_bets = 42.0
    biggest_bet = 42.0
    chips_detection = {5: False, 6: False, 1: False, 2: True, 3: False, 4: False}
    guy_to_right_bet_size = True
    has_it_been_three_bet = False
    fold_tracker = {6: False, 1: False, 2: False, 3: True, 4: True, 5: False}
    no_players_to_act_ahead_of_me = 2
    no_players_in_pot = 4
    my_SPR_before_any_betting = 3.64
    SPR_of_table_not_including_me = {6: 1.66, 1: 7.83, 2: 10.68, 3: 9.75, 4: 4.9}
    am_i_in_position_to_bettor = True
    extra_information = {'my_on_flop_action': 'FOLD', 'i_bet_on_flop': False, 'opp_bet_on_flop': False,
                         'checked_on_flop': False, 'pos_of_bettor_on_flop': 2, 'i_bet_on_turn': False,
                         'opp_bet_on_turn': True, 'checked_on_turn': False, 'pos_of_bettor_on_turn': 6}
    # action_on_flop = FOLD

    hand_ratings_board1_summary, hand_ratings_board2_summary, AMHOF = self.set_up_fill_flop_ratings(num_list, suit_list,
                                                                                                    flop1, flop2,
                                                                                                    my_position,
                                                                                                    extra_information)

    action_on_flop, check_raise_hand_condition = self.analyse_flop(guy_to_right_bet_size, pot_size, my_position,
                                                                   num_list, suit_list, big_blind,
                                                                   hand_ratings_board1_summary,
                                                                   hand_ratings_board2_summary, AMHOF,
                                                                   extra_information, no_players_to_act_ahead_of_me,
                                                                   my_SPR_before_any_betting, has_it_been_three_bet,
                                                                   no_players_in_pot, SPR_of_table_not_including_me,
                                                                   am_i_in_position_to_bettor, chips_detection)
    breakpoint()
    assert action_on_flop == 'BET'
    assert not check_raise_hand_condition


# scenario11 1:50:51
def test_bot_run_scenario11(self):
    """
    TODO: haven't changed below

    See why error - why stack was misdetected in logs and if we can make it more resilient to this.
    """
    my_position = 5
    num_list = [14, 11, 10, 10, 4, 4]
    suit_list = ['D', 'C', 'S', 'C', 'S', 'D']
    big_blind = 1.0

    flop1, flop2 = [[13, 'D'], [12, 'S'], [3, 'C']], [[11, 'S'], [10, 'H'], [8, 'D']]
    pot_size = 21.0
    total_pot_incl_bets = 42.0
    biggest_bet = 42.0
    chips_detection = {5: False, 6: False, 1: False, 2: True, 3: False, 4: False}
    guy_to_right_bet_size = True
    has_it_been_three_bet = False
    fold_tracker = {6: False, 1: False, 2: False, 3: True, 4: True, 5: False}
    no_players_to_act_ahead_of_me = 2
    no_players_in_pot = 4
    my_SPR_before_any_betting = 3.64
    SPR_of_table_not_including_me = {6: 1.66, 1: 7.83, 2: 10.68, 3: 9.75, 4: 4.9}
    am_i_in_position_to_bettor = True
    extra_information = {'my_on_flop_action': 'FOLD', 'i_bet_on_flop': False, 'opp_bet_on_flop': False,
                         'checked_on_flop': False, 'pos_of_bettor_on_flop': 2, 'i_bet_on_turn': False,
                         'opp_bet_on_turn': True, 'checked_on_turn': False, 'pos_of_bettor_on_turn': 6}
    # action_on_flop = FOLD

    hand_ratings_board1_summary, hand_ratings_board2_summary, AMHOF = self.set_up_fill_flop_ratings(num_list, suit_list,
                                                                                                    flop1, flop2,
                                                                                                    my_position,
                                                                                                    extra_information)

    action_on_flop, check_raise_hand_condition = self.analyse_flop(guy_to_right_bet_size, pot_size, my_position,
                                                                   num_list, suit_list, big_blind,
                                                                   hand_ratings_board1_summary,
                                                                   hand_ratings_board2_summary, AMHOF,
                                                                   extra_information, no_players_to_act_ahead_of_me,
                                                                   my_SPR_before_any_betting, has_it_been_three_bet,
                                                                   no_players_in_pot, SPR_of_table_not_including_me,
                                                                   am_i_in_position_to_bettor, chips_detection)
    breakpoint()
    assert action_on_flop == 'BET'
    assert not check_raise_hand_condition