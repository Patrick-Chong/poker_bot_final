from analyse_my_hand_on_flop_turn_river.fill_my_hand_on_flop import FillHandOnFlop
from analyse_my_hand_on_flop_turn_river.fill_my_hand_on_turn import FillMyHandOnTurn
from analyse_my_hand_on_flop_turn_river.analyse_my_hand_on_turn import AnalyseTurnDecision

class TestTurnScenarios:

    def set_up_fill_turn_ratings(self, num_list, suit_list, turn1, turn2, extra_information):
        AMHOT = FillMyHandOnTurn(num_list, suit_list, turn1, turn2, extra_information)
        my_hand_rating_made_on_board1, my_hand_rating_made_on_board2, \
        my_hand_rating_draw_on_board1, my_hand_rating_draw_on_board2,\
        hand_ratings_board1_summary, hand_ratings_board2_summary = AMHOT.my_hand_ratings_on_both_turns()
        return hand_ratings_board1_summary, hand_ratings_board2_summary, AMHOT

    def analyse_turn(self, guy_to_right_bet_size, pot_size, my_position, num_list, suit_list, big_blind,
                     hand_ratings_turn1_summary, hand_ratings_turn2_summary, AMHOT,
                     extra_information, no_players_to_act_ahead_of_me, my_SPR,
                     my_SPR_before_any_betting, has_it_been_three_bet, player_plaques, SPR_of_table,
                     no_players_in_pot, total_pot_including_bets, am_i_in_position_to_bettor, AMHOF, SPR_of_table_not_including_me):

        ATD = AnalyseTurnDecision(guy_to_right_bet_size,pot_size, my_position, num_list, suit_list, big_blind)
        action_on_turn, check_raise_hand_condition = ATD.analyse_action_on_turn(hand_ratings_turn1_summary, hand_ratings_turn2_summary, extra_information,
                                                                                AMHOF, AMHOT, my_SPR, my_SPR_before_any_betting, no_players_to_act_ahead_of_me,
                                                                                guy_to_right_bet_size, has_it_been_three_bet, no_players_in_pot, am_i_in_position_to_bettor,
                                                                                SPR_of_table_not_including_me)

        return action_on_turn, check_raise_hand_condition

class TestScenarios(TestTurnScenarios):

    # bot_run40_scenario1
    def test_bot_run_scenario1(self):
        """
        There is a low closed straight completed on flop.

        And other board one toned and I have top set on flop. Or two toned and I have flush draw.

        Checked on turn, and nothing changed on either flops;
        I still have top set, and on other board closed straight still there.

        SHOULD BET, and fold to any raise - it is a one and done type deal.

        On second thought, too convoluted to write out toned stuff on turn.

        Instead, if board is rainbow or flush draw on board but i have the flush draw on the board
        where I have top set -> BET
        """
        guy_to_right_bet_size = 0
        pot_size = 4.2
        total_pot_including_bets = 4.2
        my_position = 3
        num_list = [13, 13, 11, 10, 9, 3]
        suit_list = ['H', 'C', 'H', 'C', 'H', 'S']
        big_blind = 0.2

        turn1, turn2 = [[13,'D'], [11,'C'], [4,'H'], [3, 'C']], [[12,'C'], [6,'H'], [4, 'D'], [2,'D']]
        extra_information = {'checked_on_flop':True}
        no_players_to_act_ahead_of_me = 3
        my_SPR = 9
        my_SPR_before_any_betting = 9
        has_it_been_three_bet = False
        player_plaques = {1:'blue', 2: 'blue', 3: None, 4: None, 5:None, 6: None}
        SPR_of_table = {1:27, 2: 3, 3:9, 4: 7, 5:10, 6: 16}
        no_players_in_pot = 6
        am_i_in_position_to_bettor = False
        SPR_of_table_not_including_me = {plyr: SPR_of_table[plyr] for plyr in SPR_of_table if plyr != my_position}

        # AMHOF is added just as a filler so things don't break downstream
        AMHOF = FillHandOnFlop(num_list, suit_list, [[13,'D'], [4,'H'], [3, 'C']], [[6,'H'], [4, 'D'], [2,'D']], my_position, extra_information)

        hand_ratings_board1_summary, hand_ratings_board2_summary, AMHOT = self.set_up_fill_turn_ratings(num_list, suit_list, turn1, turn2, extra_information)

        action_on_turn, check_raise_hand_condition = self.analyse_turn(guy_to_right_bet_size, pot_size, my_position, num_list, suit_list, big_blind,
                                                                       hand_ratings_board1_summary, hand_ratings_board2_summary, AMHOT,
                                                                       extra_information, no_players_to_act_ahead_of_me, my_SPR,
                                                                       my_SPR_before_any_betting, has_it_been_three_bet, player_plaques,SPR_of_table,
                                                                       no_players_in_pot, total_pot_including_bets, am_i_in_position_to_bettor, AMHOF,
                                                                       SPR_of_table_not_including_me)
        breakpoint()
        assert action_on_turn == 'BET'
        assert not check_raise_hand_condition

    # bot_run40_scenario2
    def test_bot_run_scenario2(self):
        """
        I folded on the flop to a tiny bet but in the current state I would have called.

        Then on turn I expect a check raise, or a BET.

        Yes, it is indeed check raising!
        """
        guy_to_right_bet_size = 0
        pot_size = 2.45
        total_pot_including_bets = 2.45
        my_position = 1
        num_list = [11, 8, 6, 5, 4, 3]
        suit_list = ['D', 'S', 'S', 'C', 'H', 'S']
        big_blind = 0.2

        turn1, turn2 = [[13,'S'], [7,'S'], [5,'D'], [3, 'H']], [[11,'C'], [10,'S'], [4, 'C'], [3,'D']]
        extra_information = {'checked_on_flop':True}
        no_players_to_act_ahead_of_me = 3
        my_SPR = 50
        my_SPR_before_any_betting = 50
        has_it_been_three_bet = False
        player_plaques = {1:None, 2: None, 3: None, 4: None, 5:None, 6: None}
        SPR_of_table = {1:27, 2: 0, 3:9, 4: 7, 5:0, 6: 16}
        no_players_in_pot = 4
        am_i_in_position_to_bettor = False
        SPR_of_table_not_including_me = {plyr: SPR_of_table[plyr] for plyr in SPR_of_table if plyr != my_position}

        # AMHOF is added just as a filler so things don't break downstream
        AMHOF = FillHandOnFlop(num_list, suit_list, [[13,'S'], [7,'S'], [5,'D']], [[10,'S'], [4, 'C'], [3,'D']], my_position, extra_information)

        hand_ratings_board1_summary, hand_ratings_board2_summary, AMHOT = self.set_up_fill_turn_ratings(num_list, suit_list, turn1, turn2)

        action_on_turn, check_raise_hand_condition = self.analyse_turn(guy_to_right_bet_size, pot_size, my_position, num_list, suit_list, big_blind,
                                                                       hand_ratings_board1_summary, hand_ratings_board2_summary, AMHOT,
                                                                       extra_information, no_players_to_act_ahead_of_me, my_SPR,
                                                                       my_SPR_before_any_betting, has_it_been_three_bet, player_plaques,SPR_of_table,
                                                                       no_players_in_pot, total_pot_including_bets, am_i_in_position_to_bettor, AMHOF,
                                                                       SPR_of_table_not_including_me)
        breakpoint()
        assert action_on_turn == 'BET'
        assert not check_raise_hand_condition

    # bot_run40_scenario3  17:49
    def test_bot_run_scenario3(self):
        """
        Weird one this one - it is checking on the turn, whcih I don't hate.

        But in other scenarios similar to this I would not like it;
        it is checking because it is rating nothing on other board,
        where I have open-ended straight draw, which tbf is not great
        on turn. But this hasn't changed since flop and no one bet
        the flop.

        ADDING:
        weaker_draw combi that if I have straight draw and two pair with top pair, on a board where straight completed.

        N.B. For the two pair with top pair I had to create another function since the existing one nullifies
        board pair, flush complete, straight complete, and I use it in ratings with the assumption that nothing
        is completed on the board - so DO NOT change it.
        """
        guy_to_right_bet_size = 0
        pot_size = 2.5
        total_pot_including_bets = 2.5
        my_position = 2
        num_list = [14, 13, 10, 8, 7, 2]
        suit_list = ['C', 'C', 'H', 'S', 'C', 'D']
        big_blind = 0.2

        turn1, turn2 = [[12, 'D'], [11, 'S'], [10, 'S'], [3, 'D']], [[10, 'D'], [6, 'H'], [5, 'C'], [2, 'H']]
        extra_information = {'checked_on_flop': True}
        no_players_to_act_ahead_of_me = 3
        my_SPR = 50
        my_SPR_before_any_betting = 50
        has_it_been_three_bet = False
        player_plaques = {1: 'blue', 2: None, 3: None, 4: None, 5: None, 6: None}
        SPR_of_table = {1: 27, 2: 20, 3: 9, 4: 7, 5: 0, 6: 16}
        no_players_in_pot = 5
        am_i_in_position_to_bettor = False
        SPR_of_table_not_including_me = {plyr: SPR_of_table[plyr] for plyr in SPR_of_table if plyr != my_position}

        # AMHOF is added just as a filler so things don't break downstream
        AMHOF = FillHandOnFlop(num_list, suit_list, [[11, 'S'], [10, 'S'], [3, 'D']], [[6, 'H'], [5, 'C'], [2, 'H']],
                               my_position, extra_information)

        hand_ratings_board1_summary, hand_ratings_board2_summary, AMHOT = self.set_up_fill_turn_ratings(num_list,
                                                                                                        suit_list,
                                                                                                        turn1, turn2,
                                                                                                        extra_information)

        action_on_turn, check_raise_hand_condition = self.analyse_turn(guy_to_right_bet_size, pot_size, my_position,
                                                                       num_list, suit_list, big_blind,
                                                                       hand_ratings_board1_summary,
                                                                       hand_ratings_board2_summary, AMHOT,
                                                                       extra_information, no_players_to_act_ahead_of_me,
                                                                       my_SPR,
                                                                       my_SPR_before_any_betting, has_it_been_three_bet,
                                                                       player_plaques, SPR_of_table,
                                                                       no_players_in_pot, total_pot_including_bets,
                                                                       am_i_in_position_to_bettor, AMHOF,
                                                                       SPR_of_table_not_including_me)
        breakpoint()
        assert action_on_turn == 'BET'
        assert not check_raise_hand_condition

    # bot_run40_scenario4  33:49
    def test_bot_run_scenario4(self):
        """
        This is a classic example of my bot going quite wrong, or I'm missing something big.

        I was aggressor on flop, nuts changed on turn, SPR of opp is like 0.02.
        And I am check folding with lots of equity on turn.

        ADDING:
        1) If I was aggressor on flop, and SPR <= 0.5 between me or opp -> BET and get it in.
        If anything rated or BOARD NOT PAIRED.

        2) Second nut flush, and two inside straight draws to the nuts.
        Should at least rate this weaker_draw
        """
        guy_to_right_bet_size = 10
        pot_size = 48.6
        total_pot_including_bets = 48.6
        my_position = 1
        num_list = [13, 13, 11, 10, 9, 5]
        suit_list = ['S', 'H', 'H', 'D', 'S', 'H']
        big_blind = 0.2

        turn1, turn2 = [[14, 'H'], [11, 'S'], [7, 'C'], [2, 'S']], [[13, 'D'], [7, 'S'], [6, 'D'], [5, 'S']]
        extra_information = {'i_bet_on_flop': True}
        no_players_to_act_ahead_of_me = 1
        my_SPR = 1.8
        my_SPR_before_any_betting = 1.8
        has_it_been_three_bet = False
        player_plaques = {1: None, 2: None, 3: 'grey', 4: 'grey', 5: 'grey', 6: 'grey'}
        SPR_of_table = {1: 1.8, 2: 0.02, 3: 0, 4: 0, 5: 0, 6: 0}
        no_players_in_pot = 2
        am_i_in_position_to_bettor = False
        SPR_of_table_not_including_me = {plyr: SPR_of_table[plyr] for plyr in SPR_of_table if plyr != my_position}

        # AMHOF is added just as a filler so things don't break downstream
        AMHOF = FillHandOnFlop(num_list, suit_list, [[14, 'H'], [11, 'S'], [7, 'C']], [[13, 'D'], [6, 'D'], [5, 'S']],
                               my_position, extra_information)

        hand_ratings_board1_summary, hand_ratings_board2_summary, AMHOT = self.set_up_fill_turn_ratings(num_list,
                                                                                                        suit_list,
                                                                                                        turn1, turn2,
                                                                                                        extra_information)

        action_on_turn, check_raise_hand_condition = self.analyse_turn(guy_to_right_bet_size, pot_size, my_position,
                                                                       num_list, suit_list, big_blind,
                                                                       hand_ratings_board1_summary,
                                                                       hand_ratings_board2_summary, AMHOT,
                                                                       extra_information, no_players_to_act_ahead_of_me,
                                                                       my_SPR,
                                                                       my_SPR_before_any_betting, has_it_been_three_bet,
                                                                       player_plaques, SPR_of_table,
                                                                       no_players_in_pot, total_pot_including_bets,
                                                                       am_i_in_position_to_bettor, AMHOF,
                                                                       SPR_of_table_not_including_me)
        breakpoint()
        assert action_on_turn == 'BET'
        assert not check_raise_hand_condition

    # bot_run40_scenario5 49:46
    def test_bot_run_scenario5(self):
        """
        """
        guy_to_right_bet_size = 10
        pot_size = 48.6
        total_pot_including_bets = 48.6
        my_position = 1
        num_list = [13, 13, 11, 10, 9, 5]
        suit_list = ['S', 'H', 'H', 'D', 'S', 'H']
        big_blind = 0.2

        turn1, turn2 = [[14, 'H'], [11, 'S'], [7, 'C'], [2, 'S']], [[13, 'D'], [7, 'S'], [6, 'D'], [5, 'S']]
        extra_information = {'i_bet_on_flop': True}
        no_players_to_act_ahead_of_me = 1
        my_SPR = 1.8
        my_SPR_before_any_betting = 1.8
        has_it_been_three_bet = False
        player_plaques = {1: None, 2: None, 3: 'grey', 4: 'grey', 5: 'grey', 6: 'grey'}
        SPR_of_table = {1: 1.8, 2: 0.02, 3: 0, 4: 0, 5: 0, 6: 0}
        no_players_in_pot = 2
        am_i_in_position_to_bettor = False
        SPR_of_table_not_including_me = {plyr: SPR_of_table[plyr] for plyr in SPR_of_table if plyr != my_position}

        # AMHOF is added just as a filler so things don't break downstream
        AMHOF = FillHandOnFlop(num_list, suit_list, [[14, 'H'], [11, 'S'], [7, 'C']], [[13, 'D'], [6, 'D'], [5, 'S']],
                               my_position, extra_information)

        hand_ratings_board1_summary, hand_ratings_board2_summary, AMHOT = self.set_up_fill_turn_ratings(num_list,
                                                                                                        suit_list,
                                                                                                        turn1, turn2,
                                                                                                        extra_information)

        action_on_turn, check_raise_hand_condition = self.analyse_turn(guy_to_right_bet_size, pot_size, my_position,
                                                                       num_list, suit_list, big_blind,
                                                                       hand_ratings_board1_summary,
                                                                       hand_ratings_board2_summary, AMHOT,
                                                                       extra_information, no_players_to_act_ahead_of_me,
                                                                       my_SPR,
                                                                       my_SPR_before_any_betting, has_it_been_three_bet,
                                                                       player_plaques, SPR_of_table,
                                                                       no_players_in_pot, total_pot_including_bets,
                                                                       am_i_in_position_to_bettor, AMHOF,
                                                                       SPR_of_table_not_including_me)
        breakpoint()
        assert action_on_turn == 'BET'
        assert not check_raise_hand_condition

    # bot_run40_scenario6 49:55
    def test_bot_run_scenario6(self):
        """
        SPR in this scenario is low, but even if it wasn't I would definitely want
        to continue betting if I was aggressor on flop, but even if I wasn't
        my hand is too strong not to BET./ raise and get it in.

        If I increase the SPR and get someone to BET I am just calling, but I'd want to get this in for SURE!

        ADDING:
        - adding scenario to nut straight.
        If I have nut straight with some redraw second/nut flush draw or any set
        And on other board I have something decent like top two pair or two pair with top pair WITH second/nut flush draw -> BET
        (N.B. TO consider later maybe; on other turn no straight was there on flop, so unlikely someone has it)
        """
        guy_to_right_bet_size = 10
        pot_size = 4.8
        total_pot_including_bets = 4.8
        my_position = 5
        num_list = [14, 13, 9, 8, 7, 7]
        suit_list = ['D', 'H', 'S', 'H', 'C', 'D']
        big_blind = 0.2

        turn1, turn2 = [[14, 'C'], [13, 'C'], [12, 'H'], [6, 'H']], [[11, 'C'], [7, 'H'], [6, 'S'], [5, 'S']]
        extra_information = {'i_bet_on_flop': True}
        no_players_to_act_ahead_of_me = 1
        my_SPR = 22
        my_SPR_before_any_betting = 22
        has_it_been_three_bet = False
        player_plaques = {1: 'grey', 2: 'grey', 3: 'blue', 4: 'grey', 5: None, 6: None}
        SPR_of_table = {1: 0, 2: 0, 3: 30, 4: 0, 5: 22, 6:2}
        no_players_in_pot = 3
        am_i_in_position_to_bettor = False
        SPR_of_table_not_including_me = {plyr: SPR_of_table[plyr] for plyr in SPR_of_table if plyr != my_position}

        # AMHOF is added just as a filler so things don't break downstream
        AMHOF = FillHandOnFlop(num_list, suit_list, [[14, 'H'], [11, 'S'], [7, 'C']], [[13, 'D'], [6, 'D'], [5, 'S']],
                               my_position, extra_information)

        hand_ratings_board1_summary, hand_ratings_board2_summary, AMHOT = self.set_up_fill_turn_ratings(num_list,
                                                                                                        suit_list,
                                                                                                        turn1, turn2,
                                                                                                        extra_information)

        action_on_turn, check_raise_hand_condition = self.analyse_turn(guy_to_right_bet_size, pot_size, my_position,
                                                                       num_list, suit_list, big_blind,
                                                                       hand_ratings_board1_summary,
                                                                       hand_ratings_board2_summary, AMHOT,
                                                                       extra_information, no_players_to_act_ahead_of_me,
                                                                       my_SPR,
                                                                       my_SPR_before_any_betting, has_it_been_three_bet,
                                                                       player_plaques, SPR_of_table,
                                                                       no_players_in_pot, total_pot_including_bets,
                                                                       am_i_in_position_to_bettor, AMHOF,
                                                                       SPR_of_table_not_including_me)
        breakpoint()
        assert action_on_turn == 'BET'
        assert not check_raise_hand_condition