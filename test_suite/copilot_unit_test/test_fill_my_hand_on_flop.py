import unittest
from unittest.mock import MagicMock
from analyse_my_hand_on_flop_turn_river.fill_my_hand_on_flop import FlopHelper


"""
The below unit tests are initialisation of each of the functions, but 
they also should make sense, e.g. if dry board - the input should be dry! 
Check that and you are good. 

The unit tests are calling the functions, so I don't believe we will
need specific unit tests for the function - as that is what it is below.
"""

class TestFlopHelper(unittest.TestCase):
    def is_any_board_paired_on_flop_returns_correct_values(self):
        flop_helper = FlopHelper(
            num_list=[14, 13, 12, 11, 10, 9],
            suit_list=['S', 'H', 'D', 'C', 'S', 'H'],
            flop1=[[14, 'S'], [14, 'H'], [5, 'C']],
            flop2=[[6, 'D'], [6, 'H'], [2, 'C']]
        )
        result = flop_helper.is_any_board_paired_on_flop()
        self.assertEqual(result[0], True)
        self.assertEqual(result[1], 'high')
        self.assertEqual(result[2], 14)
        self.assertEqual(result[3], True)
        self.assertEqual(result[4], 'low')
        self.assertEqual(result[5], 6)

    def is_any_board_paired_on_flop_handles_no_pairs(self):
        flop_helper = FlopHelper(
            num_list=[14, 13, 12, 11, 10, 9],
            suit_list=['S', 'H', 'D', 'C', 'S', 'H'],
            flop1=[[14, 'S'], [13, 'H'], [5, 'C']],
            flop2=[[6, 'D'], [4, 'H'], [2, 'C']]
        )
        result = flop_helper.is_any_board_paired_on_flop()
        self.assertEqual(result[0], False)
        self.assertIsNone(result[1])
        self.assertIsNone(result[2])
        self.assertEqual(result[3], False)
        self.assertIsNone(result[4])
        self.assertIsNone(result[5])

    def is_any_board_paired_on_flop_handles_edge_case_with_all_same_cards(self):
        flop_helper = FlopHelper(
            num_list=[14, 14, 14, 13, 12, 11],
            suit_list=['S', 'H', 'D', 'C', 'S', 'H'],
            flop1=[[14, 'S'], [14, 'H'], [14, 'C']],
            flop2=[[14, 'D'], [14, 'H'], [14, 'C']]
        )
        result = flop_helper.is_any_board_paired_on_flop()
        self.assertEqual(result[0], True)
        self.assertEqual(result[1], 'high')
        self.assertEqual(result[2], 14)
        self.assertEqual(result[3], True)
        self.assertEqual(result[4], 'high')
        self.assertEqual(result[5], 14)

    def board_pair_detection_on_flop1(self):
        flop1 = [[14, 'S'], [14, 'H'], [5, 'C']]
        flop2 = [[6, 'D'], [7, 'D'], [8, 'D']]
        helper = FlopHelper(
            num_list=[14, 13, 12, 11, 10, 5],
            suit_list=['S', 'C', 'H', 'D', 'S', 'H'],
            flop1=flop1,
            flop2=flop2
        )
        self.assertTrue(helper.is_board_paired_on_flop1)
        self.assertFalse(helper.is_board_paired_on_flop2)

    def made_flush_on_flop_detects_flush_on_flop1(self):
        flop_helper = FlopHelper(
            num_list=[14, 13, 12, 11, 10, 9],
            suit_list=['H', 'H', 'H', 'D', 'C', 'S'],
            flop1=[[14, 'H'], [13, 'H'], [12, 'H']],
            flop2=[[10, 'D'], [9, 'D'], [8, 'D']]
        )
        result = flop_helper.made_flush_on_flop()
        self.assertTrue(result[0])
        self.assertEqual(result[3], 'H')

    def made_flush_on_flop_detects_flush_on_flop2(self):
        flop_helper = FlopHelper(
            num_list=[14, 13, 12, 11, 10, 9],
            suit_list=['H', 'H', 'H', 'D', 'C', 'S'],
            flop1=[[14, 'H'], [13, 'H'], [12, 'C']],
            flop2=[[10, 'D'], [9, 'D'], [8, 'D']]
        )
        result = flop_helper.made_flush_on_flop()
        self.assertTrue(result[1])
        self.assertEqual(result[5], 'D')

    def made_flush_on_flop_returns_none_when_no_flush(self):
        flop_helper = FlopHelper(
            num_list=[14, 13, 12, 11, 10, 9],
            suit_list=['H', 'H', 'D', 'C', 'S', 'H'],
            flop1=[[14, 'H'], [13, 'H'], [12, 'C']],
            flop2=[[10, 'D'], [9, 'H'], [8, 'C']]
        )
        result = flop_helper.made_flush_on_flop()
        self.assertFalse(result[0])
        self.assertFalse(result[1])
        self.assertIsNone(result[3])
        self.assertIsNone(result[5])

    def made_flush_on_flop_handles_edge_case_with_mixed_suits(self):
        flop_helper = FlopHelper(
            num_list=[14, 13, 12, 11, 10, 9],
            suit_list=['H', 'D', 'C', 'S', 'H', 'D'],
            flop1=[[14, 'H'], [13, 'H'], [12, 'H']],
            flop2=[[10, 'D'], [9, 'D'], [8, 'C']]
        )
        result = flop_helper.made_flush_on_flop()
        self.assertTrue(result[0])
        self.assertEqual(result[3], 'H')
        self.assertTrue(result[1])
        self.assertEqual(result[5], 'D')

    def nut_flush_suit_flop2_returns_correct_value_when_flush_is_completed(self):
        flop_helper = FlopHelper(
            num_list=[14, 13, 12, 11, 10, 9],
            suit_list=['H', 'H', 'H', 'D', 'C', 'S'],
            flop1=[[14, 'H'], [13, 'H'], [12, 'H']],
            flop2=[[10, 'D'], [9, 'D'], [8, 'D']]
        )
        self.assertEqual(flop_helper.nut_flush_suit_flop2, 'D')

    def nut_flush_suit_flop2_is_none_when_no_flush_is_completed(self):
        flop_helper = FlopHelper(
            num_list=[14, 13, 12, 11, 10, 9],
            suit_list=['H', 'H', 'D', 'C', 'S', 'H'],
            flop1=[[14, 'H'], [13, 'H'], [12, 'C']],
            flop2=[[10, 'D'], [9, 'H'], [8, 'C']]
        )
        self.assertIsNone(flop_helper.nut_flush_suit_flop2)

    def nut_flush_suit_flop2_handles_edge_case_with_mixed_suits(self):
        flop_helper = FlopHelper(
            num_list=[14, 13, 12, 11, 10, 9],
            suit_list=['H', 'D', 'C', 'S', 'H', 'D'],
            flop1=[[14, 'H'], [13, 'H'], [12, 'H']],
            flop2=[[10, 'D'], [9, 'D'], [8, 'C']]
        )
        self.assertEqual(flop_helper.nut_flush_suit_flop2, 'D')

    def flush_completion_detection(self):
        flop1 = [[14, 'S'], [6, 'S'], [5, 'S']]
        flop2 = [[6, 'D'], [7, 'D'], [8, 'D']]
        helper = FlopHelper(
            num_list=[14, 13, 12, 11, 6, 5],
            suit_list=['S', 'S', 'S', 'H', 'D', 'C'],
            flop1=flop1,
            flop2=flop2
        )
        self.assertTrue(helper.is_flush_completed_on_flop1)
        self.assertTrue(helper.is_flush_completed_on_flop2)

    def second_nut_flush_on_flop1_detects_correct_values(self):
        flop_helper = FlopHelper(
            num_list=[14, 13, 12, 11, 10, 9],
            suit_list=['H', 'H', 'H', 'D', 'C', 'S'],
            flop1=[[14, 'H'], [13, 'H'], [12, 'H']],
            flop2=[[10, 'D'], [9, 'D'], [8, 'D']]
        )
        result = flop_helper.second_nut_flush_check_on_flop_generator
        self.assertEqual(result[0], 11)
        self.assertEqual(result[1], 'H')

    def second_nut_flush_on_flop2_detects_correct_values(self):
        flop_helper = FlopHelper(
            num_list=[14, 13, 12, 11, 10, 9],
            suit_list=['H', 'H', 'H', 'D', 'C', 'S'],
            flop1=[[14, 'H'], [13, 'H'], [12, 'C']],
            flop2=[[10, 'D'], [9, 'D'], [8, 'D']]
        )
        result = flop_helper.second_nut_flush_check_on_flop_generator
        self.assertEqual(result[2], 7)
        self.assertEqual(result[3], 'D')

    def second_nut_flush_returns_none_when_no_flush(self):
        flop_helper = FlopHelper(
            num_list=[14, 13, 12, 11, 10, 9],
            suit_list=['H', 'H', 'D', 'C', 'S', 'H'],
            flop1=[[14, 'H'], [13, 'H'], [12, 'C']],
            flop2=[[10, 'D'], [9, 'H'], [8, 'C']]
        )
        result = flop_helper.second_nut_flush_check_on_flop_generator
        self.assertIsNone(result[0])
        self.assertIsNone(result[1])
        self.assertIsNone(result[2])
        self.assertIsNone(result[3])

    def second_nut_flush_handles_edge_case_with_mixed_suits(self):
        flop_helper = FlopHelper(
            num_list=[14, 13, 12, 11, 10, 9],
            suit_list=['H', 'D', 'C', 'S', 'H', 'D'],
            flop1=[[14, 'H'], [13, 'H'], [12, 'H']],
            flop2=[[10, 'D'], [9, 'D'], [8, 'C']]
        )
        result = flop_helper.second_nut_flush_check_on_flop_generator
        self.assertEqual(result[0], 11)
        self.assertEqual(result[1], 'H')
        self.assertEqual(result[2], 7)
        self.assertEqual(result[3], 'D')

    def straight_completion_detection(self):
        flop1 = [[2, 'S'], [3, 'H'], [4, 'C']]
        flop2 = [[6, 'D'], [7, 'D'], [8, 'D']]
        helper = FlopHelper(
            num_list=[10, 9, 8, 7, 6, 5],
            suit_list=['S', 'D', 'H', 'C', 'S', 'H'],
            flop1=flop1,
            flop2=flop2
        )
        self.assertTrue(helper.is_straight_completed_on_flop1)
        self.assertTrue(helper.is_straight_completed_on_flop2)

    def made_straight_on_flop1_detects_straight(self):
        flop_helper = FlopHelper(
            num_list=[14, 13, 12, 11, 10, 9],
            suit_list=['H', 'H', 'H', 'D', 'C', 'S'],
            flop1=[[10, 'H'], [11, 'H'], [12, 'H']],
            flop2=[[6, 'D'], [7, 'D'], [8, 'D']]
        )
        result = flop_helper.made_straight_on_flop_generator
        self.assertTrue(result[0])
        self.assertEqual(result[1], [[13, 14]])

    def made_straight_on_flop2_detects_straight(self):
        flop_helper = FlopHelper(
            num_list=[14, 13, 12, 11, 10, 9],
            suit_list=['H', 'H', 'H', 'D', 'C', 'S'],
            flop1=[[2, 'H'], [3, 'H'], [4, 'H']],
            flop2=[[10, 'D'], [11, 'D'], [12, 'D']]
        )
        result = flop_helper.made_straight_on_flop_generator
        self.assertTrue(result[3])
        self.assertEqual(result[4], [[13, 14]])

    def made_straight_on_flop_returns_none_when_no_straight(self):
        flop_helper = FlopHelper(
            num_list=[14, 13, 12, 11, 10, 9],
            suit_list=['H', 'H', 'D', 'C', 'S', 'H'],
            flop1=[[2, 'H'], [5, 'H'], [9, 'C']],
            flop2=[[3, 'D'], [7, 'H'], [8, 'C']]
        )
        result = flop_helper.made_straight_on_flop_generator
        self.assertFalse(result[0])
        self.assertFalse(result[3])
        self.assertEqual(result[1], [])
        self.assertEqual(result[4], [])

    def made_straight_on_flop_handles_edge_case_with_low_straight(self):
        flop_helper = FlopHelper(
            num_list=[14, 5, 4, 3, 2, 6],
            suit_list=['H', 'D', 'C', 'S', 'H', 'D'],
            flop1=[[14, 'H'], [2, 'H'], [3, 'H']],
            flop2=[[4, 'D'], [5, 'D'], [6, 'C']]
        )
        result = flop_helper.made_straight_on_flop_generator
        self.assertTrue(result[0])
        self.assertEqual(result[1], [[4, 5]])
        self.assertTrue(result[3])
        self.assertEqual(result[4], [[7, 8]])

    def A2345_straight_completed_on_flop1_detects_A2345_straight(self):
        flop_helper = FlopHelper(
            num_list=[14, 5, 4, 3, 2, 6],
            suit_list=['H', 'D', 'C', 'S', 'H', 'D'],
            flop1=[[14, 'H'], [2, 'H'], [3, 'H']],
            flop2=[[4, 'D'], [5, 'D'], [6, 'C']]
        )
        result = flop_helper.A2345_straight_completed_on_flop()
        self.assertTrue(result[0])
        self.assertFalse(result[1])

    def A2345_straight_completed_on_flop2_detects_A2345_straight(self):
        flop_helper = FlopHelper(
            num_list=[14, 5, 4, 3, 2, 6],
            suit_list=['H', 'D', 'C', 'S', 'H', 'D'],
            flop1=[[6, 'H'], [7, 'H'], [8, 'H']],
            flop2=[[14, 'D'], [2, 'D'], [3, 'D']]
        )
        result = flop_helper.A2345_straight_completed_on_flop()
        self.assertFalse(result[0])
        self.assertTrue(result[1])

    def A2345_straight_completed_returns_false_when_no_A2345_straight(self):
        flop_helper = FlopHelper(
            num_list=[14, 13, 12, 11, 10, 9],
            suit_list=['H', 'D', 'C', 'S', 'H', 'D'],
            flop1=[[14, 'H'], [13, 'H'], [12, 'H']],
            flop2=[[10, 'D'], [9, 'D'], [8, 'D']]
        )
        result = flop_helper.A2345_straight_completed_on_flop()
        self.assertFalse(result[0])
        self.assertFalse(result[1])

    def A2345_straight_completed_handles_edge_case_with_duplicate_cards(self):
        flop_helper = FlopHelper(
            num_list=[14, 14, 5, 4, 3, 2],
            suit_list=['H', 'H', 'C', 'S', 'H', 'D'],
            flop1=[[14, 'H'], [2, 'H'], [3, 'H']],
            flop2=[[4, 'D'], [5, 'D'], [14, 'C']]
        )
        result = flop_helper.A2345_straight_completed_on_flop()
        self.assertTrue(result[0])
        self.assertFalse(result[1])

    def flush_draw_on_flop1_detects_flush_draw(self):
        flop_helper = FlopHelper(
            num_list=[14, 13, 12, 11, 10, 9],
            suit_list=['H', 'H', 'H', 'D', 'C', 'S'],
            flop1=[[14, 'H'], [13, 'H'], [12, 'D']],
            flop2=[[10, 'D'], [9, 'D'], [8, 'D']]
        )
        result = flop_helper.flush_draw_on_flop_generator
        self.assertTrue(result[0])
        self.assertEqual(result[1], 11)
        self.assertEqual(result[2], 'H')

    def flush_draw_on_flop2_detects_flush_draw(self):
        flop_helper = FlopHelper(
            num_list=[14, 13, 12, 11, 10, 9],
            suit_list=['H', 'H', 'H', 'D', 'C', 'S'],
            flop1=[[14, 'H'], [13, 'H'], [12, 'C']],
            flop2=[[10, 'D'], [9, 'D'], [8, 'D']]
        )
        result = flop_helper.flush_draw_on_flop_generator
        self.assertTrue(result[3])
        self.assertEqual(result[4], 11)
        self.assertEqual(result[5], 'D')

    def flush_draw_returns_false_when_no_flush_draw(self):
        flop_helper = FlopHelper(
            num_list=[14, 13, 12, 11, 10, 9],
            suit_list=['H', 'H', 'D', 'C', 'S', 'H'],
            flop1=[[14, 'H'], [13, 'C'], [12, 'D']],
            flop2=[[10, 'D'], [9, 'H'], [8, 'C']]
        )
        result = flop_helper.flush_draw_on_flop_generator
        self.assertFalse(result[0])
        self.assertFalse(result[3])
        self.assertIsNone(result[1])
        self.assertIsNone(result[4])

    def flush_draw_handles_edge_case_with_mixed_suits(self):
        flop_helper = FlopHelper(
            num_list=[14, 13, 12, 11, 10, 9],
            suit_list=['H', 'D', 'C', 'S', 'H', 'D'],
            flop1=[[14, 'H'], [13, 'H'], [12, 'H']],
            flop2=[[10, 'D'], [9, 'D'], [8, 'C']]
        )
        result = flop_helper.flush_draw_on_flop_generator
        self.assertTrue(result[0])
        self.assertEqual(result[1], 11)
        self.assertEqual(result[2], 'H')
        self.assertTrue(result[3])
        self.assertEqual(result[4], 11)
        self.assertEqual(result[5], 'D')

    def second_and_third_nut_flush_draw_detects_correct_values_flop1(self):
        flop_helper = FlopHelper(
            num_list=[14, 13, 12, 11, 10, 9],
            suit_list=['H', 'H', 'H', 'D', 'C', 'S'],
            flop1=[[14, 'H'], [13, 'H'], [12, 'H']],
            flop2=[[10, 'D'], [9, 'D'], [8, 'D']]
        )
        result = flop_helper.second_and_third_nut_flush_draw_generator
        self.assertEqual(result[0], 11)
        self.assertEqual(result[2], 10)

    def second_and_third_nut_flush_draw_detects_correct_values_flop2(self):
        flop_helper = FlopHelper(
            num_list=[14, 13, 12, 11, 10, 9],
            suit_list=['H', 'H', 'H', 'D', 'C', 'S'],
            flop1=[[14, 'H'], [13, 'H'], [12, 'C']],
            flop2=[[10, 'D'], [9, 'D'], [8, 'D']]
        )
        result = flop_helper.second_and_third_nut_flush_draw_generator
        self.assertEqual(result[1], 9)
        self.assertEqual(result[3], 8)

    def second_and_third_nut_flush_draw_returns_none_when_no_draw(self):
        flop_helper = FlopHelper(
            num_list=[14, 13, 12, 11, 10, 9],
            suit_list=['H', 'H', 'D', 'C', 'S', 'H'],
            flop1=[[14, 'H'], [13, 'C'], [12, 'D']],
            flop2=[[10, 'D'], [9, 'H'], [8, 'C']]
        )
        result = flop_helper.second_and_third_nut_flush_draw_generator
        self.assertIsNone(result[0])
        self.assertIsNone(result[1])
        self.assertIsNone(result[2])
        self.assertIsNone(result[3])

    def second_and_third_nut_flush_draw_handles_edge_case_with_duplicate_cards(self):
        flop_helper = FlopHelper(
            num_list=[14, 14, 13, 12, 11, 10],
            suit_list=['H', 'H', 'H', 'D', 'C', 'S'],
            flop1=[[14, 'H'], [13, 'H'], [12, 'H']],
            flop2=[[10, 'D'], [9, 'D'], [8, 'D']]
        )
        result = flop_helper.second_and_third_nut_flush_draw_generator
        self.assertEqual(result[0], 11)
        self.assertEqual(result[2], 10)

    def wrap_draw_on_flop1_detects_wrap_draw(self):
        flop_helper = FlopHelper(
            num_list=[14, 13, 12, 11, 10, 9],
            suit_list=['H', 'H', 'H', 'D', 'C', 'S'],
            flop1=[[12, 'H'], [11, 'H'], [10, 'H']],
            flop2=[[6, 'D'], [5, 'D'], [4, 'D']]
        )
        result = flop_helper.wrap_draw_on_flop_generator
        self.assertTrue(result[0])
        self.assertEqual(result[1], [[9, 8, 7], [8, 7, 6]])

    def wrap_draw_on_flop2_detects_wrap_draw(self):
        flop_helper = FlopHelper(
            num_list=[14, 13, 12, 11, 10, 9],
            suit_list=['H', 'H', 'H', 'D', 'C', 'S'],
            flop1=[[2, 'H'], [3, 'H'], [4, 'H']],
            flop2=[[12, 'D'], [11, 'D'], [10, 'D']]
        )
        result = flop_helper.wrap_draw_on_flop_generator
        self.assertTrue(result[2])
        self.assertEqual(result[3], [[9, 8, 7], [8, 7, 6]])

    def wrap_draw_returns_false_when_no_wrap_draw(self):
        flop_helper = FlopHelper(
            num_list=[14, 13, 12, 11, 10, 9],
            suit_list=['H', 'H', 'D', 'C', 'S', 'H'],
            flop1=[[2, 'H'], [5, 'H'], [9, 'C']],
            flop2=[[3, 'D'], [7, 'H'], [8, 'C']]
        )
        result = flop_helper.wrap_draw_on_flop_generator
        self.assertFalse(result[0])
        self.assertFalse(result[2])
        self.assertEqual(result[1], [])
        self.assertEqual(result[3], [])

    def wrap_draw_handles_edge_case_with_high_cards(self):
        flop_helper = FlopHelper(
            num_list=[14, 13, 12, 11, 10, 9],
            suit_list=['H', 'D', 'C', 'S', 'H', 'D'],
            flop1=[[14, 'H'], [13, 'H'], [12, 'H']],
            flop2=[[11, 'D'], [10, 'D'], [9, 'C']]
        )
        result = flop_helper.wrap_draw_on_flop_generator
        self.assertTrue(result[0])
        self.assertEqual(result[1], [[8, 7, 6]])
        self.assertTrue(result[2])
        self.assertEqual(result[3], [[8, 7, 6]])

    def two_card_straight_draw_combi_flop1_detects_valid_combinations(self):
        flop_helper = FlopHelper(
            num_list=[14, 13, 12, 11, 10, 9],
            suit_list=['H', 'H', 'H', 'D', 'C', 'S'],
            flop1=[[12, 'H'], [11, 'H'], [10, 'H']],
            flop2=[[6, 'D'], [5, 'D'], [4, 'D']]
        )
        result = flop_helper.two_card_straight_draw_combi_flop_gen
        self.assertEqual(result[0], [[9, 8], [8, 7]])

    def two_card_straight_draw_combi_flop2_detects_valid_combinations(self):
        flop_helper = FlopHelper(
            num_list=[14, 13, 12, 11, 10, 9],
            suit_list=['H', 'H', 'H', 'D', 'C', 'S'],
            flop1=[[2, 'H'], [3, 'H'], [4, 'H']],
            flop2=[[12, 'D'], [11, 'D'], [10, 'D']]
        )
        result = flop_helper.two_card_straight_draw_combi_flop_gen
        self.assertEqual(result[1], [[9, 8], [8, 7]])

    def two_card_straight_draw_combi_returns_empty_when_no_draw(self):
        flop_helper = FlopHelper(
            num_list=[14, 13, 12, 11, 10, 9],
            suit_list=['H', 'H', 'D', 'C', 'S', 'H'],
            flop1=[[2, 'H'], [5, 'H'], [9, 'C']],
            flop2=[[3, 'D'], [7, 'H'], [8, 'C']]
        )
        result = flop_helper.two_card_straight_draw_combi_flop_gen
        self.assertEqual(result[0], [])
        self.assertEqual(result[1], [])

    def two_card_straight_draw_combi_handles_edge_case_with_high_cards(self):
        flop_helper = FlopHelper(
            num_list=[14, 13, 12, 11, 10, 9],
            suit_list=['H', 'D', 'C', 'S', 'H', 'D'],
            flop1=[[14, 'H'], [13, 'H'], [12, 'H']],
            flop2=[[11, 'D'], [10, 'D'], [9, 'C']]
        )
        result = flop_helper.two_card_straight_draw_combi_flop_gen
        self.assertEqual(result[0], [[8, 7]])
        self.assertEqual(result[1], [[8, 7]])

    def nullify_straight_flush_board_pair_handles_flush_and_straight(self):
        flop_helper = FlopHelper(
            num_list=[14, 13, 12, 11, 10, 9],
            suit_list=['H', 'H', 'H', 'D', 'C', 'S'],
            flop1=[[14, 'H'], [13, 'H'], [12, 'H']],
            flop2=[[10, 'D'], [9, 'D'], [8, 'D']]
        )
        result = flop_helper.nullify_straight_flush_board_pair()
        self.assertTrue(result[0])
        self.assertTrue(result[1])
        self.assertTrue(result[2])
        self.assertTrue(result[3])

    def nullify_straight_flush_board_pair_handles_no_flush_or_straight(self):
        flop_helper = FlopHelper(
            num_list=[14, 13, 12, 11, 10, 9],
            suit_list=['H', 'D', 'C', 'S', 'H', 'D'],
            flop1=[[14, 'H'], [13, 'D'], [12, 'C']],
            flop2=[[10, 'S'], [9, 'H'], [8, 'D']]
        )
        result = flop_helper.nullify_straight_flush_board_pair()
        self.assertFalse(result[0])
        self.assertFalse(result[1])
        self.assertFalse(result[2])
        self.assertFalse(result[3])

    def nullify_straight_flush_board_pair_handles_only_flush(self):
        flop_helper = FlopHelper(
            num_list=[14, 13, 12, 11, 10, 9],
            suit_list=['H', 'H', 'H', 'H', 'H', 'H'],
            flop1=[[14, 'H'], [13, 'H'], [12, 'H']],
            flop2=[[10, 'H'], [9, 'H'], [8, 'H']]
        )
        result = flop_helper.nullify_straight_flush_board_pair()
        self.assertTrue(result[0])
        self.assertTrue(result[1])
        self.assertTrue(result[2])
        self.assertTrue(result[3])

    def nullify_straight_flush_board_pair_handles_only_straight(self):
        flop_helper = FlopHelper(
            num_list=[14, 13, 12, 11, 10, 9],
            suit_list=['H', 'D', 'C', 'S', 'H', 'D'],
            flop1=[[14, 'H'], [13, 'D'], [12, 'C']],
            flop2=[[11, 'S'], [10, 'H'], [9, 'D']]
        )
        result = flop_helper.nullify_straight_flush_board_pair()
        self.assertTrue(result[0])
        self.assertTrue(result[1])
        self.assertFalse(result[2])
        self.assertFalse(result[3])

    def dry_flop_detection(self):
        flop1 = [[2, 'S'], [9, 'H'], [14, 'C']]
        flop2 = [[6, 'D'], [7, 'H'], [8, 'C']]
        helper = FlopHelper(
            num_list=[10, 9, 8, 7, 6, 5],
            suit_list=['S', 'D', 'H', 'C', 'S', 'H'],
            flop1=flop1,
            flop2=flop2
        )
        self.assertTrue(helper.dry_flop1)
        self.assertFalse(helper.dry_flop2)

    def rainbow_flop_detection(self):
        flop1 = [[2, 'S'], [9, 'H'], [14, 'C']]
        flop2 = [[6, 'D'], [7, 'D'], [8, 'D']]
        helper = FlopHelper(
            num_list=[10, 9, 8, 7, 6, 5],
            suit_list=['S', 'D', 'H', 'C', 'S', 'H'],
            flop1=flop1,
            flop2=flop2
        )
        self.assertTrue(helper.is_flop1_rainbow)
        self.assertFalse(helper.is_flop2_rainbow)

    def flopped_top_pair_on_dry_flop1_returns_true_when_top_pair_present(self):
        flop_helper = FlopHelper(
            num_list=[14, 13, 12, 11, 10],
            suit_list=['H', 'H', 'H', 'D', 'C'],
            flop1=[[14, 'H'], [13, 'D'], [12, 'C']],
            flop2=[[10, 'S'], [9, 'H'], [8, 'D']]
        )
        flop_helper.dry_flop1 = True
        result = flop_helper.flopped_top_pair_on_dry_flop1
        self.assertTrue(result)

    def flopped_top_pair_on_dry_flop1_returns_false_when_no_top_pair(self):
        flop_helper = FlopHelper(
            num_list=[14, 13, 12, 11, 10],
            suit_list=['H', 'H', 'H', 'D', 'C'],
            flop1=[[9, 'H'], [8, 'D'], [7, 'C']],
            flop2=[[10, 'S'], [9, 'H'], [8, 'D']]
        )
        flop_helper.dry_flop1 = True
        result = flop_helper.flopped_top_pair_on_dry_flop1
        self.assertFalse(result)

    def flopped_top_pair_on_dry_flop1_returns_false_when_flop_not_dry(self):
        flop_helper = FlopHelper(
            num_list=[14, 13, 12, 11, 10],
            suit_list=['H', 'H', 'H', 'D', 'C'],
            flop1=[[14, 'H'], [13, 'H'], [12, 'H']],
            flop2=[[10, 'S'], [9, 'H'], [8, 'D']]
        )
        flop_helper.dry_flop1 = False
        result = flop_helper.flopped_top_pair_on_dry_flop1
        self.assertFalse(result)

    def flopped_top_pair_on_dry_flop1_handles_edge_case_with_duplicate_cards(self):
        flop_helper = FlopHelper(
            num_list=[14, 14, 12, 11, 10],
            suit_list=['H', 'H', 'H', 'D', 'C'],
            flop1=[[14, 'H'], [14, 'D'], [12, 'C']],
            flop2=[[10, 'S'], [9, 'H'], [8, 'D']]
        )
        flop_helper.dry_flop1 = True
        result = flop_helper.flopped_top_pair_on_dry_flop1
        self.assertTrue(result)

    def two_toned_check_returns_true_when_both_flush_and_straight_draw_present(self):
        flop_helper = FlopHelper(
            num_list=[14, 13, 12, 11, 10],
            suit_list=['H', 'H', 'H', 'D', 'C'],
            flop1=[[14, 'H'], [13, 'H'], [12, 'H']],
            flop2=[[10, 'D'], [9, 'D'], [8, 'D']]
        )
        result = flop_helper.two_toned_check()
        self.assertTrue(result[0])
        self.assertTrue(result[1])

    def two_toned_check_returns_false_when_no_flush_or_straight_draw(self):
        flop_helper = FlopHelper(
            num_list=[14, 13, 12, 11, 10],
            suit_list=['H', 'D', 'C', 'S', 'H'],
            flop1=[[14, 'H'], [13, 'D'], [12, 'C']],
            flop2=[[10, 'S'], [9, 'H'], [8, 'D']]
        )
        result = flop_helper.two_toned_check()
        self.assertFalse(result[0])
        self.assertFalse(result[1])

    def two_toned_check_handles_edge_case_with_one_gap_straight_draw(self):
        flop_helper = FlopHelper(
            num_list=[14, 13, 12, 11, 10],
            suit_list=['H', 'H', 'H', 'D', 'C'],
            flop1=[[14, 'H'], [12, 'H'], [10, 'H']],
            flop2=[[9, 'D'], [8, 'D'], [7, 'D']]
        )
        result = flop_helper.two_toned_check()
        self.assertTrue(result[0])
        self.assertTrue(result[1])

    def two_toned_check_nullifies_when_board_paired(self):
        flop_helper = FlopHelper(
            num_list=[14, 13, 12, 11, 10],
            suit_list=['H', 'H', 'H', 'D', 'C'],
            flop1=[[14, 'H'], [14, 'H'], [12, 'H']],
            flop2=[[10, 'D'], [10, 'D'], [8, 'D']]
        )
        result = flop_helper.two_toned_check()
        self.assertFalse(result[0])
        self.assertFalse(result[1])

    def flop_one_toned_lower_cards_straight_draw_returns_true_for_valid_lower_cards(self):
        flop_helper = FlopHelper(
            num_list=[14, 13, 12, 11, 10],
            suit_list=['H', 'H', 'H', 'D', 'C'],
            flop1=[[14, 'H'], [13, 'H'], [12, 'H']],
            flop2=[[10, 'D'], [9, 'D'], [8, 'D']]
        )
        result = flop_helper.flop_one_toned_lower_cards_straight_draw()
        self.assertTrue(result[0])
        self.assertTrue(result[1])

    def flop_one_toned_lower_cards_straight_draw_returns_false_for_no_lower_cards(self):
        flop_helper = FlopHelper(
            num_list=[14, 13, 12, 11, 10],
            suit_list=['H', 'H', 'H', 'D', 'C'],
            flop1=[[14, 'H'], [13, 'H'], [12, 'H']],
            flop2=[[10, 'S'], [9, 'H'], [8, 'D']]
        )
        result = flop_helper.flop_one_toned_lower_cards_straight_draw()
        self.assertFalse(result[0])
        self.assertFalse(result[1])

    def flop_one_toned_lower_cards_straight_draw_handles_edge_case_with_duplicate_suits(self):
        flop_helper = FlopHelper(
            num_list=[14, 13, 12, 11, 10],
            suit_list=['H', 'H', 'H', 'H', 'H'],
            flop1=[[14, 'H'], [13, 'H'], [12, 'H']],
            flop2=[[10, 'H'], [9, 'H'], [8, 'H']]
        )
        result = flop_helper.flop_one_toned_lower_cards_straight_draw()
        self.assertFalse(result[0])
        self.assertFalse(result[1])

    def flop_one_toned_lower_cards_straight_draw_nullifies_when_board_paired(self):
        flop_helper = FlopHelper(
            num_list=[14, 13, 12, 11, 10],
            suit_list=['H', 'H', 'H', 'D', 'C'],
            flop1=[[14, 'H'], [14, 'H'], [12, 'H']],
            flop2=[[10, 'D'], [10, 'D'], [8, 'D']]
        )
        result = flop_helper.flop_one_toned_lower_cards_straight_draw()
        self.assertFalse(result[0])
        self.assertFalse(result[1])

    def low_closed_straight_on_flop_returns_true_for_low_closed_straight(self):
        flop_helper = FlopHelper(
            num_list=[6, 5, 4, 3, 2],
            suit_list=['H', 'D', 'C', 'S', 'H'],
            flop1=[[6, 'H'], [5, 'D'], [4, 'C']],
            flop2=[[3, 'S'], [2, 'H'], [7, 'D']]
        )
        result = flop_helper.low_closed_straight_on_flop()
        self.assertTrue(result[0])
        self.assertFalse(result[1])

    def low_closed_straight_on_flop_returns_false_when_no_low_closed_straight(self):
        flop_helper = FlopHelper(
            num_list=[9, 8, 7, 6, 5],
            suit_list=['H', 'D', 'C', 'S', 'H'],
            flop1=[[9, 'H'], [8, 'D'], [7, 'C']],
            flop2=[[6, 'S'], [5, 'H'], [4, 'D']]
        )
        result = flop_helper.low_closed_straight_on_flop()
        self.assertFalse(result[0])
        self.assertFalse(result[1])

    def low_closed_straight_on_flop_handles_edge_case_with_board_pair(self):
        flop_helper = FlopHelper(
            num_list=[6, 5, 4, 3, 2],
            suit_list=['H', 'D', 'C', 'S', 'H'],
            flop1=[[6, 'H'], [6, 'D'], [4, 'C']],
            flop2=[[3, 'S'], [2, 'H'], [7, 'D']]
        )
        result = flop_helper.low_closed_straight_on_flop()
        self.assertFalse(result[0])
        self.assertFalse(result[1])

    def low_closed_straight_on_flop_nullifies_when_flush_completed(self):
        flop_helper = FlopHelper(
            num_list=[6, 5, 4, 3, 2],
            suit_list=['H', 'H', 'H', 'H', 'H'],
            flop1=[[6, 'H'], [5, 'H'], [4, 'H']],
            flop2=[[3, 'H'], [2, 'H'], [7, 'H']]
        )
        result = flop_helper.low_closed_straight_on_flop()
        self.assertFalse(result[0])
        self.assertFalse(result[1])
