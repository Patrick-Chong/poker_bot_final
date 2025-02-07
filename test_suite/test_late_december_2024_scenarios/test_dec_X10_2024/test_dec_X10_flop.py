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
                     no_players_in_pot,total_pot_including_bets, am_i_in_position_to_bettor):
        # I don't think any of the made or draw variables actually are used, so set them to empty dicts
        my_hand_rating_made_on_flop1, my_hand_rating_made_on_flop2 = {}, {}
        my_hand_rating_draw_on_flop1, my_hand_rating_draw_on_flop2 = {}, {}
        AFD = AnalyseFlopDecision(guy_to_right_bet_size, pot_size, my_position, num_list, suit_list, big_blind)
        action_on_flop, check_raise_hand_condition = AFD.analyse_action_on_flop(hand_ratings_board1_summary, hand_ratings_board2_summary,
                                                                                AMHOF, guy_to_right_bet_size, no_players_to_act_ahead_of_me,
                                                                                my_SPR, my_SPR_before_any_betting, extra_information,
                                                                                has_it_been_three_bet, SPR_of_table, my_position, player_plaques,
                                                                                no_players_in_pot, pot_size, total_pot_including_bets, am_i_in_position_to_bettor)
        return action_on_flop, check_raise_hand_condition


class TestScenarios(TestFlopScenarios):

    # latest dec X10 2024 - scenario1_nut_wrap_rainbow_board_top_two_pairs_ob
    def test_scenario1_strong_hand_on_flop(self):
        """
        I am not in this pot but want to capture a nutted hand of one of the other players.

        What the guy has on the flop is the nut wrap on a rainbow board.
        And other the other board, top two pair open ended-straight,
        there is a flush raw that he doesn't have on the second flop.
        He actually has three pair but argument sake say top two pair.

        Adding nut wrap on rainbow board to monster draw; you have 13 clean outs
        on the turn (that's 52% by the river, ignoring potential flush draws on turn).
        """
        guy_to_right_bet_size = 0
        pot_size = 7
        total_pot_including_bets = 7
        my_position = 1
        num_list = [13, 12, 11, 10, 9, 8]
        suit_list = ['S', 'H', 'H', 'D', 'S', 'S']
        big_blind = 2

        flop1, flop2 = [[8,'H'], [7,'C'], [4,'D']], [[12,'C'], [11,'C'], [3,'S']]
        extra_information = {}
        no_players_to_act_ahead_of_me = 1
        am_i_in_position_to_bettor = False
        my_SPR = 40
        my_SPR_before_any_betting = 40
        has_it_been_three_bet = False
        player_plaques = {1:'grey', 2: None, 3: None, 4: None, 5:None, 6: None}
        SPR_of_table = {1: 0, 2: 3.5, 3: 6, 4: 0, 5: 0, 6: 5}
        no_players_in_pot = 3

        hand_ratings_board1_summary, hand_ratings_board2_summary, AMHOF = self.set_up_fill_flop_ratings(num_list, suit_list, flop1, flop2, my_position, extra_information)

        action_on_flop, check_raise_hand_condition = self.analyse_flop(guy_to_right_bet_size, pot_size, my_position, num_list, suit_list, big_blind,
                                                                       hand_ratings_board1_summary, hand_ratings_board2_summary, AMHOF,
                                                                       extra_information, no_players_to_act_ahead_of_me, my_SPR,
                                                                       my_SPR_before_any_betting, has_it_been_three_bet, player_plaques,SPR_of_table,
                                                                       no_players_in_pot, total_pot_including_bets, am_i_in_position_to_bettor)
        # breakpoint()
        assert action_on_flop == 'BET'
        assert not check_raise_hand_condition


    # latest dec X10 2024 - scenario1_5_nut_wrap_rainbow_board_top_two_pairs_ob
    def test_scenario1_5_very_similar_to_above_hand(self):
        """
        Basically the same hand as above. This feels stonger because on the board I have top two pair
        there is no flush draw- so it is one toned.

        CHANGING:
        1) Changing top two pair with open-ended straight draw to made_hand_pot_dominated.
        It is a made hand if you think about it that is potentially dominated!
        At the moment it is rated as strong_draw, but it is more made than that tbh.
        Especially if the two pairs are high.

        2) TO DO: top two pair rating should only be rated in hand_summary if the two pairs let's say are
        higher than 10. Otherwise it should not be rated, and be classes in the very weak caregory.
        """
        guy_to_right_bet_size = 92
        pot_size = 92
        total_pot_including_bets = 184
        my_position = 3
        num_list = [13, 13, 12, 11, 10, 9]
        suit_list = ['C', 'D', 'D', 'C', 'D', 'S']
        big_blind = 4

        flop1, flop2 = [[14,'H'], [8,'C'], [7,'S']], [[12,'H'], [11,'S'], [6,'C']]
        extra_information = {}
        no_players_to_act_ahead_of_me = 1
        am_i_in_position_to_bettor = False
        my_SPR = 3.2
        my_SPR_before_any_betting = 5
        has_it_been_three_bet = True
        player_plaques = {1:'grey', 2: 'orange', 3: None, 4: None, 5:None, 6: 'grey'}
        SPR_of_table = {1: 0, 2: 1.1, 3: 3.2, 4: 0, 5: 4, 6: 0}
        no_players_in_pot = 3

        hand_ratings_board1_summary, hand_ratings_board2_summary, AMHOF = self.set_up_fill_flop_ratings(num_list, suit_list, flop1, flop2, my_position, extra_information)

        action_on_flop, check_raise_hand_condition = self.analyse_flop(guy_to_right_bet_size, pot_size, my_position, num_list, suit_list, big_blind,
                                                                       hand_ratings_board1_summary, hand_ratings_board2_summary, AMHOF,
                                                                       extra_information, no_players_to_act_ahead_of_me, my_SPR,
                                                                       my_SPR_before_any_betting, has_it_been_three_bet, player_plaques,SPR_of_table,
                                                                       no_players_in_pot, total_pot_including_bets, am_i_in_position_to_bettor)
        # breakpoint()
        assert action_on_flop == 'BET'
        assert not check_raise_hand_condition




    def test_scenario2_very_similar_to_above_hand(self):
        """
        Plays as I did on flop.
        If it was 3-bet on flop, I think folding, which is what my bot does, is the right play.
        There are better positions; the nut wrap on rainbow board is strong but I have nothing on other
        board. And it is still JUST a draw. But calling a bet is the right play, which is what my bot does.
        """
        guy_to_right_bet_size = 40
        pot_size = 40
        total_pot_including_bets = 120
        my_position = 5
        num_list = [13, 9, 7, 6, 4, 2]
        suit_list = ['C', 'S', 'S', 'C', 'S', 'H']
        big_blind = 0.6

        flop1, flop2 = [[12,'S'], [5,'C'], [3,'H']], [[13,'H'], [11,'S'], [5,'D']]
        extra_information = {}
        no_players_to_act_ahead_of_me = 2
        am_i_in_position_to_bettor = False
        my_SPR = 7.5
        my_SPR_before_any_betting = 3.6
        has_it_been_three_bet = True
        player_plaques = {1:None, 2: 'orange', 3: 'green', 4: None, 5:None, 6:None}
        SPR_of_table = {1: 6, 2: 5, 3: 0, 4: 10, 5: 6, 6: 5}
        no_players_in_pot = 5

        hand_ratings_board1_summary, hand_ratings_board2_summary, AMHOF = self.set_up_fill_flop_ratings(num_list, suit_list, flop1, flop2, my_position, extra_information)

        action_on_flop, check_raise_hand_condition = self.analyse_flop(guy_to_right_bet_size, pot_size, my_position, num_list, suit_list, big_blind,
                                                                       hand_ratings_board1_summary, hand_ratings_board2_summary, AMHOF,
                                                                       extra_information, no_players_to_act_ahead_of_me, my_SPR,
                                                                       my_SPR_before_any_betting, has_it_been_three_bet, player_plaques,SPR_of_table,
                                                                       no_players_in_pot, total_pot_including_bets, am_i_in_position_to_bettor)
        breakpoint()
        assert action_on_flop == 'BET'
        assert not check_raise_hand_condition
