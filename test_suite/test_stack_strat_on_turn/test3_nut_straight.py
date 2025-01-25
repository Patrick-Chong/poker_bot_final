import pytest

from poker_bot_final.analyse_my_hand_on_flop_turn_river.fill_my_hand_on_flop import FillHandOnFlop
from poker_bot_final.analyse_my_hand_on_flop_turn_river.fill_my_hand_on_turn import FillMyHandOnTurn
from poker_bot_final.analyse_my_hand_on_flop_turn_river.analyse_my_hand_on_turn import AnalyseTurnDecision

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
                     no_players_in_pot, total_pot_including_bets, am_i_in_position_to_bettor, AMHOF):
        # I don't think any of the made or draw variables actually are used, so set them to empty dicts
        hand_rating_on_turn1_made, hand_rating_on_turn1_draw = {}, {}
        hand_rating_on_turn2_made, hand_rating_on_turn2_draw = {}, {}

        ATD = AnalyseTurnDecision(guy_to_right_bet_size,pot_size, my_position, num_list, suit_list, big_blind)
        action_on_turn, check_raise_hand_condition = ATD.analyse_action_on_turn(hand_rating_on_turn1_made, hand_rating_on_turn2_made, hand_rating_on_turn1_draw,
                                                                                hand_rating_on_turn2_draw, hand_ratings_turn1_summary, hand_ratings_turn2_summary, extra_information,
                                                                                AMHOF, AMHOT, my_SPR, my_SPR_before_any_betting, no_players_to_act_ahead_of_me,
                                                                                guy_to_right_bet_size, has_it_been_three_bet, no_players_in_pot,
                                                                                am_i_in_position_to_bettor, SPR_of_table)
        # breakpoint()
        return action_on_turn, check_raise_hand_condition

class TestScenarios(TestTurnScenarios):
    """

    """

    @pytest.mark.parametrize('turn2, extra_information, num_list, suit_list, guy_to_right_bet_size,'
                             'has_it_been_three_bet,no_players_to_act_ahead_of_me,'
                             'SPR_of_table,exp_action_on_turn,exp_check_raise', [
        # Static turn is [[7,'C'], [6,'C'], [5,'D'], [2, 'H']]

        # some set nut flush on completed straight board - I am betting and getting it in, in all scenarios
        ([[13,'S'], [6,'C'], [5, 'D'], [2,'D']], {'opp_bet_on_flop':True}, [14, 9, 8, 6, 2, 2], ['D', 'H', 'D', 'C', 'H', 'H'],
         0, False, 3, {1:7, 2: 12, 3: 14, 4: 2, 5:20, 6: 11}, 'BET', True),  # not bet
        ([[13,'S'], [6,'C'], [5, 'D'], [2,'D']], {'opp_bet_on_flop':True}, [14, 9, 8, 6, 2, 2], ['D', 'H', 'D', 'C', 'H', 'H'],
         4, False, 3, {1:7, 2: 12, 3: 14, 4: 2, 5:20, 6: 11}, 'BET', True),  # someone bet -
        ([[13,'S'], [6,'C'], [5, 'D'], [2,'D']], {'opp_bet_on_flop':True}, [14, 9, 8, 6, 2, 2], ['D', 'H', 'D', 'C', 'H', 'H'],
         12, True, 3, {1:7, 2: 12, 3: 14, 4: 2, 5:20, 6: 11}, 'BET', True),  # someone 3-bet  -
        ([[13,'S'], [6,'C'], [5, 'D'], [2,'D']], {'checked_on_flop':True}, [14, 9, 8, 6, 2, 2], ['D', 'H', 'D', 'C', 'H', 'H'],
         12, True, 3, {1:2, 2: 2, 3: 0, 4: 2, 5:1.5, 6: 1},'BET',True),  # someone 3-bet

        # top set some flush on COMPLETED straight board - get it in, in all cases
        ([[9,'S'], [8,'C'], [7, 'D'], [2,'D']], {'opp_bet_on_flop':True}, [12, 9, 9, 8, 5, 5], ['D', 'H', 'D', 'C', 'H', 'H'],
         0, False, 3, {1:7, 2: 12, 3: 14, 4: 2, 5:20, 6: 11}, 'BET', True),  # not bet
        ([[9,'S'], [8,'C'], [7, 'D'], [2,'D']], {'opp_bet_on_flop':True}, [12, 9, 9, 8, 5, 5], ['D', 'H', 'D', 'C', 'H', 'H'],
         5, False, 3, {1:7, 2: 12, 3: 14, 4: 2, 5:20, 6: 11}, 'BET', True),  # someone bet
        ([[9,'S'], [8,'C'], [7, 'D'], [2,'D']], {'opp_bet_on_flop':True}, [12, 9, 9, 8, 5, 5], ['D', 'H', 'D', 'C', 'H', 'H'],
         15, True, 3, {1:7, 2: 12, 3: 14, 4: 2, 5:20, 6: 11}, 'BET', True),  # 3-bet
        ([[9,'S'], [8,'C'], [7, 'D'], [2,'D']], {'opp_bet_on_flop':True}, [12, 9, 9, 8, 5, 5], ['D', 'H', 'D', 'C', 'H', 'H'],
         15, True, 3, {1:2, 2: 2, 3: 0, 4: 2, 5:1.5, 6: 1}, 'BET', True),  # 3-bet, but SPR < 2.5
        # #
        # straight + flush draw - get it in, in all cases
        ([[13,'S'], [8,'C'], [7, 'D'], [2,'D']], {'opp_bet_on_flop':True}, [12, 10, 9, 8, 5, 5], ['D', 'H', 'D', 'C', 'H', 'H'],
         0, False, 3, {1:7, 2: 12, 3: 14, 4: 2, 5:20, 6: 11}, 'BET', False),  # not bet
        ([[13,'S'], [8,'C'], [7, 'D'], [2,'D']], {'opp_bet_on_flop':True}, [12, 10, 9, 8, 5, 5], ['D', 'H', 'D', 'C', 'H', 'H'],
         5, False, 3, {1:7, 2: 12, 3: 14, 4: 2, 5:20, 6: 11}, 'CALL', False),  # someone bet
        ([[13,'S'], [8,'C'], [7, 'D'], [2,'D']], {'opp_bet_on_flop':True}, [12, 10, 9, 8, 5, 5], ['D', 'H', 'D', 'C', 'H', 'H'],
         15, True, 3, {1:7, 2: 12, 3: 14, 4: 2, 5:20, 6: 11}, 'FOLD', False),  # 3-bet, FOLD, I think there's better spots
        ([[13,'S'], [8,'C'], [7, 'D'], [2,'D']], {'opp_bet_on_flop':True}, [12, 10, 9, 8, 5, 5], ['D', 'H', 'D', 'C', 'H', 'H'],
         15, True, 3, {1:2, 2: 2, 3: 0, 4: 2, 5:1.5, 6: 1}, 'BET', True),  # 3-bet, but SPR < 2.5
        #
        # two pair w top pair + flush draw
        ([[13,'S'], [7,'C'], [6, 'D'], [2,'D']], {'opp_bet_on_flop':True}, [13, 9, 8, 6, 3, 3], ['D', 'H', 'D', 'C', 'H', 'H'],
         0, False, 1, {1:7, 2: 12, 3: 14, 4: 2, 5:20, 6: 11}, 'BET', True),  # no one bet
        ([[13,'S'], [7,'C'], [6, 'D'], [2,'D']], {'opp_bet_on_flop':True}, [13, 9, 8, 6, 3, 3], ['D', 'H', 'D', 'C', 'H', 'H'],
         4, False, 1, {1:7, 2: 12, 3: 14, 4: 2, 5:20, 6: 11}, 'BET', True),  # someone bet
        ([[13,'S'], [7,'C'], [6, 'D'], [2,'D']], {'opp_bet_on_flop':True}, [13, 9, 8, 6, 3, 3], ['D', 'H', 'D', 'C', 'H', 'H'],
          16, True, 1, {1:7, 2: 12, 3: 14, 4: 2, 5:20, 6: 11}, 'BET', True),  # someone 3-bet
        #
        # two pair w top pair + straight draw
        ([[13,'S'], [7,'C'], [6, 'D'], [2,'D']], {'opp_bet_on_flop':True}, [13, 12, 9, 8, 6, 3], ['D', 'H', 'C', 'C', 'H', 'H'],
         0, False, 1, {1:7, 2: 12, 3: 14, 4: 2, 5:20, 6: 11}, 'BET', True),  # no bet
        ([[13,'S'], [7,'C'], [6, 'D'], [2,'D']], {'opp_bet_on_flop':True}, [13, 12, 9, 8, 6, 3], ['D', 'H', 'C', 'C', 'H', 'H'],
         4, False, 1, {1:7, 2: 12, 3: 14, 4: 2, 5:20, 6: 11}, 'BET', True),  # someone bet
        ([[13,'S'], [7,'C'], [6, 'D'], [2,'D']], {'opp_bet_on_flop':True}, [13, 12, 9, 8, 6, 3], ['D', 'H', 'C', 'C', 'H', 'H'],
         16, True, 1, {1:7, 2: 12, 3: 14, 4: 2, 5:20, 6: 11}, 'BET', True),  # someone 3-bet
        #
        # # set on completed straight - think I want to call if someone bet, better to play tight in these spots, as better spots available
        ([[13,'S'], [5,'C'], [4, 'D'], [3,'D']], {'opp_bet_on_flop':True}, [14, 14, 9, 8, 5, 5], ['D', 'H', 'H', 'H', 'H', 'H'],
         0, False, 1, {1:7, 2: 12, 3: 14, 4: 2, 5:20, 6: 11}, 'BET', True),  # no bet, semi-bluffing
        ([[13,'S'], [5,'C'], [4, 'D'], [3,'D']], {'opp_bet_on_flop':True}, [14, 14, 9, 8, 5, 5], ['D', 'H', 'H', 'H', 'H', 'H'],
         4, False, 1, {1:7, 2: 12, 3: 14, 4: 2, 5:20, 6: 11}, 'CALL', False),  # someone bet
        ([[13,'S'], [5,'C'], [4, 'D'], [3,'D']], {'opp_bet_on_flop':True}, [14, 14, 9, 8, 5, 5], ['D', 'H', 'H', 'H', 'H', 'H'],
         16, True, 1, {1:7, 2: 12, 3: 14, 4: 2, 5:20, 6: 11}, 'CALL', False),  # someone 3-bet

    ])
    def test_bot_run_scenario1(self, turn2, extra_information, num_list, suit_list, guy_to_right_bet_size,
                               has_it_been_three_bet, exp_action_on_turn, no_players_to_act_ahead_of_me,
                               SPR_of_table, exp_check_raise):
        """Nut straight one turn, and other turn one of the other combis on paper"""
        guy_to_right_bet_size = guy_to_right_bet_size
        has_it_been_three_bet = has_it_been_three_bet
        pot_size = 3.5
        total_pot_including_bets = 3.5
        my_position = 5
        num_list = num_list
        suit_list = suit_list
        big_blind = 2

        turn1, turn2 = [[7,'C'], [6,'C'], [5,'D'], [2, 'H']], turn2
        extra_information = extra_information
        no_players_to_act_ahead_of_me = no_players_to_act_ahead_of_me
        my_SPR = 10
        my_SPR_before_any_betting = 14
        player_plaques = {1:None, 2: None, 3: None, 4: None, 5:None, 6: None}
        SPR_of_table = SPR_of_table
        no_players_in_pot = 5
        am_i_in_position_to_bettor = True

        # Just filling the below with whatever to have access to AMHOF
        AMHOF = FillHandOnFlop(num_list, suit_list, [[6,'C'], [3,'C'], [2,'D']], [[12,'S'], [6,'C'], [3, 'D']], my_position, extra_information)
        AMHOF.is_straight_completed_on_flop1 = False
        AMHOF.is_straight_completed_on_flop2 = False
        hand_ratings_board1_summary, hand_ratings_board2_summary, AMHOT = self.set_up_fill_turn_ratings(num_list, suit_list, turn1, turn2)

        action_on_turn, check_raise_hand_condition = self.analyse_turn(guy_to_right_bet_size, pot_size, my_position, num_list, suit_list, big_blind,
                                                                       hand_ratings_board1_summary, hand_ratings_board2_summary, AMHOT,
                                                                       extra_information, no_players_to_act_ahead_of_me, my_SPR,
                                                                       my_SPR_before_any_betting, has_it_been_three_bet, player_plaques,SPR_of_table,
                                                                       no_players_in_pot, total_pot_including_bets, am_i_in_position_to_bettor, AMHOF)
        # breakpoint()
        assert action_on_turn == exp_action_on_turn
        assert check_raise_hand_condition == exp_check_raise
