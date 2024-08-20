import pytest
import mock
from collections import Counter
from analyse_my_hand_on_flop_turn_river.analyse_my_hand_on_river import AnalyseMyHandOnRiver


stack_tracker = {1:500, 2:600, 3:100, 4:100, 5:300, 6:200}
SPR_tracker = {1:5, 2:6, 3:1, 4:1, 5:3, 6:2}
guy_to_right_bet_size = 100
positions_of_players_to_act_ahead_of_me = []
pot_size = 100
my_position = 5
num_list = [10, 7, 3, 3, 2, 2]
suit_list = ['S', 'S', 'S', 'S', 'S', 'S']
big_blind = 0.4


class TestAnalyseMyHandOnRiver:

    @pytest.mark.parametrize('river1,river2,expected', [
        # board paired highest card
        ([[14, 'S'], [14, 'C'], [6, 'S'], [6, 'C'], [3, 'S']], [[14, 'S'], [14, 'C'], [6, 'S'], [6, 'C'], [3, 'S']],
         (True, True, Counter({14: 2, 6: 2, 3: 1}), True, True, Counter({14: 2, 6: 2, 3: 1}))),
        # board paired but not highest card
        ([[14, 'S'], [13, 'C'], [6, 'S'], [6, 'C'], [3, 'S']], [[14, 'S'], [13, 'C'], [6, 'S'], [6, 'C'], [3, 'S']],
         (True, False, Counter({14: 1, 13:1, 6: 2, 3: 1}), True, False, Counter({14: 1, 13:1, 6: 2, 3: 1}))),
        # board is not paired
        ([[14, 'S'], [13, 'C'], [6, 'S'], [5, 'C'], [3, 'S']], [[14, 'S'], [13, 'C'], [6, 'S'], [5, 'C'], [3, 'S']],
         (False, False, Counter({14: 1, 13:1, 6: 1, 5:1, 3: 1}), False, False, Counter({14: 1, 13:1, 6: 1, 5:1, 3: 1}))),
    ])
    def test_did_board_pair_on_river(self, river1,river2, expected):
        amhor = AnalyseMyHandOnRiver(num_list, suit_list, river1, river2)
        actual = amhor.did_board_pair_on_river()

        assert actual == expected

    @pytest.mark.parametrize('river1,river2,did_board_pair_on_river,expected', [
        ([[14, 'S'], [8, 'C'], [6, 'S'], [6, 'C'], [3, 'S']], [[14, 'S'], [8, 'C'], [6, 'S'], [6, 'C'], [3, 'S']], False, (True, 13, 'S', True, 13, 'S')),  # flush completed on river
        ([[13, 'S'], [8, 'C'], [6, 'S'], [6, 'C'], [3, 'S']], [[13, 'S'], [8, 'C'], [6, 'S'], [6, 'C'], [3, 'S']], False, (True, 14, 'S', True, 14, 'S')),  # flush completed on river
        ([[14, 'S'], [8, 'C'], [6, 'S'], [6, 'C'], [3, 'H']], [[14, 'S'], [8, 'C'], [6, 'S'], [6, 'C'], [3, 'H']], False,  (False, None, None, False, None, None)),  # no flush completed on river
        # Test nut flush nums is on other board
        ([[13, 'S'], [8, 'C'], [6, 'S'], [5, 'C'], [3, 'S']], [[14, 'S'], [12, 'S'], [8, 'C'], [6, 'H'], [6, 'C']], False, (True, 11, 'S', False, None, None)),  # flush completed on river nut flush nums is on other board
        # Test flush completed but board paired
        ([[13, 'S'], [8, 'C'], [6, 'S'], [6, 'C'], [3, 'S']], [[14, 'S'], [12, 'S'], [8, 'C'], [6, 'H'], [6, 'C']], True, (False, None, None, False, None, None)),  # flush completed on river nut flush nums is on other board
    ])
    def test_flush_completed_on_river(self, river1, river2, did_board_pair_on_river, expected):
        amhor = AnalyseMyHandOnRiver(num_list, suit_list, river1, river2)
        amhor.did_board_pair_on_river1 = did_board_pair_on_river
        amhor.did_board_pair_on_river2 = did_board_pair_on_river
        actual = amhor.flush_completed_on_river()
        assert actual == expected

    @pytest.mark.parametrize('river,did_board_pair_on_river,did_flush_completed_on_river,expected', [
        (([[14, 'S'], [13, 'C'], [12, 'S'], [6, 'C'], [3, 'S']], [[14, 'S'], [13, 'C'], [12, 'S'], [6, 'C'], [3, 'S']]), False, False, (True, [[11, 10]], True, [[11, 10]])),  # One straight completed on river
        (([[13, 'S'], [12, 'C'], [11, 'S'], [9, 'C'], [8, 'S']], [[13, 'S'], [12, 'C'], [11, 'S'], [9, 'C'], [8, 'S']]), False, False, (True, [[14, 10], [10, 9], [13, 10], [10, 8], [12, 10], [10, 7]], True, [[14, 10], [10, 9], [13, 10], [10, 8], [12, 10], [10, 7]])),  # Many straight completed on river
        (([[10, 'S'], [7, 'C'], [6, 'S'], [2, 'C'], [2, 'S']], [[10, 'S'], [7, 'C'], [6, 'S'], [2, 'C'], [2, 'S']]), False, False, (True, [[9, 8]], True, [[9, 8]])),
        (([[10, 'S'], [9, 'C'], [6, 'S'], [2, 'C'], [2, 'S']], [[10, 'S'], [9, 'C'], [6, 'S'], [2, 'C'], [2, 'S']]), False, False, (True, [[8, 7]], True, [[8, 7]])),
        (([[10, 'S'], [8, 'C'], [6, 'S'], [2, 'C'], [2, 'S']], [[10, 'S'], [8, 'C'], [6, 'S'], [2, 'C'], [2, 'S']]), False, False, (True, [[9, 7]], True, [[9, 7]])),
        (([[10, 'S'], [9, 'C'], [7, 'S'], [2, 'C'], [2, 'S']], [[10, 'S'], [9, 'C'], [7, 'S'], [2, 'C'], [2, 'S']]), False, False, (True, [[11, 8], [8, 6]], True, [[11, 8], [8, 6]])),
        (([[10, 'S'], [9, 'C'], [8, 'S'], [2, 'C'], [2, 'S']], [[10, 'S'], [9, 'C'], [8, 'S'], [2, 'C'], [2, 'S']]), False, False, (True, [[12, 11], [11, 7], [7, 6]], True, [[12, 11], [11, 7], [7, 6]])),
        # Test that 14 gets considered as 1, if e.g. we have 14 2 3 on the flop, then consider 1, 2, 3
        (([[14, 'S'], [9, 'C'], [8, 'S'], [3, 'C'], [2, 'S']], [[14, 'S'], [9, 'C'], [8, 'S'], [3, 'C'], [2, 'S']]), False, False, (True, [[5, 4]], True, [[5, 4]])),
        (([[14, 'S'], [9, 'C'], [8, 'S'], [5, 'C'], [3, 'S']], [[14, 'S'], [9, 'C'], [8, 'S'], [5, 'C'], [3, 'S']]), False, False, (True, [[7, 6], [4, 2]], True, [[7, 6], [4, 2]])),
        (([[14, 'S'], [9, 'C'], [8, 'S'], [4, 'C'], [3, 'S']], [[14, 'S'], [9, 'C'], [8, 'S'], [4, 'C'], [3, 'S']]), False, False, (True, [[5, 2]], True, [[5, 2]])),
        (([[14, 'S'], [9, 'C'], [8, 'S'], [5, 'C'], [4, 'S']], [[14, 'S'], [9, 'C'], [8, 'S'], [5, 'C'], [4, 'S']]), False, False, (True, [[7, 6], [3, 2]], True, [[7, 6], [3, 2]])),
    ])
    def test_any_straight_completed_on_river(self, river, did_board_pair_on_river, did_flush_completed_on_river, expected):
        """
        Not that in this function we ignore flushes and board pairs - they get dealt with later on so even if there is a flush or board pair,
        if a straight completes, everything is still returned as though flush did not complete.
        """
        river1 = river[0]
        river2 = river[1]
        amhor = AnalyseMyHandOnRiver(num_list, suit_list, river1, river2)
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
        ([[10, 'S'], [10, 'C'], [7, 'S'], [2, 'C'], [2, 'S']], [[10, 'S'], [10, 'C'], [7, 'S'], [2, 'C'], [2, 'H']], True, []),  # no straight flush available
        ([[10, 'S'], [8, 'S'], [7, 'S'], [2, 'C'], [2, 'S']], [[10, 'S'], [10, 'C'], [8, 'C'], [7, 'C'], [2, 'H']], True, [[[11, 'S'], [9, 'S']], [[9, 'S'], [6, 'S']], [[11, 'C'], [9, 'C']], [[9, 'C'], [6, 'C']]]),  # straight flush available
        ])
    def test_two_card_straight_flush_combis_on_river_generator(self, river1, river2, did_flush_completed_on_river, expected):
        amhor = AnalyseMyHandOnRiver(num_list, suit_list, river1, river2)
        amhor.did_flush_completed_on_river1 = did_flush_completed_on_river
        amhor.did_flush_completed_on_river2 = did_flush_completed_on_river
        actual = amhor.two_card_straight_flush_combis_on_river_generator()

        assert actual == expected

    @pytest.mark.parametrize('num_list,river,setting_count_of_each_nums_on_river,board_pair_top_card_river,expected', [
        ([12, 12, 10, 9, 8, 7], ([[12, 'S'], [12, 'C'], [6, 'S'], [6, 'C'], [3, 'S']], [[12, 'S'], [12, 'C'], [6, 'S'], [6, 'C'], [3, 'S']]),
         Counter([12, 12, 6, 6, 3]), True,  ('quads', 'quads')),  # quads
        ([12, 10, 10, 9, 8, 6], ([[12, 'S'], [12, 'C'], [6, 'S'], [6, 'C'], [3, 'S']], [[12, 'S'], [12, 'C'], [6, 'S'], [6, 'C'], [3, 'S']]),
         Counter([12, 12, 6, 6, 3]), True, ('nut_house', 'nut_house')),  # nut_house
        ([12, 10, 10, 9, 8, 3], ([[12, 'S'], [12, 'C'], [6, 'S'], [6, 'C'], [3, 'S']], [[12, 'S'], [12, 'C'], [6, 'S'], [6, 'C'], [3, 'S']]),
         Counter([12, 12, 6, 6, 3]), True, ('some_house', 'some_house')),  # some_house
        ([14, 10, 10, 9, 3, 3], ([[12, 'S'], [12, 'C'], [6, 'S'], [6, 'C'], [3, 'S']], [[12, 'S'], [12, 'C'], [6, 'S'], [6, 'C'], [3, 'S']]),
         Counter([12, 12, 6, 6, 3]), True, ('some_house', 'some_house')),  # some_house (classing underhouse as some_house)
        ([14, 10, 9, 9, 6, 3], ([[12, 'S'], [10, 'C'], [6, 'S'], [6, 'C'], [3, 'S']], [[12, 'S'], [10, 'C'], [6, 'S'], [6, 'C'], [3, 'S']]),
         Counter([12, 10, 6, 6, 3]), False, ('some_house', 'some_house')),  # some_house
        ([12, 10, 9, 9, 6, 3], ([[12, 'S'], [10, 'C'], [6, 'S'], [6, 'C'], [3, 'S']], [[12, 'S'], [10, 'C'], [6, 'S'], [6, 'C'], [3, 'S']]),
         Counter([12, 10, 6, 6, 3]), False, ('some_house', 'some_house')),  # some_house
        ([12, 12, 9, 9, 6, 3], ([[12, 'S'], [10, 'C'], [6, 'S'], [6, 'C'], [3, 'S']], [[12, 'S'], [10, 'C'], [6, 'S'], [6, 'C'], [3, 'S']]),
         Counter([12, 10, 6, 6, 3]), False, ('over_house', 'over_house')),  # over_house
        ([12, 7, 5, 5, 4, 3], ([[11, 'C'], [10, 'S'], [5, 'C'], [2, 'S'], [2, 'C']], [[11, 'S'], [10, 'C'], [5, 'C'], [2, 'S'], [2, 'C']]),
         Counter([11, 10, 5, 2, 2]), False, ('over_house', 'over_house')),  # over_house not detected while running bot
        ([11, 11, 9, 9, 6, 2], ([[12, 'S'], [10, 'C'], [6, 'S'], [6, 'C'], [3, 'S']], [[12, 'S'], [10, 'C'], [6, 'S'], [6, 'C'], [3, 'S']]),
         Counter([12, 10, 6, 6, 3]), False, ('trips', 'trips')),  # trips
        # bot misdetected that I had some_house when I had nothing
        ([14, 13, 10, 9, 4, 3], ([[7, 'S'], [7, 'C'], [6, 'S'], [5, 'C'], [4, 'S']], [[7, 'S'], [7, 'C'], [6, 'S'], [5, 'C'], [4, 'S']]),
         Counter([7, 7, 6, 5, 4,]), True, (None, None)),  # some_house
    ])
    def test_did_i_river_quads_or_house_on_river(self, num_list, river, setting_count_of_each_nums_on_river, board_pair_top_card_river, expected):
        river1 = river[0]
        river2 = river[1]
        amhor = AnalyseMyHandOnRiver(num_list, suit_list, river1, river2)
        amhor.count_of_each_nums_on_river1 = setting_count_of_each_nums_on_river
        amhor.count_of_each_nums_on_river2 = setting_count_of_each_nums_on_river
        amhor.board_pair_top_card_river1 = board_pair_top_card_river
        amhor.board_pair_top_card_river2 = board_pair_top_card_river
        actual = amhor.did_i_river_quads_or_house_on_river()
        assert actual == expected

    @pytest.mark.parametrize('river1,river2,num_list,suit_list,expected', [
        # I rivered nut flush
        ([[14, 'S'], [13, 'S'], [12, 'S'], [6, 'C'], [3, 'S']], [[14, 'S'], [13, 'S'], [12, 'S'], [6, 'C'], [3, 'S']],
         [11, 10, 9, 8, 7, 6], ['S', 'S', 'C', 'C', 'C', 'C'], ('nut','nut')),
        # I rivered some flush
        ([[14, 'S'], [13, 'S'], [12, 'S'], [6, 'C'], [3, 'S']], [[14, 'S'], [13, 'S'], [12, 'S'], [6, 'C'], [3, 'S']],
         [10, 9, 9, 8, 7, 6], ['S', 'S', 'C', 'C', 'C', 'C'], ('some','some')),
        # I did not river flush
        ([[14, 'S'], [13, 'S'], [12, 'S'], [6, 'C'], [3, 'S']], [[14, 'S'], [13, 'S'], [12, 'S'], [6, 'C'], [3, 'S']],
         [11, 10, 9, 8, 7, 6], ['S', 'C', 'C', 'C', 'C', 'C'], (None, None)),
    ])
    def test_did_i_river_flush_on_river(self, river1,river2, num_list,suit_list, expected):
        amhor = AnalyseMyHandOnRiver(num_list, suit_list, river1, river2)
        actual = amhor.did_i_river_flush_on_river()

        assert actual == expected

    @pytest.mark.parametrize('river1,river2,num_list,suit_list,expected', [
        # I rivered nut straight
        ([[14, 'S'], [13, 'S'], [12, 'C'], [6, 'C'], [3, 'D']], [[14, 'S'], [13, 'S'], [12, 'C'], [6, 'C'], [3, 'D']],
         [11, 10, 9, 8, 7, 6], ['S', 'S', 'C', 'C', 'C', 'C'], ('nut_straight','nut_straight')),
        # I rivered some straight
        ([[13, 'S'], [12, 'S'], [11, 'C'], [6, 'C'], [3, 'D']], [[13, 'S'], [12, 'S'], [11, 'C'], [6, 'C'], [3, 'D']],
         [10, 9, 8, 7, 6, 5], ['S', 'S', 'C', 'C', 'C', 'C'], ('some_straight','some_straight')),
        # I rivered nut straight
        ([[13, 'S'], [12, 'S'], [11, 'C'], [6, 'C'], [3, 'D']], [[13, 'S'], [12, 'S'], [11, 'C'], [6, 'C'], [3, 'D']],
         [14, 10, 8, 7, 6, 5], ['S', 'S', 'C', 'C', 'C', 'C'], ('nut_straight','nut_straight')),
        # I rivered nut straight but board paired
        ([[14, 'S'], [13, 'S'], [12, 'C'], [6, 'C'], [6, 'D']], [[14, 'S'], [13, 'S'], [12, 'C'], [6, 'C'], [6, 'D']],
         [11, 10, 9, 8, 7, 6], ['S', 'S', 'C', 'C', 'C', 'C'], (False, False)),
        # I rivered nut straight but board paired
        ([[14, 'S'], [13, 'S'], [5, 'C'], [4, 'C'], [3, 'D']], [[14, 'S'], [13, 'S'], [5, 'C'], [4, 'C'], [3, 'D']],
         [14, 10, 10, 10, 10, 2], ['S', 'S', 'C', 'C', 'C', 'C'], ('some_straight','some_straight')),
        # I rivered nut straight but flush completed
        ([[14, 'S'], [13, 'S'], [12, 'S'], [6, 'C'], [6, 'D']], [[14, 'S'], [13, 'S'], [12, 'S'], [6, 'C'], [6, 'D']],
         [11, 10, 9, 8, 7, 6], ['S', 'S', 'C', 'C', 'C', 'C'], (False, False)),
    ])
    def test_did_i_river_straight_on_river(self, river1,river2, num_list,suit_list, expected):
        amhor = AnalyseMyHandOnRiver(num_list, suit_list, river1, river2)
        actual = amhor.did_i_river_straight_on_river()

        assert actual == expected

    @pytest.mark.parametrize('num_list,river,expected', [
        ([12, 12, 11, 9, 8, 6],  ([[12, 'S'], [11, 'C'], [6, 'S'], [6, 'C'], [3, 'S']], [[12, 'S'], [11, 'C'], [6, 'S'], [6, 'C'], [3, 'S']]),
         ('top', 'top')),  # top set
        ([13, 11, 11, 9, 8, 6],  ([[12, 'S'], [11, 'C'], [6, 'S'], [6, 'C'], [3, 'S']], [[12, 'S'], [11, 'C'], [6, 'S'], [6, 'C'], [3, 'S']]),
         ('middle', 'middle')),  # middle set
        ([13, 10, 11, 9, 3, 3],  ([[12, 'S'], [11, 'C'], [6, 'S'], [6, 'C'], [3, 'S']], [[12, 'S'], [11, 'C'], [6, 'S'], [6, 'C'], [3, 'S']]),
         ('bottom', 'bottom')),  # bottom set
        ([13, 10, 11, 9, 2, 2],  ([[12, 'S'], [11, 'C'], [6, 'S'], [6, 'C'], [3, 'S']], [[12, 'S'], [11, 'C'], [6, 'S'], [6, 'C'], [3, 'S']]),
         (None, None)),  # no set

    ])
    def test_did_i_river_set_on_river(self, num_list, river, expected):
        river1 = river[0]
        river2 = river[1]
        amhor = AnalyseMyHandOnRiver(num_list, suit_list, river1, river2)
        amhor.num_list = num_list
        amhor.river1 = river[0]
        amhor.river2 = river[1]
        actual = amhor.did_i_river_set_on_river()
        assert actual == expected

    @pytest.mark.parametrize('num_list,suit_list,two_card_straight_flush_on_river_combis,expected_res', [
        ([11, 10, 10, 9, 8, 6], ['C', 'S', 'S', 'C', 'S', 'S'], [[[10, 'S'], [8, 'S']], [[8, 'S'], [5, 'S']]], (True, True)),  # I have straight flush
        ([11, 10, 10, 9, 8, 5], ['C', 'C', 'C', 'C', 'S', 'S'], [[[10, 'S'], [8, 'S']], [[8, 'S'], [5, 'S']]], (True, True)),  # I have straight flush
        ([11, 10, 10, 9, 8, 6], ['C', 'S', 'S', 'C', 'C', 'S'], [[[10, 'S'], [8, 'S']], [[8, 'S'], [5, 'S']]], (False, False)),  # I DO NOT have straight flush
    ])
    def test_did_i_river_straight_flush_on_river(self, num_list, suit_list, two_card_straight_flush_on_river_combis, expected_res):
        amhor = AnalyseMyHandOnRiver(num_list, suit_list, [[14, 'S'], [8, 'C'], [6, 'S'], [6, 'C'], [6, 'H']], [[14, 'S'], [6, 'S'], [6, 'C'], [2, 'C'], [6, 'H']])
        amhor.num_list = num_list
        amhor.suit_list = suit_list
        amhor.two_card_straight_flush_on_river_combis = two_card_straight_flush_on_river_combis
        actual = amhor.did_i_river_straight_flush_on_river()
        assert actual == expected_res
