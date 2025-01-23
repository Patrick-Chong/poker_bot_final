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
                                                                                guy_to_right_bet_size, has_it_been_three_bet, no_players_in_pot, am_i_in_position_to_bettor,
                                                                                SPR_of_table)

        return action_on_turn, check_raise_hand_condition


class TestScenarios(TestTurnScenarios):

    @pytest.mark.parametrize('guy_to_right_bet_size,'
                             'pot_size,'
                             'total_pot_including_bets,my_position,'
                             'extra_information,no_players_to_act_ahead_of_me,'
                             'my_SPR,my_SPR_before_any_betting,'
                             'has_it_been_three_bet, player_plaques, SPR_of_table,'
                             'no_players_in_pot, am_i_in_position_to_bettor, action_on_turn', [
        # top set nothing complete both turns.
        (0, 3.5, 3.5, 5, {'i_bet_on_flop':True}, 2, 23, 23, False,
         {1:'blue', 2:'blue', 3: None, 4:None, 5:None, 6: None},
         {1:7, 2: 12, 3: 14, 4: 2, 5:20, 6: 11}, 5, False, 'BET'),
    ])
    def test_bot_run_scenario1(self, guy_to_right_bet_size, pot_size, total_pot_including_bets, my_position,
                               extra_information, no_players_to_act_ahead_of_me, my_SPR, my_SPR_before_any_betting,
                               has_it_been_three_bet, player_plaques, SPR_of_table, no_players_in_pot, am_i_in_position_to_bettor,
                               action_on_turn):
        """
        I'm thinking how to code out all the scenarios into one or a few functions;
        can split into all_nutted_hands and all_drawing_hands in two lists.

        Then run combinations, and can parametrize different scenarios and assert different things accoridng to the scenarios?
        Like can run one scenario across all combis, then assert what each would do.
        Then run next scenario across all combis, then assert what that would do,
        etc.

        No need to feed in turn1,turn2 and go through analye_turn, can trust that works.
        Mock AMHOT, and set what I have directly, then run it through analyse_turn and see the result!

        But then hand_ratings_board1_summary, hand_ratings_board2_summary are not filled?

        Second though could set up turns and just run them through set_up_fill_turn_ratings.

        ***************
        What I want to test is simply that in all my scenarios I will check raise get it in.
        And commit stacks.

        OK, start by writing out all the cenarios, then can run them through each functiona nd each function
        can represent one of all_nutted_hand, then can combine with other combis.
        Parametrize one turn, and the other turn is set to whatever the all_nutted_hand is
        ****************
        Keep in mind we don't consider SPR's etc here for check raising that is done in check raising function.
        Here it is purely based on your hand strength - for check raising at least.
        Scenario1: I am last to act;
            - bet into me
            - checked to me
        Scenario2: Players to act ahead:
            - bet into me
            - checked to me

        EPIPHANY!!!!!!!

        # ACTUALLY, NO NEED ANY SCENARIOS IN FACT!!! INITIALLY I THOUGHT NEED BECAUSE OF CHECK RAISING.
        BUT THAT IS CONSIDERED ELSEWHERE.
        CAN IN FACT REMOVE ALL SPR CONSIDERATIONS FROM TURN AND FLOP ANALYSIS.
        AND SPR CONSIDERATIONS.
        - ACTUALLY I DO, FOR CALLING BETS?
        - YES I DO, SO CAN REMOVE FOR ANY CHECK-RAISING CONSIDERATIONS.

        so  NO NEED TO CONSIDER ANY OF the above scenarios, because in this case I am NOT calling any bets, only:
        1) betting myself or;
        2) check raising.
        and that is considered downstream in are_check_raise_conditions_met in app.py

        (no need)Scenario3: Low SPR, say 1 < ? or something like that < 1.5 maybe?
        (I want to commit stacks, so if low SPR and my hand is strong on turn, just bet)
        Or would setting check_raise=True consider this in the check_raising section- I think so.
        So no need this low scenario-> if low scenario just BET and set check_raise=True.
        Downstream it will consider SPR and decide whether to BET.
        """
        num_list = [12, 12, 8, 8, 4, 3]
        suit_list = ['C', 'H', 'D', 'C', 'H', 'H']
        big_blind = 2

        turn1, turn2 = [[12,'C'], [10,'C'], [3,'D'], [2, 'H']], [[8,'S'], [7,'C'], [3, 'D'], [2,'D']]

        # AMHOF is added just as a filler so things don't break downstream
        AMHOF = FillHandOnFlop(num_list, suit_list, [[12,'C'], [10,'C'], [3,'D']], [[8,'S'], [7,'C'], [3, 'D']], my_position, extra_information)

        hand_ratings_board1_summary, hand_ratings_board2_summary, AMHOT = self.set_up_fill_turn_ratings(num_list, suit_list, turn1, turn2)

        action_on_turn, check_raise_hand_condition = self.analyse_turn(guy_to_right_bet_size, pot_size, my_position, num_list, suit_list, big_blind,
                                                                       hand_ratings_board1_summary, hand_ratings_board2_summary, AMHOT,
                                                                       extra_information, no_players_to_act_ahead_of_me, my_SPR,
                                                                       my_SPR_before_any_betting, has_it_been_three_bet, player_plaques,SPR_of_table,
                                                                       no_players_in_pot, total_pot_including_bets, am_i_in_position_to_bettor, AMHOF)
        assert action_on_turn == 'CALL'
        assert check_raise_hand_condition


