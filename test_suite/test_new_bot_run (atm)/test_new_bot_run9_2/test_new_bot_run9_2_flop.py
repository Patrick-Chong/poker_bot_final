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


    # scenario1 13:02
    def test_bot_run_scenario1(self):
        """
        My hand is quite strong here; one flop I have nut flush draw and it is one-toned flush,
        I also have top pair. and 3 overcards to the second num.

        Other flop Ihave second nut flush draw and inside straight draw.

        It's full-ring and checked to me; my SPR is around 5.
        I think it's worth betting and folding to 3-bet.

        Codewise;
        - nut flush draw on one-toned flush draw flop with top pair
        - Other flop second nut flush draw.
        """
        my_position = 4
        num_list = [14, 13, 12, 9, 7, 4]
        suit_list = ['H', 'S', 'D', 'D', 'S', 'H']
        big_blind = 0.2

        flop1, flop2 = [[12, 'H'], [8, 'C'], [2, 'H']], [[10, 'D'], [5, 'S'], [2, 'S']]
        pot_size = 4.2
        total_pot_incl_bets = 4.2
        biggest_bet = 0
        chips_detection = {4: False, 5: False, 6: False, 1: False, 2: False, 3: False}
        guy_to_right_bet_size = False
        has_it_been_three_bet = False
        fold_tracker = {5: False, 6: False, 1: False, 2: False, 3: False, 4: False}
        no_players_to_act_ahead_of_me = 2
        no_players_in_pot = 6
        my_SPR_before_any_betting = 4.99
        SPR_of_table_not_including_me = {5: 18.56, 6: 7.56, 1: 10.33, 2: 9.52, 3: 4.14}
        am_i_in_position_to_bettor = False
        extra_information = {'my_on_flop_action': 'CALL', 'i_bet_on_flop': False, 'opp_bet_on_flop': False,
                             'checked_on_flop': True, 'pos_of_bettor_on_flop': None, 'i_bet_on_turn': False,
                             'opp_bet_on_turn': True, 'checked_on_turn': False, 'pos_of_bettor_on_turn': 3,
                             'my_on_river_action': 'FOLD'}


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

# scenario2 25:00
    def test_bot_run_scenario2(self):
        """
        Part value part semi-bluff.

        Full-ring on flop, I am last to act, I have second nut flush, there are two of those flush cards on
        the other flop too. Other flop is paired, I have nothing on it.

        Checked to me -> BET. Fold to any raise.

        It is to card paired, but I think any paired I would bet in real life.

        Codewise:
        - Say I have second nut flush one flop, and other is paired, I am last to act in full-ring.
        """
        my_position = 6
        num_list = [11, 11, 10, 6, 6, 2]
        suit_list = ['H', 'C', 'C', 'C', 'D', 'H']
        big_blind = 0.2

        flop1, flop2 = [[7, 'C'], [7, 'H'], [4, 'H']], [[14, 'H'], [12, 'H'], [5, 'H']]
        pot_size = 5.4
        total_pot_incl_bets = 5.4
        biggest_bet = 0
        chips_detection = {6: False, 1: False, 2: False, 3: False, 4: False, 5: False}
        guy_to_right_bet_size = False
        has_it_been_three_bet = False
        fold_tracker = {1: False, 2: False, 3: False, 4: False, 5: False, 6: False}
        no_players_to_act_ahead_of_me = 0
        no_players_in_pot = 6
        my_SPR_before_any_betting = 5.02
        SPR_of_table_not_including_me = {1: 13.96, 2: 5.67, 3: 14.44, 4: 7.21, 5: 3.54}
        am_i_in_position_to_bettor = False
        extra_information = {'my_on_flop_action': 'CALL', 'i_bet_on_flop': False, 'opp_bet_on_flop': False,
                             'checked_on_flop': True, 'pos_of_bettor_on_flop': None, 'i_bet_on_turn': False,
                             'opp_bet_on_turn': True, 'checked_on_turn': False, 'pos_of_bettor_on_turn': 4,
                             'my_on_river_action': 'FOLD'}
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


    # scenario3 33:15
    def test_bot_run_scenario3(self):
        """
        I folded to a guy who bet who i am IP to.

        I don't hate the fold but in real life I would call at least once.

        I have trips tcp with 4 overcards.
        Other board paired low card I don't have anything,
        and importantly the non-paired card is low** i.e. nuts can change.

        SPR of me is 6 and opp who bet is a bit higher.

        Since I am IP, if I hit nut house on turn and he checks then I get it in.
        Or he might even have trips on other board, and nuts on other board more likely to change
        as the nums are smaller, and it is bcp.

        Codewise:
        - Bet but not 3-bet and I am IP to bettor
        - Trips tcp 4 or more overcards
        - Other flop board paired low card, and non-paired card is low; say 7 or lower
        - SPR of me and opp is >= 6

        CALL the bet.


        Separately also check that if I am IP, and checked to me that I am BETTING in this spot.
        Nope, I am checking at the moment, adding a BET if I am IP.
        Let's make it strict, let's say last to act.
        Because I don't mind taking a free card either and can BET on the turn when you are more sure
        others (particularly the guy in front of you if full ring) does not have much.
        """
        my_position = 4
        num_list = [13, 12, 11, 10, 8, 3]
        suit_list = ['D', 'C', 'H', 'H', 'D', 'D']
        big_blind = 0.2

        flop1, flop2 = [[3, 'D'], [2, 'H'], [2, 'D']], [[10, 'D'], [10, 'C'], [7, 'C']]
        pot_size = 5.0
        chips_detection = {6: False, 1: False, 2: False, 3: False, 4: False, 5: True}
        guy_to_right_bet_size = True
        has_it_been_three_bet = False
        no_players_to_act_ahead_of_me = 3
        no_players_in_pot = 5
        my_SPR_before_any_betting = 5.4
        SPR_of_table_not_including_me = {1: 12.77, 2: 0.0, 3: 16.37, 4: 10.44, 5: 8.04}
        am_i_in_position_to_bettor = True
        extra_information = {}

        hand_ratings_board1_summary, hand_ratings_board2_summary, AMHOF = self.set_up_fill_flop_ratings(num_list,
                                                                                                        suit_list,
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


    # scenario2 54:05
    def test_bot_run_scenario4(self):
        """
        I am last to act, I have top set on a dry flop, (KKK)
        and other flop I have open-ended straight draw with second nut flush draw.

        It has been BET, checking that I do raise.

        It only called the BET. It's also calling a 3-bet, but I want it to get it in in all cases.

        It is only calling because it's running through some generic stuff, which I'm moving further down now.
        To the bottom in fact.
        """
        my_position = 6
        num_list = [13, 13, 13, 10, 10, 5]
        suit_list = ['S', 'C', 'D', 'S', 'H', 'D']
        big_blind = 0.2

        flop1, flop2 = [[13, 'H'], [9, 'C'], [5, 'S']], [[12, 'S'], [11, 'S'], [6, 'C']]
        pot_size = 4.0
        total_pot_incl_bets = 8.0
        biggest_bet = 4.0
        chips_detection = {6: False, 1: False, 2: True, 3: False, 4: False, 5: False}
        guy_to_right_bet_size = True
        has_it_been_three_bet = True
        fold_tracker = {1: False, 2: False, 3: True, 4: True, 5: True, 6: False}
        no_players_to_act_ahead_of_me = 1
        no_players_in_pot = 3
        my_SPR_before_any_betting = 7.75
        SPR_of_table_not_including_me = {1: 15.87, 2: 7.81, 3: 0.0, 4: 9.54, 5: 12.2}
        am_i_in_position_to_bettor = True
        extra_information = {'my_on_flop_action': 'CALL', 'i_bet_on_flop': False, 'opp_bet_on_flop': True,
                             'checked_on_flop': False, 'pos_of_bettor_on_flop': 2}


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