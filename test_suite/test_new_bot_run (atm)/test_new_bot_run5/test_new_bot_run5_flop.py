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

    # scenario1 17:59
    def test_bot_run_scenario1(self):
        """
        Head up I am IP.

        I have nut house one flop and other straight completed but I have nothing.
        Checking that I do BET indeed.

        Yepp I do bet.
        """
        my_position = 6
        num_list = [14, 7, 5, 5, 2, 2]
        suit_list = ['C', 'S', 'S', 'D', 'C', 'D']
        big_blind = 4

        flop1, flop2 = [[14, 'H'], [14, 'D'], [2, 'S']], [[11, 'D'], [7, 'H'], [6, 'S']]
        pot_size = 28
        chips_detection = {5: False, 6: False, 1: False, 2: False, 3: False, 4: False}
        guy_to_right_bet_size = False
        has_it_been_three_bet = False
        no_players_to_act_ahead_of_me = 0
        no_players_in_pot = 2
        my_SPR_before_any_betting = 10
        SPR_of_table_not_including_me = {1: 0, 2: 0, 3: 0, 4: 0, 5: 20}
        am_i_in_position_to_bettor = False
        extra_information = {'my_on_flop_action': 'CALL', 'i_bet_on_flop': False, 'opp_bet_on_flop': False,
                             'checked_on_flop': True, 'pos_of_bettor_on_flop': None, 'i_bet_on_turn': False,
                             'opp_bet_on_turn': False, 'checked_on_turn': True, 'pos_of_bettor_on_turn': None,
                             'my_on_river_action': 'CALL'}

        hand_ratings_board1_summary, hand_ratings_board2_summary, AMHOF = self.set_up_fill_flop_ratings(num_list,
                                                                                                        suit_list,
                                                                                                        flop1,
                                                                                                        flop2,
                                                                                                        my_position,
                                                                                                        extra_information)

        action_on_flop, check_raise_hand_condition = self.analyse_flop(guy_to_right_bet_size, pot_size, my_position,
                                                                       num_list, suit_list, big_blind,
                                                                       hand_ratings_board1_summary,
                                                                       hand_ratings_board2_summary, AMHOF,
                                                                       extra_information,
                                                                       no_players_to_act_ahead_of_me,
                                                                       my_SPR_before_any_betting,
                                                                       has_it_been_three_bet,
                                                                       no_players_in_pot,
                                                                       SPR_of_table_not_including_me,
                                                                       am_i_in_position_to_bettor, chips_detection)
        breakpoint()
        assert action_on_flop == 'BET'
        assert not check_raise_hand_condition

# scenario1 23:26
    def test_bot_run_scenario2(self):
        """
        Heads up I am IP.

        Both flops paired, one high card and one low card.

        I have trips on high card, with one overcard.
        Nothing on other board.

        But checked to me -> BET as semi-bluff/equity.

        I say semi-bluff but it is a he has it or he doesn't situation.

        Nope it's checking.

        # TODO: in this case the other paired flop where I have nothing on is highly paired K Q Q, which makes it even more of a 'scarier'
        Consider adding something like if other board is paired above 10 or something; i.e. the NON-PAIRED card.
        """
        my_position = 6
        num_list = [14,11, 7, 7, 4, 3]
        suit_list = ['H', 'D', 'S', 'D', 'H', 'D']
        big_blind = 4

        flop1, flop2 = [[13, 'H'], [12, 'D'], [12, 'S']], [[14, 'D'], [14, 'H'], [8, 'S']]
        pot_size = 36
        chips_detection = {5: False, 6: False, 1: False, 2: False, 3: False, 4: False}
        guy_to_right_bet_size = False
        has_it_been_three_bet = False
        no_players_to_act_ahead_of_me = 0
        no_players_in_pot = 2
        my_SPR_before_any_betting = 10
        SPR_of_table_not_including_me = {1: 0, 2: 0, 3: 0, 4: 0, 5: 20}
        am_i_in_position_to_bettor = False
        extra_information = {'my_on_flop_action': 'CALL', 'i_bet_on_flop': False, 'opp_bet_on_flop': False,
                             'checked_on_flop': True, 'pos_of_bettor_on_flop': None, 'i_bet_on_turn': False,
                             'opp_bet_on_turn': False, 'checked_on_turn': True, 'pos_of_bettor_on_turn': None,
                             'my_on_river_action': 'CALL'}

        hand_ratings_board1_summary, hand_ratings_board2_summary, AMHOF = self.set_up_fill_flop_ratings(num_list,
                                                                                                        suit_list,
                                                                                                        flop1,
                                                                                                        flop2,
                                                                                                        my_position,
                                                                                                        extra_information)

        action_on_flop, check_raise_hand_condition = self.analyse_flop(guy_to_right_bet_size, pot_size, my_position,
                                                                       num_list, suit_list, big_blind,
                                                                       hand_ratings_board1_summary,
                                                                       hand_ratings_board2_summary, AMHOF,
                                                                       extra_information,
                                                                       no_players_to_act_ahead_of_me,
                                                                       my_SPR_before_any_betting,
                                                                       has_it_been_three_bet,
                                                                       no_players_in_pot,
                                                                       SPR_of_table_not_including_me,
                                                                       am_i_in_position_to_bettor, chips_detection)
        breakpoint()
        assert action_on_flop == 'BET'
        assert not check_raise_hand_condition

# scenario1 24:11
    def test_bot_run_scenario3(self):
        """
        I have nut wrap with nut flush draw one flop.
        Other flop is paired and I Have none of it.

        We are heads up and I am in position and it is checked to me.

        Adding this to check that I am BETTING.

        Nope it's checking.

        Check why, I must've added some monster draw one flop and nothing on other that is paired;

        Yes but I only added for 'low' paired boards, not high paired boards, so let's add, especially heads up!
        """
        my_position = 6
        num_list = [13,11, 10, 9, 8, 4]
        suit_list = ['H', 'S', 'H', 'S', 'H', 'D']
        big_blind = 4

        flop1, flop2 = [[12, 'S'], [9, 'H'], [7, 'H']], [[14, 'H'], [14, 'C'], [11, 'H']]
        pot_size = 14
        chips_detection = {5: False, 6: False, 1: False, 2: False, 3: False, 4: False}
        guy_to_right_bet_size = False
        has_it_been_three_bet = False
        no_players_to_act_ahead_of_me = 0
        no_players_in_pot = 2
        my_SPR_before_any_betting = 10
        SPR_of_table_not_including_me = {1: 0, 2: 0, 3: 0, 4: 0, 5: 20}
        am_i_in_position_to_bettor = False
        extra_information = {'my_on_flop_action': 'CALL', 'i_bet_on_flop': False, 'opp_bet_on_flop': False,
                             'checked_on_flop': True, 'pos_of_bettor_on_flop': None, 'i_bet_on_turn': False,
                             'opp_bet_on_turn': False, 'checked_on_turn': True, 'pos_of_bettor_on_turn': None,
                             'my_on_river_action': 'CALL'}

        hand_ratings_board1_summary, hand_ratings_board2_summary, AMHOF = self.set_up_fill_flop_ratings(num_list,
                                                                                                        suit_list,
                                                                                                        flop1,
                                                                                                        flop2,
                                                                                                        my_position,
                                                                                                        extra_information)

        action_on_flop, check_raise_hand_condition = self.analyse_flop(guy_to_right_bet_size, pot_size, my_position,
                                                                       num_list, suit_list, big_blind,
                                                                       hand_ratings_board1_summary,
                                                                       hand_ratings_board2_summary, AMHOF,
                                                                       extra_information,
                                                                       no_players_to_act_ahead_of_me,
                                                                       my_SPR_before_any_betting,
                                                                       has_it_been_three_bet,
                                                                       no_players_in_pot,
                                                                       SPR_of_table_not_including_me,
                                                                       am_i_in_position_to_bettor, chips_detection)
        breakpoint()
        assert action_on_flop == 'BET'
        assert not check_raise_hand_condition

# scenario1 43:18
    def test_bot_run_scenario4(self):
        """
        We are short handed; 3-ways (make sure to code this)

        I have AKQJ10 wrap with flush draw above 10 (Q high).

        Other board is one-toned flush draw, and I have top pair above 10 (this is important).
        I am last to act -> BET.
        """
        my_position = 6
        num_list = [14, 12, 11, 6, 3, 2]
        suit_list = ['D', 'C', 'C', 'D', 'C', 'H']
        big_blind = 4

        flop1, flop2 = [[11, 'S'], [7, 'D'], [4, 'S']], [[13, 'D'], [10, 'C'], [4, 'C']]
        pot_size = 60
        chips_detection = {5: False, 6: False, 1: False, 2: False, 3: False, 4: False}
        guy_to_right_bet_size = False
        has_it_been_three_bet = False
        no_players_to_act_ahead_of_me = 0
        no_players_in_pot = 3
        my_SPR_before_any_betting = 12
        SPR_of_table_not_including_me = {1: 7, 2: 3.4, 3: 0, 4: 0, 5: 0}
        am_i_in_position_to_bettor = False
        extra_information = {'my_on_flop_action': 'CALL', 'i_bet_on_flop': False, 'opp_bet_on_flop': False,
                             'checked_on_flop': True, 'pos_of_bettor_on_flop': None}

        hand_ratings_board1_summary, hand_ratings_board2_summary, AMHOF = self.set_up_fill_flop_ratings(num_list,
                                                                                                        suit_list,
                                                                                                        flop1,
                                                                                                        flop2,
                                                                                                        my_position,
                                                                                                        extra_information)

        action_on_flop, check_raise_hand_condition = self.analyse_flop(guy_to_right_bet_size, pot_size, my_position,
                                                                       num_list, suit_list, big_blind,
                                                                       hand_ratings_board1_summary,
                                                                       hand_ratings_board2_summary, AMHOF,
                                                                       extra_information,
                                                                       no_players_to_act_ahead_of_me,
                                                                       my_SPR_before_any_betting,
                                                                       has_it_been_three_bet,
                                                                       no_players_in_pot,
                                                                       SPR_of_table_not_including_me,
                                                                       am_i_in_position_to_bettor, chips_detection)
        breakpoint()
        assert action_on_flop == 'BET'
        assert not check_raise_hand_condition

# scenario1 45:30
    def test_bot_run_scenario5(self):
        """
        One flop is dry; with ace on it.

        Other flop rainbow I have second nut straight.

        Checked to me short handed -> BET. I am last to act.
        """
        my_position = 6
        num_list = [11, 11, 5, 3, 2, 2]
        suit_list = ['H', 'C', 'H', 'H', 'S', 'H']
        big_blind = 4

        flop1, flop2 = [[14, 'H'], [10, 'S'], [5, 'D']], [[6, 'C'], [4, 'H'], [3, 'S']]
        pot_size = 24
        chips_detection = {5: False, 6: False, 1: False, 2: False, 3: False, 4: False}
        guy_to_right_bet_size = False
        has_it_been_three_bet = False
        no_players_to_act_ahead_of_me = 0
        no_players_in_pot = 3
        my_SPR_before_any_betting = 12
        SPR_of_table_not_including_me = {1: 7, 2: 3.4, 3: 0, 4: 0, 5: 0}
        am_i_in_position_to_bettor = False
        extra_information = {'my_on_flop_action': 'CALL', 'i_bet_on_flop': False, 'opp_bet_on_flop': False,
                             'checked_on_flop': True, 'pos_of_bettor_on_flop': None}

        hand_ratings_board1_summary, hand_ratings_board2_summary, AMHOF = self.set_up_fill_flop_ratings(num_list,
                                                                                                        suit_list,
                                                                                                        flop1,
                                                                                                        flop2,
                                                                                                        my_position,
                                                                                                        extra_information)

        action_on_flop, check_raise_hand_condition = self.analyse_flop(guy_to_right_bet_size, pot_size, my_position,
                                                                       num_list, suit_list, big_blind,
                                                                       hand_ratings_board1_summary,
                                                                       hand_ratings_board2_summary, AMHOF,
                                                                       extra_information,
                                                                       no_players_to_act_ahead_of_me,
                                                                       my_SPR_before_any_betting,
                                                                       has_it_been_three_bet,
                                                                       no_players_in_pot,
                                                                       SPR_of_table_not_including_me,
                                                                       am_i_in_position_to_bettor, chips_detection)
        breakpoint()
        assert action_on_flop == 'BET'
        assert not check_raise_hand_condition

# scenario1 49:06
    def test_bot_run_scenario6(self):
        """
        Second nut wrap, but it makes the nut wrap with lowest card on rainbow flop; 11 8 6 and i have 10 9 8 7

        Other flop one toned flush, and I have top two pair, and crucially top pair is K (A or K) I would say are good here.
        I also have inside straight draw to the nut straight.

        We are short-handed, and I am second last to act, checked to me -> BET.

        One new thing to add is having second nut wrap, but it making the nut wrap with the lowest flop num;
        because then there is an extra 4 outs to the nut straight.

        It is actually two toned, but I think if I check that I have top two pair with ace or king, then it's fine.
        """
        my_position = 5
        num_list = [13, 10, 9, 8, 7, 3]
        suit_list = ['D', 'D', 'H', 'C', 'D', 'C']
        big_blind = 4

        flop1, flop2 = [[11, 'D'], [8, 'S'], [6, 'H']], [[13, 'H'], [7, 'H'], [5, 'C']]
        pot_size = 12
        chips_detection = {5: False, 6: False, 1: False, 2: False, 3: False, 4: False}
        guy_to_right_bet_size = False
        has_it_been_three_bet = False
        no_players_to_act_ahead_of_me = 1
        no_players_in_pot = 3
        my_SPR_before_any_betting = 12
        SPR_of_table_not_including_me = {1: 7, 2: 3.4, 3: 0, 4: 0, 5: 0}
        am_i_in_position_to_bettor = False
        extra_information = {'my_on_flop_action': 'CALL', 'i_bet_on_flop': False, 'opp_bet_on_flop': False,
                             'checked_on_flop': True, 'pos_of_bettor_on_flop': None}

        hand_ratings_board1_summary, hand_ratings_board2_summary, AMHOF = self.set_up_fill_flop_ratings(num_list,
                                                                                                        suit_list,
                                                                                                        flop1,
                                                                                                        flop2,
                                                                                                        my_position,
                                                                                                        extra_information)

        action_on_flop, check_raise_hand_condition = self.analyse_flop(guy_to_right_bet_size, pot_size, my_position,
                                                                       num_list, suit_list, big_blind,
                                                                       hand_ratings_board1_summary,
                                                                       hand_ratings_board2_summary, AMHOF,
                                                                       extra_information,
                                                                       no_players_to_act_ahead_of_me,
                                                                       my_SPR_before_any_betting,
                                                                       has_it_been_three_bet,
                                                                       no_players_in_pot,
                                                                       SPR_of_table_not_including_me,
                                                                       am_i_in_position_to_bettor, chips_detection)
        breakpoint()
        assert action_on_flop == 'BET'
        assert not check_raise_hand_condition

# scenario1 55:40
    def test_bot_run_scenario7(self):
        """
        Full ring I am last to act checked to me.

        I have middle set on a one-toned flush draw flop., other flop open straight completed;
        my middle set blocks the nut straight.
        N.B. quite important I also have the ace blocker on that flop as there is a flush draw (include this or rainbow).

        Just to note on the flop where I have middle set there is also a flush draw.
        If flush comes in on the turn where I have ace blocker, and SPR >= 4, I am BETTING.

        Also I actually have open ended straight draw where the straight is completed;
        so add that either flop is rainbow, I have ace blocker or I have open ended straight draw where straight is completed
        """
        my_position = 6
        num_list = [14, 13, 8, 5, 5, 3]
        suit_list = ['S', 'D', 'C', 'H', 'D', 'H']
        big_blind = 4

        flop1, flop2 = [[7, 'S'], [6, 'S'], [3, 'D']], [[9, 'C'], [5, 'C'], [2, 'S']]
        pot_size = 20
        chips_detection = {5: False, 6: False, 1: False, 2: False, 3: False, 4: False}
        guy_to_right_bet_size = False
        has_it_been_three_bet = False
        no_players_to_act_ahead_of_me = 0
        no_players_in_pot = 4
        my_SPR_before_any_betting = 20
        SPR_of_table_not_including_me = {1: 10, 2: 40, 3: 30, 4: 0, 5: 0}
        am_i_in_position_to_bettor = False
        extra_information = {'my_on_flop_action': 'CALL', 'i_bet_on_flop': False, 'opp_bet_on_flop': False,
                             'checked_on_flop': True, 'pos_of_bettor_on_flop': None}

        hand_ratings_board1_summary, hand_ratings_board2_summary, AMHOF = self.set_up_fill_flop_ratings(num_list,
                                                                                                        suit_list,
                                                                                                        flop1,
                                                                                                        flop2,
                                                                                                        my_position,
                                                                                                        extra_information)

        action_on_flop, check_raise_hand_condition = self.analyse_flop(guy_to_right_bet_size, pot_size, my_position,
                                                                       num_list, suit_list, big_blind,
                                                                       hand_ratings_board1_summary,
                                                                       hand_ratings_board2_summary, AMHOF,
                                                                       extra_information,
                                                                       no_players_to_act_ahead_of_me,
                                                                       my_SPR_before_any_betting,
                                                                       has_it_been_three_bet,
                                                                       no_players_in_pot,
                                                                       SPR_of_table_not_including_me,
                                                                       am_i_in_position_to_bettor, chips_detection)
        breakpoint()
        assert action_on_flop == 'BET'
        assert not check_raise_hand_condition