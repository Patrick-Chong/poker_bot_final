from analyse_my_hand_on_flop_turn_river.fill_my_hand_on_flop import FillHandOnFlop
from analyse_my_hand_on_flop_turn_river.fill_my_hand_on_turn import FillMyHandOnTurn
from analyse_my_hand_on_flop_turn_river.analyse_my_hand_on_turn import AnalyseTurnDecision

class TestTurnScenarios:

    def set_up_fill_turn_ratings(self, num_list, suit_list, turn1, turn2, extra_information, AMHOF):
        AMHOT = FillMyHandOnTurn(num_list, suit_list, turn1, turn2, extra_information, AMHOF)
        my_hand_rating_made_on_board1, my_hand_rating_made_on_board2, \
        my_hand_rating_draw_on_board1, my_hand_rating_draw_on_board2,\
        hand_ratings_board1_summary, hand_ratings_board2_summary = AMHOT.my_hand_ratings_on_both_turns()
        return hand_ratings_board1_summary, hand_ratings_board2_summary, AMHOT

    def analyse_turn(self, guy_to_right_bet_size, pot_size, my_position, num_list, suit_list, big_blind,
                     hand_ratings_turn1_summary, hand_ratings_turn2_summary, AMHOT,
                     extra_information, no_players_to_act_ahead_of_me,
                     my_SPR_before_any_betting, has_it_been_three_bet,
                     no_players_in_pot, am_i_in_position_to_bettor, AMHOF, SPR_of_table_not_including_me,
                     pos_of_bettor_on_flop, chips_detection, short_stack_all_in_bet):

        ATD = AnalyseTurnDecision(guy_to_right_bet_size,pot_size, my_position, num_list, suit_list, big_blind)
        action_on_turn, check_raise_hand_condition = ATD.analyse_action_on_turn(hand_ratings_turn1_summary, hand_ratings_turn2_summary, extra_information,
                                                                                AMHOF, AMHOT, my_SPR_before_any_betting, no_players_to_act_ahead_of_me,
                                                                                guy_to_right_bet_size, has_it_been_three_bet, no_players_in_pot, am_i_in_position_to_bettor,
                                                                                SPR_of_table_not_including_me, pos_of_bettor_on_flop, my_position, chips_detection,
                                                                                short_stack_all_in_bet)

        return action_on_turn, check_raise_hand_condition

class TestScenarios(TestTurnScenarios):

    # bot_run41, 1:50
    def test_bot_run_scenario1(self):
        """
        Annoying one to calculate SPR/three_bet because someone bet 1/3 then someone potted it.

        But I think it shouldn't be counted as 3-bet in reality.
        And my has_it_been_three_bet calculator on the bot also won't count it as a 3-bet.

        But it doesn't rate anything on turn2, where I have nut flush draw and inside straight draw.
        I don't have much to be fair.

        But this scenario definitely worth putting in stack strat, and I definitely should CALL in this position
        to be BET. But if it has been 3-bet I don't mind a fold. I don't hate a call either tbh but let's FOLD to genuine 3-bet.

        ADDING to stack_strat -> easiest way to code is it to say if SAME nut flush draw on both board with a set on one,
        then call a BET.
        """
        guy_to_right_bet_size = 12
        pot_size = 12
        total_pot_including_bets = 49.2
        my_position = 5
        num_list = [13, 7, 4, 4, 3, 2]
        suit_list = ['C', 'S', 'H', 'C', 'H', 'D']
        big_blind = 0.4

        turn1, turn2 = [[7,'C'], [5,'C'], [4,'S'], [2, 'H']], [[14,'C'], [11,'D'], [8, 'C'], [6,'S']]
        extra_information = {'checked_on_flop':True}
        no_players_to_act_ahead_of_me = 4
        my_SPR = 1.5
        my_SPR_before_any_betting = 4
        has_it_been_three_bet = False
        player_plaques = {1:'orange', 2: 'green', 3: 'grey', 4: 'orange', 5:None, 6: None}
        SPR_of_table = {1:20, 2: 20, 3:0, 4: 6, 5:4, 6: 0.5}
        no_players_in_pot = 5
        am_i_in_position_to_bettor = False
        SPR_of_table_not_including_me = {plyr: SPR_of_table[plyr] for plyr in SPR_of_table if plyr != my_position}

        # AMHOF is added just as a filler so things don't break downstream
        AMHOF = FillHandOnFlop(num_list, suit_list, [[7,'C'], [5,'C'], [4,'S']], [[11,'D'], [8, 'C'], [6,'S']], my_position, extra_information)
        AMHOF.is_straight_completed_on_flop2 = False

        hand_ratings_turn1_summary, hand_ratings_turn2_summary, AMHOT = self.set_up_fill_turn_ratings(num_list, suit_list, turn1, turn2, extra_information, AMHOF)
        chips_detection = {1: True, 2: True, 3: False, 4: True, 6: False}
        short_stack_all_in_bet = False
        action_on_turn, check_raise_hand_condition = self.analyse_turn(
            guy_to_right_bet_size, pot_size, my_position, num_list, suit_list, big_blind,
            hand_ratings_turn1_summary, hand_ratings_turn2_summary, AMHOT,
            extra_information, no_players_to_act_ahead_of_me,
            my_SPR_before_any_betting, has_it_been_three_bet,
            no_players_in_pot, am_i_in_position_to_bettor, AMHOF, SPR_of_table_not_including_me,
            extra_information.get('pos_of_bettor_on_flop'), chips_detection, short_stack_all_in_bet)
        breakpoint()
        assert action_on_turn == 'BET'
        assert not check_raise_hand_condition


