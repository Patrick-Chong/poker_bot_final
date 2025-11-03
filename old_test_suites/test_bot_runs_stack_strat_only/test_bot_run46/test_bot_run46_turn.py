from analyse_my_hand_on_flop_turn_river.fill_my_hand_on_flop import FillHandOnFlop
from analyse_my_hand_on_flop_turn_river.fill_my_hand_on_turn import FillMyHandOnTurn
from analyse_my_hand_on_flop_turn_river.analyse_my_hand_on_turn import AnalyseTurnDecision

class TestTurnScenarios:

    def set_up_fill_turn_ratings(self, num_list, suit_list, turn1, turn2):
        AMHOT = FillMyHandOnTurn(num_list, suit_list, turn1, turn2)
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

    # bot_run44, 17:16
    def test_bot_run_scenario1(self):
        """
        It was checked on flop, on turn;
        - I have nut flush draw with inside straight draw one turn
        - Other turn I have second set (top card blocker) on a made straight board.

        It was just bet, I should call. Especially if it was checked on the flop.
        I guess issue is that if someone raises, then im in trouble.

        N.B what makes this an easy call in real time, is that THE LAST PLAYER TO ACT BET, AND EVERYONE CHECKED.
        So you are quite sure no one has a straight, except that last player.

        COME BACK TO THE ABOVE ONCE I HAVE ADDED 'LAST PLAYER TO ACT' FLAG.
        See my notes, where I add extra detection for chips; because to detect the above my orange and green and blue
        detection for plaque detection needs to be decent.


        SEPARATE SCENARIO TO ADD TO RIVER.**
        Another scenario this made me think of:
        - If opp bet on turn, and on river I hit any nut straight on one river that wasn't there on turn.
        And other board changed in any way -> BET if I am OOP or IP and it was checked to me.
        Call down if BET/raised after I bet.

        SHOULD DO THE ABOVE IF IT IS HEADS UP OR 3-WAYS.

        IF MORE MULTI-WAY THAN THAT, THEN ONLY DO IT IF I AM LAST TO ACT.
        """
        guy_to_right_bet_size = 0
        pot_size = 1.2
        total_pot_including_bets = 1.2
        my_position = 4
        num_list = [14, 13, 12, 10, 4, 2]
        suit_list = ['S', 'H', 'H', 'S', 'H', 'C']
        big_blind = 0.1

        turn1, turn2 = [[14,'H'], [8, 'S'], [5,'H'], [2, 'D']], [[13,'C'], [9,'D'], [8, 'H'], [4,'C']]
        extra_information = {'checked_on_flop':True}
        no_players_to_act_ahead_of_me = 1
        my_SPR = 17
        my_SPR_before_any_betting = 17
        has_it_been_three_bet = False
        player_plaques = {1:None, 2: 'blue', 3: 'blue', 4: None, 5:None, 6: None}
        SPR_of_table = {1:0, 2: 1.1, 3:7, 4: 17, 5:0, 6: 12}
        no_players_in_pot = 4
        am_i_in_position_to_bettor = False
        SPR_of_table_not_including_me = {plyr: SPR_of_table[plyr] for plyr in SPR_of_table if plyr != my_position}

        # AMHOF is added just as a filler so things don't break downstream
        AMHOF = FillHandOnFlop(num_list, suit_list, [[14,'H'], [5,'H'], [2, 'D']], [[9,'D'], [8, 'H'], [4,'C']], my_position, extra_information)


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
