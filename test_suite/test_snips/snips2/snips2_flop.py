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
        TODO: change below

        I am blocking one of the nums that completed BOTH nut straights, I have an inside straight draw to one, and
        any two pair on the other, both boards rainbow.
        I am IP short-handed. (in this case last to act)
        Checked to me -> BET.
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


# scenario6 01:32
    def test_bot_run_scenario6(self):
        """
        TODO: change below

        I don't mind a BET or check on the flop, but if raised (i.e. 3-bet) I like to FOLD for sure.

        TODO: add the turn to turn scenario
        On the turn, I love a BET as a semi-bluff. It is more complete***
        i.e. on flop straight completed on turn board paired.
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


# scenario7 01:40
    def test_bot_run_scenario7(self):
        """
        TODO: change below

        I like being aggressive in this hand if it has not been bet before me, but if it has, then I like to CALL, as it is still draw.

        I don't mind getting it in, main thing to check is that I am not folding to a 3-bet or any sort of bet on the flop.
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


# scenario8 01:46/49
    def test_bot_run_scenario8(self):
        """
        TODO: change below

        Same scenario as scenario6;

        TODO:
        Add the turn scenario and make sure I am BETTING; nothign in both cases the TOP CARD PAIRED>
        N.B. I have seen people OOP sandbag with top set. So I much prefer semi-bluffing when TCP.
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


# scenario9 1:53
    def test_bot_run_scenario9(self):
        """
        TODO: change below

        Check that I am betting raising and getting it in ASAP.

        TODO: conside turn if you missed, you still want to GET IT IN. or be aggressive and call it off if checked to you.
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


# scenario10 2:20
    def test_bot_run_scenario10(self):
        """
        TODO: change below

        Check that I am betting this from any position, where top set of, can do ACES with nut flush blocker.

        Other board two pair with top pair nothing completed.

        TODO:
        Add the turn, where flush completed one board, I am OOP and SPR >= 4 and short-handed checked to me.
        Other board either straight completed OR nothing completed.
        Checked to me in ANY position, should BET.

        Fold to a raise.

        This is how I would play it in real life, and I believe is the correct play for sure.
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