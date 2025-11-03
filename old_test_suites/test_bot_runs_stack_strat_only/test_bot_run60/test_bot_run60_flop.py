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
                     my_SPR_before_any_betting, has_it_been_three_bet, player_plaques,
                     no_players_in_pot, total_pot_including_bets, SPR_of_table_not_including_me, am_i_in_position_to_bettor):
        AFD = AnalyseFlopDecision(guy_to_right_bet_size, pot_size, my_position, num_list, suit_list, big_blind)
        action_on_flop, check_raise_hand_condition = AFD.analyse_action_on_flop(hand_ratings_board1_summary, hand_ratings_board2_summary,
                                                                                AMHOF, guy_to_right_bet_size, no_players_to_act_ahead_of_me,
                                                                                my_SPR, my_SPR_before_any_betting, extra_information, has_it_been_three_bet,
                                                                                SPR_of_table_not_including_me, my_position, player_plaques, no_players_in_pot,
                                                                                pot_size, total_pot_including_bets, am_i_in_position_to_bettor)

        return action_on_flop, check_raise_hand_condition


class TestScenarios(TestFlopScenarios):

    # bot_run60 02:08
    def test_bot_run_scenario1(self):
        """
        I have middle set on one-toned straight flop.

        Other flop I have nut straight OPEN.

        In practice, I would get this in for sure.
        I could be dominated if someone has top set on other board.
        But it's just a cooler I reckon.

        I'll add scenario to get this in.
        It is folding to a BET as it is because the second set is rated made_hand_pot_dominated, which is accurateish.
        And other flop where I have nut straight on OPEN straight is made_nuts_but_likely_to_change.

        But second set with nut straight I will check raise all in. Or CALL at the very least a BET.
        Let's get it in for now - I am not aggro enough, and in this situation my second set was good.

        So I would check-raise this rather than BET out.

        N.B. Later can consider adding condition that if on the flop I have middle set, only get it in if it is one-toned (flush or straight)
        """
        guy_to_right_bet_size = 10
        pot_size = 5
        total_pot_including_bets = 5
        my_position = 2
        num_list = [10, 10, 10, 5, 4, 3]
        suit_list = ['H', 'C', 'D', 'C', 'C', 'H']
        big_blind = 0.6

        flop1, flop2 = [[6, 'D'], [5, 'S'], [2, 'D']], [[14, 'C'], [10, 'S'], [9, 'D']]
        extra_information = {}
        no_players_to_act_ahead_of_me = 4
        my_SPR = 28
        my_SPR_before_any_betting = 28
        has_it_been_three_bet = False
        player_plaques = {1:'blue', 2: None, 3: None, 4: None, 5:'grey', 6: None}
        SPR_of_table = {1:20, 2: 20, 3: 11, 4: 31, 5:0, 6: 20}
        no_players_in_pot = 5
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

    # bot_run60 05:55
    def test_bot_run_scenario2(self):
        """
        I have top set on very wet board (two-toned).

        Other board also two toned but I have top two pair with Ace.

        I should definitely get it in.
        There is a bet and two callers.

        N.B. As a rule of thumb, if by check raising I can get it in by the turn, I should
        check raise - if my hand is a strong one, even if nuts can change.
        """
        pot_size = 5
        my_position = 1
        num_list = [14, 11, 11, 10, 7, 3]
        suit_list = ['H', 'H', 'C', 'H', 'H', 'D']
        big_blind = 0.6

        flop1, flop2 = [[11, 'D'], [7, 'C'], [6, 'C']], [[14, 'D'], [7, 'D'], [6, 'S']]
        total_pot_including_bets = 14.4
        guy_to_right_bet_size = 3.6
        has_it_been_three_bet = True
        player_plaques = {1: 'grey', 2: 'grey', 3: 'grey', 4: 'grey', 5: 'grey', 6: 'grey'}
        no_players_to_act_ahead_of_me = 5
        no_players_in_pot = 6
        my_SPR = 1516.9444444444443
        my_SPR_before_any_betting = 1516.9444444444443
        SPR_of_table_not_including_me = {1: 1516.9444444444443, 2: 8.672222222222222, 3: 670.8333333333334,
                                         4: 3.1638888888888888, 5: 6.2555555555555555, 6: 56.08055555555555}
        am_i_in_position_to_bettor = False
        extra_information = {'my_on_flop_action': 'CALL', 'i_bet_on_flop': False, 'opp_bet_on_flop': False,
                             'checked_on_flop': True, 'i_bet_on_turn': False, 'opp_bet_on_turn': True,
                             'checked_on_turn': False}

        hand_ratings_board1_summary, hand_ratings_board2_summary, AMHOF = self.set_up_fill_flop_ratings(num_list, suit_list, flop1, flop2, my_position, extra_information)

        action_on_flop, check_raise_hand_condition = self.analyse_flop(guy_to_right_bet_size, pot_size, my_position, num_list, suit_list, big_blind,
                                                                       hand_ratings_board1_summary, hand_ratings_board2_summary, AMHOF,
                                                                       extra_information, no_players_to_act_ahead_of_me, my_SPR,
                                                                       my_SPR_before_any_betting, has_it_been_three_bet, player_plaques,
                                                                       no_players_in_pot, total_pot_including_bets, SPR_of_table_not_including_me,
                                                                       am_i_in_position_to_bettor)
        breakpoint()
        assert action_on_flop == 'BET'
        assert not check_raise_hand_condition

    # bot_run60 07:06
    def test_bot_run_scenario3(self):
        """

        """
        pot_size = 3.6
        my_position = 6
        num_list = [14, 14, 12, 9, 7, 4]
        suit_list = ['C', 'D', 'C', 'H', 'C', 'C']
        big_blind = 0.6

        flop1, flop2 = [[8, 'D'], [8, 'H'], [2, 'S']], [[11, 'C'], [8, 'C'], [2, 'C']]
        total_pot_including_bets = 7.2
        guy_to_right_bet_size = 3.6
        has_it_been_three_bet = False
        player_plaques = {6: 'grey', 1: 'grey', 2: 'blue', 3: 'blue', 4: 'grey', 5: 'orange'}
        no_players_to_act_ahead_of_me = 0
        no_players_in_pot = 6
        my_SPR = 14.833333333333332
        my_SPR_before_any_betting = 14.833333333333332
        SPR_of_table_not_including_me = {6: 0, 1: 0, 2: 8.063888888888888, 3: 199.72222222222223, 4: 0, 5: 59.125}
        am_i_in_position_to_bettor = True
        extra_information = {'my_on_flop_action': 'FOLD', 'i_bet_on_flop': False, 'opp_bet_on_flop': False,
                             'checked_on_flop': False}

        hand_ratings_board1_summary, hand_ratings_board2_summary, AMHOF = self.set_up_fill_flop_ratings(num_list, suit_list, flop1, flop2, my_position, extra_information)

        action_on_flop, check_raise_hand_condition = self.analyse_flop(guy_to_right_bet_size, pot_size, my_position, num_list, suit_list, big_blind,
                                                                       hand_ratings_board1_summary, hand_ratings_board2_summary, AMHOF,
                                                                       extra_information, no_players_to_act_ahead_of_me, my_SPR,
                                                                       my_SPR_before_any_betting, has_it_been_three_bet, player_plaques,
                                                                       no_players_in_pot, total_pot_including_bets, SPR_of_table_not_including_me,
                                                                       am_i_in_position_to_bettor)
        breakpoint()
        assert action_on_flop == 'BET'
        assert not check_raise_hand_condition

    # bot_run60 12:55
    def test_bot_run_scenario4(self):
        """
        Initially I wanted to change AKQJ10 nut wrap to monster (it is stronger draw)- I recall changing it
        from monster to stronger because it isn't as strong as nut flush draw + nut wrap.

        So instead add special case where if you have trips top card paired with 3+ overcards one flop,
        and on the other you have AKQJ10 wrap on rainbow -> BET and CALL any bets, don't get it in just yet.
        Still very much a draw if you don't have house!

        OOOO it is check raising!!

        I'm changing it to bet if no one bet and call any bet or raises.
        I still very much have a draw!!!

        By betting I control things more I believe or find out where others are at at least!
        """
        pot_size = 3.6
        my_position = 3
        num_list = [14, 13, 13, 12, 8, 3]
        suit_list = ['D', 'H', 'D', 'C', 'D', 'S']
        big_blind = 0.6

        flop1, flop2 = [[11, 'S'], [10, 'D'], [6, 'H']], [[14, 'S'], [14, 'C'], [7, 'C']]
        total_pot_including_bets = 3.6
        guy_to_right_bet_size = 0
        has_it_been_three_bet = False
        player_plaques = {3: 'grey', 4: 'grey', 5: 'grey', 6: 'grey', 1: 'grey', 2: 'grey'}
        no_players_to_act_ahead_of_me = 3
        no_players_in_pot = 6
        my_SPR = 14.833333333333332
        my_SPR_before_any_betting = 14.833333333333332
        SPR_of_table_not_including_me = {3: 14.833333333333332, 4: 2.9555555555555557, 5: 5.911111111111111,
                                         6: 3.772222222222222, 1: 12.622222222222222, 2: 62.31944444444444}
        am_i_in_position_to_bettor = False
        extra_information = {'my_on_flop_action': 'BET', 'i_bet_on_flop': True, 'opp_bet_on_flop': False,
                             'checked_on_flop': False, 'i_bet_on_turn': False, 'opp_bet_on_turn': False,
                             'checked_on_turn': True, 'my_on_river_action': 'FOLD'}

        hand_ratings_board1_summary, hand_ratings_board2_summary, AMHOF = self.set_up_fill_flop_ratings(num_list, suit_list, flop1, flop2, my_position, extra_information)

        action_on_flop, check_raise_hand_condition = self.analyse_flop(guy_to_right_bet_size, pot_size, my_position, num_list, suit_list, big_blind,
                                                                       hand_ratings_board1_summary, hand_ratings_board2_summary, AMHOF,
                                                                       extra_information, no_players_to_act_ahead_of_me, my_SPR,
                                                                       my_SPR_before_any_betting, has_it_been_three_bet, player_plaques,
                                                                       no_players_in_pot, total_pot_including_bets, SPR_of_table_not_including_me,
                                                                       am_i_in_position_to_bettor)
        breakpoint()
        assert action_on_flop == 'BET'
        assert not check_raise_hand_condition

# bot_run60 16:31
    def test_bot_run_scenario5(self):
        """

        """
        pot_size = 3.6
        my_position = 1
        num_list = [14, 13, 13, 12, 9, 6]
        suit_list = ['C', 'S', 'D', 'H', 'C', 'D']
        big_blind = 0.6

        flop1, flop2 = [[9, 'D'], [4, 'H'], [3, 'S']], [[4, 'D'], [3, 'C'], [2, 'C']]
        total_pot_including_bets = 6.6
        guy_to_right_bet_size = 3.6
        has_it_been_three_bet = False
        player_plaques = {1: 'grey', 2: 'grey', 3: 'grey', 4: 'grey', 5: 'grey', 6: 'grey'}
        no_players_to_act_ahead_of_me = 5
        no_players_in_pot = 6
        my_SPR = 15.844444444444443
        my_SPR_before_any_betting = 15.844444444444443
        SPR_of_table_not_including_me = {1: 15.844444444444443, 2: 8.980555555555554, 3: 5.283333333333333,
                                         4: 2.4388888888888887, 5: 11.41388888888889, 6: 60.288888888888884}
        am_i_in_position_to_bettor = False
        extra_information = {'my_on_flop_action': 'CALL', 'i_bet_on_flop': False, 'opp_bet_on_flop': False,
                             'checked_on_flop': True, 'i_bet_on_turn': False, 'opp_bet_on_turn': True,
                             'checked_on_turn': False, 'my_on_river_action': 'FOLD'}

        hand_ratings_board1_summary, hand_ratings_board2_summary, AMHOF = self.set_up_fill_flop_ratings(num_list, suit_list, flop1, flop2, my_position, extra_information)

        action_on_flop, check_raise_hand_condition = self.analyse_flop(guy_to_right_bet_size, pot_size, my_position, num_list, suit_list, big_blind,
                                                                       hand_ratings_board1_summary, hand_ratings_board2_summary, AMHOF,
                                                                       extra_information, no_players_to_act_ahead_of_me, my_SPR,
                                                                       my_SPR_before_any_betting, has_it_been_three_bet, player_plaques,
                                                                       no_players_in_pot, total_pot_including_bets, SPR_of_table_not_including_me,
                                                                       am_i_in_position_to_bettor)
        breakpoint()
        assert action_on_flop == 'BET'
        assert not check_raise_hand_condition

    # bot_run60 18:33
    def test_bot_run_scenario6(self):
        """
        Two things here:
        1) If I have nut straight on closed straight, nothing completed on other flop, then call.
        2) Add that if there is a 3 gapper between first two flop cards and three gapper
        between second two flop cards and I have two of the inbetween cards, then I have 8
        clean outs for the nut straight!
        I.e. I have a straight draw :)
        e.g. K 9 5, and I have Q J and 7 6
        Any 8 or 10 gives me the nut straight!

        Idea is that I could pick something up on the turn on the non-completed flop.
        """
        pot_size = 2.4
        my_position = 3
        num_list = [14, 12, 11, 7, 6, 2]
        suit_list = ['C', 'C', 'D', 'C', 'D', 'D']
        big_blind = 0.6

        flop1, flop2 = [[13, 'C'], [9, 'H'], [5, 'D']], [[8, 'S'], [5, 'S'], [4, 'H']]
        total_pot_including_bets = 2.4
        guy_to_right_bet_size = 2.4
        has_it_been_three_bet = False
        player_plaques = {3: 'grey', 4: 'grey', 5: 'grey', 6: 'grey', 1: 'grey', 2: 'grey'}
        no_players_to_act_ahead_of_me = 2
        no_players_in_pot = 4
        my_SPR = 22.76666666666667
        my_SPR_before_any_betting = 22.76666666666667
        SPR_of_table_not_including_me = {3: 22.76666666666667, 4: 52.87500000000001, 5: 8.875, 6: 0.0, 1: 14.675,
                                         2: 0.0}
        am_i_in_position_to_bettor = False
        extra_information = {'my_on_flop_action': 'CALL', 'i_bet_on_flop': False, 'opp_bet_on_flop': False,
                             'checked_on_flop': True, 'i_bet_on_turn': False, 'opp_bet_on_turn': True,
                             'checked_on_turn': False, 'my_on_river_action': 'FOLD'}

        hand_ratings_board1_summary, hand_ratings_board2_summary, AMHOF = self.set_up_fill_flop_ratings(num_list, suit_list, flop1, flop2, my_position, extra_information)

        action_on_flop, check_raise_hand_condition = self.analyse_flop(guy_to_right_bet_size, pot_size, my_position, num_list, suit_list, big_blind,
                                                                       hand_ratings_board1_summary, hand_ratings_board2_summary, AMHOF,
                                                                       extra_information, no_players_to_act_ahead_of_me, my_SPR,
                                                                       my_SPR_before_any_betting, has_it_been_three_bet, player_plaques,
                                                                       no_players_in_pot, total_pot_including_bets, SPR_of_table_not_including_me,
                                                                       am_i_in_position_to_bettor)
        breakpoint()
        assert action_on_flop == 'CALL'
        assert not check_raise_hand_condition

    # bot_run60 22:23
    def test_bot_run_scenario7(self):
        """
        I have nut house; I differentiated nut house before, where if paired card is 10 or above
        and non-paired is 9 or above (and it is exactly that here), then if I have anything
        decent on other board I should get it in.
        Even if on other board I have weaker draw, because the other person with the trips
        card doesn't necessarily have house!

        flopped_locked_nut_house_on_flop1 was what it was called.
        """
        pot_size = 3.6
        my_position = 6
        num_list = [14, 10, 9, 8, 5, 3]
        suit_list = ['H', 'C', 'H', 'D', 'S', 'D']
        big_blind = 0.6

        flop1, flop2 = [[10, 'S'], [10, 'H'], [9, 'S']], [[7, 'D'], [5, 'H'], [2, 'D']]
        total_pot_including_bets = 14.4
        guy_to_right_bet_size = 3.6
        has_it_been_three_bet = False
        player_plaques = {6: 'grey', 1: 'grey', 2: 'blue', 3: 'orange', 4: 'green', 5: 'green'}
        no_players_to_act_ahead_of_me = 0
        no_players_in_pot = 6
        my_SPR = 14.833333333333332
        my_SPR_before_any_betting = 14.833333333333332
        SPR_of_table_not_including_me = {6: 0, 1: 0, 2: 19.877777777777776, 3: 3.905555555555556, 4: 3.955555555555556,
                                         5: 21.924999999999997}
        am_i_in_position_to_bettor = True
        extra_information = {'my_on_flop_action': 'CALL', 'i_bet_on_flop': False, 'opp_bet_on_flop': True,
                             'checked_on_flop': False, 'i_bet_on_turn': False, 'opp_bet_on_turn': False,
                             'checked_on_turn': True, 'my_on_river_action': 'CALL'}

        hand_ratings_board1_summary, hand_ratings_board2_summary, AMHOF = self.set_up_fill_flop_ratings(num_list, suit_list, flop1, flop2, my_position, extra_information)

        action_on_flop, check_raise_hand_condition = self.analyse_flop(guy_to_right_bet_size, pot_size, my_position, num_list, suit_list, big_blind,
                                                                       hand_ratings_board1_summary, hand_ratings_board2_summary, AMHOF,
                                                                       extra_information, no_players_to_act_ahead_of_me, my_SPR,
                                                                       my_SPR_before_any_betting, has_it_been_three_bet, player_plaques,
                                                                       no_players_in_pot, total_pot_including_bets, SPR_of_table_not_including_me,
                                                                       am_i_in_position_to_bettor)
        breakpoint()
        assert action_on_flop == 'CALL'
        assert not check_raise_hand_condition

# bot_run60 24:00
    def test_bot_run_scenario8(self):
        """
        I am IP with nut wrap AKQJ10 and have trips lower card paired with 3 or more overcards.
        Though my BET is more of a semi-bluff, but it is not BETTING!

        AHHH because someone is all in, the pot size and total pot size moved, and it
        thinks someone BET, but now that i have chips detection this won't happen! YAY
        """
        pot_size = 1.62
        my_position = 5
        num_list = [12, 11, 10, 5, 5, 3]
        suit_list = ['S', 'S', 'H', 'S', 'H', 'D']
        big_blind = 0.6

        flop1, flop2 = [[6, 'C'], [3, 'C'], [3, 'S']], [[14, 'C'], [13, 'H'], [9, 'D']]
        total_pot_including_bets = 3.27
        guy_to_right_bet_size = 1.62
        has_it_been_three_bet = False
        player_plaques = {5: 'grey', 6: 'grey', 1: 'blue', 2: 'blue', 3: 'pink', 4: 'grey'}
        no_players_to_act_ahead_of_me = 1
        no_players_in_pot = 6
        my_SPR = 32.96296296296296
        my_SPR_before_any_betting = 32.96296296296296
        SPR_of_table_not_including_me = {5: 0, 6: 0, 1: 91.43827160493827, 2: 20.50617283950617, 3: 0, 4: 0}
        am_i_in_position_to_bettor = False
        extra_information = {'my_on_flop_action': 'CALL', 'i_bet_on_flop': False, 'opp_bet_on_flop': True,
                             'checked_on_flop': False, 'i_bet_on_turn': False, 'opp_bet_on_turn': False,
                             'checked_on_turn': True, 'my_on_river_action': 'CALL'}

        hand_ratings_board1_summary, hand_ratings_board2_summary, AMHOF = self.set_up_fill_flop_ratings(num_list, suit_list, flop1, flop2, my_position, extra_information)

        action_on_flop, check_raise_hand_condition = self.analyse_flop(guy_to_right_bet_size, pot_size, my_position, num_list, suit_list, big_blind,
                                                                       hand_ratings_board1_summary, hand_ratings_board2_summary, AMHOF,
                                                                       extra_information, no_players_to_act_ahead_of_me, my_SPR,
                                                                       my_SPR_before_any_betting, has_it_been_three_bet, player_plaques,
                                                                       no_players_in_pot, total_pot_including_bets, SPR_of_table_not_including_me,
                                                                       am_i_in_position_to_bettor)
        breakpoint()
        assert action_on_flop == 'CALL'
        assert not check_raise_hand_condition

    # bot_run60 30:27
    def test_bot_run_scenario9(self):
        """
        I have top set both flops where straight is completed on one and flush on the other.
        I am in position.
        Checked to me -> BETTTTT
        If raised, then need to look at SPR to consider calling.

        SORRY I have middle set on flush completed board and top set on other board ->
        Add this rating to flush completed.
        """
        pot_size = 3
        my_position = 5
        num_list = [14, 12, 11, 8, 8, 3]
        suit_list =['S', 'C', 'D', 'S', 'C', 'H']
        big_blind = 0.6

        flop1, flop2 = [[9, 'D'], [8, 'D'], [4, 'D']], [[8, 'H'], [6, 'C'], [5, 'D']]
        total_pot_including_bets = 3.0
        guy_to_right_bet_size = 0
        has_it_been_three_bet = False
        player_plaques = {5: 'grey', 6: 'grey', 1: 'blue', 2: 'grey', 3: 'grey', 4: 'grey'}
        no_players_to_act_ahead_of_me = 1
        no_players_in_pot = 5
        my_SPR = 17.599999999999998
        my_SPR_before_any_betting = 17.599999999999998
        SPR_of_table_not_including_me = {5: 17.599999999999998, 6: 20.5, 1: 39.43333333333333, 2: 0.0, 3: 2.4, 4: 46.01}
        am_i_in_position_to_bettor = False
        extra_information = {'my_on_flop_action': 'CALL', 'i_bet_on_flop': False, 'opp_bet_on_flop': False,
                             'checked_on_flop': True}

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
                                                                       my_SPR,
                                                                       my_SPR_before_any_betting, has_it_been_three_bet,
                                                                       player_plaques,
                                                                       no_players_in_pot, total_pot_including_bets,
                                                                       SPR_of_table_not_including_me,
                                                                       am_i_in_position_to_bettor)
        breakpoint()
        assert action_on_flop == 'CALL'
        assert not check_raise_hand_condition

    # bot_run60 35:49
    def test_bot_run_scenario10(self):
        """
        Flopped nut straight closed one flop.
        other flop nut flush draw non-complete board, one-toned crucially.

        I think I should get it in. 100%
        """
        pot_size = 3.6
        my_position = 6
        num_list = [14, 13, 8, 5, 4, 3]
        suit_list =['C', 'C', 'C', 'H', 'C', 'H']
        big_blind = 0.6

        flop1, flop2 =[[14, 'S'], [3, 'D'], [2, 'S']], [[12, 'H'], [9, 'C'], [3, 'C']]
        total_pot_including_bets = 7.2
        guy_to_right_bet_size = 3.6
        has_it_been_three_bet = False
        player_plaques = {6: 'grey', 1: 'grey', 2: 'blue', 3: 'blue', 4: 'orange', 5: 'grey'}
        no_players_to_act_ahead_of_me = 0
        no_players_in_pot = 5
        my_SPR = 14.833333333333332
        my_SPR_before_any_betting = 14.833333333333332
        SPR_of_table_not_including_me = {6: 0, 1: 0, 2: 13.158333333333331, 3: 2.813888888888889, 4: 3.6555555555555554,
                                         5: 0}
        am_i_in_position_to_bettor = True
        extra_information = {'my_on_flop_action': 'CALL', 'i_bet_on_flop': False, 'opp_bet_on_flop': True,
                             'checked_on_flop': False}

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
                                                                       my_SPR,
                                                                       my_SPR_before_any_betting, has_it_been_three_bet,
                                                                       player_plaques,
                                                                       no_players_in_pot, total_pot_including_bets,
                                                                       SPR_of_table_not_including_me,
                                                                       am_i_in_position_to_bettor)
        breakpoint()
        assert action_on_flop == 'CALL'
        assert not check_raise_hand_condition

# bot_run60 37:09
    def test_bot_run_scenario11(self):
        """
        CAUTIONARY TALE OF WHY YOU SHOULD NOT GET IT IN WITH NUT WRAP WITH NUT FLUSH DRAW.
        OR DRAWS IN GENERAL, BETTER TO HAVE SOMETHING MADE.

        YOUR EQUITY IS OKAY, BUT YOU ARE GAMBLING, IT IS SAFER AND MORE PROFITABLE TO CALL
        AND SEE TURN.

        I call correctly. If it was multi-way and all in multiple ways, then fine.
        But as it plays it is much better in general to call and hit nuts on turn.
        """
        pot_size = 3.6
        my_position = 5
        num_list = [14, 13, 11, 8, 5, 2]
        suit_list =['C', 'D', 'C', 'H', 'D', 'S']
        big_blind = 0.6

        flop1, flop2 =[[12, 'C'], [10, 'S'], [2, 'C']], [[11, 'S'], [3, 'C'], [2, 'H']]
        total_pot_including_bets = 6.6
        guy_to_right_bet_size = 3.0
        has_it_been_three_bet = False
        player_plaques = {5: 'grey', 6: 'grey', 1: 'orange', 2: 'grey', 3: 'grey', 4: 'green'}
        no_players_to_act_ahead_of_me = 1
        no_players_in_pot = 4
        my_SPR = 26.973333333333333
        my_SPR_before_any_betting = 26.973333333333333
        SPR_of_table_not_including_me = {5: 0, 6: 0, 1: 15.19, 2: 0, 3: 0, 4: 42.21333333333333}
        am_i_in_position_to_bettor = True
        extra_information = {'my_on_flop_action': 'CALL', 'i_bet_on_flop': False, 'opp_bet_on_flop': True,
                             'checked_on_flop': False, 'i_bet_on_turn': True, 'opp_bet_on_turn': True,
                             'checked_on_turn': False}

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
                                                                       my_SPR,
                                                                       my_SPR_before_any_betting, has_it_been_three_bet,
                                                                       player_plaques,
                                                                       no_players_in_pot, total_pot_including_bets,
                                                                       SPR_of_table_not_including_me,
                                                                       am_i_in_position_to_bettor)
        breakpoint()
        assert action_on_flop == 'CALL'
        assert not check_raise_hand_condition