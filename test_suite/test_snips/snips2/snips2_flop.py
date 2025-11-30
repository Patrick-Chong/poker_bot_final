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


    # scenario1 00:03
    def test_bot_run_scenario1(self):
        """
        Closed straight and I am covering 3 of the same nut straight blockers and have trips (bcp, but doesn't matter)
        on the other flop.

        Checked to me in position heads up.

        Check that I am betting.

        Nope it is checking.
        """
        my_position = 6
        num_list = [5, 9, 6, 3, 12, 3]
        suit_list = ['H', 'S', 'S', 'D', 'D', 'S']
        big_blind = 2

        flop1, flop2 = [[13, 'D'], [12, 'S'], [12, 'H']], [[11, 'S'], [9, 'D'], [8, 'C']]
        pot_size = 14
        total_pot_incl_bets = 14
        chips_detection = {4: False, 5: False, 6: False, 1: False, 2: False, 3: False}
        guy_to_right_bet_size = False
        has_it_been_three_bet = False
        fold_tracker = {5: False, 6: False, 1: False, 2: False, 3: False, 4: False}
        no_players_to_act_ahead_of_me = 0
        no_players_in_pot = 2
        my_SPR_before_any_betting = 12
        SPR_of_table_not_including_me = {5: 0, 2: 8, 1: 0, 4:0, 3: 0}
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


# scenario2 00:16
    def test_bot_run_scenario2(self):
        """

        CODEWISE:
        - I have nut wrap nut flush draw one flop,
        - other flop top two pairs above ten and nut straight draw

        Should bet and get it in; especially if SPR is <= 5, but I would say any SPR.

        Hmmm not sure whether to check bet or raise, I have a lot of equity is what I know.
        I don't think I'm ever doing badly so let's go for the check raise - I did in real life.
        """
        my_position = 4
        num_list = [13, 12, 11, 10, 4, 3]
        suit_list = ['S', 'C', 'S', 'C', 'C', 'S']
        big_blind = 2

        flop1, flop2 = [[12, 'D'], [10, 'S'], [5, 'D']],  [[14, 'S'], [13, 'C'], [9, 'S']]
        pot_size = 18
        total_pot_incl_bets = 18
        chips_detection = {4: False, 5: False, 6: False, 1: False, 2: False, 3: False}
        guy_to_right_bet_size = False
        has_it_been_three_bet = False
        fold_tracker = {5: False, 6: False, 1: False, 2: False, 3: False, 4: False}
        no_players_to_act_ahead_of_me = 1
        no_players_in_pot = 2
        my_SPR_before_any_betting = 12
        SPR_of_table_not_including_me = {6: 5, 2: 8, 1: 0, 5:0, 3: 0}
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


# scenario3 00:45
    def test_bot_run_scenario3(self):
        """
        Top set two toned flop; other flop AKQJ10 straight completed and 3 of the same nut straight blockers accounted
        for by my top set, pretty sure this is coded but let's check.

        It is checked to me IP heads up, but even more players in pot I would bet out I believe, even OOP? I think so if checked to me.

        TODO: nahh after some thought you want to play stack strat, and being OOP with this hand not sure i want to bet, unless
            you are doing it as SEMI-BLUFF, what if someone IP to you calls? Do you continue aggression on turn?

            IT IS VERY MUCH A SEMI-BLUFF AFTER SOMET THOUGHT - YOU ARE NEVER WINNING BOTH HANDS (OR UNLIKELY AT LEAST)
            SO AS WITH ANY SEMI-BLUFF BET IT IN POSITION ONLY.
            1) BECAUSE IT IS EASIER TO PLAY ON FUTURE STREETS.
            2) YOU DISGUISE YOUR TOP SET IF YOU HIT HOUSE,

        GOOD, when I change the scenario below to multi-way and OOP it checks :)
        """
        my_position = 6
        num_list = [11, 11, 9, 9, 8, 3]
        suit_list = ['D', 'H', 'C', 'H', 'S', 'C']
        big_blind = 2

        flop1, flop2 = [[14, 'D'], [13, 'C'], [12, 'D']],  [[11, 'S'], [9, 'S'], [2, 'H']]
        pot_size = 10
        total_pot_incl_bets = 10
        chips_detection = {4: False, 5: False, 6: False, 1: False, 2: False, 3: False}
        guy_to_right_bet_size = False
        has_it_been_three_bet = False
        no_players_to_act_ahead_of_me = 0
        no_players_in_pot = 2
        my_SPR_before_any_betting = 20
        SPR_of_table_not_including_me = {2: 10, 1: 0, 5:0, 3: 0}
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


# scenario4 00:51
    def test_bot_run_scenario4(self):
        """
        I have bottom set on a rainbow flop (I am blocking the top two cards actually but doesn't matter in code in this case)

        Other board I have open-ended straight draw - the dummy end. there is a flush draw but I don't have it, so this is VERY weak.

        I am IP heads up.

        I think worth coding up that the other card where I have bottom set is LOW card, because less straight draws available :)
        It is A 9 3 in this case, so the A 3, not many straights available.
        But even without this, if I am LAST TO ACT, I like a BET.

        TODO: again, need to adjust weaker draw to make it nutted draw like in this case.
            because e.g. on the turn, if I am STILL IP, I could have open-ended straight with flush draw if a spade hits on the turn

        CODEWISE:
        - Currently checking, let's BET with a set on a board that is rainbow, and other flop I have weak/nutted draw
        - I am in position checked to me.
        """
        my_position = 6
        num_list = [14, 9, 6, 4, 3, 3]
        suit_list = ['D', 'S', 'D', 'S', 'S', 'H']
        big_blind = 2

        flop1, flop2 = [[14, 'S'], [9, 'H'], [3, 'C']],  [[11, 'S'], [6, 'H'], [5, 'H']]
        pot_size = 10
        total_pot_incl_bets = 10
        chips_detection = {4: False, 5: False, 6: False, 1: False, 2: False, 3: False}
        guy_to_right_bet_size = False
        has_it_been_three_bet = False
        no_players_to_act_ahead_of_me = 0
        no_players_in_pot = 2
        my_SPR_before_any_betting = 20
        SPR_of_table_not_including_me = {2: 10, 1: 0, 5:0, 3: 0}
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


# scenario5 01:28
    def test_bot_run_scenario5(self):
        """
        I am blocking one of the nums that completed BOTH nut straights, I have an inside straight draw to one, and
        any two pair on the other, both boards rainbow.
        I am IP short-handed. (in this case last to act)
        Checked to me -> BET.

        """
        my_position = 6
        num_list = [13, 11, 9, 6, 4, 2]
        suit_list = ['S', 'H', 'C', 'C', 'D', 'D']
        big_blind = 2

        flop1, flop2 = [[14, 'S'], [5, 'D'], [2, 'H']],  [[6, 'S'], [3, 'D'], [2, 'C']]
        pot_size = 30
        total_pot_incl_bets = 30
        chips_detection = {4: False, 5: False, 6: False, 1: False, 2: False, 3: False}
        guy_to_right_bet_size = False
        has_it_been_three_bet = False
        no_players_to_act_ahead_of_me = 0
        no_players_in_pot = 3
        my_SPR_before_any_betting = 16
        SPR_of_table_not_including_me = {4: 16, 5: 11, 1:0, 3: 0}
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


# scenario6 01:33
    def test_bot_run_scenario6(self):
        """
        I don't mind a BET or check on the flop, but if raised (i.e. 3-bet) I like to FOLD for sure on the flop.

        TODO: add the turn to turn scenario
        On the turn, I love a BET as a semi-bluff. It is more complete***
        i.e. on flop straight completed on turn board paired.

        It is checking, I like it!
        """
        my_position = 6
        num_list = [14, 12, 12, 9, 4, 3]
        suit_list = ['D', 'H', 'S', 'C', 'H', 'H']
        big_blind = 2

        flop1, flop2 = [[9, 'S'], [7, 'C'], [6, 'S']],  [[12, 'C'], [11, 'S'], [4, 'C']]
        pot_size = 27
        total_pot_incl_bets = 27
        chips_detection = {4: False, 5: False, 6: False, 1: False, 2: False, 3: False}
        guy_to_right_bet_size = False
        has_it_been_three_bet = False
        no_players_to_act_ahead_of_me = 0
        no_players_in_pot = 3
        my_SPR_before_any_betting = 17
        SPR_of_table_not_including_me = {2: 17, 1: 0, 5:0, 3: 8}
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


# scenario7 01:40
    def test_bot_run_scenario7(self):
        """
        I like being aggressive in this hand if it has not been bet before me, but if it has, then I like to CALL, as it is still draw.

        I don't mind getting it in, main thing to check is that I am not folding to a 3-bet or any sort of bet on the flop.

        If I AM IN POSITION TO BETTOR, it plays it perfectly as follows:
        It is betting even if OOP full-ring, which I like.
        It is indeed calling a bet, which is perfect.
        And it is indeed calling a 3-bet, perfection!

        TODO: consider if below is correct if I am NOT in position to bettor:
        If I am NOT in position to bettor it raises it*
        """
        my_position = 4
        num_list = [13, 12, 9, 8, 7, 5]
        suit_list = ['S', 'H', 'H', 'H', 'H', 'C']
        big_blind = 0.6

        flop1, flop2 = [[8, 'C'], [8, 'S'], [2, 'H']],  [[9, 'C'], [6, 'D'], [3, 'S']]
        pot_size = 5
        total_pot_incl_bets = 5
        chips_detection = {4: False, 5: False, 6: False, 1: False, 2: False, 3: True}
        guy_to_right_bet_size = True
        has_it_been_three_bet = False
        no_players_to_act_ahead_of_me = 2
        no_players_in_pot = 5
        my_SPR_before_any_betting = 20
        SPR_of_table_not_including_me = {2: 20, 1: 0, 5:0, 3: 10}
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


# scenario8 01:46
    def test_bot_run_scenario8(self):
        """
        Same scenario as scenario6;
        N.B. It is NOTTTT the same; in scenario6 there straight is completed and I DID NOT have the flush draw or anything on that flop.

        In this case I have backdoor diamonds and inside straight draw TO THE NUTS.

        It is indeed betting, which I love.

        ADDING TURN SCENARIO;
        Add the turn scenario and make sure I am BETTING; nothing in both cases the TOP CARD PAIRED>
        N.B. I have seen people OOP sandbag with top set. So I much prefer semi-bluffing when TCP.
        """
        my_position = 6
        num_list = [14, 12, 12, 10, 10, 2]
        suit_list = ['C', 'S', 'D', 'S', 'D', 'D']
        big_blind = 1

        flop1, flop2 = [[12, 'C'], [11, 'C'], [3, 'D']],  [[13, 'D'], [9, 'H'], [5, 'C']]
        pot_size = 4.5
        total_pot_incl_bets = 4.5
        chips_detection = {4: False, 5: False, 6: False, 1: False, 2: False, 3: False}
        guy_to_right_bet_size = False
        has_it_been_three_bet = False
        no_players_to_act_ahead_of_me = 0
        no_players_in_pot = 2
        my_SPR_before_any_betting = 40
        SPR_of_table_not_including_me = {2: 10, 1: 0, 5:0, 3: 0}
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


# scenario9 1:53
    def test_bot_run_scenario9(self):
        """
        Check that I am betting raising and getting it in ASAP.

        It is calling a bet if I am IP to bettor and if I am OOP to bettor.

        CODEWISE:
        - second nut wrap with nut flush draw Overpair one flop
        - Other flop nut flush draw overpair and set.
        - Nut flush draw on both boards and second nut wrap on one, and two pair with top pair or any set on other (GET IT IN.)

        DONE, added.

        ADDING TURN SCENARIO;
        TODO: consider turn if you missed, you still want to GET IT IN. or be aggressive and call it off if checked to you.
        """
        my_position = 6
        num_list = [14, 14, 5, 5, 3, 2]
        suit_list = ['D', 'H', 'D', 'S', 'S', 'H']
        big_blind = 0.6

        flop1, flop2 = [[11, 'S'], [4, 'D'], [3, 'D']],  [[11, 'H'], [9, 'S'], [5, 'H']]
        pot_size = 3.6
        total_pot_incl_bets = 7.2
        chips_detection = {4: True, 5: False, 6: False, 1: False, 2: False, 3: False}
        guy_to_right_bet_size = True
        has_it_been_three_bet = False
        no_players_to_act_ahead_of_me = 3
        no_players_in_pot = 6
        my_SPR_before_any_betting = 20
        SPR_of_table_not_including_me = {2: 10, 1: 20, 5:0, 3: 0, 4:20}
        am_i_in_position_to_bettor = True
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


# scenario10 2:21
    def test_bot_run_scenario10(self):
        """
        Check that I am betting this from any position, where top set of, can do ACES with nut flush blocker.

        Other board two pair with top pair nothing completed.

        It is indeed betting.



        TODO: ADDED A TURN SCENARIO
        Add the turn, where flush completed one board, I am OOP and SPR >= 2.5 and short-handed checked to me.
        Other board either straight completed OR nothing completed.
        Checked to me in ANY position, should BET.

        Fold to a raise on the turn.

        This is how I would play it in real life, and I believe is the correct play for sure.
        """
        my_position = 1
        num_list = [14, 14, 11, 8, 4, 3]
        suit_list = ['C', 'H', 'D', 'D', 'D', 'D']
        big_blind = 1

        flop1, flop2 = [[14, 'S'], [6, 'C'], [2, 'C']],  [[11, 'C'], [10, 'H'], [3, 'H']]
        pot_size = 20
        total_pot_incl_bets = 20
        chips_detection = {4: False, 5: False, 6: False, 1: False, 2: False, 3: False}
        guy_to_right_bet_size = False
        has_it_been_three_bet = False
        no_players_to_act_ahead_of_me = 3
        no_players_in_pot = 4
        my_SPR_before_any_betting = 10
        SPR_of_table_not_including_me = {3: 12, 1: 0, 5:2.5, 2: 0, 6: 2.5}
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
