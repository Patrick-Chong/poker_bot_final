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


    # scenario1 2:40
    def test_bot_run_scenario1(self):
        """
        I am not in this hand, but I want to check that it plays it the wat I intend for it to be played

        I am playing as vipamaha in this case.

        I have top set on a rainbow board of A Q 8; other board 9 6 4 with two
        clubs; I have no clubs, and don't have much on this board atm.
        SPR of person who bet is 8 and mine is 12.

        Other person bet, I should CALL here I believe.

        Wow... it's folding
        Added a catch all if other board nothing completed; I will CALL a bet but fold to 3-bet.

        Also, I checked that if checked to me and I am IP, I would bet if no one bet if I
        just have a set on one flop and other flop nothing completed.
        """
        my_position = 4
        num_list = [14, 14, 6, 4, 3, 2]
        suit_list = ['S', 'D', 'D', 'S', 'S', 'S']
        big_blind = 0.4

        flop1, flop2 = [[9, 'C'], [6, 'H'], [4, 'C']], [[14, 'H'], [12, 'C'], [8, 'D']]
        pot_size = 7.2
        chips_detection = {3: True, 5: False, 6: False, 1: False, 2: False}
        guy_to_right_bet_size = True
        has_it_been_three_bet = False
        no_players_to_act_ahead_of_me = 3
        no_players_in_pot = 5
        my_SPR_before_any_betting = 12
        SPR_of_table_not_including_me = {3: 8, 5: 16.15, 6: 21.37, 1: 0.0, 2: 20.81}
        am_i_in_position_to_bettor = False
        extra_information = {}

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


# scenario2 5:48
    def test_bot_run_scenario2(self):
        """
        I have nut straight closed A 2 3 and I have 4 5 6 6 7

        Other flop is 9 5 4; I have u straight draw on rainbow flop
        Both flops are rainbow.

        In any position I should BET if not bet to me, and even consider raising if it has been bet.
        I think if I am OOP to bettor I prefer Raising and getting it in.
        But if I am IP to bettor I prefer a call.

        CODEWISE:
        - I have nut straight closed with higher straight re-draw on rainbow flop.
        - Other flop I have nut straight draw on rainbow flop.
        Idea of calling is to make sure I still have nut straight on the turn, and to get
        it in on the turn with nut straight and a draw on other turn, which is always the aim.

        N.B. I already had similar scenario; see use of flopped_nut_straight_with_nut_wrap_redraw_rainbow_flop1.
        """
        my_position = 3
        num_list = [12, 7, 6, 6, 5, 4]
        suit_list = ['D', 'D', 'S', 'D', 'S', 'D']
        big_blind = 0.4

        flop1, flop2 = [[9, 'D'], [5, 'H'], [4, 'C']], [[14, 'H'], [3, 'S'], [2, 'C']]
        pot_size = 8.4
        chips_detection = {3: False, 4: False, 5: False, 6: False, 1: True, 2: True}
        guy_to_right_bet_size = False
        has_it_been_three_bet = False
        no_players_to_act_ahead_of_me = 3
        no_players_in_pot = 6
        my_SPR_before_any_betting = 5.07
        SPR_of_table_not_including_me = {4: 5.38, 5: 9.36, 6: 12.36, 1: 10.91, 2: 3.03}
        am_i_in_position_to_bettor = False
        extra_information = {'my_on_flop_action': 'CALL', 'i_bet_on_flop': False, 'opp_bet_on_flop': False,
                             'checked_on_flop': True, 'pos_of_bettor_on_flop': None, 'i_bet_on_turn': False,
                             'opp_bet_on_turn': False, 'checked_on_turn': True, 'pos_of_bettor_on_turn': None,
                             'my_on_river_action': 'CALL'}
        # action_on_flop = CALL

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


# scenario3 7:20
    def test_bot_run_scenario3(self):
        """
        I folded to a fake-bet because it was detected as a 3-bet.

        I should defo have called; I would have hit nut straight closed on one turn.
        And two pair with top pair on other turn where nothing was completed on flop, and top pairs on
        both flops.

        It's because pot_size detected as 0.12 when it is 12.

        So adding that if pot_size is 80X < total_pot_incl_bets; then multiply it by 100.
        """
        my_position = 2
        num_list = [14, 12, 9, 7, 5, 2]
        suit_list = ['C', 'S', 'H', 'D', 'S', 'H']
        big_blind = 0.4

        flop1, flop2 = [[12, 'C'], [10, 'C'], [6, 'D']], [[12, 'D'], [4, 'S'], [3, 'D']]
        pot_size = 12.0

        chips_detection = {2: False, 3: False, 4: False, 5: False, 6: False, 1: False}
        guy_to_right_bet_size = False
        has_it_been_three_bet = False
        no_players_to_act_ahead_of_me = 4
        no_players_in_pot = 6
        my_SPR_before_any_betting = 5.41
        SPR_of_table_not_including_me = {3: 3.6, 4: 8.41, 5: 4.93, 6: 7.44, 1: 1.92}
        am_i_in_position_to_bettor = False
        extra_information = {'my_on_flop_action': 'CALL', 'i_bet_on_flop': False, 'opp_bet_on_flop': False,
                             'checked_on_flop': True, 'pos_of_bettor_on_flop': None, 'i_bet_on_turn': True,
                             'opp_bet_on_turn': False, 'checked_on_turn': False, 'pos_of_bettor_on_turn': None,
                             'my_on_river_action': 'CALL'}
        # action_on_flop = CALL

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

# scenario4 8:03
    def test_bot_run_scenario4(self):
        """
        I have top set on one-toned flush flop.
        Other flop straight completed closed AKQJ10; but 3 of the straight cards accounted for by me
        having a set on other flop, and I have nut flush draw.

        Full ring I am first to act, I think I should 100% BET OUT.

        And then worry if I am raised, I am never in terrible shape.


        Codewise:
        - top set on one toned flush flop
        - nut flush draw on other flop
        BET it regardless of SPR and position with the above... you want to build a pot!
        I think get it in if someone raises? Nahh better to see nothing changes on the flop I have top set,
        and get it in on turn.

        """
        my_position = 1
        num_list = [13, 13, 4, 3, 2, 2]
        suit_list = ['C', 'D', 'C', 'C', 'C', 'D']
        big_blind = 0.4

        flop1, flop2 = [[13, 'H'], [7, 'C'], [3, 'H']], [[14, 'D'], [11, 'D'], [10, 'S']]
        pot_size = 3.6
        chips_detection = {1: False, 2: False, 3: False, 4: False, 5: False, 6: False}
        guy_to_right_bet_size = False
        has_it_been_three_bet = False
        no_players_to_act_ahead_of_me = 5
        no_players_in_pot = 6
        my_SPR_before_any_betting = 17.86
        SPR_of_table_not_including_me = {2: 16.81, 3: 27.19, 4: 15.61, 5: 23.97, 6: 6.24}
        am_i_in_position_to_bettor = False
        extra_information = {'my_on_flop_action': 'CALL', 'i_bet_on_flop': False, 'opp_bet_on_flop': False,
                             'checked_on_flop': True, 'pos_of_bettor_on_flop': None}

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

    def test_bot_run_scenario5(self):
        """
        Not a real scenario but a variant of the scenario4;

        Say I have inside straight draw and nut flush draw; I think I should get it in; in particular if flop is not completed on other
        flop.
        Or top two pair or set on other flop with nut flush draw.

        Yepp nice I am getting it in; nut flush draw other flop nothing completed, I am getting it in.
        If on the main flop I have top set one-toned.
        """
        my_position = 1
        num_list = [13, 13, 9, 3, 2, 2]
        suit_list = ['C', 'D', 'C', 'C', 'C', 'D']
        big_blind = 0.4

        flop1, flop2 = [[13, 'H'], [7, 'C'], [3, 'H']], [[14, 'D'], [11, 'D'], [2, 'S']]
        pot_size = 3.6
        chips_detection = {1: False, 2: False, 3: False, 4: True, 5: False, 6: False}
        guy_to_right_bet_size = True
        has_it_been_three_bet = True
        no_players_to_act_ahead_of_me = 5
        no_players_in_pot = 6
        my_SPR_before_any_betting = 17.86
        SPR_of_table_not_including_me = {2: 16.81, 3: 27.19, 4: 15.61, 5: 23.97, 6: 6.24}
        am_i_in_position_to_bettor = False
        extra_information = {'my_on_flop_action': 'CALL', 'i_bet_on_flop': False, 'opp_bet_on_flop': False,
                             'checked_on_flop': True, 'pos_of_bettor_on_flop': None}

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


    # scenario6 14:41
    def test_bot_run_scenario6(self):
        """
        TODO: below has NOT been done, remove this note once done
        9.6 in pot and someone bet 3 and it was considered a real bet?

        Nothing seems to be misdetected from logs but look again
        """
        my_position = 1
        num_list = [13, 13, 9, 3, 2, 2]
        suit_list = ['C', 'D', 'C', 'C', 'C', 'D']
        big_blind = 0.4

        flop1, flop2 = [[13, 'H'], [7, 'C'], [3, 'H']], [[14, 'D'], [11, 'D'], [2, 'S']]
        pot_size = 3.6
        chips_detection = {1: False, 2: False, 3: False, 4: True, 5: False, 6: False}
        guy_to_right_bet_size = True
        has_it_been_three_bet = True
        no_players_to_act_ahead_of_me = 5
        no_players_in_pot = 6
        my_SPR_before_any_betting = 17.86
        SPR_of_table_not_including_me = {2: 16.81, 3: 27.19, 4: 15.61, 5: 23.97, 6: 6.24}
        am_i_in_position_to_bettor = False
        extra_information = {'my_on_flop_action': 'CALL', 'i_bet_on_flop': False, 'opp_bet_on_flop': False,
                             'checked_on_flop': True, 'pos_of_bettor_on_flop': None}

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


# scenario6 17:56
    def test_bot_run_scenario7(self):
        """
        TODO: below has NOT been done, remove this note once done

        'top' set

        need to add to fold if it's been three bet, and I have one bet out there and 2 bets at least back in my stack.
        """
        my_position = 1
        num_list = [13, 13, 9, 3, 2, 2]
        suit_list = ['C', 'D', 'C', 'C', 'C', 'D']
        big_blind = 0.4

        flop1, flop2 = [[13, 'H'], [7, 'C'], [3, 'H']], [[14, 'D'], [11, 'D'], [2, 'S']]
        pot_size = 3.6
        chips_detection = {1: False, 2: False, 3: False, 4: True, 5: False, 6: False}
        guy_to_right_bet_size = True
        has_it_been_three_bet = True
        no_players_to_act_ahead_of_me = 5
        no_players_in_pot = 6
        my_SPR_before_any_betting = 17.86
        SPR_of_table_not_including_me = {2: 16.81, 3: 27.19, 4: 15.61, 5: 23.97, 6: 6.24}
        am_i_in_position_to_bettor = False
        extra_information = {'my_on_flop_action': 'CALL', 'i_bet_on_flop': False, 'opp_bet_on_flop': False,
                             'checked_on_flop': True, 'pos_of_bettor_on_flop': None}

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

    # scenario8 20:39
    def test_bot_run_scenario8(self):
        """
        TODO: below has NOT been done, remove this note once done

        Trips tcp with 4 or more overs, other board I have a flush.

        Full-ring I am first to act and SPR >= 10.
        Should be out I believe.

        Idea is that you get heads up with other guy who has trips without the flush draw;
        importantly, two of the flush draw cards are also on the other flop!
        But even without it, if SPR is high I think worth a bet
        """
        my_position = 1
        num_list = [13, 13, 9, 3, 2, 2]
        suit_list = ['C', 'D', 'C', 'C', 'C', 'D']
        big_blind = 0.4

        flop1, flop2 = [[13, 'H'], [7, 'C'], [3, 'H']], [[14, 'D'], [11, 'D'], [2, 'S']]
        pot_size = 3.6
        chips_detection = {1: False, 2: False, 3: False, 4: True, 5: False, 6: False}
        guy_to_right_bet_size = True
        has_it_been_three_bet = True
        no_players_to_act_ahead_of_me = 5
        no_players_in_pot = 6
        my_SPR_before_any_betting = 17.86
        SPR_of_table_not_including_me = {2: 16.81, 3: 27.19, 4: 15.61, 5: 23.97, 6: 6.24}
        am_i_in_position_to_bettor = False
        extra_information = {'my_on_flop_action': 'CALL', 'i_bet_on_flop': False, 'opp_bet_on_flop': False,
                             'checked_on_flop': True, 'pos_of_bettor_on_flop': None}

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


# scenario9 22:11
    def test_bot_run_scenario9(self):
        """
        TODO: below has NOT been done, remove this note once done

        full-ring last to act, nut straight closed on rainbow flop

        Other flop one toned flush draw, and I have top pair; I have overcards, but no flush draw, I do have inside striaght draw.
        I think important that i have overcards to the flop.

        And one of the nut straight cards/nums is accounted for on the other flop.
        """
        my_position = 1
        num_list = [13, 13, 9, 3, 2, 2]
        suit_list = ['C', 'D', 'C', 'C', 'C', 'D']
        big_blind = 0.4

        flop1, flop2 = [[13, 'H'], [7, 'C'], [3, 'H']], [[14, 'D'], [11, 'D'], [2, 'S']]
        pot_size = 3.6
        chips_detection = {1: False, 2: False, 3: False, 4: True, 5: False, 6: False}
        guy_to_right_bet_size = True
        has_it_been_three_bet = True
        no_players_to_act_ahead_of_me = 5
        no_players_in_pot = 6
        my_SPR_before_any_betting = 17.86
        SPR_of_table_not_including_me = {2: 16.81, 3: 27.19, 4: 15.61, 5: 23.97, 6: 6.24}
        am_i_in_position_to_bettor = False
        extra_information = {'my_on_flop_action': 'CALL', 'i_bet_on_flop': False, 'opp_bet_on_flop': False,
                             'checked_on_flop': True, 'pos_of_bettor_on_flop': None}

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

# scenario10 28:07
    def test_bot_run_scenario10(self):
        """
        TODO: below has NOT been done, remove this note once done

        TODO: look at turn and river of this scenario too, interesting.
        """
        my_position = 1
        num_list = [13, 13, 9, 3, 2, 2]
        suit_list = ['C', 'D', 'C', 'C', 'C', 'D']
        big_blind = 0.4

        flop1, flop2 = [[13, 'H'], [7, 'C'], [3, 'H']], [[14, 'D'], [11, 'D'], [2, 'S']]
        pot_size = 3.6
        chips_detection = {1: False, 2: False, 3: False, 4: True, 5: False, 6: False}
        guy_to_right_bet_size = True
        has_it_been_three_bet = True
        no_players_to_act_ahead_of_me = 5
        no_players_in_pot = 6
        my_SPR_before_any_betting = 17.86
        SPR_of_table_not_including_me = {2: 16.81, 3: 27.19, 4: 15.61, 5: 23.97, 6: 6.24}
        am_i_in_position_to_bettor = False
        extra_information = {'my_on_flop_action': 'CALL', 'i_bet_on_flop': False, 'opp_bet_on_flop': False,
                             'checked_on_flop': True, 'pos_of_bettor_on_flop': None}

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


# scenario11 29:14
    def test_bot_run_scenario11(self):
        """
        TODO: below has NOT been done, remove this note once done

        I have trips tcp with lots of overs, other flop is bcp. Checked to me full-ring I am IP second last to act.
        Should defo BET.
        """
        my_position = 1
        num_list = [13, 13, 9, 3, 2, 2]
        suit_list = ['C', 'D', 'C', 'C', 'C', 'D']
        big_blind = 0.4

        flop1, flop2 = [[13, 'H'], [7, 'C'], [3, 'H']], [[14, 'D'], [11, 'D'], [2, 'S']]
        pot_size = 3.6
        chips_detection = {1: False, 2: False, 3: False, 4: True, 5: False, 6: False}
        guy_to_right_bet_size = True
        has_it_been_three_bet = True
        no_players_to_act_ahead_of_me = 5
        no_players_in_pot = 6
        my_SPR_before_any_betting = 17.86
        SPR_of_table_not_including_me = {2: 16.81, 3: 27.19, 4: 15.61, 5: 23.97, 6: 6.24}
        am_i_in_position_to_bettor = False
        extra_information = {'my_on_flop_action': 'CALL', 'i_bet_on_flop': False, 'opp_bet_on_flop': False,
                             'checked_on_flop': True, 'pos_of_bettor_on_flop': None}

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

    # scenario11 35:56
    def test_bot_run_scenario12(self):
        """
        TODO: below has NOT been done, remove this note once done

        MAYBE NOTHING TO DO, BUT SEEMS A SHAME FOLDING THIS HAND WHEN just over 1/3 was bet.
        """
        my_position = 1
        num_list = [13, 13, 9, 3, 2, 2]
        suit_list = ['C', 'D', 'C', 'C', 'C', 'D']
        big_blind = 0.4

        flop1, flop2 = [[13, 'H'], [7, 'C'], [3, 'H']], [[14, 'D'], [11, 'D'], [2, 'S']]
        pot_size = 3.6
        chips_detection = {1: False, 2: False, 3: False, 4: True, 5: False, 6: False}
        guy_to_right_bet_size = True
        has_it_been_three_bet = True
        no_players_to_act_ahead_of_me = 5
        no_players_in_pot = 6
        my_SPR_before_any_betting = 17.86
        SPR_of_table_not_including_me = {2: 16.81, 3: 27.19, 4: 15.61, 5: 23.97, 6: 6.24}
        am_i_in_position_to_bettor = False
        extra_information = {'my_on_flop_action': 'CALL', 'i_bet_on_flop': False, 'opp_bet_on_flop': False,
                             'checked_on_flop': True, 'pos_of_bettor_on_flop': None}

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


# scenario13 37:15
    def test_bot_run_scenario13(self):
        """
        TODO: below has NOT been done, remove this note once done

        Top set one flop and same card middle set on other rainbow both flops.
        """
        my_position = 1
        num_list = [13, 13, 9, 3, 2, 2]
        suit_list = ['C', 'D', 'C', 'C', 'C', 'D']
        big_blind = 0.4

        flop1, flop2 = [[13, 'H'], [7, 'C'], [3, 'H']], [[14, 'D'], [11, 'D'], [2, 'S']]
        pot_size = 3.6
        chips_detection = {1: False, 2: False, 3: False, 4: True, 5: False, 6: False}
        guy_to_right_bet_size = True
        has_it_been_three_bet = True
        no_players_to_act_ahead_of_me = 5
        no_players_in_pot = 6
        my_SPR_before_any_betting = 17.86
        SPR_of_table_not_including_me = {2: 16.81, 3: 27.19, 4: 15.61, 5: 23.97, 6: 6.24}
        am_i_in_position_to_bettor = False
        extra_information = {'my_on_flop_action': 'CALL', 'i_bet_on_flop': False, 'opp_bet_on_flop': False,
                             'checked_on_flop': True, 'pos_of_bettor_on_flop': None}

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


# scenario14 41:51
    def test_bot_run_scenario14(self):
        """
        TODO: below has NOT been done, remove this note once done

        Check that it would call a normal bet - in this case it was 3-bet because i manually interfered and bet
        when it would have checked.
        """
        my_position = 1
        num_list = [13, 13, 9, 3, 2, 2]
        suit_list = ['C', 'D', 'C', 'C', 'C', 'D']
        big_blind = 0.4

        flop1, flop2 = [[13, 'H'], [7, 'C'], [3, 'H']], [[14, 'D'], [11, 'D'], [2, 'S']]
        pot_size = 3.6
        chips_detection = {1: False, 2: False, 3: False, 4: True, 5: False, 6: False}
        guy_to_right_bet_size = True
        has_it_been_three_bet = True
        no_players_to_act_ahead_of_me = 5
        no_players_in_pot = 6
        my_SPR_before_any_betting = 17.86
        SPR_of_table_not_including_me = {2: 16.81, 3: 27.19, 4: 15.61, 5: 23.97, 6: 6.24}
        am_i_in_position_to_bettor = False
        extra_information = {'my_on_flop_action': 'CALL', 'i_bet_on_flop': False, 'opp_bet_on_flop': False,
                             'checked_on_flop': True, 'pos_of_bettor_on_flop': None}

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


# scenario15 45:37
    def test_bot_run_scenario15(self):
        """
        TODO: below has NOT been done, remove this note once done

        Trips tcp with lots of overs, other flop top pair rainbow board.

        If you look at the hands in the end I was actually in trouble, kinda.  §
        """
        my_position = 1
        num_list = [13, 13, 9, 3, 2, 2]
        suit_list = ['C', 'D', 'C', 'C', 'C', 'D']
        big_blind = 0.4

        flop1, flop2 = [[13, 'H'], [7, 'C'], [3, 'H']], [[14, 'D'], [11, 'D'], [2, 'S']]
        pot_size = 3.6
        chips_detection = {1: False, 2: False, 3: False, 4: True, 5: False, 6: False}
        guy_to_right_bet_size = True
        has_it_been_three_bet = True
        no_players_to_act_ahead_of_me = 5
        no_players_in_pot = 6
        my_SPR_before_any_betting = 17.86
        SPR_of_table_not_including_me = {2: 16.81, 3: 27.19, 4: 15.61, 5: 23.97, 6: 6.24}
        am_i_in_position_to_bettor = False
        extra_information = {'my_on_flop_action': 'CALL', 'i_bet_on_flop': False, 'opp_bet_on_flop': False,
                             'checked_on_flop': True, 'pos_of_bettor_on_flop': None}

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