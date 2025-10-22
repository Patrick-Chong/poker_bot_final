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


    # scenario1 00:08
    def test_bot_run_scenario1(self):
        """
        I would bet in real life, nah but it's not right, better to check and take free card, you are not in terrific
        share against someone with any two pairs with an ace, you are purely drawing.
        And NOT in IP. If IP then I would say betting is not bad.

        Keeping it as a check.
        """
        my_position = 6
        num_list = [13, 12, 11, 9, 4, 3]
        suit_list = ['D', 'H', 'C', 'S', 'C', 'S']
        big_blind = 0.2

        flop1, flop2 = [[12, 'C'], [8, 'S'], [4, 'D']], [[13, 'C'], [9, 'D'], [8, 'H']]
        pot_size = 1.2
        total_pot_incl_bets = 1.2
        biggest_bet = 0
        chips_detection = {6: False, 1: False, 2: False, 3: False, 4: False, 5: False}
        guy_to_right_bet_size = False
        has_it_been_three_bet = False
        fold_tracker = {1: False, 2: False, 3: False, 4: False, 5: False, 6: False}
        no_players_to_act_ahead_of_me = 0
        no_players_in_pot = 6
        my_SPR_before_any_betting = 39.85
        SPR_of_table_not_including_me = {1: 25.32, 2: 8.83, 3: 17.62, 4: 8.17, 5: 11.68}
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


# scenario1 03:28
    def test_bot_run_scenario2(self):
        """
        If you look at river I do lose in the end had I played.
        But on the flop I for sure should call this once with the flush draw
        on non-paired board, and guy has small SPR on flop.

        On second thought I don't hate the fold, there for sure better spots'
        if it was checked to me and I was IP, THEN I don't mind a BET.

        So let's code this up instead and check if that is what I do.

        The only reason I don't hate this call is that I am in position to bettor.

        Nope it isn't betting, but it should, if I was IP and checked to me with this hand.
        BET to see where I am at, and to get folds. Logic is that guy with a 7 won't like
        this because of other board that is quite complete.
        (It is on the semi-bluffing side tbf)

        CODEWISE:
        - I have second nut flush draw, and one flop AKQJ10 completed
        - Other flop is bcp and I have trips.

        N.B. even someone with A J straight will likely FOLD, unless they have the nut flush draw too then not.
        But odds are they don't given it was checked to me IP.
        """
        my_position = 6
        num_list = [13, 7, 6, 5, 2, 2]
        suit_list = ['S', 'D', 'C', 'D', 'S', 'C']
        big_blind = 0.2

        flop1, flop2 = [[13, 'C'], [12, 'S'], [10, 'S']], [[8, 'S'], [7, 'C'], [7, 'S']]
        pot_size = 1.2
        total_pot_incl_bets = 2.4
        biggest_bet = 1.2
        chips_detection = {6: False, 1: False, 2: False, 3: False, 4: False, 5: False}
        guy_to_right_bet_size = False
        has_it_been_three_bet = False
        fold_tracker = {1: False, 2: False, 3: True, 4: False, 5: False, 6: False}
        no_players_to_act_ahead_of_me = 0
        no_players_in_pot = 5
        my_SPR_before_any_betting = 39.77
        SPR_of_table_not_including_me = {1: 23.67, 2: 10.44, 3: 17.67, 4: 16.97, 5: 9.12}
        am_i_in_position_to_bettor = True
        extra_information = {'my_on_flop_action': 'FOLD', 'i_bet_on_flop': False, 'opp_bet_on_flop': False,
                             'checked_on_flop': False, 'pos_of_bettor_on_flop': 5, 'i_bet_on_turn': True,
                             'opp_bet_on_turn': False, 'checked_on_turn': False, 'pos_of_bettor_on_turn': None,
                             'my_on_river_action': 'BET'}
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


# scenario3 08:18
    def test_bot_run_scenario3(self):
        """
        NOT a HAND that happened, but look at this timestamp AND;
        code up some scenarios where guy's SPR on flop is 3 like in this case.
        And BCP; If I had the 2 in this case, code up some cases where I would
        put it on.
        IN PARTICULAR, if this guy was last to act or second last**

        e.g. if you had nut house with overhouse avail one flop, and nothing much on other?
        Actually, can leave it here.

        TODO: reconsider this in the future, but for now leave it, I didn't have the hand anyway.
            just wanted to make a point of considering lower SPR players on the flop.

        I don't hate folding, unless I have something decent on both boards; his SPR is around 3 on the flop
        so it's not tiny. If it was 1 then fine
        """


# scenario3 13:02
    def test_bot_run_scenario4(self):
        """
        I WOULD BET AND GET IT IN; rainbow board straight closed
        and you cover the higher straight, so only backdoors can beat you
        or a pair up.
        And if anyone does go all in they 99% will have nut flush, rather
        than set on board where I have straight!

        Look how it plays out, money does go in, and you would be VERY GOOD.
        ALMOST SCOOPING 3-ways!

        CODEWISE:
        - one flop I have set where flush completed
        - other flop I have nut straight closed with the higher straight covered,
        e.g. in this case A 3 5 on the flop and I have 2 4 6
        - AND importantly it is rainbow on the straight board.

        N.B. reconsider getting it in unless it is 3-ways? I'm not sure actually,
        thinking about hands that dominate me, 2 4 with the nut flush comes to mind.
        But then again, person with nut flush and nothing much on the straight board I am in
        some ways dominating them.

        Very neatly I have a nicely packaged attribute: flopped_nut_straight_with_nut_wrap_redraw_rainbow_flop1

        I just noticed I have a set on the board where I have straight too!
        (But can leave that out).
        """
        my_position = 3
        num_list = [8, 6, 4, 3, 3, 2]
        suit_list = ['S', 'D', 'S', 'S', 'D', 'D']
        big_blind = 0.2

        flop1, flop2 = [[14, 'D'], [5, 'H'], [3, 'C']], [[10, 'H'], [6, 'H'], [3, 'H']]
        pot_size = 4.8
        total_pot_incl_bets = 19.6
        biggest_bet = 14.8
        chips_detection = {3: False, 4: True, 5: False, 6: False, 1: False, 2: True}
        guy_to_right_bet_size = True
        has_it_been_three_bet = True
        fold_tracker = {4: False, 5: True, 6: True, 1: True, 2: False, 3: False}
        no_players_to_act_ahead_of_me = 0
        no_players_in_pot = 3
        my_SPR_before_any_betting = 9.61
        SPR_of_table_not_including_me = {4: 5.73, 5: 0.93, 6: 4.05, 1: 3.41, 2: 3.04}
        am_i_in_position_to_bettor = True
        extra_information = {'my_on_flop_action': 'FOLD', 'i_bet_on_flop': False, 'opp_bet_on_flop': False,
                             'checked_on_flop': False, 'pos_of_bettor_on_flop': 2, 'i_bet_on_turn': False,
                             'opp_bet_on_turn': True, 'checked_on_turn': False, 'pos_of_bettor_on_turn': 2,
                             'my_on_river_action': 'CALL'}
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


# scenario5 17:21
    def test_bot_run_scenario5(self):
        """
        I would defo call this.

        AHH look it is stack detection issue; something to figure out/fix?/make more resilient

        DONE - made it more resilient, by doing less detection; simply by setting the
        stack_tracker of the pos when it is my turn to act, to their stack at the start
        of street when they have not bet!
        """
        my_position = 3
        num_list = [13, 13, 11, 8, 7, 6]
        suit_list = ['S', 'H', 'H', 'H', 'H', 'C']
        big_blind = 0.2

        flop1, flop2 = [[13, 'D'], [12, 'S'], [10, 'D']], [[11, 'C'], [9, 'D'], [6, 'D']]
        pot_size = 2.1
        chips_detection = {3: False, 4: False, 5: True, 6: False, 1: True, 2: True}
        guy_to_right_bet_size = True
        has_it_been_three_bet = False
        no_players_to_act_ahead_of_me = 1
        no_players_in_pot = 5
        my_SPR_before_any_betting = 18.88
        SPR_of_table_not_including_me = {4: 4.48, 5: 17.25, 6: 7.5, 1: 11.79, 2: 4.96}
        am_i_in_position_to_bettor = True
        extra_information = {'my_on_flop_action': 'FOLD', 'i_bet_on_flop': False, 'opp_bet_on_flop': False,
                             'checked_on_flop': False, 'pos_of_bettor_on_flop': 2, 'i_bet_on_turn': True,
                             'opp_bet_on_turn': False, 'checked_on_turn': False, 'pos_of_bettor_on_turn': None,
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


# scenario6 20:46
    def test_bot_run_scenario6(self):
        """
        TODO: potentially reconsider? I don't hate the fold.
            I like a call if the full pot wasn't bet, I think.
            leave it as a fold for now.
            N.B. I would prefer the call a lot more IN_POSITION!
        I think it is worth one call? - especially if not full pot was bet.
        But don't think I should code it like this.

        Call it once if SPR is high enough, especially if non-paired card is low.

        THINK: then again, I don't hate the fold.
        """
        my_position = 3
        num_list = [14, 12, 12, 7, 2, 2]
        suit_list = ['D', 'S', 'D', 'H', 'C', 'D']
        big_blind = 0.2

        flop1, flop2 = [[12, 'H'], [7, 'S'], [5, 'S']], [[13, 'C'], [13, 'H'], [6, 'D']]
        pot_size = 4.0
        total_pot_incl_bets = 6.0
        biggest_bet = 2.0
        chips_detection = {3: False, 4: False, 5: True, 6: False, 1: False, 2: False}
        guy_to_right_bet_size = True
        has_it_been_three_bet = False
        fold_tracker = {4: False, 5: False, 6: True, 1: True, 2: True, 3: False}
        no_players_to_act_ahead_of_me = 1
        no_players_in_pot = 3
        my_SPR_before_any_betting = 9.81
        SPR_of_table_not_including_me = {4: 7.18, 5: 5.16, 6: 5.21, 1: 6.4, 2: 0.0}
        am_i_in_position_to_bettor = False
        extra_information = {'my_on_flop_action': 'FOLD', 'i_bet_on_flop': False, 'opp_bet_on_flop': False,
                             'checked_on_flop': False, 'pos_of_bettor_on_flop': 5}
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


# scenario7 24:04
    def test_bot_run_scenario7(self):
        """
        Very special situation, I think I raise here if a shortly bets behind me, which he did.
        Because very sure he has trips card, so prevent others from entering.
        And if they do, I have quite an easy POT on the turn if my nut house holds.

        CODEWISE:
        - if someone with <= 2 SPR on the flop bets, and I have nut house, and other flop
        is not completed, RAISE.

        Ideas is that if other flop is draw heavy someone might want to continue.
        Which we are milking/free-rolling since odds are that the guy with small stack that
        bet has trips!
        - Check that my_spr is >= 9 and opp's is <= 4, then you guarantee that his SPR is not huge because
        you are checking yours too.
        If opp's SPR is higher you want something on other board too!
        """
        my_position = 5
        num_list = [14, 12, 8, 7, 3, 2]
        suit_list = ['H', 'C', 'S', 'C', 'S', 'C']
        big_blind = 0.2

        flop1, flop2 = [[12, 'S'], [12, 'H'], [8, 'H']], [[10, 'C'], [9, 'D'], [2, 'H']]
        pot_size = 1.2
        total_pot_incl_bets = 2.4
        biggest_bet = 1.2
        chips_detection = {5: False, 6: False, 1: False, 2: False, 3: True, 4: False}
        guy_to_right_bet_size = True
        has_it_been_three_bet = False
        fold_tracker = {6: False, 1: False, 2: False, 3: False, 4: True, 5: False}
        no_players_to_act_ahead_of_me = 3
        no_players_in_pot = 5
        my_SPR_before_any_betting = 33.17
        SPR_of_table_not_including_me = {6: 23.53, 1: 18.49, 2: 17.1, 3: 2.66, 4: 37.17}
        am_i_in_position_to_bettor = True
        extra_information = {'my_on_flop_action': 'CALL', 'i_bet_on_flop': False, 'opp_bet_on_flop': True,
                             'checked_on_flop': False, 'pos_of_bettor_on_flop': 3}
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


# scenario7 29:07
    def test_bot_run_scenario8(self):
        """
        Not sure if I should call, have a think. I don't hate the fold for sure.
        After a bit og thought I'm leaning way towards folding. I think so.

        TODO: come back later to reconsider, for now I don't hate the fold.
        Even a bet of SPR <= 1. My hand isn't great, and likely dead on one flop.
        """
        my_position = 1
        num_list = [13, 12, 10, 7, 7, 4]
        suit_list = ['D', 'H', 'H', 'H', 'D', 'S']
        big_blind = 0.2

        flop1, flop2 = [[11, 'H'], [2, 'S'], [2, 'C']], [[13, 'S'], [7, 'S'], [3, 'D']]
        pot_size = 4.2
        total_pot_incl_bets = 8.4
        biggest_bet = 4.2
        chips_detection = {1: False, 2: False, 3: False, 4: False, 5: True, 6: False}
        guy_to_right_bet_size = True
        has_it_been_three_bet = False
        fold_tracker = {2: False, 3: False, 4: False, 5: False, 6: True, 1: False}
        no_players_to_act_ahead_of_me = 3
        no_players_in_pot = 5
        my_SPR_before_any_betting = 9.6
        SPR_of_table_not_including_me = {2: 6.85, 3: 5.47, 4: 4.69, 5: 221.43, 6: 9.2}
        am_i_in_position_to_bettor = False
        extra_information = {'my_on_flop_action': 'FOLD', 'i_bet_on_flop': False, 'opp_bet_on_flop': False,
                             'checked_on_flop': False, 'pos_of_bettor_on_flop': 5, 'i_bet_on_turn': False,
                             'opp_bet_on_turn': True, 'checked_on_turn': False, 'pos_of_bettor_on_turn': 4}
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


# scenario9 31:02
    def test_bot_run_scenario9(self):
        """
        In position to bettor 99% I would call this if I was playing, my hand is way too strong.

        Look at turn, I would bet and everyone would fold most likely.

        Then look at river too, but can't be so results orientated, the call on the flop
        is right and the pot on the turn would be right too!

        N.B. in this case I love a raise, because initial bettor who has SPR of about 10, when my SPR is about
        40, i.e. he is short-stacked is betting, so I should RAISE.
        There is a guy with higher SPR who called inbetween but I love a raise in this case, because
        my hand is pretty made.

        TODO: GENERAL TODO: add this to other scenarios too where SPR of opp who bet is low and my own SPR is high,
            i.e. they are short stacked and bet, and a lot of situations I would get it in.

        CODEWISE:
        - Pair of aces on both boards, second nut flush draw one board and top two pair other rainbow.
        Nothing completed on either flops.
        - Guy with SPR around 10 bets, when my SPR is 40, RAISE.
        If it is 3-bet by someone with high SPR, then FOLD (I think)

        TODO: NOTHING TODO, JUST A NOTE ON WHAT I WILL CODE:
            I was thinking to mark it as a non-bet if someone with small stack bets on the flop
            but how would this work if I am SEMI-Bluffing I wouldn't want to bet.

            *** ANOTHER IDEA: can simply compare my SPR to that of bettor? ****

        TODO: THIS IS A TO DO: want to differentiate bets where I am semi-bluffing;
            has come up multiple times and intuitively I know this is what I want.
        """
        my_position = 5
        num_list = [14, 12, 10, 4, 4, 2]
        suit_list = ['S', 'H', 'S', 'S', 'H', 'S']
        big_blind = 0.2

        flop1, flop2 = [[14, 'D'], [10, 'C'], [7, 'H']], [[14, 'H'], [9, 'H'], [8, 'C']]
        pot_size = 1.2
        total_pot_incl_bets = 3.6
        biggest_bet = 2.4000000000000004
        chips_detection = {5: False, 6: False, 1: False, 2: False, 3: True, 4: True}
        guy_to_right_bet_size = True
        has_it_been_three_bet = False
        fold_tracker = {6: False, 1: False, 2: False, 3: False, 4: False, 5: False}
        no_players_to_act_ahead_of_me = 3
        no_players_in_pot = 6
        my_SPR_before_any_betting = 33.17
        SPR_of_table_not_including_me = {6: 23.22, 1: 19.69, 2: 17.0, 3: 9.32, 4: 31.46}
        am_i_in_position_to_bettor = True
        extra_information = {'my_on_flop_action': 'FOLD', 'i_bet_on_flop': False, 'opp_bet_on_flop': False,
                             'checked_on_flop': False, 'pos_of_bettor_on_flop': 4, 'i_bet_on_turn': False,
                             'opp_bet_on_turn': True, 'checked_on_turn': False, 'pos_of_bettor_on_turn': 4}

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


# scenario9 46:03
    def test_bot_run_scenario10(self):
        """
        I would defo call if playing.

        On the turn when I make my second nut flush, I would BET to see where I am at
        since SPR is around 4, it is the perfect size!

        CALLING especially because  I am IP to bettor, otherwise I like a fold.

        CODEWISE:
        - second nut flush draw and second set (and inside straight draw but no need to code this),
        neither board is completed, and other flop is not completed.
        On second thought I would like inside straight draw or any straight draw;
        since I have nothing on other board I want something strong.
        - SPR is 20+ for me. (i.e. small pot)
        """
        my_position = 5
        num_list = [13, 11, 9, 7, 7, 6]
        suit_list = ['D', 'H', 'S', 'H', 'D', 'D']
        big_blind = 0.2

        flop1, flop2 = [[13, 'C'], [10, 'D'], [4, 'C']], [[8, 'D'], [7, 'S'], [2, 'D']]
        pot_size = 1.2
        chips_detection = {5: False, 6: False, 1: False, 2: False, 3: True, 4: False}
        guy_to_right_bet_size = True
        has_it_been_three_bet = False
        fold_tracker = {6: False, 1: False, 2: False, 3: False, 4: True, 5: False}
        no_players_to_act_ahead_of_me = 3
        no_players_in_pot = 5
        my_SPR_before_any_betting = 33.17
        SPR_of_table_not_including_me = {6: 32.5, 1: 21.96, 2: 8.42, 3: 16.29, 4: 45.66}
        am_i_in_position_to_bettor = True
        extra_information = {'my_on_flop_action': 'FOLD', 'i_bet_on_flop': False, 'opp_bet_on_flop': False,
                             'checked_on_flop': False, 'pos_of_bettor_on_flop': 3, 'i_bet_on_turn': False,
                             'opp_bet_on_turn': True, 'checked_on_turn': False, 'pos_of_bettor_on_turn': 2,
                             'my_on_river_action': 'FOLD'}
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


# scenario11 35:59
    def test_bot_run_scenario11(self):
        """
        Full ring I am OOP, someone bet not 3-bet.

        I have top two pair above 10 with nut flush draw.

        Other board inside straight draw to nuts nad second nut flush draw.
        """
        my_position = 1
        num_list = [14, 12, 11, 7, 3, 3]
        suit_list = ['S', 'H', 'C', 'H', 'S', 'D']
        big_blind = 0.2

        flop1, flop2 = [[13, 'H'], [9, 'H'], [6, 'S']], [[12, 'S'], [11, 'D'], [4, 'S']]
        pot_size = 1.5
        total_pot_incl_bets = 3.0
        biggest_bet = 1.5
        chips_detection = {1: False, 2: False, 3: False, 4: False, 5: True, 6: False}
        guy_to_right_bet_size = True
        has_it_been_three_bet = False
        fold_tracker = {2: False, 3: False, 4: False, 5: False, 6: True, 1: False}
        no_players_to_act_ahead_of_me = 3
        no_players_in_pot = 5
        my_SPR_before_any_betting = 26.5
        SPR_of_table_not_including_me = {2: 21.51, 3: 16.3, 4: 12.4, 5: 7.75, 6: 27.52}
        am_i_in_position_to_bettor = False
        extra_information = {'my_on_flop_action': 'FOLD', 'i_bet_on_flop': False, 'opp_bet_on_flop': False,
                             'checked_on_flop': False, 'pos_of_bettor_on_flop': 5, 'i_bet_on_turn': False,
                             'opp_bet_on_turn': True, 'checked_on_turn': False, 'pos_of_bettor_on_turn': 1,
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