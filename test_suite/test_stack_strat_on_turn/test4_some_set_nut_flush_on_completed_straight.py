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

        # some set nut flush on completed straight board - still a draw so better see river
        ([[14,'S'], [12,'S'], [11, 'D'], [2,'D']], {'opp_bet_on_flop':True}, [14, 13, 12, 12, 6, 6], ['C', 'S', 'D', 'C', 'S', 'H'],
         0, False, 3, {1:7, 2: 12, 3: 14, 4: 2, 5:20, 6: 11}, 'BET', False),  # not bet
        ([[14,'S'], [12,'S'], [11, 'D'], [2,'D']], {'opp_bet_on_flop':True}, [14, 13, 12, 12, 6, 6], ['C', 'S', 'D', 'C', 'S', 'H'],
         4, False, 3, {1:7, 2: 12, 3: 14, 4: 2, 5:20, 6: 11}, 'CALL', False),  # someone bet
        ([[14,'S'], [12,'S'], [11, 'D'], [2,'D']], {'opp_bet_on_flop':True}, [14, 13, 12, 12, 6, 6], ['C', 'S', 'D', 'C', 'S', 'H'],
         14, True, 3, {1:7, 2: 12, 3: 14, 4: 2, 5:20, 6: 11}, 'FOLD', False),  # someone 3-bet
        ([[14,'S'], [12,'S'], [11, 'D'], [2,'D']], {'opp_bet_on_flop':True}, [14, 13, 12, 12, 6, 6], ['C', 'S', 'D', 'C', 'S', 'H'],
         14, True, 3, {1:2, 2: 2, 3: 0, 4: 2, 5:1.5, 6: 1}, 'BET', True),  # someone 3-bet, but my SPR < 2.5 or max SPR < 2.5

        # top set some flush on COMPLETED straight board
        ([[14,'S'], [12,'S'], [11, 'D'], [2,'D']], {'opp_bet_on_flop':True}, [14, 14, 12, 11, 6, 6], ['C', 'S', 'D', 'D', 'C', 'C'],
         0, False, 3, {1:7, 2: 12, 3: 14, 4: 2, 5:20, 6: 11}, 'BET', False),  # not bet
        ([[14,'S'], [12,'S'], [11, 'D'], [2,'D']], {'opp_bet_on_flop':True}, [14, 14, 12, 11, 6, 6], ['C', 'S', 'D', 'D', 'C', 'C'],
         4, False, 3, {1:7, 2: 12, 3: 14, 4: 2, 5:20, 6: 11}, 'CALL', False),  # someone bet
        ([[14,'S'], [12,'S'], [11, 'D'], [2,'D']], {'opp_bet_on_flop':True}, [14, 14, 12, 11, 6, 6], ['C', 'S', 'D', 'D', 'C', 'C'],
         14, True, 1, {1:7, 2: 12, 3: 14, 4: 2, 5:20, 6: 11}, 'CALL', False),  # someone 3-bet, on the fence about FOLDING, but call for now IN POSITION
        ([[14,'S'], [12,'S'], [11, 'D'], [2,'D']], {'opp_bet_on_flop':True}, [14, 14, 12, 11, 6, 6], ['C', 'S', 'D', 'D', 'C', 'C'],
         14, True, 3, {1:7, 2: 12, 3: 14, 4: 2, 5:20, 6: 11}, 'FOLD', False),  # someone 3-bet, more than 1 players to act ahead of me
        ([[14,'S'], [12,'S'], [11, 'D'], [2,'D']], {'opp_bet_on_flop':True}, [14, 14, 12, 11, 6, 6], ['C', 'S', 'D', 'D', 'C', 'C'],
         14, True, 3, {1:2, 2: 2, 3: 0, 4: 2, 5:1.5, 6: 1}, 'BET', True),  # someone 3-bet, but my SPR < 2.5 or max SPR < 2.5

        # straight + flush draw - Betting in position, call bet in position, bet in position if checked to, fold to 3-bets unless SPR < 1
        # this is a PURE DRAWING HAND - ONLY PLAY IT IN POSITION!!! FOld other time, or check it to see turn
        ([[13,'S'], [8,'C'], [7, 'D'], [2,'D']], {'opp_bet_on_flop':True}, [14, 14, 10, 9, 6, 6], ['C', 'S', 'D', 'D', 'C', 'C'],
         0, False, 3, {1:7, 2: 12, 3: 14, 4: 2, 5:20, 6: 11}, 'CALL', False),  # not bet; bet only in position checked to me
        ([[13,'S'], [8,'C'], [7, 'D'], [2,'D']], {'opp_bet_on_flop':True}, [14, 14, 10, 9, 6, 6], ['C', 'S', 'D', 'D', 'C', 'C'],
         0, False, 1, {1:7, 2: 12, 3: 14, 4: 2, 5:20, 6: 11}, 'BET', False),  # not bet; bet only in position checked to me
        ([[13,'S'], [8,'C'], [7, 'D'], [2,'D']], {'opp_bet_on_flop':True}, [14, 14, 10, 9, 6, 6], ['C', 'S', 'D', 'D', 'C', 'C'],
         5, False, 3, {1:7, 2: 12, 3: 14, 4: 2, 5:20, 6: 11}, 'FOLD', False),  # someone bet, I am OOP
        ([[13,'S'], [8,'C'], [7, 'D'], [2,'D']], {'opp_bet_on_flop':True}, [14, 14, 10, 9, 6, 6], ['C', 'S', 'D', 'D', 'C', 'C'],
         5, False, 1, {1:7, 2: 12, 3: 14, 4: 2, 5:20, 6: 11}, 'CALL', False),  # someone bet, I am IP
        ([[13,'S'], [8,'C'], [7, 'D'], [2,'D']], {'opp_bet_on_flop':True}, [14, 14, 10, 9, 6, 6], ['C', 'S', 'D', 'D', 'C', 'C'],
         15, True, 1, {1:7, 2: 12, 3: 14, 4: 2, 5:20, 6: 11}, 'FOLD', False),  # 3-bet, FOLD, there are much better spots
        ([[13,'S'], [8,'C'], [7, 'D'], [2,'D']], {'opp_bet_on_flop':True}, [14, 14, 10, 9, 6, 6], ['C', 'S', 'D', 'D', 'C', 'C'],
         15, True, 3, {1:2, 2: 2, 3: 0, 4: 2, 5:1.5, 6: 1}, 'FOLD', False),  # 3-bet, SPR's <== 2.5 still  fold, my hand is too weak.
        ([[13,'S'], [8,'C'], [7, 'D'], [2,'D']], {'opp_bet_on_flop':True}, [14, 14, 10, 9, 6, 6], ['C', 'S', 'D', 'D', 'C', 'C'],
         15, True, 3, {1:1, 2: 0.5, 3: 0, 4: 1, 5:0.3, 6: 0.2}, 'BET', True),  # 3-bet, SPR <= 1, get it in, not enough to fold

        # # two pair w top pair + some flush draw - call bet in position, bet in position if checked to, fold to 3-bets unless SPR < 1
        ([[13,'S'], [7,'C'], [5, 'D'], [2,'D']], {'opp_bet_on_flop':True}, [14, 13, 7, 6, 6, 3], ['C', 'S', 'D', 'D', 'C', 'C'],
         0, False, 1, {1:7, 2: 12, 3: 14, 4: 2, 5:20, 6: 11}, 'BET', False),  # no one bet, bet if IP checked to me else check
        ([[13,'S'], [7,'C'], [5, 'D'], [2,'D']], {'opp_bet_on_flop':True}, [14, 13, 7, 6, 6, 3], ['C', 'S', 'D', 'D', 'C', 'C'],
         4, False, 1, {1:7, 2: 12, 3: 14, 4: 2, 5:20, 6: 11}, 'CALL', False),  # someone bet, I am IP
        ([[13,'S'], [7,'C'], [5, 'D'], [2,'D']], {'opp_bet_on_flop':True}, [14, 13, 7, 6, 6, 3], ['C', 'S', 'D', 'D', 'C', 'C'],
         4, False, 3, {1:7, 2: 12, 3: 14, 4: 2, 5:20, 6: 11}, 'CALL', False),  # someone bet, I am OOP, worth a call as long as not 3-bet
        ([[13,'S'], [7,'C'], [5, 'D'], [2,'D']], {'opp_bet_on_flop':True}, [14, 13, 7, 6, 6, 3], ['C', 'S', 'D', 'D', 'C', 'C'],
          16, True, 1, {1:7, 2: 12, 3: 14, 4: 2, 5:20, 6: 11}, 'FOLD', False),  # someone 3-bet
        ([[13,'S'], [7,'C'], [5, 'D'], [2,'D']], {'opp_bet_on_flop':True}, [14, 13, 7, 6, 6, 3], ['C', 'S', 'D', 'D', 'C', 'C'],
          16, True, 1, {1:2, 2: 2, 3: 0, 4: 2, 5:1.5, 6: 1}, 'FOLD', False),  # someone 3-bet, SPR <= 2.5, still fold
        ([[13,'S'], [7,'C'], [5, 'D'], [2,'D']], {'opp_bet_on_flop':True}, [14, 13, 7, 6, 6, 3], ['C', 'S', 'D', 'D', 'C', 'C'],
          16, True, 1, {1:1, 2: 0.5, 3: 0, 4: 1, 5:0.3, 6: 0.2}, 'BET', True),  # someone 3-bet, max SPR <= 1 -> CALL/BET get it in

        # # two pair w top pair + straight draw - call bet in position, bet in position if checked to, fold to 3-bets unless SPR < 1
        ([[14,'S'], [9,'C'], [8, 'D'], [2,'D']], {'opp_bet_on_flop':True}, [14, 11, 10, 8, 6, 6], ['C', 'H', 'C', 'C', 'H', 'H'],
         0, False, 1, {1:7, 2: 12, 3: 14, 4: 2, 5:20, 6: 11}, 'BET', False),   # no one bet, bet if IP checked to me else check
        ([[14,'S'], [9,'C'], [8, 'D'], [2,'D']], {'opp_bet_on_flop':True}, [14, 11, 10, 8, 6, 6], ['C', 'H', 'C', 'C', 'H', 'H'],
         0, False, 3, {1:7, 2: 12, 3: 14, 4: 2, 5:20, 6: 11}, 'CALL', False),   # no one bet, OOP check and take free card
        ([[14,'S'], [9,'C'], [8, 'D'], [2,'D']], {'opp_bet_on_flop':True}, [14, 11, 10, 8, 6, 6], ['C', 'H', 'C', 'C', 'H', 'H'],
         4, False, 1, {1:7, 2: 12, 3: 14, 4: 2, 5:20, 6: 11}, 'CALL', False),  # someone bet, IP calling
        ([[14,'S'], [9,'C'], [8, 'D'], [2,'D']], {'opp_bet_on_flop':True}, [14, 11, 10, 8, 6, 6], ['C', 'H', 'C', 'C', 'H', 'H'],
         4, False, 3, {1:7, 2: 12, 3: 14, 4: 2, 5:20, 6: 11}, 'FOLD', False),  # OOP folding, there are better spots
        ([[14,'S'], [9,'C'], [8, 'D'], [2,'D']], {'opp_bet_on_flop':True}, [14, 11, 10, 8, 6, 6], ['C', 'H', 'C', 'C', 'H', 'H'],
         16, True, 1, {1:7, 2: 12, 3: 14, 4: 2, 5:20, 6: 11}, 'FOLD', False),  # someone 3-bet, fold in all cases
        ([[14,'S'], [9,'C'], [8, 'D'], [2,'D']], {'opp_bet_on_flop':True}, [14, 11, 10, 8, 6, 6], ['C', 'H', 'C', 'C', 'H', 'H'],
         16, True, 1, {1:2, 2: 2.2, 3: 0, 4: 2, 5:1.5, 6: 1}, 'FOLD', False),  # someone 3-bet, SPR < 2.5, still fold
        ([[14,'S'], [9,'C'], [8, 'D'], [2,'D']], {'opp_bet_on_flop':True}, [14, 11, 10, 8, 6, 6], ['C', 'H', 'C', 'C', 'H', 'H'],
         16, True, 1, {1:1, 2: 0.5, 3: 0, 4: 1, 5:0.3, 6: 0.2}, 'BET', True),  # someone 3-bet, except if SPR <= 1

        # set on completed straight - call bet in position, bet in position if checked to, fold to 3-bets unless SPR < 1
        ([[13,'S'], [5,'C'], [4, 'D'], [3,'D']], {'opp_bet_on_flop':True}, [14, 14, 10, 8, 5, 5], ['C', 'H', 'H', 'H', 'C', 'C'],
         0, False, 1, {1:7, 2: 12, 3: 14, 4: 2, 5:20, 6: 11}, 'BET', False),  # no bet, semi-bluffing
        ([[13,'S'], [5,'C'], [4, 'D'], [3,'D']], {'opp_bet_on_flop':True}, [14, 14, 10, 8, 5, 5], ['C', 'H', 'H', 'H', 'C', 'C'],
         4, False, 3, {1:7, 2: 12, 3: 14, 4: 2, 5:20, 6: 11}, 'FOLD', False),  # someone bet, I am OOP
        ([[13,'S'], [5,'C'], [4, 'D'], [3,'D']], {'opp_bet_on_flop':True}, [14, 14, 10, 8, 5, 5], ['C', 'H', 'H', 'H', 'C', 'C'],
         4, False, 1, {1:7, 2: 12, 3: 14, 4: 2, 5:20, 6: 11}, 'CALL', False),  # someone bet, I am IP
        ([[13,'S'], [5,'C'], [4, 'D'], [3,'D']], {'opp_bet_on_flop':True}, [14, 14, 10, 8, 5, 5], ['C', 'H', 'H', 'H', 'C', 'C'],
         16, True, 1, {1:7, 2: 12, 3: 14, 4: 2, 5:20, 6: 11}, 'FOLD', False),  # someone 3-bet, I am folding
        ([[13,'S'], [5,'C'], [4, 'D'], [3,'D']], {'opp_bet_on_flop':True}, [14, 14, 10, 8, 5, 5], ['C', 'H', 'H', 'H', 'C', 'C'],
         16, True, 1, {1:1, 2: 0.5, 3: 0, 4: 1, 5:0.3, 6: 0.2}, 'BET', True),  # someone 3-bet, unless SPR < 1

    ])
    def test_some_set_nut_flush_on_completed_straight(self, turn2, extra_information, num_list, suit_list, guy_to_right_bet_size,
                                                      has_it_been_three_bet, exp_action_on_turn, no_players_to_act_ahead_of_me,
                                                      SPR_of_table, exp_check_raise):
        """
        REMINDER ABOUT PLAYING DRAWS:
        As a reminder, only continue with draws in position, continue aggressively if no
        one has shown interest. If too much action, FOLD.
        OOP, take the free card, DO NOT be aggressive in any way!!!
        """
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
