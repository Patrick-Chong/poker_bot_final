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

    # bot_run38
    def test_bot_run_scenario1(self):
        """
        Some flush completed on turn1 and I did not have it.

        On other turn straight completed, and I have top set of aces with nut flush draw.
        Someone bet and I called OOP.

        Think I should fold tbh.

        Okay it does fold now... and it rates it perfectly in fact - so nothing to do.
        """
        guy_to_right_bet_size = 3.33
        pot_size = 5
        total_pot_including_bets = 8.33
        my_position = 1
        num_list = [14, 14, 9, 8, 6, 5]
        suit_list = ['D', 'C', 'D', 'D', 'S', 'C']
        big_blind = 0.1

        turn1, turn2 = [[13,'H'], [6,'H'], [4,'H'], [2, 'D']], [[14,'H'], [12,'C'], [11, 'D'], [4,'D']]
        extra_information = {'checked_on_flop':True}
        no_players_to_act_ahead_of_me = 1
        my_SPR = 2.2
        my_SPR_before_any_betting = 3.2
        has_it_been_three_bet = False
        player_plaques = {1:'blue', 2: 'grey', 3: 'blue', 4: 'grey', 5:'orange', 6: 'grey'}
        SPR_of_table = {1:3.2, 2: 0, 3:1.9, 4: 0, 5:8, 6: 0}
        no_players_in_pot = 3
        am_i_in_position_to_bettor = False
        SPR_of_table_not_including_me = {plyr: SPR_of_table[plyr] for plyr in SPR_of_table if plyr != my_position}

        # AMHOF is added just as a filler so things don't break downstream
        AMHOF = FillHandOnFlop(num_list, suit_list, [[13,'H'], [4,'H'], [2, 'D']], [[14,'H'], [12,'C'], [11, 'D']], my_position, extra_information)
        AMHOF.is_straight_completed_on_flop2 = False

        hand_ratings_board1_summary, hand_ratings_board2_summary, AMHOT = self.set_up_fill_turn_ratings(num_list, suit_list, turn1, turn2)

        action_on_turn, check_raise_hand_condition = self.analyse_turn(guy_to_right_bet_size, pot_size, my_position, num_list, suit_list, big_blind,
                                                                       hand_ratings_board1_summary, hand_ratings_board2_summary, AMHOT,
                                                                       extra_information, no_players_to_act_ahead_of_me, my_SPR,
                                                                       my_SPR_before_any_betting, has_it_been_three_bet, player_plaques,SPR_of_table,
                                                                       no_players_in_pot, total_pot_including_bets, am_i_in_position_to_bettor, AMHOF,
                                                                       SPR_of_table_not_including_me)
        # breakpoint()
        assert action_on_turn == 'BET'
        assert check_raise_hand_condition

    # bot_run38 45:19
    def test_bot_run38_scenario2(self):
        """
        This is a continuation from a scenario5 on the flop.

        On the turn SPR < 1 for everyone.

        I turned nut house one turn and other turn I have nut wrap with top two pair, on straight completed board.
        I need to just get it in - but it checks, and im not sure if it calls a bet but I think it does.

        Wow.. it does fold to a bet.

        Ahh it is not detecting that I have nut straight on the turn on turn2.
        And just weaker draw on turn1.

        Turn2 is the main concern.

        Right, the issue is there is an edge case, where if 4 of the 5 of A K Q J 10
        are on the turn, then there are lots of combi's with the missing 5th card
        that make the straight flush, but my two_card_combi doesn't calculate that.
        So need to add that there.

        Or rather, because I reference two_card_combi[0] for the nut straight let's
        not add it to two_card_combi but instead straight in did_i_turn_any_straight()

        Added it. Excellent.
        """
        guy_to_right_bet_size = 10
        pot_size = 37.36
        total_pot_including_bets = 37.36
        my_position = 1
        num_list = [13, 10, 10, 9, 8, 7]
        suit_list = ['C', 'S', 'H', 'C', 'C', 'S']
        big_blind = 0.1

        turn1, turn2 = [[13, 'D'], [7, 'C'], [6,'D'], [3,'S']], [[14, 'C'], [12,'H'], [11,'H'], [10,'D']]
        extra_information = {'opp_bet_on_flop':True}
        no_players_to_act_ahead_of_me = 4
        my_SPR = 0.5
        my_SPR_before_any_betting = 0.5
        has_it_been_three_bet = True
        player_plaques = {1:None, 2: 'grey', 3: None, 4: 'pink', 5:'grey', 6: None}
        SPR_of_table = {1:0.5, 2: 0, 3:0.5, 4: 0, 5:0, 6: 0.01}
        no_players_in_pot = 4
        am_i_in_position_to_bettor = False
        SPR_of_table_not_including_me = {plyr: SPR_of_table[plyr] for plyr in SPR_of_table if plyr != my_position}

        # AMHOF is added just as a filler so things don't break downstream
        AMHOF = FillHandOnFlop(num_list, suit_list, [[7, 'C'], [6,'D'], [3,'S']], [[12,'H'], [11,'H'], [10,'D']], my_position, extra_information)
        AMHOF.is_straight_completed_on_flop2 = False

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

