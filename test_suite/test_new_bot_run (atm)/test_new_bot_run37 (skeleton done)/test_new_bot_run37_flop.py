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


    # scenario1 4:25
    def test_bot_run_scenario1(self):
        """
        I bet manually, check I bot is betting.
        One factor is that it is quite dry- even though I don't have much on the other board;
        I like coding out this specific scenario, where the top pair on the OTHER
        board is either in my hand or on the other flop too- both rainbow etc.

        Since I don't have much on the other flop.

        Crucially the SPR is 4.6 < 5; so a bet here and then on the turn gives me an SPR of almost all in.


        Ooo it is betting, yepp and for the right reasons; lots of other scenarios like this found.
        Where my top set is on one-toned board and other one I have overpair and some backdoor stuff :)
        """
        my_position = 4
        num_list = [13, 13, 13, 7, 7, 5]
        suit_list = ['H', 'C', 'D', 'S', 'D', 'S']
        big_blind = 0.4

        flop1, flop2 = [[11, 'D'], [9, 'H'], [5, 'C']], [[13, 'S'], [11, 'C'], [3, 'D']]
        pot_size = 10.8
        total_pot_incl_bets = 10.8
        biggest_bet = 0
        chips_detection = {1: False, 2: False, 3: False, 4: False, 5: False, 6: False}
        guy_to_right_bet_size = False
        has_it_been_three_bet = False
        no_players_to_act_ahead_of_me = 3
        no_players_in_pot = 6
        my_SPR_before_any_betting = 26.25
        SPR_of_table_not_including_me = {2: 0.0, 3: 0.0, 4: 23.15, 5: 30.01, 6: 40.88}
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

    # scenario1 9:50
    def test_bot_run_scenario2(self):
        """
        If other flop is NOT completed 100% you should bet here, with trips non-shared.
        And checked to you in ANY POSITION.

        Nope it is checking.

        Adding that if I have inside/straight draw and any flush draw and it has been three bet, then just get it in.
        """
        my_position = 4
        num_list = [14, 11, 10, 4, 4, 2]
        suit_list = ['D', 'D', 'C', 'S', 'H', 'C']
        big_blind = 0.4

        flop1, flop2 = [[12, 'C'], [11, 'C'], [6, 'H']], [[11, 'S'], [11, 'H'], [3, 'D']]
        pot_size = 9.6
        total_pot_incl_bets = 9.6
        biggest_bet = 0
        chips_detection = {4: False, 5: False, 6: False, 1: False, 2: False, 3: False}
        guy_to_right_bet_size = False
        has_it_been_three_bet = False
        fold_tracker = {5: False, 6: False, 1: False, 2: False, 3: False, 4: False}
        no_players_to_act_ahead_of_me = 2
        no_players_in_pot = 0
        my_SPR_before_any_betting = 6.49
        SPR_of_table_not_including_me = {5: 5.1, 6: 5.29, 1: 1.52, 2: 3.33, 3: 20.17}
        am_i_in_position_to_bettor = False
        extra_information = {'my_on_flop_action': 'CALL', 'i_bet_on_flop': False, 'opp_bet_on_flop': False,
                             'checked_on_flop': True, 'pos_of_bettor_on_flop': None, 'pot_size_on_flop': 9.6,
                             'total_pot_incl_bets_on_flop': 9.6}
        # action_on_flop = CALL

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


# scenario1 12:08
    def test_bot_run_scenario3(self):
        """
        It is temping to bet here as a SEMI-BLUFF/equity; I don't love it because I have literally NOTHING
        on the other board, and the other board is likely to complete/draw heavy, no overpair or pairs at all
        in fact I have an underpair of 4's to the board, which is not good.

        *****
        NOTE, this is very much a SEMI-BLUFF, if someone shows a lot of interest, FOLD if you get
        raised.
        Can see the river, you are indeed losing to another A Q, but they have something decent on the
        other board, and were waiting to raise.
        ****

        MORAL: CHECK THAT I AM EITHER BETTING THE FLOP OR TURN BUT NOT*** BOTH
        I PREFER THE TURN ONCE EVERYONE HAS CHECKED ON THE FLOP AND IT'S BEEN CHECKED TO ME.
        Then on the river, call a bet if I still have nuts on one board;

        WHAT MAKES THIS HAND AWKWARD IS THAT I AM IN EARLY POSITION!
            AND IF I BET THE FLOP AND CHECK THE TURN IT GIVES INFO AWAY/SHOWS WEAKNESS.

        N.B. if other board something completes like flush, and I am IP heads up on the river
        and it is checked to me, 100% bet.

        I believe the bot will check.

        It is betting out.
        It was raising a bet, but because of a bug- fixed it. Now it is calling a bet.

        # TODO: add scenario, where heads up and opp checks on the turn and we are on the river. I should BET heads up.
        """
        my_position = 2
        num_list = [14, 12, 6, 5, 4, 4]
        suit_list = ['H', 'H', 'D', 'D', 'H', 'D']
        big_blind = 1

        flop1, flop2 = [[9, 'D'], [7, 'S'], [2, 'S']], [[14, 'S'], [14, 'C'], [12, 'D']]
        pot_size = 4.8
        total_pot_incl_bets = 0
        biggest_bet = 0
        chips_detection = {1: False, 2: False, 3: False, 4: True, 5: False, 6: False}
        guy_to_right_bet_size = True
        has_it_been_three_bet = False
        no_players_to_act_ahead_of_me = 4
        no_players_in_pot = 6
        my_SPR_before_any_betting = 26.25
        SPR_of_table_not_including_me = {2: 0.0, 3: 0.0, 4: 23.15, 5: 30.01, 6: 40.88}
        am_i_in_position_to_bettor = False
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

    # scenario4 20:44
    def test_bot_run_scenario4(self):
        """
        Check why I am calling here, I don't love it but I don't hate it either.
        I don't love it because i am OOP.
        I also don't love it because I am not drawing to the nuts with straight draws.

        I don't hate it because my equity is not bad, and a lot of the hearts are accounted for.

        ADDED: I am changing it so that the strong_draw rating I previously had of second nut flush draw and any straight draw
        changing to second nut flush draw and nut straight draw.

        So it is now FOLDING to a bet, which I don't hate.
        I like a call though given I am blocking so many of the hearts, but I don't hate a fold, especially being OOP.
        """
        my_position = 1
        num_list = [13, 12, 7, 6, 5, 2]
        suit_list = ['D', 'H', 'C', 'D', 'H', 'D']
        big_blind = 0.4

        flop1, flop2 = [[9, 'D'], [7, 'H'], [4, 'H']], [[14, 'H'], [11, 'H'], [7, 'D']]
        pot_size = 4.8
        total_pot_incl_bets = 8.0
        biggest_bet = 3.200000000000003
        chips_detection = {1: False, 2: True, 3: False, 4: False, 5: False, 6: False}
        guy_to_right_bet_size = True
        has_it_been_three_bet = False
        fold_tracker = {2: False, 3: True, 4: True, 5: True, 6: True, 1: False}
        no_players_to_act_ahead_of_me = 0
        no_players_in_pot = 2
        my_SPR_before_any_betting = 15.53
        SPR_of_table_not_including_me = {2: 15.6, 3: 35.23, 4: 4.24, 5: 5.19, 6: 32.6}
        am_i_in_position_to_bettor = False
        extra_information = {'my_on_flop_action': 'CALL', 'i_bet_on_flop': False, 'opp_bet_on_flop': True,
                             'checked_on_flop': False, 'pos_of_bettor_on_flop': 2, 'pot_size_on_flop': 4.8,
                             'total_pot_incl_bets_on_flop': 8.0, 'i_bet_on_turn': False, 'opp_bet_on_turn': False,
                             'checked_on_turn': True, 'pos_of_bettor_on_turn': None, 'pot_size_on_turn': 18.0,
                             'total_pot_incl_bets_on_turn': 18.0, 'my_on_river_action': 'CALL'}
        # action_on_flop = CALL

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

    # scenario5 21:49
    def test_bot_run_scenario5(self):
        """
        Check why I am betting here.

        I don't hate it at all. But make sure it is for the right reasons.

        One thing I noticed is that extra_information is not being reinitialised to {} at the start of each hand
        based on the logs.
        If you think about it, it doesn't actually matter, because on each street, it will override what it had.
        Moreover, on each street it will only use information from the previous street, never future so nothing can go wrong.


        It is betting because no_players_in_pot and no_players_to_act_ahead_of_me both = 0?????
        BUG, fixed.

        But having a look I do like a bet BEING LAST TO ACT***
        But I am NOT blocking any 10 J; but I do have 3 pair on both boards :) and covering the nut flush draw on other flop.

        CODEWISE:
        - last to act checked to me; one flop AKQJ10 straight completed (it implies only one possible combi that completes straight)
        - Other baord nothing completed rainbow (or I have nut flush draw), and I have three pair on straight completed board
        - And I have at least top two pair on other board, and both are with ACE!
        - I like there ot be a flush draw on the AKQJ10 compelted flop, makes it scarier.

        """
        my_position = 6
        num_list = [14, 13, 12, 7, 4, 3]
        suit_list = ['C', 'D', 'D', 'D', 'S', 'D']
        big_blind = 0.4

        flop1, flop2 = [[14, 'H'], [13, 'H'], [12, 'S']], [[14, 'D'], [7, 'C'], [4, 'C']]
        pot_size = 6.0
        total_pot_incl_bets = 6.0
        biggest_bet = 0
        chips_detection = {6: False, 1: False, 2: False, 3: False, 4: False, 5: False}
        guy_to_right_bet_size = False
        has_it_been_three_bet = False
        fold_tracker = {1: False, 2: False, 3: False, 4: False, 5: False, 6: False}
        no_players_to_act_ahead_of_me = 0
        no_players_in_pot = 6
        my_SPR_before_any_betting = 11.72
        SPR_of_table_not_including_me = {1: 13.54, 2: 28.02, 3: 3.22, 4: 3.98, 5: 25.92}
        am_i_in_position_to_bettor = False
        extra_information = {'my_on_flop_action': 'BET', 'i_bet_on_flop': True, 'opp_bet_on_flop': False,
                             'checked_on_flop': False, 'pos_of_bettor_on_flop': None, 'pot_size_on_flop': 6.0,
                             'total_pot_incl_bets_on_flop': 6.0, 'i_bet_on_turn': False, 'opp_bet_on_turn': True,
                             'checked_on_turn': False, 'pos_of_bettor_on_turn': 2, 'pot_size_on_turn': 11.2,
                             'total_pot_incl_bets_on_turn': 18.66, 'my_on_river_action': 'CALL'}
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

    # scenario3 23:01
    def test_new_bot_run_scenario6(self):
        """
        TODO: FIXED
            EMERGENCY - BET WAS NOT DETECTED. check why and fix it.

        Ahh, total_pot_incl_bets = 18
        pot_size = 3
        biggest_bet = 0.12 ????

        It is because biggest_bet calculation was calculated as last of the stack_tracker differences,
        rather than taking the largest diff, but now I've changed it to take the largest diff.
        """

    # scenario4 CONTINUATION from scenario6 above
    def test_new_bot_run_scenario7(self):
        """
        Even though the bug in scenario6 has been resolved.
        There is still an issue it would have hit with the bug fix, and I believe I hit it later on.

        The issue is that his stack is reported as 1.55 rather than 155 on first time on street.
        And then on stack tracker my turn it is detected as 1.43;

        So the difference is 0.12, but in fact it went from 155 to 143,
        so the bet is actually 12.
        And he happens to be the last guy's stack, which is why the biggest_bet was set at 0.12.

        TODO: it's because there is no decimal point, so I believe I hard code it in.
            if I am going to play bigger tables, I defo should not hard code that.

            FIX: N.B. not too often someone's stack will be a whole number.
            Can put in these checks:
            1) if it puts their stack to less than 1; then DO NOT divide it by 100
            2) if 3 or more players has stack size >= their stack/10, then DO NOT divide by 100
            you can check start of street stacks so you have more stacks ot work with.
        """


# scenario6 25:55
    def test_bot_run_scenario6(self):
        """
        Check it is betting, I like a bet here.

        Nope it is checking; I like it because I am blocking a lot of the flush draw nums; two of them, but both flops have the same flush draws too.

        CODEWISE:
        - top set noth complete one flop.
        Other flop nothing complete, same flush draw.
        - CRUCIALLY!! SHOULD CODE UP TOP SET ABOVE 10; IF THE TOP SET IS SMALL YOU COULD BE GETTING ROLLED!
            it is top set of aces in this case, but above 10 will do? Nah I like aces only.
            Let's code aces.

        I have baby flush draw in this case but any will do.
        """
        my_position = 2
        num_list = [14, 14, 13, 7, 4, 2]
        suit_list = ['C', 'D', 'H', 'S', 'S', 'H']
        big_blind = 0.4

        flop1, flop2 = [[14, 'S'], [13, 'S'], [3, 'C']], [[11, 'S'], [10, 'D'], [5, 'S']]
        pot_size = 3.6
        total_pot_incl_bets = 3.6
        biggest_bet = 0
        chips_detection = {1: False, 2: False, 3: False, 4: False, 5: False, 6: False}
        guy_to_right_bet_size = False
        has_it_been_three_bet = False
        no_players_to_act_ahead_of_me = 4
        no_players_in_pot = 6
        my_SPR_before_any_betting = 18
        SPR_of_table_not_including_me = {2: 0.0, 3: 0.0, 4: 23.15, 5: 30.01, 6: 40.88}
        am_i_in_position_to_bettor = False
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


# scenario7 33:05
    def test_bot_run_scenario7(self):
        """
        TODO: change below - come back

        Very specific one to add, if you are full-ring last to act; look at Commutador's play here.

        ***Think about blockers if you had that you would BET this with.***
        Look at guy betting, everyone folded; it's because it's so hard to have something
        super strong here unless you have the nut straight with the nut flush re-draw.
        """
        my_position = 1
        num_list = [13, 11, 9, 6, 6, 5]
        suit_list = ['H', 'D', 'C', 'S', 'D', 'D']
        big_blind = 0.6

        flop1, flop2 = [[11, 'S'], [6, 'C'], [4, 'C']], [[12, 'S'], [9, 'S'], [4, 'H']]
        pot_size = 2.4
        total_pot_incl_bets = 4.8
        biggest_bet = 2.3999999999999915
        chips_detection = {1: False, 2: False, 3: False, 4: False, 5: False, 6: True}
        guy_to_right_bet_size = True
        has_it_been_three_bet = False
        fold_tracker = {2: True, 3: True, 4: False, 5: False, 6: False, 1: False}
        no_players_to_act_ahead_of_me = 2
        no_players_in_pot = 4
        my_SPR_before_any_betting = 26.25
        SPR_of_table_not_including_me = {2: 0.0, 3: 0.0, 4: 23.15, 5: 30.01, 6: 40.88}
        am_i_in_position_to_bettor = False
        extra_information = {'my_on_flop_action': 'FOLD', 'i_bet_on_flop': False, 'opp_bet_on_flop': False,
                             'checked_on_flop': False, 'pos_of_bettor_on_flop': 6, 'pot_size_on_flop': 2.4,
                             'total_pot_incl_bets_on_flop': 4.8, 'i_bet_on_turn': False, 'opp_bet_on_turn': True,
                             'checked_on_turn': False, 'pos_of_bettor_on_turn': 5, 'pot_size_on_turn': 12.0,
                             'total_pot_incl_bets_on_turn': 24.0}
        # action_on_flop = FOLD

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


# scenario8 39:23
    def test_bot_run_scenario8(self):
        """

        Code roughly this SPR on the flop, <= 4?

        Should get it in - middle set with top set blocker.
        Other flop top pair, flush draw higher than 10, inside straight draw.

        CODEWISE:
        - middle set with top set blocker on rainbow
        - other flop inside straight draw with flush draw above 10 and (overpair or top pair)

        TODO: left a note in the code, if SPR is > 5, and it's been 3-bet, not so sure what to do. Didn't code it.
        """
        my_position = 3
        num_list = [12, 11, 10, 10, 9, 7]
        suit_list = ['H', 'S', 'S', 'H', 'D', 'D']
        big_blind = 0.4

        flop1, flop2 = [[12, 'S'], [10, 'D'], [5, 'C']], [[11, 'H'], [6, 'H'], [5, 'S']]
        pot_size = 12.0
        total_pot_incl_bets = 12.0
        biggest_bet = 0
        chips_detection = {3: False, 4: False, 5: False, 6: False, 1: False, 2: False}
        guy_to_right_bet_size = False
        has_it_been_three_bet = False
        fold_tracker = {4: False, 5: False, 6: False, 1: False, 2: False, 3: False}
        no_players_to_act_ahead_of_me = 3
        no_players_in_pot = 0
        my_SPR_before_any_betting = 4.27
        SPR_of_table_not_including_me = {4: 7.31, 5: 15.22, 6: 1.29, 1: 3.29, 2: 12.56}
        am_i_in_position_to_bettor = False
        extra_information = {'my_on_flop_action': 'CALL', 'i_bet_on_flop': False, 'opp_bet_on_flop': False,
                             'checked_on_flop': True, 'pos_of_bettor_on_flop': None, 'pot_size_on_flop': 12.0,
                             'total_pot_incl_bets_on_flop': 12.0}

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


# scenario9 41:43
    def test_bot_run_scenario9(self):
        """
        Should get this in if SPR <= 4;
        given my blockers and equity.

        This SPR will be quite common when playing 0.2/0.4 or 0.3/0.6 so worth coding up.

        CODEWISE:
        - nut straight on rainbow flop with higher straight redraw
        - Other flop 3 of the straight cards blocked (10 10 J), and I have two pair and it is rainbow.
        - Crucially blockers are on a CLOSED straight - it is K Q 9 straight which is closed (I think I'll need to code this,
        I know I made AKQJ10 straight closed, but any KQJ109 is also always closed. Nothing to go higher with.

        N.B. In fact, QJ1098 is also closed (quite sure). Yeah let's code it.
        if is_straight_completed_on_flop1 and self.flop1_nums[0] >= 12:
            open_or_closed_straight_flop1 = 'C'
        if is_straight_completed_on_flop2 and self.flop2_nums[0] >= 12:
            open_or_closed_straight_flop2 = 'C'

        The above was already coded :) before this scenario, so guess it agrees in another scenario too!

        """
        my_position = 1
        num_list = [13, 10, 10, 9, 6, 4]
        suit_list = ['D', 'H', 'D', 'S', 'C', 'C']
        big_blind = 0.4

        flop1, flop2 = [[12, 'C'], [11, 'H'], [8, 'D']], [[13, 'C'], [12, 'S'], [9, 'D']]
        pot_size = 12.0
        total_pot_incl_bets = 12.0
        biggest_bet = 0
        chips_detection = {1: False, 2: False, 3: False, 4: False, 5: False, 6: False}
        guy_to_right_bet_size = False
        has_it_been_three_bet = False
        fold_tracker = {2: False, 3: False, 4: False, 5: False, 6: False, 1: False}
        no_players_to_act_ahead_of_me = 5
        no_players_in_pot = 0
        my_SPR_before_any_betting = 3.92
        SPR_of_table_not_including_me = {2: 7.06, 3: 15.88, 4: 1.43, 5: 3.04, 6: 12.31}
        am_i_in_position_to_bettor = False
        extra_information = {'my_on_flop_action': 'CALL', 'i_bet_on_flop': False, 'opp_bet_on_flop': False,
                             'checked_on_flop': True, 'pos_of_bettor_on_flop': None, 'pot_size_on_flop': 12.0,
                             'total_pot_incl_bets_on_flop': 12.0, 'i_bet_on_turn': False, 'opp_bet_on_turn': True,
                             'checked_on_turn': False, 'pos_of_bettor_on_turn': 4, 'pot_size_on_turn': 6.0,
                             'total_pot_incl_bets_on_turn': 36.0}
        # action_on_flop = CALL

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


# scenario10 54:23
    def test_bot_run_scenario10(self):
        """
        TODO: change below

        SPR <= 4 it's right to get it in.
        Have a think, but it worked out in this hand.

        N.B. one consideration is that we are NOT multiway? I prefer it like that.
        If SPR is higher, than multi-way definitely a consideration but SPR <= 5 -> GET IT IN.

        CODEWISE:
        - nut straight closed with higher straight redraw on RAINBOW flop;
        - other flop any flush draw and any two pair.
        - Checked to me, or even if bet into me.
        - CRUCIALLY the SPR is too shallow to do anything else.
        """
        my_position = 1
        num_list = [13, 11, 9, 6, 6, 5]
        suit_list = ['H', 'D', 'C', 'S', 'D', 'D']
        big_blind = 0.6

        flop1, flop2 = [[11, 'S'], [6, 'C'], [4, 'C']], [[12, 'S'], [9, 'S'], [4, 'H']]
        pot_size = 2.4
        total_pot_incl_bets = 4.8
        biggest_bet = 2.3999999999999915
        chips_detection = {1: False, 2: False, 3: False, 4: False, 5: False, 6: True}
        guy_to_right_bet_size = True
        has_it_been_three_bet = False
        fold_tracker = {2: True, 3: True, 4: False, 5: False, 6: False, 1: False}
        no_players_to_act_ahead_of_me = 2
        no_players_in_pot = 4
        my_SPR_before_any_betting = 26.25
        SPR_of_table_not_including_me = {2: 0.0, 3: 0.0, 4: 23.15, 5: 30.01, 6: 40.88}
        am_i_in_position_to_bettor = False
        extra_information = {'my_on_flop_action': 'FOLD', 'i_bet_on_flop': False, 'opp_bet_on_flop': False,
                             'checked_on_flop': False, 'pos_of_bettor_on_flop': 6, 'pot_size_on_flop': 2.4,
                             'total_pot_incl_bets_on_flop': 4.8, 'i_bet_on_turn': False, 'opp_bet_on_turn': True,
                             'checked_on_turn': False, 'pos_of_bettor_on_turn': 5, 'pot_size_on_turn': 12.0,
                             'total_pot_incl_bets_on_turn': 24.0}
        # action_on_flop = FOLD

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


# scenario11 55:29
    def test_bot_run_scenario11(self):
        """
        TODO: change below

        SPR <= 4/5 I like getting it in here for sure.

        Look at what he has - a cautionary tale about having middle set with top set blocker.
        """
        my_position = 1
        num_list = [13, 11, 9, 6, 6, 5]
        suit_list = ['H', 'D', 'C', 'S', 'D', 'D']
        big_blind = 0.6

        flop1, flop2 = [[11, 'S'], [6, 'C'], [4, 'C']], [[12, 'S'], [9, 'S'], [4, 'H']]
        pot_size = 2.4
        total_pot_incl_bets = 4.8
        biggest_bet = 2.3999999999999915
        chips_detection = {1: False, 2: False, 3: False, 4: False, 5: False, 6: True}
        guy_to_right_bet_size = True
        has_it_been_three_bet = False
        fold_tracker = {2: True, 3: True, 4: False, 5: False, 6: False, 1: False}
        no_players_to_act_ahead_of_me = 2
        no_players_in_pot = 4
        my_SPR_before_any_betting = 26.25
        SPR_of_table_not_including_me = {2: 0.0, 3: 0.0, 4: 23.15, 5: 30.01, 6: 40.88}
        am_i_in_position_to_bettor = False
        extra_information = {'my_on_flop_action': 'FOLD', 'i_bet_on_flop': False, 'opp_bet_on_flop': False,
                             'checked_on_flop': False, 'pos_of_bettor_on_flop': 6, 'pot_size_on_flop': 2.4,
                             'total_pot_incl_bets_on_flop': 4.8, 'i_bet_on_turn': False, 'opp_bet_on_turn': True,
                             'checked_on_turn': False, 'pos_of_bettor_on_turn': 5, 'pot_size_on_turn': 12.0,
                             'total_pot_incl_bets_on_turn': 24.0}
        # action_on_flop = FOLD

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


# scenario12 58:12
    def test_bot_run_scenario12(self):
        """
        TODO: change below

        Another one to add to special case, where quads but the paired card is low, and the intention
        is for a higher card to hit and someone to have an overhouse.

        Other board you should have some draws, and ideally it is not completed**
        Like in this case, inside straight draw and backdoor flush draws.

        TODO: Watch the turn and river, and put in provisions
        """
        my_position = 1
        num_list = [13, 11, 9, 6, 6, 5]
        suit_list = ['H', 'D', 'C', 'S', 'D', 'D']
        big_blind = 0.6

        flop1, flop2 = [[11, 'S'], [6, 'C'], [4, 'C']], [[12, 'S'], [9, 'S'], [4, 'H']]
        pot_size = 2.4
        total_pot_incl_bets = 4.8
        biggest_bet = 2.3999999999999915
        chips_detection = {1: False, 2: False, 3: False, 4: False, 5: False, 6: True}
        guy_to_right_bet_size = True
        has_it_been_three_bet = False
        fold_tracker = {2: True, 3: True, 4: False, 5: False, 6: False, 1: False}
        no_players_to_act_ahead_of_me = 2
        no_players_in_pot = 4
        my_SPR_before_any_betting = 26.25
        SPR_of_table_not_including_me = {2: 0.0, 3: 0.0, 4: 23.15, 5: 30.01, 6: 40.88}
        am_i_in_position_to_bettor = False
        extra_information = {'my_on_flop_action': 'FOLD', 'i_bet_on_flop': False, 'opp_bet_on_flop': False,
                             'checked_on_flop': False, 'pos_of_bettor_on_flop': 6, 'pot_size_on_flop': 2.4,
                             'total_pot_incl_bets_on_flop': 4.8, 'i_bet_on_turn': False, 'opp_bet_on_turn': True,
                             'checked_on_turn': False, 'pos_of_bettor_on_turn': 5, 'pot_size_on_turn': 12.0,
                             'total_pot_incl_bets_on_turn': 24.0}
        # action_on_flop = FOLD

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


# scenario13 1:00:42
    def test_bot_run_scenario13(self):
        """
        TODO: change below

        TODO: watch the turn and river.

        I like the turn call (I think) even if he had bigger stack, or I would say especially if he had bigger stack.
        """
        my_position = 1
        num_list = [13, 11, 9, 6, 6, 5]
        suit_list = ['H', 'D', 'C', 'S', 'D', 'D']
        big_blind = 0.6

        flop1, flop2 = [[11, 'S'], [6, 'C'], [4, 'C']], [[12, 'S'], [9, 'S'], [4, 'H']]
        pot_size = 2.4
        total_pot_incl_bets = 4.8
        biggest_bet = 2.3999999999999915
        chips_detection = {1: False, 2: False, 3: False, 4: False, 5: False, 6: True}
        guy_to_right_bet_size = True
        has_it_been_three_bet = False
        fold_tracker = {2: True, 3: True, 4: False, 5: False, 6: False, 1: False}
        no_players_to_act_ahead_of_me = 2
        no_players_in_pot = 4
        my_SPR_before_any_betting = 26.25
        SPR_of_table_not_including_me = {2: 0.0, 3: 0.0, 4: 23.15, 5: 30.01, 6: 40.88}
        am_i_in_position_to_bettor = False
        extra_information = {'my_on_flop_action': 'FOLD', 'i_bet_on_flop': False, 'opp_bet_on_flop': False,
                             'checked_on_flop': False, 'pos_of_bettor_on_flop': 6, 'pot_size_on_flop': 2.4,
                             'total_pot_incl_bets_on_flop': 4.8, 'i_bet_on_turn': False, 'opp_bet_on_turn': True,
                             'checked_on_turn': False, 'pos_of_bettor_on_turn': 5, 'pot_size_on_turn': 12.0,
                             'total_pot_incl_bets_on_turn': 24.0}
        # action_on_flop = FOLD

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


# scenario14 1:08:52
    def test_bot_run_scenario14(self):
        """
        TODO: change below

        I like a bet from one of the later positions after it was checked on the flop,
        I wouldn't love it too much if I was first to act.
        """
        my_position = 1
        num_list = [13, 11, 9, 6, 6, 5]
        suit_list = ['H', 'D', 'C', 'S', 'D', 'D']
        big_blind = 0.6

        flop1, flop2 = [[11, 'S'], [6, 'C'], [4, 'C']], [[12, 'S'], [9, 'S'], [4, 'H']]
        pot_size = 2.4
        total_pot_incl_bets = 4.8
        biggest_bet = 2.3999999999999915
        chips_detection = {1: False, 2: False, 3: False, 4: False, 5: False, 6: True}
        guy_to_right_bet_size = True
        has_it_been_three_bet = False
        fold_tracker = {2: True, 3: True, 4: False, 5: False, 6: False, 1: False}
        no_players_to_act_ahead_of_me = 2
        no_players_in_pot = 4
        my_SPR_before_any_betting = 26.25
        SPR_of_table_not_including_me = {2: 0.0, 3: 0.0, 4: 23.15, 5: 30.01, 6: 40.88}
        am_i_in_position_to_bettor = False
        extra_information = {'my_on_flop_action': 'FOLD', 'i_bet_on_flop': False, 'opp_bet_on_flop': False,
                             'checked_on_flop': False, 'pos_of_bettor_on_flop': 6, 'pot_size_on_flop': 2.4,
                             'total_pot_incl_bets_on_flop': 4.8, 'i_bet_on_turn': False, 'opp_bet_on_turn': True,
                             'checked_on_turn': False, 'pos_of_bettor_on_turn': 5, 'pot_size_on_turn': 12.0,
                             'total_pot_incl_bets_on_turn': 24.0}
        # action_on_flop = FOLD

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


# scenario15 1:11:04
    def test_bot_run_scenario15(self):
        """
        TODO: change below

        I intervened manually or was playing manually, check what the bot would do.
        """
        my_position = 1
        num_list = [13, 11, 9, 6, 6, 5]
        suit_list = ['H', 'D', 'C', 'S', 'D', 'D']
        big_blind = 0.6

        flop1, flop2 = [[11, 'S'], [6, 'C'], [4, 'C']], [[12, 'S'], [9, 'S'], [4, 'H']]
        pot_size = 2.4
        total_pot_incl_bets = 4.8
        biggest_bet = 2.3999999999999915
        chips_detection = {1: False, 2: False, 3: False, 4: False, 5: False, 6: True}
        guy_to_right_bet_size = True
        has_it_been_three_bet = False
        fold_tracker = {2: True, 3: True, 4: False, 5: False, 6: False, 1: False}
        no_players_to_act_ahead_of_me = 2
        no_players_in_pot = 4
        my_SPR_before_any_betting = 26.25
        SPR_of_table_not_including_me = {2: 0.0, 3: 0.0, 4: 23.15, 5: 30.01, 6: 40.88}
        am_i_in_position_to_bettor = False
        extra_information = {'my_on_flop_action': 'FOLD', 'i_bet_on_flop': False, 'opp_bet_on_flop': False,
                             'checked_on_flop': False, 'pos_of_bettor_on_flop': 6, 'pot_size_on_flop': 2.4,
                             'total_pot_incl_bets_on_flop': 4.8, 'i_bet_on_turn': False, 'opp_bet_on_turn': True,
                             'checked_on_turn': False, 'pos_of_bettor_on_turn': 5, 'pot_size_on_turn': 12.0,
                             'total_pot_incl_bets_on_turn': 24.0}
        # action_on_flop = FOLD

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


# scenario16 1:34:39
    def test_bot_run_scenario16(self):
        """
        TODO: change below
            EMERGENCY!! NEED TO THINK ABOUT HOW TO HANDLE THIS
                trouble is that i don't know whether to divide one by 100 or multiply other by 100

        stack_tracker_start_of_street is: {3: 95.81, 4: 93.2, 5: 257.84, 6: 18.78, 1: 94.91, 2: 1.65}
        stack_tracker_my_turn is: {3: 95.81, 4: 93.2, 5: 257.84, 6: 18.78, 1: 94.91, 2: 157.8}

        Guy in position 2 bet, and his stack first time on street is 165

        CONSIDER ADDING PROVISION:
        -
        """
        my_position = 1
        num_list = [13, 11, 9, 6, 6, 5]
        suit_list = ['H', 'D', 'C', 'S', 'D', 'D']
        big_blind = 0.6

        flop1, flop2 = [[11, 'S'], [6, 'C'], [4, 'C']], [[12, 'S'], [9, 'S'], [4, 'H']]
        pot_size = 2.4
        total_pot_incl_bets = 4.8
        biggest_bet = 2.3999999999999915
        chips_detection = {1: False, 2: False, 3: False, 4: False, 5: False, 6: True}
        guy_to_right_bet_size = True
        has_it_been_three_bet = False
        fold_tracker = {2: True, 3: True, 4: False, 5: False, 6: False, 1: False}
        no_players_to_act_ahead_of_me = 2
        no_players_in_pot = 4
        my_SPR_before_any_betting = 26.25
        SPR_of_table_not_including_me = {2: 0.0, 3: 0.0, 4: 23.15, 5: 30.01, 6: 40.88}
        am_i_in_position_to_bettor = False
        extra_information = {'my_on_flop_action': 'FOLD', 'i_bet_on_flop': False, 'opp_bet_on_flop': False,
                             'checked_on_flop': False, 'pos_of_bettor_on_flop': 6, 'pot_size_on_flop': 2.4,
                             'total_pot_incl_bets_on_flop': 4.8, 'i_bet_on_turn': False, 'opp_bet_on_turn': True,
                             'checked_on_turn': False, 'pos_of_bettor_on_turn': 5, 'pot_size_on_turn': 12.0,
                             'total_pot_incl_bets_on_turn': 24.0}
        # action_on_flop = FOLD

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