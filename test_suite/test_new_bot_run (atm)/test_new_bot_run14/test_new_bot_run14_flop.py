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
        TODO: come back, still can't figure out why it is.
        9.6 in pot and someone bet 3 and it was considered a real bet?

        Nothing seems to be misdetected from logs but look again

        But logs also doesn't say FAKE BET.
        It has guy_to_right_bet_size = True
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
        TODO: nothing to do for now, see next time if I should fold this instead; I think
            it's just a cooler if someone has Kings.
        TODO: come back to this scenario, I should have let it run out...
        Here both flops has a king on them and both have diamond flush draw; I do not have the diamond flush draw at all.

        K 7 4 and K 9 5;

        I have two 9's in my hand.

        I also have the nut wrap in my hand on the other flop.


        The worrying thing is that someone in front of me BET, i called and a guy behind 3-bet;
        I put them on nut flush draw and other guy has kings who 3-bet; I am NOT in good share.

        CODEWISE:
        - When getting money in on the flop I want to for sure have the BEST hand at the moment.
        E.g. top set; the real TOP set.
        - And if SPR >= 3, I want to fold to a 3-bet unless I do have the BEST hand or I have a monster draw on BOTH boards,
        i.e. I want the nuts. Otherwise don't get it in, UNLESS me or opp have shallow SPR.

        In this case, SPR my myself and opp is >= 8.

        - I want to distinguish REAL TOP SET vs. I have second set and there are blockers to top set.

        ACTUALLY, code out this scenario specifically; if it is 3-bet and there is the same TOP card on both boards, and
        I have 'top' set, then fold to 3-bet.
        THEN AGAIN, isn't there more combos of the guy having two pair with top pair? - I think so.

        TODO: come back to this scenario, I should have let it run out... instead of interfering
            See my note above about guy having two pair with top pair, I am in PRETTY good shape against this.


        I want to add folding if it's been 3-bet but again guy could have two pair with top pair...
        """
        my_position = 4
        num_list = [12, 9, 9, 8, 6, 5]
        suit_list = ['D', 'H', 'C', 'H', 'C', 'C']
        big_blind = 0.2

        flop1, flop2 = [[13, 'D'], [7, 'C'], [4, 'D']], [[13, 'H'], [9, 'D'], [5, 'D']]
        pot_size = 6.0
        chips_detection = {4: False, 5: False, 6: False, 1: False, 2: True, 3: False}
        guy_to_right_bet_size = True
        has_it_been_three_bet = True
        no_players_to_act_ahead_of_me = 2
        no_players_in_pot = 4
        my_SPR_before_any_betting = 7.13
        SPR_of_table_not_including_me = {5: 0.0, 6: 13.37, 1: 12.66, 2: 14.27, 3: 5.08}
        am_i_in_position_to_bettor = True
        extra_information = {'my_on_flop_action': 'BET', 'i_bet_on_flop': True, 'opp_bet_on_flop': False,
                             'checked_on_flop': False, 'pos_of_bettor_on_flop': 2, 'i_bet_on_turn': False,
                             'opp_bet_on_turn': True, 'checked_on_turn': False, 'pos_of_bettor_on_turn': 3,
                             'my_on_river_action': 'FOLD'}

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
        Trips tcp with 4 or more overs, other board I have a flush draw (it is baby).

        Full-ring I am first to act and SPR >= 10.
        Should be out I believe.

        Idea is that you get heads up with other guy who has trips without the flush draw;
        importantly, two of the flush draw cards are also on the other flop!
        But even without it, if SPR is high I think worth a bet

        N.B. I think SPR is important, particularly mine. If SPR was aorund 4 in this case I'm not sure if betting is right;
        but it kinda is!
        Let's just bet for now and navigate in the future.


        N.B. What makes my hand 'weak' in this case is on the board where I have flush draw, my nums are all small;
        Whereas on the board there is already an A and J, so unless flush hits, I am FOR SURE not good.
        WITH THIS IN MIND, if IT IS 3-bet, unless it leaves an SPR of at least 1 on the turn, FOLD it.

        CODEWISE:
        - I have trips tcp 4 or more overs.
        - Other board I have ANY flush draw.
        BET OUT if not bet before me, and if 3-bet see above; if calling leaves an SPR of at least 1 on the turn, then call,
        else FOLD. There are better spots where you have the house on the flop.
        """
        my_position = 1
        num_list = [10, 9, 9, 8, 7, 6]
        suit_list = ['S', 'S', 'D', 'C', 'D', 'C']
        big_blind = 0.4

        flop1, flop2 = [[7, 'S'], [7, 'C'], [5, 'C']], [[14, 'S'], [11, 'C'], [3, 'C']]
        pot_size = 3.5
        chips_detection = {1: False, 2: False, 3: False, 4: False, 5: False, 6: False}
        guy_to_right_bet_size = False
        has_it_been_three_bet = False
        no_players_to_act_ahead_of_me = 4
        no_players_in_pot = 5
        my_SPR_before_any_betting = 12.37
        SPR_of_table_not_including_me = {2: 0.0, 3: 33.29, 4: 22.31, 5: 22.09, 6: 9.31}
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
        full-ring last to act, nut straight closed on rainbow flop

        Other flop one toned flush draw, and I have top pair; I have overcards, but no flush draw, I do have inside striaght draw.
        I think important that i have overcards to the flop.

        And one of the nut straight cards/nums is accounted for on the other flop.


        I don't understand, it is betting when I run it through here, but in play it checked.
        Stuff was moved around but I didn't think anything involving this.
        """
        my_position = 6
        num_list = [12, 11, 10, 8, 7, 4]
        suit_list = ['C', 'H', 'S', 'D', 'C', 'C']
        big_blind = 0.4

        flop1, flop2 = [[10, 'D'], [5, 'D'], [3, 'H']], [[11, 'C'], [9, 'D'], [8, 'S']]
        pot_size = 9.0
        chips_detection = {6: False, 1: False, 2: False, 3: False, 4: False, 5: False}
        guy_to_right_bet_size = False
        has_it_been_three_bet = False
        no_players_to_act_ahead_of_me = 0
        no_players_in_pot = 5
        my_SPR_before_any_betting = 4.69
        SPR_of_table_not_including_me = {1: 0.0, 2: 12.75, 3: 8.68, 4: 6.83, 5: 5.15}
        am_i_in_position_to_bettor = False
        extra_information = {'my_on_flop_action': 'CALL', 'i_bet_on_flop': False, 'opp_bet_on_flop': False,
                             'checked_on_flop': True, 'pos_of_bettor_on_flop': None, 'i_bet_on_turn': False,
                             'opp_bet_on_turn': True, 'checked_on_turn': False, 'pos_of_bettor_on_turn': 6}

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
        I have second set on a dry-ish board A K 4; I have K K in my hand (K K K) actually.

        Other flop is 6 5 2 rainbow and I have 7 8 .

        I am in pretty bad shape against A A, but most likely people betting 3 4 for the nut open straight.

        CODEWISE:
        - Add new attribute where open straight completed like 2 5 6 and I have nut straight draw 7 8
        (Or no need attribute, it's quite easy to write it out open completed straight and I have nut straight draw)
        - Then in the analysis, add that if it has been bet but no 3-bet and this is the scenario we are facing,
        and SPR is an amount that leaves 1 SPR at least on the turn, then raise.
        Otherwise call.
        That SPR is 9/10ish. So let's say >= 9.
        - N.B. let's say that my set is above 10 to make it more reasonably decent.

        Make sure the flop is rainbow too on both** ; can add variants later.

        N.B. aces would also be scared because the straight is completed!
        So I don't think we should be afraid of aces; i.e. they wouldn't get it in, not on flop anyway.
        """
        my_position = 6
        num_list = [13, 13, 13, 10, 8, 7]
        suit_list = ['S', 'C', 'D', 'H', 'D', 'C']
        big_blind = 0.4

        flop1, flop2 = [[6, 'S'], [5, 'C'], [2, 'S']], [[14, 'D'], [13, 'H'], [4, 'C']]
        pot_size = 5
        chips_detection = {1: False, 2: False, 3: False, 4: True, 5: True, 6: False}
        guy_to_right_bet_size = True
        has_it_been_three_bet = False
        no_players_to_act_ahead_of_me = 2
        no_players_in_pot = 5
        my_SPR_before_any_betting = 13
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
        I have trips tcp with 4 or more overs, other flop is bcp and I have trips bcp with 2 overs to the non-paired card.
        Checked to me full-ring I am IP second last to act.
        Should defo BET.

        Even OOP should BET to see where I am AT, and consider calling 3-bet, but maybe not.
        Depending on SPR.
        """
        my_position = 4
        num_list = [14, 13, 7, 6, 5, 4]
        suit_list = ['S', 'D', 'H', 'H', 'D', 'C']
        big_blind = 0.4

        flop1, flop2 = [[13, 'C'], [13, 'S'], [2, 'C']], [[11, 'C'], [5, 'C'], [5, 'S']]
        pot_size = 4.0
        chips_detection = {4: False, 5: False, 6: False, 1: False, 2: False, 3: False}
        guy_to_right_bet_size = False
        has_it_been_three_bet = False
        no_players_to_act_ahead_of_me = 1
        no_players_in_pot = 5
        my_SPR_before_any_betting = 21.73
        SPR_of_table_not_including_me = {5: 0.0, 6: 26.43, 1: 17.8, 2: 21.69, 3: 6.95}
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
        MAYBE NOTHING TO DO, BUT SEEMS A SHAME FOLDING THIS HAND WHEN just over 1/3 was bet.

        TODO: nothing to do for now, I think it's okay to fold, you need to draw the line somewhere.
        TODO: come back, for now not sure how to adjust it other than riasing 1/3 to like 1/3.555 or something silly like that.
            leave it for now.
        """
        my_position = 3
        num_list = [12, 8, 4, 2, 2, 2]
        suit_list = ['D', 'D', 'S', 'S', 'H', 'C']
        big_blind = 0.4

        flop1, flop2 = [[13, 'D'], [6, 'S'], [2, 'D']], [[7, 'S'], [5, 'S'], [3, 'D']]
        pot_size = 12.0
        chips_detection = {3: False, 4: False, 5: False, 6: False, 1: False, 2: True}
        guy_to_right_bet_size = True
        has_it_been_three_bet = True
        no_players_to_act_ahead_of_me = 4
        no_players_in_pot = 6
        my_SPR_before_any_betting = 7.05
        SPR_of_table_not_including_me = {4: 2.61, 5: 8.77, 6: 5.02, 1: 6.74, 2: 1.8}
        am_i_in_position_to_bettor = True
        extra_information = {'my_on_flop_action': 'FOLD', 'i_bet_on_flop': False, 'opp_bet_on_flop': False,
                             'checked_on_flop': False, 'pos_of_bettor_on_flop': 2}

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
        TODO: actually it is not dry, but dry-ish, ADD IT AS NEW ATTRIBUTE, where it is J 6 3 ;
            particularly two gapper between bottom two cards, I've seen this a lot of times, it is still consieered one-toned but worth
            making the distinction IMO.
            I HAVE NOT ADDED IT, CONSIDER ADDING IT IN THE FUTURE.

        Top set one flop and same card middle set on other rainbow both flops.
        It is set of JJ in this case, i think how big the set is matters, i.e. that it is JJ vs. like 6 6

        But I think no matter how big or small I should BET out to build pot with top set and middle set on rainbow flops.

        N.B. No need really to check how high the set is, especially if I am adding dry flop; this isn't possible unless set is high.

        Codewise:
        - Add to bet if no one bet before me from any position; adding if one-toned flop where I have top set, and other flop
        I have any set.
        - Als adding that if it has been 3-bet then check if on flop I do not have top set, if I have draws like flush or straight draws;
        or backdoors, if I have a combi of 2 of any of them, then CALL the three bet.

        """
        my_position = 1
        num_list = [14, 11, 11, 8, 6, 3]
        suit_list = ['D', 'S', 'C', 'C', 'D', 'S']
        big_blind = 0.4

        flop1, flop2 = [[11, 'D'], [6, 'C'], [3, 'H']], [[12, 'S'], [11, 'H'], [2, 'C']]
        pot_size = 3.6
        chips_detection = {1: False, 2: False, 3: False, 4: False, 5: False, 6: False}
        guy_to_right_bet_size = False
        has_it_been_three_bet = False
        no_players_to_act_ahead_of_me = 5
        no_players_in_pot = 6
        my_SPR_before_any_betting = 23.22
        SPR_of_table_not_including_me = {2: 7.76, 3: 28.96, 4: 16.47, 5: 22.2, 6: 10.08}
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
        Check that it would call a normal bet - in this case it was 3-bet because I MANUALLY INTERFERRED and bet
        when it would have checked.

        Yepp it is indeed calling :)
        """
        my_position = 3
        num_list = [14, 14, 13, 10, 5, 4]
        suit_list = ['S', 'C', 'S', 'S', 'D', 'S']
        big_blind = 0.4

        flop1, flop2 = [[10, 'H'], [4, 'D'], [2, 'H']], [[11, 'S'], [7, 'H'], [5, 'S']]
        pot_size = 4.8
        chips_detection = {3: False, 4: False, 5: False, 6: True, 1: True, 2: True}
        guy_to_right_bet_size = True
        has_it_been_three_bet = False
        no_players_to_act_ahead_of_me = 0
        no_players_in_pot = 3
        my_SPR_before_any_betting = 17.12
        SPR_of_table_not_including_me = {4: 4.03, 5: 22.83, 6: 11.35, 1: 16.36, 2: 8.58}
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
        Nut house but likely to change with lots of overs, other flop top pair rainbow board.
        My hand is A A K J 10 2;

        If you look at the hands in the end I was actually in trouble, kinda.

        I actually prefer a call, especially in position, see what the bot would have done.
        I don't mind getting it in though.

        Yepp it is calling.


        CODE UP:
        - Get it in if I have nut house with 4 overs and other flop rainbow and;
        - I have top pair with 3 cards 10 or higher, with the ACE (the ace is important for the trips board and this board)
        - Or I have two pair with top pair with 2 cards above 10
        - Or top pair open-ended straight draw with 2 cards above 10
        Important thing is that I have high cards above 10.
        Any set I think it is getting it in anyway. YEPP

        SEE SCENARIO BELOW ADDING A NEW ONE.
        """
        my_position = 5
        num_list = [14, 14, 13, 11, 10, 2]
        suit_list = ['C', 'D', 'D', 'S', 'C', 'S']
        big_blind = 0.4

        flop1, flop2 = [[10, 'H'], [8, 'C'], [5, 'D']], [[13, 'H'], [13, 'S'], [2, 'C']]
        pot_size = 9.0
        chips_detection = {5: False, 6: False, 1: False, 2: True, 3: False, 4: False}
        guy_to_right_bet_size = True
        has_it_been_three_bet = False
        no_players_to_act_ahead_of_me = 1
        no_players_in_pot = 3
        my_SPR_before_any_betting = 7.75
        SPR_of_table_not_including_me = {6: 0.0, 1: 6.78, 2: 11.08, 3: 7.7, 4: 8147.44}
        am_i_in_position_to_bettor = True
        extra_information = {'my_on_flop_action': 'CALL', 'i_bet_on_flop': False, 'opp_bet_on_flop': True,
                             'checked_on_flop': False, 'pos_of_bettor_on_flop': 2}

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

# scenario16 45:40
    def test_bot_run_scenario16(self):
        """
        See scenario 15 above comments.

        I have nut house one flop, and other flop;
        top pair with open-ended straight draw on rainbow flow.
        Crucially I have 14 in my hand.
        And two cards over 10
        """
        my_position = 5
        num_list = [14, 13, 10, 9, 7, 2]
        suit_list = ['C', 'D', 'D', 'S', 'C', 'S']
        big_blind = 0.4

        flop1, flop2 = [[10, 'H'], [8, 'C'], [5, 'D']], [[13, 'H'], [13, 'S'], [2, 'C']]
        pot_size = 9.0
        chips_detection = {5: False, 6: False, 1: False, 2: True, 3: False, 4: False}
        guy_to_right_bet_size = True
        has_it_been_three_bet = False
        no_players_to_act_ahead_of_me = 1
        no_players_in_pot = 3
        my_SPR_before_any_betting = 7.75
        SPR_of_table_not_including_me = {6: 0.0, 1: 6.78, 2: 11.08, 3: 7.7, 4: 8147.44}
        am_i_in_position_to_bettor = True
        extra_information = {'my_on_flop_action': 'CALL', 'i_bet_on_flop': False, 'opp_bet_on_flop': True,
                             'checked_on_flop': False, 'pos_of_bettor_on_flop': 2}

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