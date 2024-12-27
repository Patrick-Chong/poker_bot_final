import pytest
import mock
from collections import Counter, defaultdict
from poker_bot_final.analyse_my_hand_on_flop_turn_river.fill_my_hand_on_river import FillMyHandOnRiver


stack_tracker = {1:500, 2:600, 3:100, 4:100, 5:300, 6:200}
SPR_tracker = {1:5, 2:6, 3:1, 4:1, 5:3, 6:2}
guy_to_right_bet_size = 100
positions_of_players_to_act_ahead_of_me = []
pot_size = 100
my_position = 5
num_list = [10, 7, 3, 3, 2, 2]
suit_list = ['S', 'S', 'S', 'S', 'S', 'S']
big_blind = 0.4
river1 = [[10, 'S'], [9, 'C'], [7, 'S'], [3, 'C'], [2, 'D']]
river2 = [[10, 'S'], [9, 'C'], [7, 'S'], [3, 'C'], [2, 'D']]


class TestFillMyHandOnRiver:

    @pytest.mark.parametrize('river1,river2,expected', [
        # board paired highest card
        ([[14, 'S'], [14, 'C'], [6, 'S'], [6, 'C'], [3, 'S']], [[14, 'S'], [14, 'C'], [6, 'S'], [6, 'C'], [3, 'S']],
         (True, True, Counter({14: 2, 6: 2, 3: 1}), True, True, Counter({14: 2, 6: 2, 3: 1}))),
        # board paired but not highest card
        ([[14, 'S'], [13, 'C'], [6, 'S'], [6, 'C'], [3, 'S']], [[14, 'S'], [13, 'C'], [6, 'S'], [6, 'C'], [3, 'S']],
         (True, False, Counter({14: 1, 13: 1, 6: 2, 3: 1}), True, False, Counter({14: 1, 13: 1, 6: 2, 3: 1}))),
        # board is not paired
        ([[14, 'S'], [13, 'C'], [6, 'S'], [5, 'C'], [3, 'S']], [[14, 'S'], [13, 'C'], [6, 'S'], [5, 'C'], [3, 'S']],
         (False, False, Counter({14: 1, 13: 1, 6: 1, 5: 1, 3: 1}), False, False,
          Counter({14: 1, 13: 1, 6: 1, 5: 1, 3: 1}))),
    ])
    def test_did_board_pair_on_river(self, river1, river2, expected):
        amhor = FillMyHandOnRiver(num_list, suit_list, river1, river2)
        actual = amhor.did_board_pair_on_river()
        assert actual == expected

    @pytest.mark.parametrize('river1,river2,did_board_pair_on_river,expected', [
        ([[14, 'S'], [8, 'C'], [6, 'S'], [6, 'C'], [3, 'S']], [[14, 'S'], [8, 'C'], [6, 'S'], [6, 'C'], [3, 'S']], False,
        (True, 13, 'S', True, 13, 'S')),  # flush completed on river
        ([[13, 'S'], [8, 'C'], [6, 'S'], [6, 'C'], [3, 'S']], [[13, 'S'], [8, 'C'], [6, 'S'], [6, 'C'], [3, 'S']], False,
        (True, 14, 'S', True, 14, 'S')),  # flush completed on river
        ([[14, 'S'], [8, 'C'], [6, 'S'], [6, 'C'], [3, 'H']], [[14, 'S'], [8, 'C'], [6, 'S'], [6, 'C'], [3, 'H']], False,
        (False, None, None, False, None, None)),  # no flush completed on river
        # Test nut flush nums is on other board
        ([[13, 'S'], [8, 'C'], [6, 'S'], [5, 'C'], [3, 'S']], [[14, 'S'], [12, 'S'], [8, 'C'], [6, 'H'], [6, 'C']],
         False, (True, 11, 'S', False, None, None)),  # flush completed on river nut flush nums is on other board
        # Test Nullification - flush completed but board paired
        ([[13, 'S'], [8, 'C'], [6, 'S'], [6, 'C'], [3, 'S']], [[14, 'S'], [12, 'S'], [8, 'C'], [6, 'H'], [6, 'C']], True,
        (False, None, None, False, None, None)),
    ])
    def test_flush_completed_on_river(self, river1, river2, did_board_pair_on_river, expected):
        amhor = FillMyHandOnRiver(num_list, suit_list, river1, river2)
        amhor.did_board_pair_on_river1 = did_board_pair_on_river
        amhor.did_board_pair_on_river2 = did_board_pair_on_river
        actual = amhor.flush_completed_on_river()
        assert actual == expected

    @pytest.mark.parametrize('river,did_board_pair_on_river,did_flush_completed_on_river,expected', [
        (([[14, 'S'], [13, 'C'], [12, 'S'], [6, 'C'], [3, 'S']], [[14, 'S'], [13, 'C'], [12, 'S'], [6, 'C'], [3, 'S']]),
         False, False, (True, [[11, 10]], True, [[11, 10]])),  # One straight completed on river
        (([[13, 'S'], [12, 'C'], [11, 'S'], [9, 'C'], [8, 'S']], [[13, 'S'], [12, 'C'], [11, 'S'], [9, 'C'], [8, 'S']]),
         False, False, (True, [[14, 10], [10, 9], [13, 10], [10, 8], [12, 10], [10, 7]], True,
                        [[14, 10], [10, 9], [13, 10], [10, 8], [12, 10], [10, 7]])),  # Many straight completed on river
        (([[10, 'S'], [7, 'C'], [6, 'S'], [2, 'C'], [2, 'S']], [[10, 'S'], [7, 'C'], [6, 'S'], [2, 'C'], [2, 'S']]),
         False, False, (True, [[9, 8]], True, [[9, 8]])),
        (([[10, 'S'], [9, 'C'], [6, 'S'], [2, 'C'], [2, 'S']], [[10, 'S'], [9, 'C'], [6, 'S'], [2, 'C'], [2, 'S']]),
         False, False, (True, [[8, 7]], True, [[8, 7]])),
        (([[10, 'S'], [8, 'C'], [6, 'S'], [2, 'C'], [2, 'S']], [[10, 'S'], [8, 'C'], [6, 'S'], [2, 'C'], [2, 'S']]),
         False, False, (True, [[9, 7]], True, [[9, 7]])),
        (([[10, 'S'], [9, 'C'], [7, 'S'], [2, 'C'], [2, 'S']], [[10, 'S'], [9, 'C'], [7, 'S'], [2, 'C'], [2, 'S']]),
         False, False, (True, [[11, 8], [8, 6]], True, [[11, 8], [8, 6]])),
        (([[10, 'S'], [9, 'C'], [8, 'S'], [2, 'C'], [2, 'S']], [[10, 'S'], [9, 'C'], [8, 'S'], [2, 'C'], [2, 'S']]),
         False, False, (True, [[12, 11], [11, 7], [7, 6]], True, [[12, 11], [11, 7], [7, 6]])),
        # Test that 14 gets considered as 1, if e.g. we have 14 2 3 on the flop, then consider 1, 2, 3
        (([[14, 'S'], [9, 'C'], [8, 'S'], [3, 'C'], [2, 'S']], [[14, 'S'], [9, 'C'], [8, 'S'], [3, 'C'], [2, 'S']]),
         False, False, (True, [[5, 4]], True, [[5, 4]])),
        (([[14, 'S'], [9, 'C'], [8, 'S'], [5, 'C'], [3, 'S']], [[14, 'S'], [9, 'C'], [8, 'S'], [5, 'C'], [3, 'S']]),
         False, False, (True, [[7, 6], [4, 2]], True, [[7, 6], [4, 2]])),
        (([[14, 'S'], [9, 'C'], [8, 'S'], [4, 'C'], [3, 'S']], [[14, 'S'], [9, 'C'], [8, 'S'], [4, 'C'], [3, 'S']]),
         False, False, (True, [[5, 2]], True, [[5, 2]])),
        (([[14, 'S'], [9, 'C'], [8, 'S'], [5, 'C'], [4, 'S']], [[14, 'S'], [9, 'C'], [8, 'S'], [5, 'C'], [4, 'S']]),
         False, False, (True, [[7, 6], [3, 2]], True, [[7, 6], [3, 2]])),
    ])
    def test_any_straight_completed_on_river(self, river, did_board_pair_on_river, did_flush_completed_on_river,
                                             expected):
        """
        Not that in this function we ignore flushes and board pairs - they get dealt with later on so even if there is a flush or board pair,
        if a straight completes, everything is still returned as though flush did not complete.
        """
        river1 = river[0]
        river2 = river[1]
        amhor = FillMyHandOnRiver(num_list, suit_list, river1, river2)
        amhor.river1 = river1
        amhor.river2 = river2
        amhor.did_board_pair_on_river1 = did_board_pair_on_river
        amhor.did_board_pair_on_river2 = did_board_pair_on_river
        amhor.did_flush_completed_on_river1 = did_flush_completed_on_river
        amhor.did_flush_completed_on_river2 = did_flush_completed_on_river
        actual = amhor.any_straight_completed_on_river()  # just passing in one of the rivers.
        for two_card_combi in expected[1]:
            assert two_card_combi in actual[1]
        for two_card_combi in expected[3]:
            assert two_card_combi in actual[3]
        assert expected[0] == actual[0]
        assert expected[2] == actual[2]

    @pytest.mark.parametrize('river1,river2,did_flush_completed_on_river,expected', [
        (
        [[10, 'S'], [10, 'C'], [7, 'S'], [2, 'C'], [2, 'S']], [[10, 'S'], [10, 'C'], [7, 'S'], [2, 'C'], [2, 'H']],
         True, []),  # no straight flush available
        (
        [[10, 'S'], [8, 'S'], [7, 'S'], [2, 'C'], [2, 'S']], [[10, 'S'], [10, 'C'], [8, 'C'], [7, 'C'], [2, 'H']], True,
        [[[11, 'S'], [9, 'S']], [[9, 'S'], [6, 'S']], [[11, 'C'], [9, 'C']], [[9, 'C'], [6, 'C']]]),  # straight flush available
        (
        [[10, 'S'], [8, 'C'], [7, 'S'], [2, 'C'], [2, 'S']],
        [[10, 'S'], [10, 'H'], [8, 'C'], [7, 'H'], [2, 'H']], True,
        []),  # straight but no flush completed that makes up the straight flush possible
        (
        [[10, 'S'], [8, 'C'], [7, 'S'], [2, 'C'], [2, 'S']],
        [[14, 'S'], [13, 'S'], [9, 'S'], [7, 'H'], [2, 'H']], True,
        []),  # flush completed but no straight that makes straight flush
    ])
    def test_two_card_straight_flush_combis_on_river_generator(self, river1, river2, did_flush_completed_on_river,
                                                               expected):
        amhor = FillMyHandOnRiver(num_list, suit_list, river1, river2)
        amhor.did_flush_completed_on_river1 = did_flush_completed_on_river
        amhor.did_flush_completed_on_river2 = did_flush_completed_on_river
        actual = amhor.two_card_straight_flush_combis_on_river_generator()
        assert actual == expected

    @pytest.mark.parametrize('did_flush_completed_on_river1,did_straight_complete_on_river1,did_board_pair_on_river1,'
                             'did_flush_completed_on_river2,did_straight_complete_on_river2,did_board_pair_on_river2,'
                             'expected', [
        (False, False, False, False, False, False, (True, True)),  # nothing completed on river
        (True, False, False, True, False, False, (False, False)),  # flush completed on river
        (False, True, False, False, True, False, (False, False)),  # straight completed on river
        (False, False, True, False, False, True, (False, False)),  # board paired on river
    ])
    def test_nothing_completed_on_river(self, did_flush_completed_on_river1,did_straight_complete_on_river1,did_board_pair_on_river1,
                                        did_flush_completed_on_river2,did_straight_complete_on_river2,did_board_pair_on_river2, expected):
        amhor = FillMyHandOnRiver(num_list, suit_list, river1, river2)
        amhor.did_flush_completed_on_river1 = did_flush_completed_on_river1
        amhor.did_straight_complete_on_river1 = did_straight_complete_on_river1
        amhor.did_board_pair_on_river1 = did_board_pair_on_river1
        amhor.did_flush_completed_on_river2 = did_flush_completed_on_river2
        amhor.did_straight_complete_on_river2 = did_straight_complete_on_river2
        amhor.did_board_pair_on_river2 = did_board_pair_on_river2
        actual = amhor.nothing_completed_on_river()
        assert actual == expected

    @pytest.mark.parametrize('did_board_pair_on_river1,river1_nums,'
                             'did_board_pair_on_river2,river2_nums,'
                             'num_list,expected',
                             [
                                 (False, [10, 9, 7, 3, 2], False, [10, 9, 7, 3, 2], [10, 9, 8, 7, 6, 5], (True, True, True, True)),  # I have top two pair (thus two pair with top pair too)
                                 (False, [10, 9, 7, 3, 2], False, [10, 9, 7, 3, 2], [10, 7, 6, 5, 4, 3], (False, False, True, True)),  # I have two pair with top pair but not top two pair
                                 (False, [10, 9, 7, 3, 2], False, [10, 9, 7, 3, 2], [10, 5, 5, 5, 5, 4], (False, False, False, False)),  # I have top pair but not two pair
                                 (False, [10, 9, 7, 3, 2], False, [10, 9, 7, 3, 2], [9, 7, 5, 5, 5, 4], (False, False, False, False)),  # I have two pair but not top pair
                                 (True, [10, 9, 7, 3, 3], True, [10, 9, 7, 3, 3], [10, 9, 8, 7, 6, 5], (False, False, False, False)),  # I have top two pair but board is paired
                             ])
    def test_two_pair_on_river_generator(self, did_board_pair_on_river1,river1_nums,
                                         did_board_pair_on_river2,river2_nums, num_list,expected):
        amhor = FillMyHandOnRiver(num_list, suit_list, river1, river2)
        amhor.did_board_pair_on_river1 = did_board_pair_on_river1
        amhor.river1_nums = river1_nums
        amhor.did_board_pair_on_river2 = did_board_pair_on_river2
        amhor.river2_nums = river2_nums
        amhor.num_list = num_list
        actual = amhor.two_pair_on_river()
        assert actual == expected

    @pytest.mark.parametrize('num_list,river,setting_count_of_each_nums_on_river,board_pair_top_card_river,expected', [
        ([12, 12, 10, 9, 8, 7],
         ([[12, 'S'], [12, 'C'], [6, 'S'], [6, 'C'], [3, 'S']], [[12, 'S'], [12, 'C'], [6, 'S'], [6, 'C'], [3, 'S']]),
         Counter([12, 12, 6, 6, 3]), True, ('quads', 'quads')),  # quads
        ([12, 10, 10, 9, 8, 6],
         ([[12, 'S'], [12, 'C'], [6, 'S'], [6, 'C'], [3, 'S']], [[12, 'S'], [12, 'C'], [6, 'S'], [6, 'C'], [3, 'S']]),
         Counter([12, 12, 6, 6, 3]), True, ('nut_house', 'nut_house')),  # nut_house
        ([12, 10, 10, 9, 8, 3],
         ([[12, 'S'], [12, 'C'], [6, 'S'], [6, 'C'], [3, 'S']], [[12, 'S'], [12, 'C'], [6, 'S'], [6, 'C'], [3, 'S']]),
         Counter([12, 12, 6, 6, 3]), True, ('some_house', 'some_house')),  # some_house
        ([14, 10, 10, 9, 3, 3],
         ([[12, 'S'], [12, 'C'], [6, 'S'], [6, 'C'], [3, 'S']], [[12, 'S'], [12, 'C'], [6, 'S'], [6, 'C'], [3, 'S']]),
         Counter([12, 12, 6, 6, 3]), True, ('some_house', 'some_house')),
        # some_house (classing underhouse as some_house)
        ([14, 10, 9, 9, 6, 3],
         ([[12, 'S'], [10, 'C'], [6, 'S'], [6, 'C'], [3, 'S']], [[12, 'S'], [10, 'C'], [6, 'S'], [6, 'C'], [3, 'S']]),
         Counter([12, 10, 6, 6, 3]), False, ('some_house', 'some_house')),  # some_house
        ([12, 10, 9, 9, 6, 3],
         ([[12, 'S'], [10, 'C'], [6, 'S'], [6, 'C'], [3, 'S']], [[12, 'S'], [10, 'C'], [6, 'S'], [6, 'C'], [3, 'S']]),
         Counter([12, 10, 6, 6, 3]), False, ('some_house', 'some_house')),  # some_house
        ([12, 12, 9, 9, 6, 3],
         ([[12, 'S'], [10, 'C'], [6, 'S'], [6, 'C'], [3, 'S']], [[12, 'S'], [10, 'C'], [6, 'S'], [6, 'C'], [3, 'S']]),
         Counter([12, 10, 6, 6, 3]), False, ('over_house', 'over_house')),  # over_house
        ([12, 7, 5, 5, 4, 3],
         ([[11, 'C'], [10, 'S'], [5, 'C'], [2, 'S'], [2, 'C']], [[11, 'S'], [10, 'C'], [5, 'C'], [2, 'S'], [2, 'C']]),
         Counter([11, 10, 5, 2, 2]), False, ('over_house', 'over_house')),  # over_house not detected while running bot
        ([11, 11, 9, 9, 6, 2],
         ([[12, 'S'], [10, 'C'], [6, 'S'], [6, 'C'], [3, 'S']], [[12, 'S'], [10, 'C'], [6, 'S'], [6, 'C'], [3, 'S']]),
         Counter([12, 10, 6, 6, 3]), False, ('trips', 'trips')),  # trips
        # bot misdetected that I had some_house when I had nothing
        ([14, 13, 10, 9, 4, 3],
         ([[7, 'S'], [7, 'C'], [6, 'S'], [5, 'C'], [4, 'S']], [[7, 'S'], [7, 'C'], [6, 'S'], [5, 'C'], [4, 'S']]),
         Counter([7, 7, 6, 5, 4, ]), True, (None, None)),  # some_house
    ])
    def test_did_i_river_quads_or_house_on_river(self, num_list, river, setting_count_of_each_nums_on_river,
                                                 board_pair_top_card_river, expected):
        river1 = river[0]
        river2 = river[1]
        amhor = FillMyHandOnRiver(num_list, suit_list, river1, river2)
        amhor.count_of_each_nums_on_river1 = setting_count_of_each_nums_on_river
        amhor.count_of_each_nums_on_river2 = setting_count_of_each_nums_on_river
        amhor.board_pair_top_card_river1 = board_pair_top_card_river
        amhor.board_pair_top_card_river2 = board_pair_top_card_river
        actual = amhor.did_i_river_quads_or_house_on_river()
        assert actual == expected

    @pytest.mark.parametrize('river1,river2,num_list,suit_list,expected', [
        # I rivered nut flush
        ([[14, 'S'], [13, 'S'], [12, 'S'], [6, 'C'], [3, 'S']], [[14, 'S'], [13, 'S'], [12, 'S'], [6, 'C'], [3, 'S']],
         [11, 10, 9, 8, 7, 6], ['S', 'S', 'C', 'C', 'C', 'C'], ('nut', 'nut')),
        # I rivered some flush
        ([[14, 'S'], [13, 'S'], [12, 'S'], [6, 'C'], [3, 'S']], [[14, 'S'], [13, 'S'], [12, 'S'], [6, 'C'], [3, 'S']],
         [10, 9, 9, 8, 7, 6], ['S', 'S', 'C', 'C', 'C', 'C'], ('some', 'some')),
        # I did not river flush
        ([[14, 'S'], [13, 'S'], [12, 'S'], [6, 'C'], [3, 'S']], [[14, 'S'], [13, 'S'], [12, 'S'], [6, 'C'], [3, 'S']],
         [11, 10, 9, 8, 7, 6], ['S', 'C', 'C', 'C', 'C', 'C'], (None, None)),
    ])
    def test_did_i_river_flush_on_river(self, river1, river2, num_list, suit_list, expected):
        amhor = FillMyHandOnRiver(num_list, suit_list, river1, river2)
        actual = amhor.did_i_river_flush_on_river()
        assert actual == expected

    @pytest.mark.parametrize('river1,river2,num_list,suit_list,expected', [
        # I rivered nut straight
        ([[14, 'S'], [13, 'S'], [12, 'C'], [6, 'C'], [3, 'D']], [[14, 'S'], [13, 'S'], [12, 'C'], [6, 'C'], [3, 'D']],
         [11, 10, 9, 8, 7, 6], ['S', 'S', 'C', 'C', 'C', 'C'], ('nut_straight', 'nut_straight')),
        # I rivered some straight
        ([[13, 'S'], [12, 'S'], [11, 'C'], [6, 'C'], [3, 'D']], [[13, 'S'], [12, 'S'], [11, 'C'], [6, 'C'], [3, 'D']],
         [10, 9, 8, 7, 6, 5], ['S', 'S', 'C', 'C', 'C', 'C'], ('some_straight', 'some_straight')),
        # I rivered nut straight
        ([[13, 'S'], [12, 'S'], [11, 'C'], [6, 'C'], [3, 'D']], [[13, 'S'], [12, 'S'], [11, 'C'], [6, 'C'], [3, 'D']],
         [14, 10, 8, 7, 6, 5], ['S', 'S', 'C', 'C', 'C', 'C'], ('nut_straight', 'nut_straight')),
        # I rivered nut straight but board paired -- Nullification below three tests
        ([[14, 'S'], [13, 'S'], [12, 'C'], [6, 'C'], [6, 'D']], [[14, 'S'], [13, 'S'], [12, 'C'], [6, 'C'], [6, 'D']],
         [11, 10, 9, 8, 7, 6], ['S', 'S', 'C', 'C', 'C', 'C'], (False, False)),
        # I rivered nut straight but board paired
        ([[14, 'S'], [13, 'S'], [5, 'C'], [4, 'C'], [3, 'D']], [[14, 'S'], [13, 'S'], [5, 'C'], [4, 'C'], [3, 'D']],
         [14, 10, 10, 10, 10, 2], ['S', 'S', 'C', 'C', 'C', 'C'], ('some_straight', 'some_straight')),
        # I rivered nut straight but flush completed
        ([[14, 'S'], [13, 'S'], [12, 'S'], [6, 'C'], [6, 'D']], [[14, 'S'], [13, 'S'], [12, 'S'], [6, 'C'], [6, 'D']],
         [11, 10, 9, 8, 7, 6], ['S', 'S', 'C', 'C', 'C', 'C'], (False, False)),
    ])
    def test_did_i_river_straight_on_river(self, river1, river2, num_list, suit_list, expected):
        amhor = FillMyHandOnRiver(num_list, suit_list, river1, river2)
        actual = amhor.did_i_river_straight_on_river()
        assert actual == expected

    @pytest.mark.parametrize('num_list,river,expected', [
        ([12, 12, 11, 9, 8, 6],
         ([[12, 'S'], [11, 'C'], [6, 'S'], [6, 'C'], [3, 'S']], [[12, 'S'], [11, 'C'], [6, 'S'], [6, 'C'], [3, 'S']]),
         ('top', 'top')),  # top set
        ([13, 11, 11, 9, 8, 6],
         ([[12, 'S'], [11, 'C'], [6, 'S'], [6, 'C'], [3, 'S']], [[12, 'S'], [11, 'C'], [6, 'S'], [6, 'C'], [3, 'S']]),
         ('middle', 'middle')),  # middle set
        ([13, 10, 11, 9, 3, 3],
         ([[12, 'S'], [11, 'C'], [6, 'S'], [6, 'C'], [3, 'S']], [[12, 'S'], [11, 'C'], [6, 'S'], [6, 'C'], [3, 'S']]),
         ('bottom', 'bottom')),  # bottom set
        ([13, 10, 11, 9, 2, 2],
         ([[12, 'S'], [11, 'C'], [6, 'S'], [6, 'C'], [3, 'S']], [[12, 'S'], [11, 'C'], [6, 'S'], [6, 'C'], [3, 'S']]),
         (None, None)),  # no set
    ])
    def test_did_i_river_set_on_river(self, num_list, river, expected):
        river1 = river[0]
        river2 = river[1]
        amhor = FillMyHandOnRiver(num_list, suit_list, river1, river2)
        amhor.num_list = num_list
        amhor.river1 = river[0]
        amhor.river2 = river[1]
        actual = amhor.did_i_river_set_on_river()
        assert actual == expected

    @pytest.mark.parametrize('num_list,suit_list,two_card_straight_flush_on_river_combis,expected_res', [
        ([11, 10, 10, 9, 8, 6], ['C', 'S', 'S', 'C', 'S', 'S'], [[[10, 'S'], [8, 'S']], [[8, 'S'], [5, 'S']]],
         (True, True)),  # I have straight flush
        ([11, 10, 10, 9, 8, 5], ['C', 'C', 'C', 'C', 'S', 'S'], [[[10, 'S'], [8, 'S']], [[8, 'S'], [5, 'S']]],
         (True, True)),  # I have straight flush
        ([11, 10, 10, 9, 8, 6], ['C', 'S', 'S', 'C', 'C', 'S'], [[[10, 'S'], [8, 'S']], [[8, 'S'], [5, 'S']]],
         (False, False)),  # I DO NOT have straight flush
    ])
    def test_did_i_river_straight_flush_on_river(self, num_list, suit_list, two_card_straight_flush_on_river_combis,
                                                 expected_res):
        amhor = FillMyHandOnRiver(num_list, suit_list, [[14, 'S'], [8, 'C'], [6, 'S'], [6, 'C'], [6, 'H']],
                                     [[14, 'S'], [6, 'S'], [6, 'C'], [2, 'C'], [6, 'H']])
        amhor.num_list = num_list
        amhor.suit_list = suit_list
        amhor.two_card_straight_flush_on_river_combis = two_card_straight_flush_on_river_combis
        actual = amhor.did_i_river_straight_flush_on_river()
        assert actual == expected_res

    @pytest.mark.parametrize('did_i_river_set_on_river1,nothing_completed_river1,'
                             'did_i_river_set_on_river2,nothing_completed_river2,'
                             'expected_res', [
        (('top', True, 'top', True, (True, True, True, True))),  # I have top set with nothing completed
        (('middle', True, 'middle', True, (False, False, True, True))),  # I have some set with nothing completed
        ((False, True, False, True, (False, False, False, False))),  # I do not have a set
        ((True, False, True, False, (False, False, False, False))),  # I have a set but something is completed
    ])
    def test_set_nothing_complete_river1(self, did_i_river_set_on_river1,nothing_completed_river1,
                                         did_i_river_set_on_river2,nothing_completed_river2, expected_res):
        amhor = FillMyHandOnRiver(num_list, suit_list, [[14, 'S'], [8, 'C'], [6, 'S'], [6, 'C'], [6, 'H']],
                                  [[14, 'S'], [6, 'S'], [6, 'C'], [2, 'C'], [6, 'H']])
        amhor.did_i_river_set_on_river1 = did_i_river_set_on_river1
        amhor.nothing_completed_river1 = nothing_completed_river1
        amhor.did_i_river_set_on_river2 = did_i_river_set_on_river2
        amhor.nothing_completed_river2 = nothing_completed_river2
        actual = amhor.set_nothing_complete_river1()
        assert actual == expected_res

    @pytest.mark.parametrize('top_two_pair_on_river1,nothing_completed_river1,'
                             'top_two_pair_on_river2,nothing_completed_river2,'
                             'two_pair_with_top_pair_river1,two_pair_with_top_pair_river2,'
                             'expected_res', [
                                 ((True, True, True, True, False, False, (True, True, False, False))),  # I rivered top two pair nothing completed
                                 ((False, True, False, True, True, True, (False, False, True, True))), # I rivered  two pair with top pair nothing complete
                                 ((True, False, True, False, True, True, (False, False, False, False))),  # I rivered top two pair and two pair with top pair but something completed
                             ])
    def test_river_two_pair_nothing_complete(self,top_two_pair_on_river1,nothing_completed_river1,
                                             top_two_pair_on_river2,nothing_completed_river2,
                                             two_pair_with_top_pair_river1,two_pair_with_top_pair_river2, expected_res):
        amhor = FillMyHandOnRiver(num_list, suit_list, [[14, 'S'], [8, 'C'], [6, 'S'], [6, 'C'], [6, 'H']],
                                  [[14, 'S'], [6, 'S'], [6, 'C'], [2, 'C'], [6, 'H']])
        amhor.top_two_pair_on_river1 = top_two_pair_on_river1
        amhor.nothing_completed_river1 = nothing_completed_river1
        amhor.top_two_pair_on_river2 = top_two_pair_on_river2
        amhor.nothing_completed_river2 = nothing_completed_river2
        amhor.two_pair_with_top_pair_river1 = two_pair_with_top_pair_river1
        amhor.two_pair_with_top_pair_river2 = two_pair_with_top_pair_river2
        actual = amhor.river_two_pair_nothing_complete()
        assert actual == expected_res

    @pytest.mark.parametrize('did_board_pair_on_river1,river1,'
                             'did_board_pair_on_river2,river2,'
                             'num_list,expected_res,', [
                                 ((True, [[14, 'S'], [14, 'C'], [7, 'H'], [3, 'D'], [2, 'S']], False,
                                   [[14, 'S'], [13, 'C'], [5, 'H'], [4, 'D'], [3, 'S']],
                                   [14, 13, 12, 11, 10, 2], (True, False))), # I rivered nut_house_non_shared_river1
                                ((False, [[14, 'S'], [13, 'C'], [5, 'H'], [4, 'D'], [3, 'S']], True,
                                  [[14, 'S'], [14, 'C'], [7, 'H'], [3, 'D'], [2, 'S']],
                                  [14, 13, 12, 11, 10, 2], (False, True))),  # I rivered nut_house_non_shared_river2
                                ((True, [[14, 'S'], [14, 'C'], [7, 'H'], [3, 'D'], [2, 'S']], True,
                                  [[13, 'S'], [13, 'C'], [5, 'H'], [4, 'D'], [3, 'S']],
                                  [14, 7, 12, 11, 10, 2], (False, False))),  # I rivered nut_house but it could be shared
                                ((True, [[14, 'S'], [14, 'C'], [7, 'H'], [3, 'D'], [2, 'S']], True,
                                  [[14, 'S'], [13, 'C'], [5, 'H'], [4, 'D'], [3, 'S']],
                                  [13, 13, 12, 11, 10, 2], (False, False))),  # There is nut_house_non_shared but I dont have it
                             ])
    def test_rivered_nut_house_non_shared(self, did_board_pair_on_river1,river1, did_board_pair_on_river2,river2,
                                          num_list,expected_res):
        amhor = FillMyHandOnRiver(num_list, suit_list, river1, river2)
        amhor.did_board_pair_on_river1 = did_board_pair_on_river1
        amhor.did_board_pair_on_river2 = did_board_pair_on_river2
        amhor.num_list = num_list
        actual = amhor.rivered_nut_house_non_shared()
        assert actual == expected_res

    @pytest.mark.parametrize('did_i_river_flush_on_river1,did_i_river_straight_on_river1,'
                             'did_i_river_set_nothing_complete_river1, expected_res', [
                                 ('nut', 'nut_straight', True, (True, True, True, True)),  # setting one from each group to True
                                 (False, False, False, (False, False, False, False)),  # setting all to False
                             ])

    def test_hand_ratings_river1_summary(self, did_i_river_flush_on_river1,did_i_river_straight_on_river1,
                                            did_i_river_set_nothing_complete_river1, expected_res):
        amhor = FillMyHandOnRiver(num_list, suit_list, river1, river2)
        amhor.did_i_river_flush_on_river1 = did_i_river_flush_on_river1
        amhor.did_i_river_straight_on_river1 = did_i_river_straight_on_river1
        amhor.did_i_river_set_nothing_complete_river1 = did_i_river_set_nothing_complete_river1

        actual_res = amhor.my_hand_ratings_on_both_rivers()
        hand_ratings_river1_summary = actual_res[2]

        # N.B. don't change order of the below it matters.
        assert hand_ratings_river1_summary.get('non_shared_nuts') == expected_res[0]
        assert hand_ratings_river1_summary.get('shared_nuts') == expected_res[1]
        assert hand_ratings_river1_summary.get('sth_strong_nothing_completed_on_river') == expected_res[2]
        assert hand_ratings_river1_summary.get('sth_strong_completed_on_river') == expected_res[3]

    @pytest.mark.parametrize('did_i_river_flush_on_river2,did_i_river_straight_on_river2,'
                             'did_i_river_set_nothing_complete_river2, expected_res', [
                                 ('nut', 'nut_straight', True, (True, True, True, True)),
                                 # setting one from each group to True
                                 (False, False, False, (False, False, False, False)),  # setting all to False
                             ])
    def test_hand_ratings_river2_summary(self, did_i_river_flush_on_river2, did_i_river_straight_on_river2,
                                         did_i_river_set_nothing_complete_river2, expected_res):
        amhor = FillMyHandOnRiver(num_list, suit_list, river1, river2)
        amhor.did_i_river_flush_on_river2 = did_i_river_flush_on_river2
        amhor.did_i_river_straight_on_river2 = did_i_river_straight_on_river2
        amhor.did_i_river_set_nothing_complete_river2 = did_i_river_set_nothing_complete_river2

        actual_res = amhor.my_hand_ratings_on_both_rivers()
        hand_ratings_river2_summary = actual_res[3]

        # N.B. don't change order of the below it matters.
        assert hand_ratings_river2_summary.get('non_shared_nuts') == expected_res[0]
        assert hand_ratings_river2_summary.get('shared_nuts') == expected_res[1]
        assert hand_ratings_river2_summary.get('sth_strong_nothing_completed_on_river') == expected_res[2]
        assert hand_ratings_river2_summary.get('sth_strong_completed_on_river') == expected_res[3]

    @pytest.mark.parametrize('did_i_river_flush_on_river, did_i_river_quads_or_house_on_river,'
                             'did_i_river_straight_flush_river,rivered_nut_house_non_shared_river,'
                             'expected_res', [
                                 ('nut', 'over_house', True, True, (True, True, False, True, True)),
                                 ('nut', 'quads', True, True, (True, False, True, True, True)),
                                 ('nut', 'nut_house', True, True, (True, False, False, True, True)),
                             ])
    def test_hand_ratings_river_non_shared_nuts(self, did_i_river_flush_on_river, did_i_river_quads_or_house_on_river,
                                                 did_i_river_straight_flush_river,rivered_nut_house_non_shared_river,
                                                 expected_res
                                     ):
        amhor = FillMyHandOnRiver(num_list, suit_list, river1, river2)
        amhor.did_i_river_flush_on_river1 = did_i_river_flush_on_river
        amhor.did_i_river_quads_or_house_on_river1 = did_i_river_quads_or_house_on_river
        amhor.did_i_river_straight_flush_river1 = did_i_river_straight_flush_river
        amhor.rivered_nut_house_non_shared_river1 = rivered_nut_house_non_shared_river
        amhor.did_i_river_flush_on_river2 = did_i_river_flush_on_river
        amhor.did_i_river_quads_or_house_on_river2 = did_i_river_quads_or_house_on_river
        amhor.did_i_river_straight_flush_river2 = did_i_river_straight_flush_river
        amhor.rivered_nut_house_non_shared_river2 = rivered_nut_house_non_shared_river

        expected_results = defaultdict(str)
        expected_results['nut_flush'] = expected_res[0]
        expected_results['overhouse'] = expected_res[1]
        expected_results['quads'] = expected_res[2]
        expected_results['straight_flush'] = expected_res[3]
        expected_results['non_shared_house'] = expected_res[4]


        actual_res = amhor.my_hand_ratings_on_both_rivers()
        hand_ratings_river1 = actual_res[0]
        hand_ratings_river2 = actual_res[1]
        for hand in expected_results:
            assert hand_ratings_river1['non_shared_nuts'][hand] == expected_results[hand]
            assert hand_ratings_river2['non_shared_nuts'][hand] == expected_results[hand]

    @pytest.mark.parametrize('did_i_river_straight_on_river, expected_res', [
                                 ('nut_straight', True),
                                 ('some_straight', False),
                                 (False, False),
                             ])
    def test_hand_ratings_river_shared_nuts(self, did_i_river_straight_on_river, expected_res):
        amhor = FillMyHandOnRiver(num_list, suit_list, river1, river2)
        amhor.did_i_river_straight_on_river1 = did_i_river_straight_on_river
        amhor.did_i_river_straight_on_river2 = did_i_river_straight_on_river

        expected_results = defaultdict(str)
        expected_results['nut_straight'] = expected_res

        actual_res = amhor.my_hand_ratings_on_both_rivers()
        hand_ratings_river1 = actual_res[0]
        hand_ratings_river2 = actual_res[1]
        for hand in expected_results:
            assert hand_ratings_river1['shared_nuts'][hand] == expected_results[hand]
            assert hand_ratings_river2['shared_nuts'][hand] == expected_results[hand]

    @pytest.mark.parametrize('did_i_river_set_nothing_complete_river,'
                             'did_i_river_top_two_pair_nothing_complete_river,'
                             'expected_res', [
        (True, True,(True, True)),
        (False, True, (False, True)),
        (True, False, (True, False)),
    ])
    def test_hand_ratings_river_sth_strong_nothing_completed_on_river(self, did_i_river_set_nothing_complete_river,
                                                                      did_i_river_top_two_pair_nothing_complete_river,
                                                                      expected_res):
        amhor = FillMyHandOnRiver(num_list, suit_list, river1, river2)
        amhor.did_i_river_set_nothing_complete_river1 = did_i_river_set_nothing_complete_river
        amhor.did_i_river_top_two_pair_nothing_complete_river1 = did_i_river_top_two_pair_nothing_complete_river

        amhor.did_i_river_set_nothing_complete_river2 = did_i_river_set_nothing_complete_river
        amhor.did_i_river_top_two_pair_nothing_complete_river2 = did_i_river_top_two_pair_nothing_complete_river

        expected_results = defaultdict(str)
        expected_results['any_set_nothing_complete'] = expected_res[0]
        expected_results['top_two_pair_nothing_complete'] = expected_res[1]

        actual_res = amhor.my_hand_ratings_on_both_rivers()
        hand_ratings_river1 = actual_res[0]
        hand_ratings_river2 = actual_res[1]
        for hand in expected_results:
            assert hand_ratings_river1['sth_strong_nothing_completed_on_river'][hand] == expected_results[hand]
            assert hand_ratings_river2['sth_strong_nothing_completed_on_river'][hand] == expected_results[hand]


    @pytest.mark.parametrize('did_i_river_quads_or_house_on_river,'
                             'did_i_river_flush_on_river,'
                             'did_i_river_straight_on_river,'
                             'expected_res', [
                                # I'll just test lots of different combis
                                # rivered trips and some straight
                                ('trips', True, 'some_straight', (True, False, True, True)),
                                ('some_house', False, False, (False, True, False, False)),
                                (False, False, False, (False, False, False, False)),
                             ])
    def test_hand_ratings_river_sth_strong_completed_on_river(self, did_i_river_quads_or_house_on_river,
                                                              did_i_river_flush_on_river,
                                                              did_i_river_straight_on_river,
                                                              expected_res):
        amhor = FillMyHandOnRiver(num_list, suit_list, river1, river2)
        amhor.did_i_river_quads_or_house_on_river1 = did_i_river_quads_or_house_on_river
        amhor.did_i_river_flush_on_river1 = did_i_river_flush_on_river
        amhor.did_i_river_straight_on_river1 = did_i_river_straight_on_river

        amhor.did_i_river_quads_or_house_on_river2 = did_i_river_quads_or_house_on_river
        amhor.did_i_river_flush_on_river2 = did_i_river_flush_on_river
        amhor.did_i_river_straight_on_river2 = did_i_river_straight_on_river

        expected_results = defaultdict(str)
        expected_results['trips'] = expected_res[0]
        expected_results['some_house'] = expected_res[1]
        expected_results['some_flush_made_on_river'] = expected_res[2]
        expected_results['non_nut_straight_made_on_river_no_straights_avail_on_turn'] = expected_res[3]

        actual_res = amhor.my_hand_ratings_on_both_rivers()
        hand_ratings_river1 = actual_res[0]
        hand_ratings_river2 = actual_res[1]
        for hand in expected_results:
            assert hand_ratings_river1['sth_strong_completed_on_river'][hand] == expected_results[hand]
            assert hand_ratings_river2['sth_strong_completed_on_river'][hand] == expected_results[hand]

    def test_flow_of_class_TestFillMyHandOnRiver(self):

        amhor = FillMyHandOnRiver(num_list, suit_list, river1, river2)
        amhor.did_board_pair_on_river()
        amhor.flush_completed_on_river()
        amhor.any_straight_completed_on_river()
        amhor.two_card_straight_flush_combis_on_river_generator()
        amhor.nothing_completed_on_river()
        amhor.two_pair_on_river()
        amhor.did_i_river_quads_or_house_on_river()
        amhor.did_i_river_flush_on_river()
        amhor.did_i_river_straight_on_river()
        amhor.did_i_river_set_on_river()
        amhor.did_i_river_set_on_river1
        amhor.did_i_river_set_on_river2
        amhor.did_i_river_straight_flush_on_river()
        amhor.set_nothing_complete_river1()
        amhor.river_two_pair_nothing_complete()
        amhor.rivered_nut_house_non_shared()