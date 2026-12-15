import random
import sys, os
sys.path.insert(0, os.path.abspath(os.path.join(os.path.dirname(__file__), '..')))
from analyse_my_hand_on_flop_turn_river.fill_my_hand_on_flop import FillHandOnFlop
from analyse_my_hand_on_flop_turn_river.fill_my_hand_on_turn import FillMyHandOnTurn
from analyse_my_hand_on_flop_turn_river.analyse_my_hand_on_turn import AnalyseTurnDecision

import unittest
from unittest.mock import MagicMock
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

class TestScenarios(TestTurnScenarios, unittest.TestCase):


    def test_new_bot_run_scenario1(self):
        """

        """
        scenarios = generate_scenarios(1000)
        for scenario in scenarios:
            my_position =  scenario['my_position']
            num_list = scenario['num_list']
            suit_list = scenario['suit_list']
            big_blind = 0.2

            flop1, flop2 = scenario['flop1'], scenario['flop2']
            turn1, turn2 = scenario['turn1'], scenario['turn2']
            pot_size = scenario['pot_size']
            total_pot_incl_bets = 15.8
            biggest_bet = 0
            chips_detection = scenario['chips_detection']
            guy_to_right_bet_size = scenario['guy_to_right_bet_size']
            has_it_been_three_bet = scenario['has_it_been_three_bet']
            no_players_to_act_ahead_of_me = scenario['no_players_to_act_ahead_of_me']
            no_players_in_pot = scenario['no_players_in_pot']
            my_SPR_before_any_betting = scenario['my_SPR_before_any_betting']
            SPR_of_table_not_including_me = scenario['SPR_of_table_not_including_me']
            am_i_in_position_to_bettor = scenario['am_i_in_position_to_bettor']
            short_stack_all_in_bet = scenario['short_stack_all_in_bet']
            extra_information = scenario['extra_information']
            AMHOF = FillHandOnFlop(num_list, suit_list, flop1, flop2 , my_position, extra_information)

            hand_ratings_turn1_summary, hand_ratings_turn2_summary, AMHOT = self.set_up_fill_turn_ratings(num_list,
                                                                                                          suit_list, turn1,
                                                                                                          turn2,
                                                                                                          extra_information,
                                                                                                          AMHOF)

            action, check_raise = self.analyse_turn(
                guy_to_right_bet_size, pot_size, my_position, num_list, suit_list, big_blind,
                hand_ratings_turn1_summary, hand_ratings_turn2_summary, AMHOT,
                extra_information, no_players_to_act_ahead_of_me,
                my_SPR_before_any_betting, has_it_been_three_bet,
                no_players_in_pot, am_i_in_position_to_bettor, AMHOF, SPR_of_table_not_including_me,
                extra_information.get('pos_of_bettor_on_flop'), chips_detection, short_stack_all_in_bet)
            self.assertIn(action, ('BET', 'CALL', 'FOLD'))
            self.assertIsInstance(check_raise, bool)


def generate_scenarios(num_scenarios=10, seed=42):
    rng = random.Random(seed)
    deck = [(rank, suit) for rank in range(2, 15) for suit in "CDHS"]
    scenarios = []
    SPR_values = [0.5, 1, 3, 4, 9, 20]
    pot_size_values = [1, 4, 10, 20, 50]
    for _ in range(num_scenarios):
        my_position = rng.randint(1, 6)
        cards = rng.sample(deck, 14)
        hand = sorted(cards[:6], reverse=True)
        num_list = [rank for rank, suit in hand]
        suit_list = [suit for rank, suit in hand]
        big_blind = 0.2
        def board(deal):
            return [list(card) for card in sorted(deal, reverse=True)]

        flop1, turn1 = board(cards[6:9]), board(cards[6:10])
        flop2, turn2 = board(cards[10:13]), board(cards[10:14])
        pot_size = rng.choice(pot_size_values)
        total_pot_incl_bets = 10
        biggest_bet = 10

        guy_to_right_bet_size = rng.choice([True, False])
        has_it_been_three_bet = rng.choice([True, False]) if guy_to_right_bet_size else False
        short_stack_all_in_bet = guy_to_right_bet_size and rng.choice([True, False])
        # TODO: change hard-code of extra_information below
        extra_information = {'my_on_flop_action': 'CALL', 'i_bet_on_flop': True, 'opp_bet_on_flop': False,
                             'checked_on_flop': False, 'pos_of_bettor_on_flop': 3, 'pot_size_on_flop': 4.2,
                             'total_pot_incl_bets_on_flop': 9.0, }
        seats = range(1, 7)
        opponents = rng.sample([i for i in seats if i != my_position], rng.randint(1, 5))
        no_players_in_pot = len(opponents) + 1
        bettors = rng.sample(opponents, rng.randint(1, len(opponents))) if guy_to_right_bet_size else []
        chips_detection = {i: i in bettors for i in seats}
        no_players_to_act_ahead_of_me = rng.randint(0, len(opponents) - len(bettors))
        my_SPR_before_any_betting = rng.choice(SPR_values)
        SPR_of_table_not_including_me = {i: rng.choice(SPR_values) if i in opponents else 0 for i in seats}
        am_i_in_position_to_bettor = any(chips_detection[k] for k in chips_detection if k < my_position)

        scenario = {
            'my_position': my_position,
            'num_list': num_list,
            'suit_list': suit_list,
            'big_blind': big_blind,
            'flop1': flop1,
            'flop2': flop2,
            'pot_size': pot_size,
            'turn1': turn1,
            'turn2': turn2,
            'total_pot_incl_bets': total_pot_incl_bets,
            'biggest_bet': biggest_bet,
            'guy_to_right_bet_size': guy_to_right_bet_size,
            'has_it_been_three_bet': has_it_been_three_bet,
            'chips_detection': chips_detection,
            'no_players_to_act_ahead_of_me': no_players_to_act_ahead_of_me,
            'no_players_in_pot': no_players_in_pot,
            'my_SPR_before_any_betting': my_SPR_before_any_betting,
            'SPR_of_table_not_including_me': SPR_of_table_not_including_me,
            'am_i_in_position_to_bettor': am_i_in_position_to_bettor,
            'short_stack_all_in_bet': short_stack_all_in_bet,
            'extra_information': extra_information,
        }
        scenarios.append(scenario)
    return scenarios

class TestShortStackAllInBetAnalysis(unittest.TestCase):

    def test_short_stack_all_in_bet_analysis(self):
        # Mock objects for AMHOF and AMHOT
        AMHOF = MagicMock()
        AMHOT = MagicMock()
        # Set up hit_anything_rated_turn1/2 to True to trigger the main branch
        hit_anything_rated_turn1 = True
        hit_anything_rated_turn2 = False

        # Other parameters typical for a short stack all-in scenario
        guy_to_right_bet_size = True
        has_it_been_three_bet = False
        extra_information = {}
        SPR_of_table_not_including_me = {1: 1, 2: 2, 3: 3, 4: 1.5, 5: 2, 6: 1}
        my_SPR_before_any_betting = 2.0
        no_players_to_act_ahead_of_me = 0
        higest_SPR_of_other_players_in_pot = 2.0
        no_players_in_pot = 2
        chips_detection = {1: True, 2: False, 3: False, 4: False, 5: False, 6: False}
        my_position = 2
        in_position = True
        num_list = sorted(random.sample(range(2, 15), 6), reverse=True)
        suit_list = [random.choice(['S', 'C', 'H', 'D']) for _ in range(6)]
        big_blind = 0.2
        pot_size = 10

        # Create instance
        analyser = AnalyseTurnDecision(guy_to_right_bet_size,pot_size,
            my_position, num_list, suit_list, big_blind)

        result = analyser.short_stack_all_in_bet_analysis(
            AMHOF, AMHOT, guy_to_right_bet_size, has_it_been_three_bet,
            extra_information, SPR_of_table_not_including_me, my_SPR_before_any_betting,
            no_players_to_act_ahead_of_me, higest_SPR_of_other_players_in_pot,
            no_players_in_pot, chips_detection, my_position, in_position,
            hit_anything_rated_turn1, hit_anything_rated_turn2
        )

        # Assert expected output for this scenario
        self.assertNotEqual(result, (False, 'filler', 'filler'))

if __name__ == '__main__':
    unittest.main()