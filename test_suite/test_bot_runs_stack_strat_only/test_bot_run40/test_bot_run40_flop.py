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
                     hand_ratings_board1_summary, hand_ratings_board2_summary, AMHOF,
                     extra_information, no_players_to_act_ahead_of_me, my_SPR,
                     my_SPR_before_any_betting, has_it_been_three_bet, player_plaques, SPR_of_table,
                     no_players_in_pot, total_pot_including_bets, SPR_of_table_not_including_me, am_i_in_position_to_bettor):
        AFD = AnalyseFlopDecision(guy_to_right_bet_size, pot_size, my_position, num_list, suit_list, big_blind)
        action_on_flop, check_raise_hand_condition = AFD.analyse_action_on_flop(hand_ratings_board1_summary, hand_ratings_board2_summary,
                                                                                AMHOF, guy_to_right_bet_size, no_players_to_act_ahead_of_me,
                                                                                my_SPR, my_SPR_before_any_betting, extra_information, has_it_been_three_bet,
                                                                                SPR_of_table_not_including_me, my_position, player_plaques, no_players_in_pot,
                                                                                pot_size, total_pot_including_bets, am_i_in_position_to_bettor)

        return action_on_flop, check_raise_hand_condition


class TestScenarios(TestFlopScenarios):

    # bot_run40
    # 4:54
    def test_bot_run_scenario1(self):
        """
        I have set on one board, and that set num completes closed straight on other board.
        BET

        Before it was checking, but recently I added this exact scenario to BET, and it is BETTING NOW :)

        Damn actually, in the scenario I had the straight, so let's take the 7 away from my hand.

        Had to adjust the scenario a bit, but the above is hit in this scenario below :)
        In all cases it bets so happy days.
        """
        guy_to_right_bet_size = 0
        pot_size = 4.2
        total_pot_including_bets = 4.2
        my_position = 6
        num_list = [13, 12, 9, 9, 6, 4]
        suit_list = ['H', 'H', 'H', 'C', 'C', 'C']
        big_blind = 0.2

        flop1, flop2 = [[10,'S'], [8,'H'], [6,'D']], [[14,'D'], [9,'S'], [2,'D']]
        extra_information = {}
        no_players_to_act_ahead_of_me = 0
        my_SPR = 22
        my_SPR_before_any_betting = 22
        has_it_been_three_bet = False
        player_plaques = {1:'blue', 2: 'blue', 3: 'blue', 4: 'blue', 5:'blue', 6: None}
        SPR_of_table = {1:15, 2: 9, 3: 9, 4: 13, 5:10, 6: 9.3}
        no_players_in_pot = 6
        SPR_of_table_not_including_me = {plyr: SPR_of_table[plyr] for plyr in SPR_of_table if plyr != my_position}
        am_i_in_position_to_bettor = False

        hand_ratings_board1_summary, hand_ratings_board2_summary, AMHOF = self.set_up_fill_flop_ratings(num_list, suit_list, flop1, flop2, my_position, extra_information)

        action_on_flop, check_raise_hand_condition = self.analyse_flop(guy_to_right_bet_size, pot_size, my_position, num_list, suit_list, big_blind,
                                                                       hand_ratings_board1_summary, hand_ratings_board2_summary, AMHOF,
                                                                       extra_information, no_players_to_act_ahead_of_me, my_SPR,
                                                                       my_SPR_before_any_betting, has_it_been_three_bet, player_plaques, SPR_of_table,
                                                                       no_players_in_pot, total_pot_including_bets, SPR_of_table_not_including_me,
                                                                       am_i_in_position_to_bettor)
        breakpoint()
        assert action_on_flop == 'CALL'
        assert check_raise_hand_condition

    # bot_run40
    # 19:31
    def test_bot_run_scenario2(self):
        """
        Not sure why it bet, when I run it here it is not betting.

        I don't hate the bet but just not sure why it is betting.
        The only thing I can think of is the top two pair above 10, and nothing completed
        on other board, and I am SEMI-BLUFFING.
        """
        guy_to_right_bet_size = 0
        pot_size = 4.2
        total_pot_including_bets = 4.2
        my_position = 5
        num_list = [14, 11, 9, 6, 5, 2]
        suit_list = ['D', 'd', 'S', 'S', 'S', 'H']
        big_blind = 0.2

        flop1, flop2 = [[14,'C'], [11,'H'], [3, 'S']], [[9,'H'], [8,'D'], [2,'C']]
        extra_information = {}
        no_players_to_act_ahead_of_me = 6
        my_SPR = 22
        my_SPR_before_any_betting = 22
        has_it_been_three_bet = False
        player_plaques = {1:'blue', 2: 'blue', 3: 'blue', 4: 'blue', 5:None, 6: None}
        SPR_of_table = {1:15, 2: 9, 3: 9, 4: 13, 5:10, 6: 9.3}
        no_players_in_pot = 6
        SPR_of_table_not_including_me = {plyr: SPR_of_table[plyr] for plyr in SPR_of_table if plyr != my_position}
        am_i_in_position_to_bettor = False

        hand_ratings_board1_summary, hand_ratings_board2_summary, AMHOF = self.set_up_fill_flop_ratings(num_list, suit_list, flop1, flop2, my_position, extra_information)

        action_on_flop, check_raise_hand_condition = self.analyse_flop(guy_to_right_bet_size, pot_size, my_position, num_list, suit_list, big_blind,
                                                                       hand_ratings_board1_summary, hand_ratings_board2_summary, AMHOF,
                                                                       extra_information, no_players_to_act_ahead_of_me, my_SPR,
                                                                       my_SPR_before_any_betting, has_it_been_three_bet, player_plaques, SPR_of_table,
                                                                       no_players_in_pot, total_pot_including_bets, SPR_of_table_not_including_me,
                                                                       am_i_in_position_to_bettor)
        breakpoint()
        assert action_on_flop == 'CALL'
        assert check_raise_hand_condition

    # bot_run40
    # 26:06
    def test_bot_run_scenario3(self):
        """
        This is perfect scenario to make me aware of calling with weaker hands.
        Where I have underhouse, someone in position to me BET, and I am calling
        And I have basically othing on other flop, but other flop nothing completed.

        DOING:
        100% should FOLD. So I'm removing underhouse, and that play altogether.
        """
        guy_to_right_bet_size = 4.6
        pot_size = 6
        total_pot_including_bets = 10.6
        my_position = 4
        num_list = [12, 10, 9, 9, 5, 5]
        suit_list = ['D', 'S', 'C', 'D', 'H', 'D']
        big_blind = 0.2

        flop1, flop2 = [[12,'H'], [6,'S'], [3, 'C']], [[13,'C'], [13,'H'], [9,'S']]
        extra_information = {}
        no_players_to_act_ahead_of_me = 0
        my_SPR = 22
        my_SPR_before_any_betting = 22
        has_it_been_three_bet = False
        player_plaques = {1:'grey', 2: 'grey', 3: 'grey', 4: 'blue', 5:'orange', 6: 'grey'}
        SPR_of_table = {1:0, 2: 0, 3: 0, 4: 2, 5:4, 6: 0}
        no_players_in_pot = 2
        SPR_of_table_not_including_me = {plyr: SPR_of_table[plyr] for plyr in SPR_of_table if plyr != my_position}
        am_i_in_position_to_bettor = False

        hand_ratings_board1_summary, hand_ratings_board2_summary, AMHOF = self.set_up_fill_flop_ratings(num_list, suit_list, flop1, flop2, my_position, extra_information)

        action_on_flop, check_raise_hand_condition = self.analyse_flop(guy_to_right_bet_size, pot_size, my_position, num_list, suit_list, big_blind,
                                                                       hand_ratings_board1_summary, hand_ratings_board2_summary, AMHOF,
                                                                       extra_information, no_players_to_act_ahead_of_me, my_SPR,
                                                                       my_SPR_before_any_betting, has_it_been_three_bet, player_plaques, SPR_of_table,
                                                                       no_players_in_pot, total_pot_including_bets, SPR_of_table_not_including_me,
                                                                       am_i_in_position_to_bettor)
        breakpoint()
        assert action_on_flop == 'CALL'
        assert check_raise_hand_condition

    # bot_run40
    # 37:50
    def test_bot_run_scenario4(self):
        """
        I have nut straight on one flop, and not much on other,
        but there isn't much to have on other, it is 7 3 2 rainbow.

        Someone bet and one call, and I fold, I think I should call once.

        Yepp, on the other board, if it is one toned, I will call once and see what happens on turn.
        Opp might slow down if nothing changes on board where I have nut straight, and they don't.

        Ahh importantly the straight should be closed - if it is open you are inviting trouble.

        ADDING:
        N.B. In this scenario it is Q J 9 ; need to add CAVEAT to closed!
        If three cards are close to AKQJ10, I think the lowest closed is
        exactly 9 J Q; because there is no higher straight if someone has A K.

        But 8 10 J, if someone has Q K, there is a highest straight draw.
        """
        guy_to_right_bet_size = 5
        pot_size = 5
        total_pot_including_bets = 15
        my_position = 2
        num_list = [13, 10, 8, 4, 3, 2]
        suit_list = ['S', 'S', 'H', 'D', 'C', 'S']
        big_blind = 0.2

        flop1, flop2 = [[7,'H'], [3,'S'], [2, 'D']], [[12,'S'], [11,'D'], [9,'D']]
        extra_information = {}
        no_players_to_act_ahead_of_me = 1
        my_SPR = 22
        my_SPR_before_any_betting = 22
        has_it_been_three_bet = False
        player_plaques = {1:'green', 2: None, 3: 'blue', 4: 'orange', 5:'grey', 6: 'grey'}
        SPR_of_table = {1:20, 2: 22, 3: 10, 4: 20, 5:0, 6: 0}
        no_players_in_pot = 4
        SPR_of_table_not_including_me = {plyr: SPR_of_table[plyr] for plyr in SPR_of_table if plyr != my_position}
        am_i_in_position_to_bettor = False

        hand_ratings_board1_summary, hand_ratings_board2_summary, AMHOF = self.set_up_fill_flop_ratings(num_list, suit_list, flop1, flop2, my_position, extra_information)

        action_on_flop, check_raise_hand_condition = self.analyse_flop(guy_to_right_bet_size, pot_size, my_position, num_list, suit_list, big_blind,
                                                                       hand_ratings_board1_summary, hand_ratings_board2_summary, AMHOF,
                                                                       extra_information, no_players_to_act_ahead_of_me, my_SPR,
                                                                       my_SPR_before_any_betting, has_it_been_three_bet, player_plaques, SPR_of_table,
                                                                       no_players_in_pot, total_pot_including_bets, SPR_of_table_not_including_me,
                                                                       am_i_in_position_to_bettor)
        breakpoint()
        assert action_on_flop == 'CALL'
        assert check_raise_hand_condition

    # bot_run40
    # 40:07
    def test_bot_run_scenario5(self):
        """

        """
        guy_to_right_bet_size = 10
        pot_size = 6
        total_pot_including_bets = 6
        my_position = 4
        num_list = [10, 9, 5, 3, 3, 2]
        suit_list = ['H', 'D', 'D', 'C', 'D', 'S']
        big_blind = 0.2

        flop1, flop2 = [[12,'C'], [11,'S'], [5, 'H']], [[9,'C'], [9,'H'], [2,'D']]
        extra_information = {}
        no_players_to_act_ahead_of_me = 2
        my_SPR = 17
        my_SPR_before_any_betting = 17
        has_it_been_three_bet = True
        player_plaques = {1:'blue', 2: 'blue', 3: 'blue', 4: None, 5:None, 6: None}
        SPR_of_table = {1:20, 2: 22, 3: 10, 4: 20, 5:0, 6: 20}
        no_players_in_pot = 6
        SPR_of_table_not_including_me = {plyr: SPR_of_table[plyr] for plyr in SPR_of_table if plyr != my_position}
        am_i_in_position_to_bettor = False

        hand_ratings_board1_summary, hand_ratings_board2_summary, AMHOF = self.set_up_fill_flop_ratings(num_list, suit_list, flop1, flop2, my_position, extra_information)

        action_on_flop, check_raise_hand_condition = self.analyse_flop(guy_to_right_bet_size, pot_size, my_position, num_list, suit_list, big_blind,
                                                                       hand_ratings_board1_summary, hand_ratings_board2_summary, AMHOF,
                                                                       extra_information, no_players_to_act_ahead_of_me, my_SPR,
                                                                       my_SPR_before_any_betting, has_it_been_three_bet, player_plaques, SPR_of_table,
                                                                       no_players_in_pot, total_pot_including_bets, SPR_of_table_not_including_me,
                                                                       am_i_in_position_to_bettor)
        breakpoint()
        assert action_on_flop == 'CALL'
        assert check_raise_hand_condition

    # bot_run40
    # 53:19
    def test_bot_run_scenario6(self):
        """
        Last to act, nut straight one flop, nothing on other but other is not completed.
        SHOULD BET it wasn't betting in the vid, but it is with my currency code.
        """
        guy_to_right_bet_size = 0
        pot_size = 0.8
        total_pot_including_bets = 0.8
        my_position = 6
        num_list = [14, 14, 10, 8, 7, 2]
        suit_list = ['H', 'D', 'D', 'S', 'H', 'S']
        big_blind = 0.2

        flop1, flop2 = [[11,'H'], [10,'S'], [5, 'D']], [[9,'C'], [7,'C'], [6,'H']]
        extra_information = {}
        no_players_to_act_ahead_of_me = 0
        my_SPR = 100
        my_SPR_before_any_betting = 100
        has_it_been_three_bet = False
        player_plaques = {1:'blue', 2: 'blue', 3: 'blue', 4: None, 5:'grey', 6: 'grey'}
        SPR_of_table = {1:20, 2: 22, 3: 10, 4: 20, 5:0, 6: 0}
        no_players_in_pot = 4
        SPR_of_table_not_including_me = {plyr: SPR_of_table[plyr] for plyr in SPR_of_table if plyr != my_position}
        am_i_in_position_to_bettor = False

        hand_ratings_board1_summary, hand_ratings_board2_summary, AMHOF = self.set_up_fill_flop_ratings(num_list, suit_list, flop1, flop2, my_position, extra_information)

        action_on_flop, check_raise_hand_condition = self.analyse_flop(guy_to_right_bet_size, pot_size, my_position, num_list, suit_list, big_blind,
                                                                       hand_ratings_board1_summary, hand_ratings_board2_summary, AMHOF,
                                                                       extra_information, no_players_to_act_ahead_of_me, my_SPR,
                                                                       my_SPR_before_any_betting, has_it_been_three_bet, player_plaques, SPR_of_table,
                                                                       no_players_in_pot, total_pot_including_bets, SPR_of_table_not_including_me,
                                                                       am_i_in_position_to_bettor)
        breakpoint()
        assert action_on_flop == 'BET'
        assert not check_raise_hand_condition