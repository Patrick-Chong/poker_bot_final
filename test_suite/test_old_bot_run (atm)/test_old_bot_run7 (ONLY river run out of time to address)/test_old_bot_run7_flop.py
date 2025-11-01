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


    # scenario1 9:59
    def test_bot_run_scenario1(self):
        """
        Interesting spot, just to watch what people get it in with from the flop.

        And why I should fold this, because I have nothing on other flop.

        Or rather having two closed straights even without redraws can win it!****
        From the flop;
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

    # scenario2 10:59
    def test_bot_run_scenario2(self):
        """
        Should be getting this in rather than folding.

        You would have lost both though!

        It would be a cooler.
        Lesson I suppose is be careful if suited and you don't have the flush or blockers, better to see a turn.
        But if it gets raised you have no choice, you're doing decently multi-way, especially with the set redraw on the straight board.
        And two pair is usually good, but guy with aces just has a monster.

        On second thought; I don't hate a fold to a real 3-bet, but I want to call a BET at the minimum.
        It is indeed calling a BET :)

        OK - I am adding it so that if the flop where I have nut straight closed and set is rainbow,
        AND I have backdoor flush draw or flush draw on the two pair board or inside straight draw, then I'll call a 3-bet / get it in,
        otherwise I don't hate a fold, as you can see in this scenario.
        Make it so that I have top two pair above ten on other flop.
        TODO: reconsider: should it matter if top two pair on other board is above 10?
        """
        my_position = 4
        num_list = [13, 11, 11, 10, 9, 4]
        suit_list = ['H', 'S', 'H', 'D', 'D', 'S']
        big_blind = 0.2

        flop1, flop2 = [[13, 'C'], [10, 'C'], [3, 'H']], [[12, 'D'], [11, 'H'], [9, 'C']]
        pot_size = 3.0
        total_pot_incl_bets = 3.0
        biggest_bet = 3
        chips_detection = {4: False, 5: False, 6: False, 1: True, 2: False, 3: False}
        guy_to_right_bet_size = True
        has_it_been_three_bet = True
        fold_tracker = {5: False, 6: False, 1: False, 2: False, 3: False, 4: False}
        no_players_to_act_ahead_of_me = 2
        no_players_in_pot = 6
        my_SPR_before_any_betting = 8.5
        SPR_of_table_not_including_me = {5: 16.76, 6: 21.02, 1: 25.23, 2: 14.8, 3: 5.43}
        am_i_in_position_to_bettor = False
        extra_information = {'my_on_flop_action': 'CALL', 'i_bet_on_flop': False, 'opp_bet_on_flop': False,
                             'checked_on_flop': True, 'pos_of_bettor_on_flop': None, 'i_bet_on_turn': True,
                             'opp_bet_on_turn': True, 'checked_on_turn': False, 'pos_of_bettor_on_turn': 4}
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


# scenario3 12:23
    def test_bot_run_scenario3(self):
        """
        Should call it.

        I would call it if straight isn't completed I think, with top set.
        So if straight completed and I have top set should still call it - look at turn.

        And check what I would have done on the turn.

        CODEWISE:
        Flush completed one flop and we have set or any two pair
        Other flop we have nut straight with top set, or top set on any board.

        If it has been bet and not 3-bet and there are 2 players to act behind, or 2 players already in pot.
        Then call.

        N.B. IMPORTANTLY: I'm removing nullification from flopped_any_two_pair_flop1 and 2, because the way
        I think of two pair is it can be on any board, so I would naturally check that nothing completed,
        rather than nullifying it and adding a new attribute to represent two pair on board completed flop.
        """
        my_position = 3
        num_list = [12, 11, 10, 10, 8, 3]
        suit_list = ['D', 'S', 'S', 'D', 'H', 'S']
        big_blind = 0.2

        flop1, flop2 = [[10, 'H'], [9, 'H'], [8, 'S']], [[12, 'C'], [11, 'C'], [8, 'C']]
        pot_size = 4.8
        total_pot_incl_bets = 14.4
        biggest_bet = 9.600000000000001
        chips_detection = {3: False, 4: True, 5: True, 6: False, 1: False, 2: False}
        guy_to_right_bet_size = True
        has_it_been_three_bet = False
        fold_tracker = {4: False, 5: False, 6: True, 1: True, 2: True, 3: False}
        no_players_to_act_ahead_of_me = 0
        no_players_in_pot = 3
        my_SPR_before_any_betting = 5.25
        SPR_of_table_not_including_me = {4: 8.17, 5: 23.73, 6: 15.6, 1: 9.09, 2: 3.23}
        am_i_in_position_to_bettor = False
        extra_information = {'my_on_flop_action': 'FOLD', 'i_bet_on_flop': False, 'opp_bet_on_flop': False,
                             'checked_on_flop': False, 'pos_of_bettor_on_flop': 5, 'i_bet_on_turn': True,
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


# scenario5 19:29
    def test_bot_run_scenario5(self):
        """
        Folding to min bet?

        Ahh look few secs ahead I think it hit an error. Yes it hit an error that has been fixed.
        """



# scenario6 26:35
    def test_bot_run_scenario6(self):
        """
        I like a check/call here to a min bet. Because let others hit something on the other turn.
        I am later to act and lots of people ahead of me who acted, on the turn someone may hit something
        or may have second nut house! If you bet now it's hard for people to continue.

        DO this sandbagging, when you have one flop locked up, and other very strong equity.
        And lots of people behind/ahead. Let a free card come.

        CODEWISE:
        - In position, it has been checked to me;
        - Overhouse on one flop, and top set on the other. If it hasn't been BET, you should check in position.
        Let other bet on the turn; faint a bit of weakness, then raise on the turn.

        ADDED: check_to_faint_weakness_with_nuts to check rather than BET to faint weakness in specific situations.
        """
        my_position = 5
        num_list = [14, 14, 13, 9, 9, 3]
        suit_list = ['S', 'H', 'C', 'H', 'C', 'C']
        big_blind = 0.2

        flop1, flop2 = [[14, 'C'], [5, 'D'], [5, 'H']], [[14, 'D'], [11, 'H'], [10, 'D']]
        pot_size = 4.2
        total_pot_incl_bets = 4.92
        biggest_bet = 0.3599999999999999
        chips_detection = {5: False, 6: False, 1: False, 2: False, 3: True, 4: True}
        guy_to_right_bet_size = False
        has_it_been_three_bet = False
        fold_tracker = {6: False, 1: False, 2: False, 3: False, 4: False, 5: False}
        no_players_to_act_ahead_of_me = 1
        no_players_in_pot = 6
        my_SPR_before_any_betting = 6.64
        SPR_of_table_not_including_me = {6: 7.12, 1: 25.43, 2: 28.39, 3: 0.09, 4: 5.82}
        am_i_in_position_to_bettor = False
        extra_information = {'my_on_flop_action': 'BET', 'i_bet_on_flop': True, 'opp_bet_on_flop': False,
                             'checked_on_flop': False, 'pos_of_bettor_on_flop': None, 'i_bet_on_turn': False,
                             'opp_bet_on_turn': True, 'checked_on_turn': False, 'pos_of_bettor_on_turn': 4,
                             'my_on_river_action': 'BET'}
        # action_on_flop = BET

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


# scenario7 30:29
    def test_bot_run_scenario7(self):
        """
        Very interesting, doesn't look super strong at first glance, but when multi-way,
        and you look at what others have and your wrap and straights, it's decent.
        Especially if your SPR isn't super high.

        Check that with current hand that it CALLS a normal bet but folds to a 3-bet.
        In particular because on flop1 I am blocking KK, so if Q hits I still like my hand.

        And if I had Q in my hand, that I would go with it all in if exactly like this scenario*
        I have too much equity to fold.

        It's folding ATM to a bet, so add a CALL.

        CODEWISE:
        - any straight draw on one flop, with two nut straight draw blockers?
        - Other flop I have nut or second nut wrap
        - Both flops rainbow;
        - CALL a bet but not 3-bet.

        I suppose it's flop1 that my bot will think is weak, but it is stronger with the KK blockers.

        TODO: I didn't add the above, on second thought I don't love this hand; because of flop1,
            you are setting yourself up to get rolled? And OOP as well.
            Even if you hit nut straight one flop, you don't have much on the J 10 6, and unless specifically the
            7 hits, you are in no mans land?
        """
        my_position = 2
        num_list = [13, 13, 9, 8, 5, 2]
        suit_list = ['S', 'H', 'C', 'S', 'S', 'D']
        big_blind = 0.2

        flop1, flop2 = [[11, 'S'], [10, 'D'], [6, 'H']], [[14, 'H'], [7, 'C'], [6, 'S']]
        # IN GAME IT WAS THREE-BET BUT I'M SETTING IT TO BET TO CHECK THAT I AM CALLING WITH MY HAND.
        pot_size = 5.0
        total_pot_incl_bets = 15
        biggest_bet = 0
        chips_detection = {2: False, 3: True, 4: False, 5: True, 6: False, 1: True}
        guy_to_right_bet_size = True
        has_it_been_three_bet = False
        fold_tracker = {3: False, 4: False, 5: False, 6: True, 1: False, 2: False}
        no_players_to_act_ahead_of_me = 3
        no_players_in_pot = 5
        my_SPR_before_any_betting = 5.88
        SPR_of_table_not_including_me = {3: 5.54, 4: 22.45, 5: 22.99, 6: 0.0, 1: 4.22}
        am_i_in_position_to_bettor = False
        extra_information = {'my_on_flop_action': 'CALL', 'i_bet_on_flop': False, 'opp_bet_on_flop': False,
                             'checked_on_flop': True, 'pos_of_bettor_on_flop': 3}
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


# scenario8 1:01:16
    def test_bot_run_scenario8(self):
        """
        Should be betting this.

        Can look on the river, had you bet on the flop you would have won. Or given my hand can apply pressure on the turn
        and fold to any aggression.

        There was a scenario already added where if I am IP to BET with nut flush blocker and other board not completed.
        But the issue was that it had SPR > 6, and in this case my SPR is just about less than 6, so changed it to 5 in code.
        """
        my_position = 5
        num_list = [14, 13, 12, 10, 5, 3]
        suit_list = ['C', 'H', 'D', 'C', 'D', 'C']
        big_blind = 0.2

        flop1, flop2 = [[13, 'S'], [12, 'C'], [4, 'H']], [[14, 'H'], [7, 'H'], [5, 'H']]
        pot_size = 4.8
        total_pot_incl_bets = 4.8
        biggest_bet = 0
        chips_detection = {5: False, 6: False, 1: False, 2: False, 3: False, 4: False}
        guy_to_right_bet_size = False
        has_it_been_three_bet = False
        fold_tracker = {6: False, 1: False, 2: False, 3: False, 4: False, 5: False}
        no_players_to_act_ahead_of_me = 1
        no_players_in_pot = 6
        my_SPR_before_any_betting = 5.48
        SPR_of_table_not_including_me = {6: 1.52, 1: 9.54, 2: 4.97, 3: 23.69, 4: 8.79}
        am_i_in_position_to_bettor = False
        extra_information = {'my_on_flop_action': 'CALL', 'i_bet_on_flop': False, 'opp_bet_on_flop': False,
                             'checked_on_flop': True, 'pos_of_bettor_on_flop': None, 'i_bet_on_turn': False,
                             'opp_bet_on_turn': True, 'checked_on_turn': False, 'pos_of_bettor_on_turn': 5}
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


# scenario9 1:04:00
    def test_bot_run_scenario9_1(self):
        """
        ****Mainly to capture flop2; I think this should have its own categorization******
        YES I AM GOING TO CREATE IT.

        N.B. where 4 nums will give you the wrap.
        J 7 5 in this case on flop and I have 10 9 8 6
        So to identify the space between the three cards needs to be a certain way.

        J 8 6 also possible and I have Q 10 9 7 in my hand; same as above 4 nums to nut straight.

        It is like a wrap, but a bit stronger*** and on rainbow you have more than half the deck to hit it from flop!

        ADDED: flopped_four_card_wrap_on_flop1, flopped_four_card_wrap_on_flop2

        Codewise:
        - If i have this 4 card wrap on rainbow flop and other flop I'm drawing to any nuts, CALL a bet.
        - If I have a stronger draw, or something decent made on the other flop, like some wrap on rainbow,
         or middle/top set, then call 3-bet even

         It is betting because it detects I have 'top' set.
         So Creating a new scenario below this where I don't have 'top' set.
        """
        my_position = 3
        num_list = [12, 10, 10, 9, 8, 6]
        suit_list = ['H', 'S', 'D', 'D', 'C', 'D']
        big_blind = 0.2

        flop1, flop2 = [[11, 'S'], [10, 'H'], [4, 'H']], [[11, 'C'], [7, 'H'], [5, 'D']]
        pot_size = 2.1
        total_pot_incl_bets = 210.0
        biggest_bet = 0
        chips_detection = {3: False, 4: False, 5: False, 6: False, 1: False, 2: False}
        guy_to_right_bet_size = False
        has_it_been_three_bet = False
        fold_tracker = {4: False, 5: False, 6: False, 1: False, 2: False, 3: False}
        no_players_to_act_ahead_of_me = 3
        no_players_in_pot = 6
        my_SPR_before_any_betting = 12.21
        SPR_of_table_not_including_me = {4: 3.82, 5: 22.14, 6: 12.36, 1: 52.47, 2: 21.08}
        am_i_in_position_to_bettor = False
        extra_information = {'my_on_flop_action': 'BET', 'i_bet_on_flop': True, 'opp_bet_on_flop': False,
                             'checked_on_flop': False, 'pos_of_bettor_on_flop': None, 'i_bet_on_turn': False,
                             'opp_bet_on_turn': True, 'checked_on_turn': False, 'pos_of_bettor_on_turn': 4}
        # action_on_flop = BET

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

    # scenario9_2 another version of above scenario9_1
    def test_bot_run_scenario9_2(self):
        """
        Scenario from above but I don't have set.

        Codewise:
        - If i have this 4 card wrap on rainbow flop and other flop I'm drawing to any nuts, CALL a bet.
        - If I have a stronger draw, or something decent made on the other flop, like some wrap on rainbow,
         or middle/top set, then call 3-bet even
         - If I am drawing to any nuts on other flop, should BET out if checked to me.

         Because I have so much equity, I should BET if checked to me.

        TODO: come back to add 3-bet calling/continuing condition.
        """
        my_position = 3
        num_list = [14, 12, 10, 9, 8, 6]
        suit_list = ['H', 'S', 'D', 'D', 'C', 'D']
        big_blind = 0.2

        flop1, flop2 = [[11, 'S'], [10, 'H'], [4, 'H']], [[11, 'C'], [7, 'H'], [5, 'D']]
        pot_size = 2.1
        biggest_bet = 0
        chips_detection = {3: False, 4: False, 5: False, 6: False, 1: False, 2: False}
        guy_to_right_bet_size = False
        has_it_been_three_bet = False
        fold_tracker = {4: False, 5: False, 6: False, 1: False, 2: False, 3: False}
        no_players_to_act_ahead_of_me = 3
        no_players_in_pot = 6
        my_SPR_before_any_betting = 12.21
        SPR_of_table_not_including_me = {4: 3.82, 5: 22.14, 6: 12.36, 1: 52.47, 2: 21.08}
        am_i_in_position_to_bettor = False
        extra_information = {'my_on_flop_action': 'BET', 'i_bet_on_flop': True, 'opp_bet_on_flop': False,
                             'checked_on_flop': False, 'pos_of_bettor_on_flop': None, 'i_bet_on_turn': False,
                             'opp_bet_on_turn': True, 'checked_on_turn': False, 'pos_of_bettor_on_turn': 4}
        # action_on_flop = BET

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