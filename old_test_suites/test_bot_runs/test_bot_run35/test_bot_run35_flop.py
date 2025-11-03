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
                     no_players_in_pot, total_pot_including_bets, am_i_in_position_to_bettor):
        AFD = AnalyseFlopDecision(guy_to_right_bet_size, pot_size, my_position, num_list, suit_list, big_blind)
        action_on_flop, check_raise_hand_condition = AFD.analyse_action_on_flop(hand_ratings_board1_summary, hand_ratings_board2_summary,
                                                                                AMHOF, guy_to_right_bet_size, no_players_to_act_ahead_of_me,
                                                                                my_SPR, my_SPR_before_any_betting, extra_information,
                                                                                has_it_been_three_bet, SPR_of_table, my_position, player_plaques,
                                                                                no_players_in_pot, pot_size, total_pot_including_bets, am_i_in_position_to_bettor)

        return action_on_flop, check_raise_hand_condition


class TestScenarios(TestFlopScenarios):

    # 00:00
    # bot_run35- scenario1
    def test_bot_run_scenario1(self):
        """
        I had nut house one flop and other flop straight was completed.
        Checked to me I am on the button and I didn't bet.
        """
        guy_to_right_bet_size = 0
        pot_size = 2.5
        total_pot_including_bets = 2.4
        my_position = 6
        num_list = [14, 13, 11, 10, 7, 3]
        suit_list = ['D', 'S', 'D', 'C', 'H', 'S']
        big_blind = 0.6

        flop1, flop2 = [[8,'H'], [7,'S'], [5,'H']], [[11,'C'], [11,'S'], [3,'D']]
        extra_information = dict()
        no_players_to_act_ahead_of_me = 0
        my_SPR = 50
        my_SPR_before_any_betting = 50
        has_it_been_three_bet = False
        player_plaques = {1:'blue', 2: None, 3:None, 4:'blue', 5:'blue', 6: None}
        SPR_of_table = {1:20, 2: 0, 3: 0, 4: 20, 5:20, 6: 50}
        no_players_in_pot = 4
        am_i_in_position_to_bettor = False

        hand_ratings_board1_summary, hand_ratings_board2_summary, AMHOF = self.set_up_fill_flop_ratings(num_list, suit_list, flop1, flop2, my_position, extra_information)

        action_on_flop, check_raise_hand_condition = self.analyse_flop(guy_to_right_bet_size, pot_size, my_position, num_list, suit_list, big_blind,
                                                                       hand_ratings_board1_summary, hand_ratings_board2_summary, AMHOF,
                                                                       extra_information, no_players_to_act_ahead_of_me, my_SPR,
                                                                       my_SPR_before_any_betting, has_it_been_three_bet, player_plaques,SPR_of_table,
                                                                       no_players_in_pot, total_pot_including_bets, am_i_in_position_to_bettor)
        breakpoint()
        assert action_on_flop == 'BET'
        assert not check_raise_hand_condition

    # 28:04
    # bot_run35- scenario2
    def test_bot_run_scenario2(self):
        """
        Main thing here is that i had nut wrap on a rainbow flop2.
        Other flop is DRY, and I have top pair.

        I think it is worth ranking top pair on DRY board as made_hand_but_pot_dom.
        Because odds are other ppl missed the board completely.

        Or rather I prefer to NOT rate it, add a special case for it?
        Yeah let's do that for now.
        I think if I want to rate it I want two pair on a dry board, that is much better.

        Decided to add as special case.

        So if I have top pair on dry flop and any monster_draw, if checked to me IP -> BET.
        I don't really want to continue if someone bet, but maybe.Can add later.
        Because the one pair although decent on dry board I don't want to contend for a pot
        or continue to next street - supposed to be a one and done type deal here.
        """
        guy_to_right_bet_size = 10
        pot_size = 3.6
        total_pot_including_bets = 3.6
        my_position = 5
        num_list = [13, 12, 9, 6, 5, 4]
        suit_list = ['D', 'H', 'S', 'C', 'C', 'C']
        big_blind = 0.6

        flop1, flop2 = [[12, 'C'], [8,'H'], [2,'S']], [[8,'D'], [3,'S'], [2,'H']]
        extra_information = {}
        no_players_to_act_ahead_of_me = 1
        my_SPR = 16
        my_SPR_before_any_betting = 16
        has_it_been_three_bet = False
        player_plaques = {1:'blue', 2: 'blue', 3:'blue', 4:'blue', 5:None, 6: None}
        SPR_of_table = {1:20, 2: 20, 3: 20, 4: 20, 5:20, 6: 50}
        no_players_in_pot = 6
        am_i_in_position_to_bettor = False

        hand_ratings_board1_summary, hand_ratings_board2_summary, AMHOF = self.set_up_fill_flop_ratings(num_list, suit_list, flop1, flop2, my_position, extra_information)

        action_on_flop, check_raise_hand_condition = self.analyse_flop(guy_to_right_bet_size, pot_size, my_position, num_list, suit_list, big_blind,
                                                                       hand_ratings_board1_summary, hand_ratings_board2_summary, AMHOF,
                                                                       extra_information, no_players_to_act_ahead_of_me, my_SPR,
                                                                       my_SPR_before_any_betting, has_it_been_three_bet, player_plaques,SPR_of_table,
                                                                       no_players_in_pot, total_pot_including_bets, am_i_in_position_to_bettor)
        breakpoint()
        assert action_on_flop == 'BET'
        assert not check_raise_hand_condition

    # 29:18
    # bot_run35- scenario3 nut flush draw one flop other flop not completed
    def test_bot_run_scenario3(self):
        """
        If I am drawing to the nuts, and IP, and there was a bet and many calls, it is worth calling.
        Because if I hit the nuts on turn, it is easy game.

        In this case it is nut flush draw.

        ADDING: if I am IP, and a bet and a call behind me.
        I have nut flush draw one flop, and other flop not completed.
        I will call.
        If SPR of myself and highest_of_other is >= 9.
        """
        guy_to_right_bet_size = 3.6
        pot_size = 3.6
        total_pot_including_bets = 14.4
        my_position = 2
        num_list = [14, 14, 10, 7, 4, 3]
        suit_list = ['C', 'D', 'D', 'D', 'H', 'C']
        big_blind = 0.6

        flop1, flop2 = [[11, 'S'], [8,'D'], [6,'S']], [[7,'C'], [6,'D'], [5,'C']]
        extra_information = {}
        no_players_to_act_ahead_of_me = 1
        my_SPR = 16
        my_SPR_before_any_betting = 16
        has_it_been_three_bet = False
        player_plaques = {1:'green', 2: 'blue', 3:'blue', 4:'orange', 5:'green', 6: 'grey'}
        SPR_of_table = {1:20, 2: 20, 3: 20, 4: 20, 5:20, 6: 0}
        no_players_in_pot = 5
        am_i_in_position_to_bettor = False

        hand_ratings_board1_summary, hand_ratings_board2_summary, AMHOF = self.set_up_fill_flop_ratings(num_list, suit_list, flop1, flop2, my_position, extra_information)

        action_on_flop, check_raise_hand_condition = self.analyse_flop(guy_to_right_bet_size, pot_size, my_position, num_list, suit_list, big_blind,
                                                                       hand_ratings_board1_summary, hand_ratings_board2_summary, AMHOF,
                                                                       extra_information, no_players_to_act_ahead_of_me, my_SPR,
                                                                       my_SPR_before_any_betting, has_it_been_three_bet, player_plaques,SPR_of_table,
                                                                       no_players_in_pot, total_pot_including_bets, am_i_in_position_to_bettor)
        breakpoint()
        assert action_on_flop == 'CALL'
        assert not check_raise_hand_condition

    # 8:37
    # bot_run35- scenario4 Top set one board but nothing on other and very weak on other, has been 3-bet
    def test_bot_run_scenario4(self):
        """
        I have top set in this case on a draw heavy board, and nothing much else on other flop.
        Other flop is two high cards ad one low rainbow and I have nothing on it -> FOLD.

        If I had top pair or over pair on other flop, then I could think about continuing,
        but I didn't. And the hand where I have top set on it draw heavy.

        I would definitely call a BET, but a three-bet I don't think is the right call for sure.

        Coding wise, I will code that if I have top set on two-toned board, and nothing on other,
        and it has been three-bet -> FOLD!!!

        IT FOLDS ACTUALLY!!!! - THE ISSUE IS THAT IT DID NOT DETECT THE 3-BET.


        (R) TODO: will need at adjust 3-betting, look at the plaques in this case when it is my turn.
        The guy who initially bet, then called the 3-bet has a green plaque now!!
        """
        guy_to_right_bet_size = 21.6
        pot_size = 3.6
        total_pot_including_bets = 54
        my_position = 3
        num_list = [14, 10, 7, 7, 7, 2]
        suit_list = ['C', 'H', 'S', 'H', 'D', 'H']
        big_blind = 0.6

        flop1, flop2 = [[7, 'C'], [4,'D'], [2,'D']], [[13,'D'], [10,'S'], [3,'C']]
        extra_information = {}
        no_players_to_act_ahead_of_me = 1
        my_SPR = 5
        my_SPR_before_any_betting = 30
        has_it_been_three_bet = True
        player_plaques = {1:'green', 2: 'grey', 3:'green', 4:'green', 5:'grey', 6: 'orange'}
        SPR_of_table = {1:50, 2: 0, 3: 30, 4: 1.5, 5:0, 6: 0.3}
        no_players_in_pot = 4
        am_i_in_position_to_bettor = False

        hand_ratings_board1_summary, hand_ratings_board2_summary, AMHOF = self.set_up_fill_flop_ratings(num_list, suit_list, flop1, flop2, my_position, extra_information)

        action_on_flop, check_raise_hand_condition = self.analyse_flop(guy_to_right_bet_size, pot_size, my_position, num_list, suit_list, big_blind,
                                                                       hand_ratings_board1_summary, hand_ratings_board2_summary, AMHOF,
                                                                       extra_information, no_players_to_act_ahead_of_me, my_SPR,
                                                                       my_SPR_before_any_betting, has_it_been_three_bet, player_plaques,SPR_of_table,
                                                                       no_players_in_pot, total_pot_including_bets, am_i_in_position_to_bettor)
        breakpoint()
        assert action_on_flop == 'CALL'
        assert not check_raise_hand_condition
