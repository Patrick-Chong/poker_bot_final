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


    # scenario1 3:14
    def test_bot_run_scenario1(self):
        """
        Full-ring I am OOP.

        I have top set on one-toned flush flop.
        Other flop nothing completed, and I have overpair; it is rainbow, and low cards.
        (I have two backdoor flush draw and backdoor wrap)

        I think given high SPR I should bet to see where I am, but bet for sure.

        Codewise:
        - top set on one-toned flush board and other board rainbow with any two backdoor flush/wrap draws/overpair;
        since a board pair would not be terrible.
        No one bet before you -> BET, or CALL a bet.
        """
        my_position = 2
        num_list = [12, 10, 10, 9, 5, 2]
        suit_list = ['C', 'H', 'C', 'D', 'C', 'H']
        big_blind = 0.2

        flop1, flop2 = [[8, 'S'], [3, 'H'], [2, 'C']], [[10, 'S'], [7, 'D'], [3, 'S']]
        pot_size = 2.4
        chips_detection = {2: False, 3: True, 4: False, 5: False, 6: False, 1: False}
        guy_to_right_bet_size = True
        has_it_been_three_bet = False
        no_players_to_act_ahead_of_me = 4
        no_players_in_pot = 6
        my_SPR_before_any_betting = 11.67
        SPR_of_table_not_including_me = {3: 17.97, 4: 12.54, 5: 5.6, 6: 4.67, 1: 11.23}
        am_i_in_position_to_bettor = False
        extra_information = {'my_on_flop_action': 'CALL', 'i_bet_on_flop': False, 'opp_bet_on_flop': False,
                             'checked_on_flop': True, 'pos_of_bettor_on_flop': None, 'i_bet_on_turn': False,
                             'opp_bet_on_turn': True, 'checked_on_turn': False, 'pos_of_bettor_on_turn': 2}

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

# scenario2 10:04
    def test_bot_run_scenario2(self):
        """
        I am IP full ring, one person bets before me.
        His SPR is 7ish, mine is a bit more. Any higher SPR and I would prefer a call.

        Should I raise and get it in? I think so given my hand and the SPR;
        nut house one board, other board two pair with top pair (CRUCIALLY top pair is A).
        Pretty tough to have me beat on both, and when board pair 99% people will play that board.

        But call isn't terrible, I just think it's a good spot to raise and get it in.
        Or raise, he calls and get it in no matter what on the turn, which is basically getting it in now,
        Since SPR on the turn will be slightly less than 1.

        Board paired flop I have nut house with 5 overs. it is 10 10 2 so he probably has lots of overs too
        but the fact that I have a nut house already is big.

        Look at what he has, I was in very good shape to 3/4 him.

        CODEWISE:
        - I have nut house with 4 or more overs
        - Other flop is rainbow and I have two pair with top pair, and top pair is ace.
        - Smallest SPR between myself and opp is 7.5

        If you think about it, as long as opp does not have ace, he is losing the other flop,
        unless he has a set, which I am blocking with my two pair with top pair.
        """
        my_position = 5
        num_list = [14, 10, 9, 6, 3, 2]
        suit_list = ['S', 'S', 'S', 'D', 'C', 'D']
        big_blind = 0.2

        flop1, flop2 = [[10, 'D'], [10, 'C'], [2, 'S']], [[14, 'H'], [13, 'D'], [6, 'S']]

        pot_size = 3.6
        chips_detection = {5: False, 6: False, 1: False, 2: False, 3: False, 4: True}
        guy_to_right_bet_size = True
        has_it_been_three_bet = False
        no_players_to_act_ahead_of_me = 3
        no_players_in_pot = 5
        my_SPR_before_any_betting = 7.61
        SPR_of_table_not_including_me = {6: 10.14, 1: 8.41, 2: 7.85, 3: 1.0, 4: 6.46}
        am_i_in_position_to_bettor = True
        extra_information = {'my_on_flop_action': 'CALL', 'i_bet_on_flop': False, 'opp_bet_on_flop': True,
                             'checked_on_flop': False, 'pos_of_bettor_on_flop': 4}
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


# scenario2 23:47 / 24:17
    def test_bot_run_scenario3(self):
        """
        I am IP full ring, one person bets before me, SPR is quite high.

        Should I raise and get it in? I think so given my hand;
        nut house one board, other board two pair with top pair (CRUCIALLY top pair is A).
        Pretty tough to have me beat on both, and when board pair 99% people will play that board.

        SPR of opp is 7ish, so just get it in, any higher SPR I would call.

        But call isn't terrible, I just think it's a good spot to raise and get it in.

        Other flop I have nut house with 5 overs. it is 10 10 2 so he probably has lots of overs too
        but the fact that I have a nut house already is big.

        Look at what he has, I was in very good shape to 3/4 him.

        Again, I only want to do this as close to IP as possible;
        - And more justification when 6 players and I am third last to act (2 players ahead of me)
        then I can consider to be IP.
        If it is checked on the flop, then on the turn this is what I have.

        On the flop actually I don't want to add this in the general case; it's becoming loose!

        CODEWISE:
        In this case I don't hate it, because what I should code si that I have flush draw,
        on BOTH flops, it is baby, but als I have top set on a board that is one-toned flush
        I should BET, and if raised consider folding.
        But should bet to see where I am. Good things can happen, especially if I end up
        in position on the turn or the board pairs on the turn.

        My spr is 9; but CODEWISE can make it 7; so if a few callers, leaves the perfect SPR
        on turn to shove.
        I do have inside straight draw on other flop as well, so add that;
        any straight or inside straight draw with my baby flush.

        More justification for betting is that I am blocking flushes with my two spades.

        If pot sized raise I would fold.

        ADD THAT I'M IP OR 6 HANDED AND THIRD LAST TO ACT**
        """
        my_position = 4
        num_list = [12, 12, 12, 6, 6, 2]
        suit_list = ['H', 'C', 'D', 'S', 'D', 'S']
        big_blind = 0.2

        flop1, flop2 = [[9, 'S'], [5, 'C'], [3, 'S']], [[12, 'S'], [7, 'S'], [2, 'D']]
        pot_size = 3.0
        chips_detection = {4: False, 5: False, 6: False, 1: False, 2: False, 3: False}
        guy_to_right_bet_size = False
        has_it_been_three_bet = False
        no_players_to_act_ahead_of_me = 2
        no_players_in_pot = 6
        my_SPR_before_any_betting = 9.17
        SPR_of_table_not_including_me = {5: 3.3, 6: 7.64, 1: 13.01, 2: 4.02, 3: 5.0}
        am_i_in_position_to_bettor = False
        extra_information = {}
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


# scenario3 36:33
    def test_bot_run_scenario4(self):
        """
        TODO: add the timestamp, I have not added it.
            below is a copy and paste from previous scenario above

        I should be calling given SPR and my hand.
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


# scenario5 51:32
    def test_bot_run_scenario5(self):
        """
        TODO: add the timestamp, I have not added it.
            below is a copy and paste from previous scenario above

        COnsider calling? I don't have much on other board.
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


# scenario6 57:32
    def test_bot_run_scenario6(self):
        """
        TODO: add the timestamp, I have not added it.
            below is a copy and paste from previous scenario above

        SHould defo bet IP.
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


# scenario7 58:42 / 59:08
    def test_bot_run_scenario7(self):
        """
        TODO: add the timestamp, I have not added it.
            below is a copy and paste from previous scenario above

        SHould defo bet IP.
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


# scenario8 1:05:34
    def test_bot_run_scenario8(self):
        """
        TODO: add the timestamp, I have not added it.
            below is a copy and paste from previous scenario above

        Nut flush draw on both flops; both completed, and I have second nut straight on one flop.
        SHould CALL or BET for sure.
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