from poker_bot_final.analyse_my_hand_on_flop_turn_river.fill_my_hand_on_flop import FillHandOnFlop
from poker_bot_final.analyse_my_hand_on_flop_turn_river.analyse_my_hand_on_flop import AnalyseFlopDecision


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
                     no_players_in_pot, total_pot_including_bets):
        # I don't think any of the made or draw variables actually are used, so set them to empty dicts
        my_hand_rating_made_on_flop1, my_hand_rating_made_on_flop2 = {}, {}
        my_hand_rating_draw_on_flop1, my_hand_rating_draw_on_flop2 = {}, {}
        AFD = AnalyseFlopDecision(guy_to_right_bet_size, pot_size, my_position, num_list, suit_list, big_blind)
        action_on_flop, check_raise_hand_condition = AFD.analyse_action_on_flop(my_hand_rating_made_on_flop1, my_hand_rating_made_on_flop2,
                                                                                my_hand_rating_draw_on_flop1, my_hand_rating_draw_on_flop2,
                                                                                hand_ratings_board1_summary, hand_ratings_board2_summary,
                                                                                AMHOF, guy_to_right_bet_size, no_players_to_act_ahead_of_me,
                                                                                my_SPR, my_SPR_before_any_betting, extra_information,
                                                                                has_it_been_three_bet, SPR_of_table, my_position, player_plaques,
                                                                                no_players_in_pot, pot_size, total_pot_including_bets)

        return action_on_flop, check_raise_hand_condition


class TestScenarios(TestFlopScenarios):

    # 5:36 -> 6:36
    # bot_run12 - monster_draw_SPR_greater_than_four_facing_bet
    def test_bot_run_scenario1(self):
        """
        If I have nut flush draw inside straight draw:
        1) worth calling if bet is small relative to stack sizes
        2) if anything strong rated on other board, get it in
        3) if weak draw or ANYTHING on other board continue, if not 3-bet
        (might be covered in (1) above)

        I think main thing here is that the bet isn't massive, or it wasn't 3-bet I should
        call at least with the nutted draw!

        May need to add inside straight draw? has come yup more than once.
        ADDING: flopped_nut_flush_draw_inside_straight_draw_flop1 to MONSTER DRAW

        Also, I have overpair in this case, worth a consideration too?

        I THINK MAIN THING IN THIS CASE is if bet is small enough, if you have MONSTER DRAW
        on one hand, it is worth a call.
        What is the limit, I suppose you want to have a full bet on the next street for implied odds.
        So let's say SPR_before_betting >=4
        """
        guy_to_right_bet_size = 0
        pot_size = 4.5
        total_pot_including_bets = 4.5
        my_position = 5
        num_list = [14, 12, 9, 7, 3, 2]
        suit_list = ['H', 'H', 'C', 'C', 'D', 'C']
        big_blind = 0.6

        flop1, flop2 = [[6,'S'], [5,'S'], [4,'H']], [[12,'D'], [5,'H'], [2,'H']]
        extra_information = {}
        no_players_to_act_ahead_of_me = 1
        my_SPR = 24
        my_SPR_before_any_betting = 24
        has_it_been_three_bet = False
        player_plaques = {1:'grey', 2: None, 3: 'grey', 4:None, 5:None, 6: None}
        SPR_of_table = {1:0, 2: 0, 3: 0, 4: 0, 5:24, 6: 2.3}
        no_players_in_pot = 2

        hand_ratings_board1_summary, hand_ratings_board2_summary, AMHOF = self.set_up_fill_flop_ratings(num_list, suit_list, flop1, flop2, my_position, extra_information)

        action_on_flop, check_raise_hand_condition = self.analyse_flop(guy_to_right_bet_size, pot_size, my_position, num_list, suit_list, big_blind,
                                                                       hand_ratings_board1_summary, hand_ratings_board2_summary, AMHOF,
                                                                       extra_information, no_players_to_act_ahead_of_me, my_SPR,
                                                                       my_SPR_before_any_betting, has_it_been_three_bet, player_plaques,SPR_of_table,
                                                                       no_players_in_pot, total_pot_including_bets)
        assert action_on_flop == 'CALL'
        assert not check_raise_hand_condition

    # 5:36 -> 6:36
    # bot_run12 - scenario2_strong_draw_and_weak_draw_in_position_full_ring
    def test_bot_run_scenario2(self):
        """
        I am last to act (but I think I should do this second last to act too).
        I have second nut flush draw, nut straight draw one board.

        And other board I have some straight draw.
        Neither flops are completed.

        Checked to me.
        """
        guy_to_right_bet_size = 0
        pot_size = 7.5
        total_pot_including_bets = 7.5
        my_position = 6
        num_list = [13, 11, 9, 8, 3, 2]
        suit_list = ['D', 'D', 'C', 'D', 'D', 'S']
        big_blind = 0.6

        flop1, flop2 = [[12,'H'], [10,'D'], [5,'D']], [[11,'C'], [10,'C'], [2,'H']]
        extra_information = {}
        no_players_to_act_ahead_of_me = 0
        my_SPR = 13
        my_SPR_before_any_betting = 13
        has_it_been_three_bet = False
        player_plaques = {1:None, 2: None, 3: None, 4:None, 5:None, 6: None}
        SPR_of_table = {1:0, 2: 10, 3: 8, 4: 3, 5:5, 6: 13}
        no_players_in_pot = 5

        hand_ratings_board1_summary, hand_ratings_board2_summary, AMHOF = self.set_up_fill_flop_ratings(num_list, suit_list, flop1, flop2, my_position, extra_information)

        action_on_flop, check_raise_hand_condition = self.analyse_flop(guy_to_right_bet_size, pot_size, my_position, num_list, suit_list, big_blind,
                                                                       hand_ratings_board1_summary, hand_ratings_board2_summary, AMHOF,
                                                                       extra_information, no_players_to_act_ahead_of_me, my_SPR,
                                                                       my_SPR_before_any_betting, has_it_been_three_bet, player_plaques,SPR_of_table,
                                                                       no_players_in_pot, total_pot_including_bets)
        assert action_on_flop == 'BET'
        assert not check_raise_hand_condition

    # 17:27
    # bot_run12 - scenario3_top_set_on_straight_made_board_SPR_greater_than_four_last_to_act_facing_bet
    def test_bot_run_scenario3(self):
        """
        Being last or second last to act is powerful, especially if you have nutted draws.
        Because when you get there you are likely to free-roll others.
        ESPECIALLY if you have anything on other flop

        N.B. I NEED TO HAVE SOMETHING ON OTHER BOARD, EVEN IF INSIGNIFICANT, BUT NED TO HAVE SOMETHING, OTHERWISE
        NOT WORTH CALLING.
        OR IF OTHER BOARD NOT COMPLETE ALSO OK.
        """
        guy_to_right_bet_size = 6.3
        pot_size = 18
        total_pot_including_bets = 30.6
        my_position = 6
        num_list = [10, 8, 6, 6, 5, 2]
        suit_list = ['S', 'H', 'H', 'C', 'S', 'D']
        big_blind = 0.6

        flop1, flop2 = [[14, 'D'], [11, 'H'], [7, 'H']], [[6, 'S'], [5, 'D'], [4, 'D']]
        extra_information = {}
        no_players_to_act_ahead_of_me = 0
        my_SPR = 3.4
        my_SPR_before_any_betting = 9.7
        has_it_been_three_bet = False
        player_plaques = {1: 'blue', 2: 'blue', 3: 'blue', 4: 'orange', 5: 'green', 6: None}
        SPR_of_table = {1: 6, 2: 10, 3: 2, 4: 10, 5: 1.5, 6: 9.7}
        no_players_in_pot = 6

        hand_ratings_board1_summary, hand_ratings_board2_summary, AMHOF = self.set_up_fill_flop_ratings(num_list,
                                                                                                        suit_list,
                                                                                                        flop1,
                                                                                                        flop2,
                                                                                                        my_position,
                                                                                                        extra_information)

        action_on_flop, check_raise_hand_condition = self.analyse_flop(guy_to_right_bet_size, pot_size, my_position,
                                                                       num_list, suit_list, big_blind,
                                                                       hand_ratings_board1_summary,
                                                                       hand_ratings_board2_summary, AMHOF,
                                                                       extra_information,
                                                                       no_players_to_act_ahead_of_me, my_SPR,
                                                                       my_SPR_before_any_betting,
                                                                       has_it_been_three_bet, player_plaques,
                                                                       SPR_of_table,
                                                                       no_players_in_pot, total_pot_including_bets)

        assert action_on_flop == 'CALL'
        assert not check_raise_hand_condition

    # 21:10
    # bot_run12 - scenario4_trips_under_card_paired_with_three_or_more_overcards_nothing_complete_ob
    def test_bot_run_scenario4(self):
        """
        In this case I have trips with 3 overs, under card is paired so need to be careful.
        I think it's ok to bet.
        If raised, then fold.
        Betting to see where I am, and likely everyone also missed.

        Or the guy with the other trips is scared and fill fold; as I am repping a house.

        ALSO ADDING: flopped_pair_of_aces_one_toned_or_dry_flop1; to something_weak
        I think pair of aces is quite strong on dry or one-toned board; likely to hit two pair, which will be good
        a lot of the time.
        """
        guy_to_right_bet_size = 0
        pot_size = 12.6
        total_pot_including_bets = 12.6
        my_position = 1
        num_list = [14, 13, 13, 11, 5, 4]
        suit_list = ['C', 'S', 'C', 'D', 'H', 'S']
        big_blind = 0.6

        flop1, flop2 = [[10, 'S'], [5, 'S'], [5, 'D']], [[14, 'D'], [8, 'C'], [6, 'S']]
        extra_information = {}
        no_players_to_act_ahead_of_me = 5
        my_SPR = 9.8
        my_SPR_before_any_betting = 9.8
        has_it_been_three_bet = False
        player_plaques = {1: None, 2: None, 3: None, 4: None, 5: None, 6: None}
        SPR_of_table = {1: 6, 2: 10, 3: 2, 4: 10, 5: 1.5, 6: 9.7}
        no_players_in_pot = 6

        hand_ratings_board1_summary, hand_ratings_board2_summary, AMHOF = self.set_up_fill_flop_ratings(num_list,
                                                                                                        suit_list,
                                                                                                        flop1,
                                                                                                        flop2,
                                                                                                        my_position,
                                                                                                        extra_information)

        action_on_flop, check_raise_hand_condition = self.analyse_flop(guy_to_right_bet_size, pot_size, my_position,
                                                                       num_list, suit_list, big_blind,
                                                                       hand_ratings_board1_summary,
                                                                       hand_ratings_board2_summary, AMHOF,
                                                                       extra_information,
                                                                       no_players_to_act_ahead_of_me, my_SPR,
                                                                       my_SPR_before_any_betting,
                                                                       has_it_been_three_bet, player_plaques,
                                                                       SPR_of_table,
                                                                       no_players_in_pot, total_pot_including_bets)

        assert action_on_flop == 'BET'
        assert not check_raise_hand_condition

    # 22:35
    # bot_run12 - scenario5_strong_and_weak_draw_last_to_act_bet_but_not_three_bet
    def test_bot_run_scenario5(self):
        """
        I have a pretty strong draw, and am last to act.
        This is detected fine on flop1, but on flop2 it doesn't rate anything.

        But it should. I have third nut flush draw, with inside straight.
        It looks stronger than it is, but this should be rated a WEAK DRAW.
        At least, and I should be calling this bet.

        When I look on the river what the others have, I am dominating both
        players...at least on the flop.
        """
        guy_to_right_bet_size = 2.7
        pot_size = 5.4
        total_pot_including_bets = 10.8
        my_position = 6
        num_list = [13, 12, 11, 9, 7, 5]
        suit_list = ['C', 'S', 'H', 'H', 'S', 'C']
        big_blind = 0.6

        flop1, flop2 = [[13, 'S'], [10, 'H'], [4, 'S']], [[14, 'C'], [12, 'H'], [8, 'H']]
        extra_information = {}
        no_players_to_act_ahead_of_me = 0
        my_SPR = 12
        my_SPR_before_any_betting = 24
        has_it_been_three_bet = False
        player_plaques = {1: 'blue', 2: 'blue', 3: 'orange', 4: 'green', 5: 'grey', 6: None}
        SPR_of_table = {1: 18, 2: 35, 3: 4, 4: 25, 5: 0, 6: 24}
        no_players_in_pot = 5

        hand_ratings_board1_summary, hand_ratings_board2_summary, AMHOF = self.set_up_fill_flop_ratings(num_list,
                                                                                                        suit_list,
                                                                                                        flop1,
                                                                                                        flop2,
                                                                                                        my_position,
                                                                                                        extra_information)

        action_on_flop, check_raise_hand_condition = self.analyse_flop(guy_to_right_bet_size, pot_size, my_position,
                                                                       num_list, suit_list, big_blind,
                                                                       hand_ratings_board1_summary,
                                                                       hand_ratings_board2_summary, AMHOF,
                                                                       extra_information,
                                                                       no_players_to_act_ahead_of_me, my_SPR,
                                                                       my_SPR_before_any_betting,
                                                                       has_it_been_three_bet, player_plaques,
                                                                       SPR_of_table,
                                                                       no_players_in_pot, total_pot_including_bets)
        assert action_on_flop == 'CALL'
        assert not check_raise_hand_condition