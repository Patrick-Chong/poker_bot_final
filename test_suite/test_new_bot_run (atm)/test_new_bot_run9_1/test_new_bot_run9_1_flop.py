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

    # scenario1 7:05
    def test_bot_run_scenario1(self):
        """
        Not sure why I am betting I have 4th nut flush one flop and middle set/'top' set other flop.

        Ohh actually I flopped middle set on the flush completed board too!

        The issue is that AKQJ10 straight completed on the non-flush completed board on turn.
        And nothing changed on the flush completed board.

        Heads up I am OOP on turn, guy bet and I folded; if I am going to BET on flop.
        I have to call on turn, especially if SPR is higher, and it is like 6ish or bit less.
        """
        my_position = 3
        num_list = [12, 10, 10, 9, 6, 4]
        suit_list = ['C', 'C', 'D', 'S', 'S', 'C']
        big_blind = 0.2

        flop1, flop2 = [[12, 'S'], [10, 'H'], [4, 'D']], [[13, 'S'], [10, 'S'], [3, 'S']]
        pot_size = 1.5
        total_pot_incl_bets = 1.5
        biggest_bet = 0
        chips_detection = {3: False, 4: False, 5: False, 6: False, 1: False, 2: False}
        guy_to_right_bet_size = False
        has_it_been_three_bet = False
        fold_tracker = {4: False, 5: False, 6: False, 1: True, 2: False, 3: False}
        no_players_to_act_ahead_of_me = 3
        no_players_in_pot = 5
        my_SPR_before_any_betting = 19.2
        SPR_of_table_not_including_me = {4: 29.31, 5: 16.15, 6: 21.37, 1: 0.0, 2: 20.81}
        am_i_in_position_to_bettor = False
        extra_information = {'my_on_flop_action': 'BET', 'i_bet_on_flop': True, 'opp_bet_on_flop': False,
                             'checked_on_flop': False, 'pos_of_bettor_on_flop': None, 'i_bet_on_turn': True,
                             'opp_bet_on_turn': False, 'checked_on_turn': False, 'pos_of_bettor_on_turn': None}
        # action_on_flop = BET


        hand_ratings_board1_summary, hand_ratings_board2_summary, AMHOF = self.set_up_fill_flop_ratings(num_list, suit_list, flop1, flop2, my_position, extra_information)

        action_on_flop, check_raise_hand_condition = self.analyse_flop(guy_to_right_bet_size, pot_size, my_position, num_list, suit_list, big_blind,
                                                                       hand_ratings_board1_summary, hand_ratings_board2_summary, AMHOF,
                                                                       extra_information, no_players_to_act_ahead_of_me,
                                                                       my_SPR_before_any_betting, has_it_been_three_bet,
                                                                       no_players_in_pot, SPR_of_table_not_including_me,
                                                                       am_i_in_position_to_bettor, chips_detection)
        breakpoint()
        assert action_on_flop == 'BET'
        assert not check_raise_hand_condition

    # scenario2 33:10
    def test_bot_run_scenario2(self):
        """
        I have trips tcp with 4 overcards.

        Other board is one-toned straight draw.

        TODO: ONE THING TO NOTE:
            It is K Q 4; this is less draw heavy than say A 6 7; because you can go upwards from 6 7,
            but not from K Q!

        TODO: Worth adding one-toned straight AKQJ10; as this is less draw heavy!
            Or at least KQ, QJ, are less draw heavy; J10 has the full upper draw still.
            Given the above lets call it one-toned straight KQJ straight draw.

        CODEWISE:
        - I think if I have top two pair with top pair above 10 one board, and other trips with 4 or more overcards,
        I am ready to get it in, or at least to BET if checked to me, and to CALL if I am IN POSITION to bettor
        Or Raise if I am not.
        """
        my_position = 4
        num_list = [14, 13, 9, 7, 6, 4]
        suit_list = ['D', 'D', 'H', 'H', 'H', 'D']
        big_blind = 0.2

        flop1, flop2 = [[9, 'S'], [9, 'C'], [5, 'H']], [[13, 'C'], [12, 'S'], [4, 'H']]
        pot_size = 6.0
        total_pot_incl_bets = 6.0
        biggest_bet = 0
        chips_detection = {4: False, 5: False, 6: False, 1: False, 2: False, 3: False}
        guy_to_right_bet_size = False
        has_it_been_three_bet = False
        fold_tracker = {5: False, 6: False, 1: False, 2: False, 3: False, 4: False}
        no_players_to_act_ahead_of_me = 2
        no_players_in_pot = 6
        my_SPR_before_any_betting = 4.47
        SPR_of_table_not_including_me = {5: 6.67, 6: 11.7, 1: 3.06, 2: 10.67, 3: 2.8}
        am_i_in_position_to_bettor = False
        extra_information = {'my_on_flop_action': 'CALL', 'i_bet_on_flop': False, 'opp_bet_on_flop': False,
                             'checked_on_flop': True, 'pos_of_bettor_on_flop': None, 'i_bet_on_turn': False,
                             'opp_bet_on_turn': True, 'checked_on_turn': False, 'pos_of_bettor_on_turn': 2,
                             'my_on_river_action': 'CALL'}
        # action_on_flop = CALL


        hand_ratings_board1_summary, hand_ratings_board2_summary, AMHOF = self.set_up_fill_flop_ratings(num_list, suit_list, flop1, flop2, my_position, extra_information)

        action_on_flop, check_raise_hand_condition = self.analyse_flop(guy_to_right_bet_size, pot_size, my_position, num_list, suit_list, big_blind,
                                                                       hand_ratings_board1_summary, hand_ratings_board2_summary, AMHOF,
                                                                       extra_information, no_players_to_act_ahead_of_me,
                                                                       my_SPR_before_any_betting, has_it_been_three_bet,
                                                                       no_players_in_pot, SPR_of_table_not_including_me,
                                                                       am_i_in_position_to_bettor, chips_detection)
        breakpoint()
        assert action_on_flop == 'BET'
        assert not check_raise_hand_condition


    # scenario3 35:05
    def test_bot_run_scenario3(self):
        """
        Nothing to add here as I folded in game, just to show why top two pair on both flops and second
        nut flush draw can be doing badly and you want to only get in money if you have close to the nuts.
        Especially on earlier streets.

        The timestamp is correct.
        """