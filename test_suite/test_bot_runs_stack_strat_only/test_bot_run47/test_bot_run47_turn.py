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

    # bot_run47, 01:13
    def test_bot_run_scenario1(self):
        """
        I have nut straight one turn and other turn, just nut wrap.
        It was bet before me and two callers inbetween, defo should raise it.
        Should raise it in any situation.

        Note that actually all things considered a call is not bad.

        But what makes this a raise after something thinking is that the straight was not there on the flop
        where I hit the straight and it was checked on the flop. So maybe no one has straight.

        Also note that on the board where I have the nut wrap it is rainbow, if it was non-rainbow and I had the wrap + flush draw
        I think that would be rated enough for me to raise.
        Yes it is I checked - even if it is 3-bet I raise all in!
        I have made hand + super strong draw.
        """
        guy_to_right_bet_size = 2.1
        pot_size = 2.1
        total_pot_including_bets = 9.9
        my_position = 4
        num_list = [14, 11, 10, 8, 7, 4]
        suit_list = ['H', 'H', 'D', 'D', 'C', 'H']
        big_blind = 0.6

        turn1, turn2 = [[13,'C'], [6, 'S'], [5,'H'], [3, 'S']], [[13,'H'], [12,'C'], [4, 'D'], [2,'S']]
        extra_information = {'checked_on_flop':True}
        no_players_to_act_ahead_of_me = 2
        my_SPR = 7
        my_SPR_before_any_betting = 18
        has_it_been_three_bet = False
        player_plaques = {1:'orange', 2: 'blue', 3: 'blue', 4: None, 5:None, 6: None}
        SPR_of_table = {1:20, 2: 10, 3:17, 4: 17, 5:10, 6: 12}
        no_players_in_pot = 6
        am_i_in_position_to_bettor = False
        SPR_of_table_not_including_me = {plyr: SPR_of_table[plyr] for plyr in SPR_of_table if plyr != my_position}

        # AMHOF is added just as a filler so things don't break downstream
        AMHOF = FillHandOnFlop(num_list, suit_list, [[13,'C'], [6, 'S'], [5,'H'], [3, 'S']], [[13,'H'], [12,'C'], [4, 'D'], [2,'S']], my_position, extra_information)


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

# bot_run47, 01:13
    def test_bot_run_scenario1(self):
        """
        I have nut flush draw on both boards - same one on the turn.

        Someone bet and one caller - I should call for sure too, as long as SPR >= 4 on turn,
        I have massive implied odds.
        I actually had two pair as well with top pair, which makes it even stronger.

        I would fold to 3-bet but just bet, for sure call.
        """
        guy_to_right_bet_size = 2.1
        pot_size = 2.1
        total_pot_including_bets = 9.9
        my_position = 4
        num_list = [14, 11, 10, 8, 7, 4]
        suit_list = ['H', 'H', 'D', 'D', 'C', 'H']
        big_blind = 0.6

        turn1, turn2 = [[13,'C'], [6, 'S'], [5,'H'], [3, 'S']], [[13,'H'], [12,'C'], [4, 'D'], [2,'S']]
        extra_information = {'checked_on_flop':True}
        no_players_to_act_ahead_of_me = 2
        my_SPR = 7
        my_SPR_before_any_betting = 18
        has_it_been_three_bet = False
        player_plaques = {1:'orange', 2: 'blue', 3: 'blue', 4: None, 5:None, 6: None}
        SPR_of_table = {1:20, 2: 10, 3:17, 4: 17, 5:10, 6: 12}
        no_players_in_pot = 6
        am_i_in_position_to_bettor = False
        SPR_of_table_not_including_me = {plyr: SPR_of_table[plyr] for plyr in SPR_of_table if plyr != my_position}

        # AMHOF is added just as a filler so things don't break downstream
        AMHOF = FillHandOnFlop(num_list, suit_list, [[13,'C'], [6, 'S'], [5,'H'], [3, 'S']], [[13,'H'], [12,'C'], [4, 'D'], [2,'S']], my_position, extra_information)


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
