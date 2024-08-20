"""
In this test package I will write unit tests to make sure that all the functions input and output what I'd expect.

Also, I will test how long it takes to run each of the classes- as timing is crucial when running the bot in real time.
"""
import pytest
import mock
from analyse_my_hand_on_flop_turn_river.analyse_my_hand_on_flop import FlopHelper, AnalyseMyHandOnFlop, AnalyseFlopDecision


class TestFlopHelper:

    @pytest.mark.parametrize('flop,expected_output', [
        ([[14, 'S'], [6, 'S'], [6, 'C']], [True, 'low']),
        ([[14, 'S'], [14, 'S'], [5, 'C']], [True, 'high']),
        ([[14, 'S'], [13, 'S'], [5, 'C']], [False, None]),
    ])
    @mock.patch('flop_turn_river_cards.TheFlop.detect_flop_nums_and_suit')
    def test_is_any_board_paired_on_flop(self, mock_detect_turn_nums_and_suit, flop, expected_output):
        x = FlopHelper([10, 10, 10, 10, 10, 10], ['S', 'S', 'S', 'S', 'S', 'S'], flop, flop)
        actual_output = x.is_any_board_paired_on_flop()
        assert actual_output[0] == expected_output[0]
        assert actual_output[1] == expected_output[1]

    @pytest.mark.parametrize('flop1,flop2,expected_output', [
        ([[14, 'S'], [6, 'S'], [5, 'S']], [[14, 'S'], [6, 'S'], [5, 'S']], (True, True, 13, 'S', 13, 'S')),
        ([[13, 'S'], [6, 'S'], [5, 'S']], [[13, 'S'], [6, 'S'], [5, 'S']], (True, True, 14, 'S', 14, 'S')),
        ([[14, 'S'], [13, 'S'], [5, 'S']], [[14, 'S'], [13, 'S'], [5, 'S']], (True, True, 12, 'S', 12, 'S')),
        ([[14, 'S'], [13, 'S'], [12, 'S']], [[14, 'S'], [13, 'S'], [12, 'S']], (True, True, 11, 'S', 11, 'S')),
        ([[14, 'S'], [7, 'S'], [6, 'S']], [[14, 'S'], [7, 'S'], [6, 'S']], (True, True, 13, 'S', 13, 'S')),
        # Test what happens if nut flush card is on other board!
        ([[14, 'S'], [13, 'S'], [12, 'S']], [[11, 'S'], [10, 'S'], [2, 'S']], (True, True, 9, 'S', 9, 'S')),
        ([[14, 'S'], [13, 'S'], [12, 'S']], [[11, 'C'], [10, 'C'], [11, 'S']], (True, False, 10, 'S', None, None)),
        ([[14, 'S'], [13, 'S'], [6, 'S']], [[14, 'S'], [13, 'S'], [6, 'S']], (True, True, 12, 'S', 12, 'S')),
        # no flush
        ([[14, 'S'], [13, 'C'], [6, 'C']], [[14, 'S'], [13, 'C'], [6, 'C']], (False, False, None, None, None, None)),
    ])
    @mock.patch('flop_turn_river_cards.TheFlop.detect_flop_nums_and_suit')
    def test_made_flush_on_flop(self, mock_detect_turn_nums_and_suit, flop1, flop2, expected_output):
        x = FlopHelper([10, 10, 10, 10, 10, 10], ['S', 'S', 'S', 'S', 'S', 'S'], flop1, flop2)
        actual_output = x.made_flush_on_flop()
        assert actual_output == expected_output

    @pytest.mark.parametrize('flop,is_flush_completed_on_flop,expected_output', [
        ([[9, 'C'], [7, 'S'], [5, 'S']], False, (True, [[8, 6]], 'C', True, [[8, 6]], 'C')),
        ([[9, 'C'], [8, 'S'], [7, 'S']], False, (True, [[11, 10], [10, 6], [6, 5]], 'C', True, [[11, 10], [10, 6], [6, 5]], 'C')),
        ([[9, 'C'], [6, 'S'], [5, 'S']], False, (True, [[8, 7]], 'C', True, [[8, 7]], 'C')),
        ([[9, 'C'], [8, 'S'], [5, 'S']], False, (True, [[7, 6]], 'O', True, [[7, 6]], 'O')),
        ([[9, 'C'], [8, 'S'], [6, 'S']], False, (True, [[10, 7], [7, 5]], 'C', True, [[10, 7], [7, 5]], 'C')),
        ([[9, 'C'], [7, 'S'], [6, 'S']], False, (True, [[10, 8], [8, 5]], 'C', True, [[10, 8], [8, 5]], 'C')),
        ([[5, 'C'], [4, 'S'], [2, 'S']], False, (True, [[6, 3], [3, 1]], 'C', True, [[6, 3], [3, 1]], 'C')),
        ([[14, 'C'], [13, 'S'], [12, 'S']], False, (True, [[11, 10]], 'C', True, [[11, 10]], 'C')),
        ([[13, 'C'], [12, 'S'], [10, 'S']], False, (True, [[14, 11], [11, 9]], 'C', True, [[14, 11], [11, 9]], 'C')),
        ([[14, 'C'], [12, 'S'], [11, 'S']], False, (True, [[13, 10]], 'C', True, [[13, 10]], 'C')),
        ([[13, 'C'], [11, 'S'], [10, 'S']], False, (True, [[14, 12], [12, 9]], 'C', True, [[14, 12], [12, 9]], 'C')),
        ([[10, 'C'], [9, 'S'], [7, 'S']], False, (True, [[11, 8], [8, 6]], 'C', True, [[11, 8], [8, 6]], 'C')),  # from bot
        ([[7, 'H'], [7, 'D'], [4, 'C']], False, (False, [], None, False, [], None)),  # from bot
        # Testing 14 gets treated as 1 as well as 14
        ([[14, 'H'], [3, 'D'], [2, 'C']], False, (True, [[5, 4]], 'O', True, [[5, 4]], 'O')),
        ([[14, 'H'], [4, 'D'], [3, 'C']], False, (True, [[5, 2]], 'O', True, [[5, 2]], 'O')),
        ([[5, 'H'], [4, 'D'], [3, 'C']], False, (True, [[7, 6], [6, 2], [2, 1]], 'C', True, [[7, 6], [6, 2], [2, 1]], 'C')),
        # from bot
        ([[6, 'H'], [5, 'D'], [2, 'C']], False, (True, [[4, 3]], 'O', True, [[4, 3]], 'O')),
    ])
    @mock.patch('flop_turn_river_cards.TheFlop.detect_flop_nums_and_suit')
    @mock.patch('analyse_my_hand_on_flop_turn_river.analyse_my_hand_on_flop.FlopHelper')
    def test_made_straight_on_flop(self, mock_organise_flop, mock_detect_turn_nums_and_suit, flop, is_flush_completed_on_flop, expected_output):
        x = FlopHelper([10, 10, 10, 10, 10, 10], ['S', 'S', 'S', 'S', 'S', 'S'], flop, flop)
        x.is_flush_completed_on_flop1 = is_flush_completed_on_flop
        x.is_flush_completed_on_flop2 = is_flush_completed_on_flop
        actual_output = x.made_straight_on_flop()
        assert actual_output == expected_output

    @pytest.mark.parametrize('flop1,flop2,is_flush_completed_on_flop,is_board_paired_on_flop,expected_output', [
        ([[9, 'S'], [7, 'S'], [5, 'C']], [[9, 'S'], [7, 'S'], [5, 'C']], False, False, (True, 14, 'S', True, 14, 'S')),
        # Test no flush draw
        ([[9, 'S'], [8, 'C'], [7, 'D']], [[9, 'S'], [8, 'C'], [7, 'D']], False, False, (False, None, None, False, None, None)),
        ([[14, 'S'], [6, 'S'], [5, 'C']], [[14, 'S'], [6, 'S'], [5, 'C']], False, False, (True, 13, 'S', True, 13, 'S')),
        ([[14, 'S'], [13, 'S'], [5, 'C']], [[14, 'S'], [13, 'S'], [5, 'C']], False, False, (True, 12, 'S', True, 12, 'S')),
        ([[10, 'H'], [6, 'D'], [4, 'S']], [[13, 'H'], [12, 'C'], [2, 'C']], False, False, (False, None, None, True, 14, 'C')),
        # Test if nut flush nums is on other board
        ([[14, 'S'], [13, 'S'], [5, 'C']], [[12, 'S'], [11, 'S'], [5, 'C']], False, False, (True, 10, 'S', True, 10, 'S')),
        # Test if board is paired
        ([[14, 'S'], [13, 'S'], [13, 'C']], [[12, 'S'], [11, 'S'], [11, 'C']], False, True, (False, None, None, False, None, None)),
    ])
    @mock.patch('flop_turn_river_cards.TheFlop.detect_flop_nums_and_suit')
    def test_flush_draw_on_flop(self, mock_detect_turn_nums_and_suit, flop1, flop2, is_flush_completed_on_flop, is_board_paired_on_flop, expected_output):
        x = FlopHelper([10, 10, 10, 10, 10, 10], ['S', 'S', 'S', 'S', 'S', 'S'], flop1, flop2)
        x.is_flush_completed_on_flop1 = is_flush_completed_on_flop
        x.is_flush_completed_on_flop2 = is_flush_completed_on_flop
        x.is_board_paired_on_flop1 = is_board_paired_on_flop
        x.is_board_paired_on_flo2 = is_board_paired_on_flop
        actual_output = x.flush_draw_on_flop()
        assert actual_output == expected_output

    @pytest.mark.parametrize('flop1,flop2,nut_flush_draw_nums_on_flop,nut_flush_draw_suit_on_flop,'
                             'is_board_paired_on_flop,expected_output', [
        ([[9, 'S'], [7, 'S'], [5, 'C']], [[9, 'S'], [7, 'S'], [5, 'C']], 14, 'S', False, (13, 13, 12, 12)),
        # Test if second nut flush draw nums is on other board
        ([[9, 'S'], [7, 'S'], [5, 'C']], [[13, 'S'], [7, 'S'], [5, 'C']], 14, 'S', False, (12, 12, 11, 11)),
        # # Test if the second nut flush is on one of the boards (13, 'S') in this case
        ([[9, 'S'], [7, 'S'], [5, 'C']], [[13, 'S'], [7, 'S'], [5, 'C']], 14, 'S', False, (12, 12, 11, 11)),
        # # Test if the a few of the nutted flush draws are on both flops
        ([[9, 'S'], [11, 'S'], [5, 'C']], [[13, 'S'], [12, 'S'], [5, 'C']], 14, 'S', False, (10, 10, 8, 8)),
        # # Test nullificaiton if board paired
        ([[9, 'S'], [8, 'S'], [9, 'C']], [[13, 'S'], [7, 'S'], [7, 'C']], 14, 'S', True, (False, False, False, False)),
        # Test if no flush draw
        ([[9, 'S'], [7, 'H'], [5, 'C']], [[9, 'S'], [7, 'H'], [5, 'C']], None, None, False, (None, None, None, None)),
    ])
    def test_second_nut_flush_draw(self, flop1, flop2, nut_flush_draw_nums_on_flop, nut_flush_draw_suit_on_flop,
                                   is_board_paired_on_flop, expected_output):
        x = FlopHelper([10, 10, 10, 10, 10, 10], ['S', 'S', 'S', 'S', 'S', 'S'], flop1, flop2)
        x.is_board_paired_on_flop1 = is_board_paired_on_flop
        x.is_board_paired_on_flop2 = is_board_paired_on_flop
        x.nut_flush_draw_nums_on_flop1 = nut_flush_draw_nums_on_flop
        x.nut_flush_draw_nums_on_flop2 = nut_flush_draw_nums_on_flop
        x.nut_flush_draw_suit_on_flop1 = nut_flush_draw_suit_on_flop
        x.nut_flush_draw_suit_on_flop2 = nut_flush_draw_suit_on_flop
        actual_output = x.second_and_third_nut_flush_draw()
        assert actual_output == expected_output

    @pytest.mark.parametrize('flop1,flop2,expected_output', [
        ([[14, 'S'], [9, 'S'], [2, 'C']], [[14, 'S'], [9, 'S'], [2, 'C']], [False, None, []]),
        ([[14, 'S'], [13, 'S'], [9, 'C']], [[14, 'S'], [13, 'S'], [9, 'C']], [True, True, [[12, 11, 10]]]),
        ([[14, 'S'], [9, 'S'], [5, 'C']], [[14, 'S'], [9, 'S'], [5, 'C']], [True, True, [[8, 7, 6]]]),
        ([[10, 'S'], [7, 'S'], [5, 'C']], [[10, 'S'], [7, 'S'], [5, 'C']], [True, True, [[11, 9, 8], [9, 8, 6], [8, 6, 4], [6, 4, 3]]]),
        ([[14, 'S'], [11, 'S'], [2, 'C']], [[14, 'S'], [11, 'S'], [2, 'C']], [True, True, [[13, 12, 10]]]),
        ([[10, 'S'], [9, 'S'], [2, 'C']], [[10, 'S'], [9, 'S'], [2, 'C']], [True, False, [[12, 11, 8], [13, 12, 11], [11, 8, 7], [8, 7, 6]]]),
        ([[13, 'S'], [11, 'S'], [7, 'C']], [[13, 'S'], [11, 'S'], [7, 'C']], [True, False, [[10, 9, 8], [14, 12, 10], [12, 10, 9]]]),
        ([[13, 'S'], [4, 'S'], [2, 'C']], [[13, 'S'], [4, 'S'], [2, 'C']], [True, True,  [[3, 1, 0], [5, 3, 1], [6, 5, 3]]]),
        ([[14, 'H'], [12, 'H'], [6, 'D']], [[14, 'H'], [12, 'H'], [6, 'D']], [False, False,  []]),  # from running bot; ALREADY COVERED IN AKJQ10_wrap detection
        ([[11, 'H'], [9, 'H'], [6, 'D']], [[11, 'H'], [9, 'H'], [6, 'D']], [True, True, [[13, 12, 10], [12, 10, 8], [10, 8, 7], [8, 7, 5]]]),  # from running bot
    ])
    @mock.patch('analyse_my_hand_on_flop_turn_river.analyse_my_hand_on_flop.FlopHelper.flush_draw_on_flop')
    @mock.patch('analyse_my_hand_on_flop_turn_river.analyse_my_hand_on_flop.FlopHelper.made_straight_on_flop')
    @mock.patch('analyse_my_hand_on_flop_turn_river.analyse_my_hand_on_flop.FlopHelper.made_flush_on_flop')
    @mock.patch('analyse_my_hand_on_flop_turn_river.analyse_my_hand_on_flop.FlopHelper.is_any_board_paired_on_flop')
    @mock.patch('analyse_my_hand_on_flop_turn_river.analyse_my_hand_on_flop.FlopHelper.second_and_third_nut_flush_draw', return_value=[None, None, None, None])
    def test_wrap_draw_on_flop(self, mock_second_nut_flush_draw, mock_is_any_board_paired_on_flop, mock_made_flush_on_flop, mock_made_straight_on_flop,
                               mock_flush_draw_on_flop, flop1, flop2, expected_output):
        with mock.patch('flop_turn_river_cards.TheFlop.detect_flop_nums_and_suit', return_value=(flop1, flop2)):
            x = FlopHelper([10, 10, 10, 10, 10, 10], ['S', 'S', 'S', 'S', 'S', 'S'], flop1, flop2)  # filling flop1 and flop2 with anything as we do not use these
            actual_output = x.wrap_draw_on_flop(flop1)
            for combi in expected_output[2]:
                if combi not in actual_output[2]:
                    assert False

    @pytest.mark.parametrize('flop1,flop2,expected_output', [
        ([[14, 'S'], [9, 'S'], [2, 'C']], [[14, 'S'], [9, 'S'], [2, 'C']], ([], [])),
        ([[14, 'S'], [13, 'S'], [9, 'C']], [[14, 'S'], [13, 'S'], [9, 'C']], ([[12, 11]], [[12, 11]])),
        ([[14, 'S'], [13, 'S'], [12, 'C']], [[14, 'S'], [13, 'S'], [12, 'C']], ([], [])),
        # edge case, if 13 12 on the flop, then only make 11 10 a straight draw and not 14 11, because the latter is much weaker
        # i.e. 13 12 has 8 nut straight possibilities but 14 11 only has 4 which I don't think is enough
        ([[13, 'S'], [12, 'S'], [7, 'C']], [[13, 'S'], [12, 'S'], [7, 'C']], ([[11, 10]], [[11, 10]])),
        ([[14, 'H'], [12, 'H'], [6, 'D']], [[14, 'H'], [12, 'H'], [6, 'D']], ([], [])),  # from running bot
        ([[12, 'H'], [9, 'H'], [4, 'D']], [[12, 'H'], [9, 'H'], [4, 'D']], ([[11, 10]], [[11, 10]])),  # from running bot
    ])
    @mock.patch('analyse_my_hand_on_flop_turn_river.analyse_my_hand_on_flop.FlopHelper.flush_draw_on_flop')
    @mock.patch('analyse_my_hand_on_flop_turn_river.analyse_my_hand_on_flop.FlopHelper.made_straight_on_flop', return_value=[False,False, False, False,False, False])
    @mock.patch('analyse_my_hand_on_flop_turn_river.analyse_my_hand_on_flop.FlopHelper.made_flush_on_flop', return_value=[False,False, False, False,False, False])
    @mock.patch('analyse_my_hand_on_flop_turn_river.analyse_my_hand_on_flop.FlopHelper.is_any_board_paired_on_flop', return_value=[False,False, False, False,False, False])
    @mock.patch('analyse_my_hand_on_flop_turn_river.analyse_my_hand_on_flop.FlopHelper.second_and_third_nut_flush_draw', return_value=[None, None, None, None])
    def test_straight_draw_on_flop(self, mock_second_nut_flush_draw, mock_is_any_board_paired_on_flop, mock_made_flush_on_flop, mock_made_straight_on_flop,
                               mock_flush_draw_on_flop, flop1, flop2, expected_output):
        with mock.patch('flop_turn_river_cards.TheFlop.detect_flop_nums_and_suit', return_value=(flop1, flop2)):
            x = FlopHelper([10, 10, 10, 10, 10, 10], ['S', 'S', 'S', 'S', 'S', 'S'], flop1, flop2)  # filling flop1 and flop2 with anything as we do not use these
            actual_output = x.straight_draw_on_flop()
            assert actual_output == expected_output

    @pytest.mark.parametrize('flop1,flop2,expected_output', [
        ([[9, 'S'], [6, 'C'], [5, 'D']], [[9, 'S'], [6, 'S'], [5, 'C']], (True, False)),  # flop1 is rainbow but not flop2
        ([[9, 'S'], [6, 'C'], [5, 'D']], [[9, 'S'], [6, 'H'], [5, 'C']], (True, True)),  # both flops are rainbow
        ([[9, 'S'], [6, 'S'], [5, 'D']], [[9, 'S'], [6, 'C'], [5, 'C']], (False, False)),  # neither flops are rainbow
    ])
    def test_is_flop_rainbow(self,flop1, flop2, expected_output):
        with mock.patch('flop_turn_river_cards.TheFlop.detect_flop_nums_and_suit', return_value=(flop1, flop2)):
            x = FlopHelper([10, 10, 10, 10, 10, 10], ['S', 'S', 'S', 'S', 'S', 'S'], flop1, flop2)
            actual_output = x.is_flop_rainbow()
            assert actual_output == expected_output

    @pytest.mark.parametrize('flop1,flop2,nut_flush_suit,is_flush_completed_on_flop,expected_output', [
        ([[9, 'S'], [6, 'S'], [5, 'S']], [[9, 'S'], [6, 'S'], [5, 'S']], 'S', True, [[[8, 'S'], [7, 'S']]]),  # two gapper 9 6 5
        ([[9, 'S'], [7, 'S'], [6, 'S']], [[9, 'S'], [7, 'S'], [6, 'S']], 'S', True, [[[10, 'S'], [8, 'S']], [[8, 'S'], [5, 'S']]]),  # one gapper 9 7 6
        ([[9, 'S'], [8, 'S'], [7, 'S']], [[9, 'S'], [8, 'S'], [7, 'S']], 'S', True, [[[11, 'S'], [10, 'S']], [[10, 'S'], [6, 'S']], [[6, 'S'], [5, 'S']]]),  # no gapper 9 8 7
        ([[9, 'S'], [8, 'S'], [4, 'S']], [[9, 'S'], [8, 'S'], [4, 'S']], 'S', True, []),  # no straight flush, nums too far apart
    ])
    def test_two_card_straight_flush_combis_on_flop_generator(self, flop1, flop2, nut_flush_suit, is_flush_completed_on_flop, expected_output):

        with mock.patch('flop_turn_river_cards.TheFlop.detect_flop_nums_and_suit', return_value=(flop1, flop2)):
            x = FlopHelper([10, 10, 10, 10, 10, 10], ['S', 'S', 'S', 'S', 'S', 'S'], flop1, flop2)  # filling flop1 and flop2 with anything as we do not use these
            actual_output = x.two_card_straight_flush_combis_on_flop_generator()
            for combi in actual_output:
                assert combi in expected_output
            for combi in expected_output:
                assert combi in actual_output

    @pytest.mark.parametrize('flop1,flop2,two_card_straight_draw_combi_flop,is_flush_draw_on_flop,is_board_paired_on_flop,expected_output', [
        ([[6, 'D'], [6, 'D'], [6, 'D']], [[6, 'D'], [6, 'D'], [6, 'D']], [], False, False, (True, True)),  # flops are dry
        ([[6, 'D'], [6, 'D'], [6, 'D']], [[6, 'D'], [6, 'D'], [6, 'D']], [[10, 9]], False, False, (False, False)),  # flops not dry because of straight draw
        ([[6, 'D'], [6, 'D'], [6, 'D']], [[6, 'D'], [6, 'D'], [6, 'D']], [], True, False, (False, False)),  # flops not dry because of straight draw
        ([[6, 'D'], [6, 'D'], [6, 'D']], [[6, 'D'], [6, 'D'], [6, 'D']], [], False, True, (False, False)),  # flops not dry because of straight draw
    ])
    def test_dry_flop(self, flop1, flop2, two_card_straight_draw_combi_flop,is_flush_draw_on_flop,is_board_paired_on_flop, expected_output):

        with mock.patch('flop_turn_river_cards.TheFlop.detect_flop_nums_and_suit', return_value=(flop1, flop2)):
            x = FlopHelper([10, 10, 10, 10, 10, 10], ['S', 'S', 'S', 'S', 'S', 'S'], flop1, flop2)
            x.two_card_straight_draw_combi_flop1 = two_card_straight_draw_combi_flop
            x.two_card_straight_draw_combi_flop2 = two_card_straight_draw_combi_flop
            x.is_flush_draw_on_flop1 = is_flush_draw_on_flop
            x.is_flush_draw_on_flop2 = is_flush_draw_on_flop
            x.is_board_paired_on_flop1 = is_board_paired_on_flop
            x.is_board_paired_on_flop2 = is_board_paired_on_flop
            actual_output = x.dry_flop()
            assert actual_output == expected_output

    @pytest.mark.parametrize('flop1,flop2,is_flush_draw_on_flop,two_card_straight_draw_combi_flop,expected_output', [
        ([[6, 'D'], [6, 'D'], [6, 'D']], [[6, 'D'], [6, 'D'], [6, 'D']], True, [], (True, True)),  # one toned-flop flush draw only
        ([[6, 'D'], [6, 'D'], [6, 'D']], [[6, 'D'], [6, 'D'], [6, 'D']], False, [[10, 9]], (True, True)),  # one toned-flop straight draw only
        ([[6, 'D'], [6, 'D'], [6, 'D']], [[6, 'D'], [6, 'D'], [6, 'D']], True, [[10, 9]], (False, False)),  # two toned flop; flush and striagh draw
    ])
    def test_one_toned_flop(self, flop1, flop2, is_flush_draw_on_flop,two_card_straight_draw_combi_flop, expected_output):

        with mock.patch('flop_turn_river_cards.TheFlop.detect_flop_nums_and_suit', return_value=(flop1, flop2)):
            x = FlopHelper([10, 10, 10, 10, 10, 10], ['S', 'S', 'S', 'S', 'S', 'S'], flop1, flop2)
            x.is_flush_draw_on_flop1 = is_flush_draw_on_flop
            x.is_flush_draw_on_flop2 = is_flush_draw_on_flop
            x.two_card_straight_draw_combi_flop1 = two_card_straight_draw_combi_flop
            x.two_card_straight_draw_combi_flop2 = two_card_straight_draw_combi_flop
            actual_output = x.one_toned_flop()
            assert actual_output == expected_output

    @pytest.mark.parametrize('flop1,flop2,is_flush_completed_on_flop,is_straight_completed_on_flop,is_board_paired_on_flop,expected_output', [
        ([[6, 'D'], [6, 'D'], [6, 'D']], [[6, 'D'], [6, 'D'], [6, 'D']], False, False, False, (True, True)),  # nothing completed on flop
        ([[6, 'D'], [6, 'D'], [6, 'D']], [[6, 'D'], [6, 'D'], [6, 'D']], True, False, False, (False, False)),  # something completed on flop
        ([[6, 'D'], [6, 'D'], [6, 'D']], [[6, 'D'], [6, 'D'], [6, 'D']], False, True, True, (False, False)),  # something completed on flop
    ])
    def test_nothing_completed(self, flop1, flop2, is_flush_completed_on_flop, is_straight_completed_on_flop, is_board_paired_on_flop, expected_output):

        with mock.patch('flop_turn_river_cards.TheFlop.detect_flop_nums_and_suit', return_value=(flop1, flop2)):
            x = FlopHelper([10, 10, 10, 10, 10, 10], ['S', 'S', 'S', 'S', 'S', 'S'], flop1, flop2)
            x.is_flush_completed_on_flop1 = is_flush_completed_on_flop
            x.is_flush_completed_on_flop2 = is_flush_completed_on_flop
            x.is_straight_completed_on_flop1 = is_straight_completed_on_flop
            x.is_straight_completed_on_flop2 = is_straight_completed_on_flop
            x.is_board_paired_on_flop1 = is_board_paired_on_flop
            x.is_board_paired_on_flop2 = is_board_paired_on_flop
            actual_output = x.nothing_completed()
            assert actual_output == expected_output

    # need to finish off the below unit test- I just copied the above unit test, ahven't changed anything except thename
    @pytest.mark.parametrize('num_list,is_flush_completed_on_flop,is_board_paired_on_flop,is_straight_completed_on_flop,'
                             'three_card_wrap_combis_on_flop1,three_card_wrap_combis_on_flop2,'
                             'two_card_straight_draw_combi_flop1,two_card_straight_draw_combi_flop2,expected_output',
                            [
        # ([12, 11, 10, 9, 8, 7], False, False, False, [[11, 10, 9], [10, 9, 6], [9, 6, 5], [6, 5, 4]], [], [], [[10, 9], [9, 6], [6, 5]], True),  # nut wrap flop1 and same cards to make nut straight flop2
        ([14, 13, 12, 11, 10, 9], False, False, False, [[11, 10, 9], [10, 9, 6], [9, 6, 5], [6, 5, 4]], [[14, 13, 12], [10, 9, 6], [9, 6, 5], [6, 5, 4]], [], [], True),  # nut wrap flop1 and same cards to make nut wrap flop2

    ])
    def test_wrap_condition_for_very_connected_board_gen(self, num_list,is_flush_completed_on_flop,is_board_paired_on_flop,is_straight_completed_on_flop,
                                                         three_card_wrap_combis_on_flop1,three_card_wrap_combis_on_flop2,
                                                         two_card_straight_draw_combi_flop1,two_card_straight_draw_combi_flop2,expected_output):
        # COME BACK, I CAN'T QUITE GET IT RIGHT - PROBLEM IS THAT I CAN'T GET three_card_wrap_combis_on_flop1 to point to the right thing
        with mock.patch('flop_turn_river_cards.TheFlop.detect_flop_nums_and_suit', return_value=([[11, 'D'], [9, 'C'], [2, 'C']], [[8, 'D'], [7, 'C'], [2, 'C']],)):
            x = FlopHelper(num_list, ['S', 'S', 'S', 'S', 'S', 'S'], [[11, 'D'], [9, 'C'], [2, 'C']], [[8, 'D'], [7, 'C'], [2, 'C']],)
            x.num_list = num_list
            x.is_flush_completed_on_flop1 = is_flush_completed_on_flop
            x.is_flush_completed_on_flop2 = is_flush_completed_on_flop
            x.is_straight_completed_on_flop1 = is_straight_completed_on_flop
            x.is_straight_completed_on_flop2 = is_straight_completed_on_flop
            x.is_board_paired_on_flop1 = is_board_paired_on_flop
            x.is_board_paired_on_flop2 = is_board_paired_on_flop
            x.two_card_straight_draw_combi_flop1 = two_card_straight_draw_combi_flop1
            x.two_card_straight_draw_combi_flop2 = two_card_straight_draw_combi_flop2
            from unittest.mock import Mock
            x.wrap_draw_on_flop = Mock()
            x.wrap_draw_on_flop.side_effect = [[True, True, three_card_wrap_combis_on_flop1], [True, True, three_card_wrap_combis_on_flop2]]
            x.three_card_wrap_combis_on_flop1 = three_card_wrap_combis_on_flop1
            x.three_card_wrap_combis_on_flop2 = three_card_wrap_combis_on_flop2

            actual_output = x.wrap_condition_for_very_connected_board_gen()
            assert actual_output == expected_output


stack_tracker = {1:356, 2:356, 3:377.10, 4:100, 5:331.40, 6:0}
SPR_tracker = {1:20, 2:25, 3:25, 4:0, 5:23, 6:0}
guy_to_right_bet_size = 0
positions_of_players_to_act_ahead_of_me = 0
pot_size = 2.0
my_position = 4
num_list = [13, 13, 6]
suit_list = ['S', 'C', 'S']
big_blind = 0.4
flop1, flop2 = [[12, 'S'], [5, 'S'], [5, 'C']], [[12, 'S'], [5, 'S'], [5, 'C']]


class TestAnalyseMyHandOnFlop:

    # @pytest.mark.parametrize('flop1,flop2,has_it_been_three_bet_or_more,my_hand_rating_made_on_board1,my_hand_rating_made_on_board2,my_hand_rating_draw_on_board1,'
    #                          'my_hand_rating_draw_on_board2,possible_exploit,guy_to_right_bet_size,expected_action', [
    #     # ([[14, 'S'], [9, 'S'], [2, 'C']], [[14, 'S'], [9, 'S'], [2, 'C']], False, 7, 0, 0, 0, False, 0, 'BET'),  # I have 7 rated hand on flop, bet regardless of anything
    #     # ([[14, 'S'], [9, 'S'], [2, 'C']], [[14, 'S'], [9, 'S'], [2, 'C']], True, 0, 7, 0, 0, False, 0, 'BET'),  # I have 6.75 5.5 rated hands on flop
    #     # ([[14, 'S'], [9, 'S'], [2, 'C']], [[14, 'S'], [9, 'S'], [2, 'C']], True, 6, 5, 5, 0, False, 10, 'FOLD'),  # I have 7 rated hand and it is three bet pre_flop and 14 on flop
    #     ([[14, 'S'], [9, 'S'], [2, 'C']], [[14, 'S'], [9, 'S'], [2, 'C']], False, 6.75, None, False, 10, {'three_bet_pre_flop': True}, ('FOLD', {'three_bet_pre_flop': True})),  # I have 6.75 None rated hand and it is three bet pre_flop and 14 on flop
    #     # ([[14, 'S'], [9, 'S'], [2, 'C']], [[14, 'S'], [9, 'S'], [2, 'C']], 5.5, 5.5, False, 10, {}, ('CALL', {})),  # I have 5.5 rated for both and last to act and bet into me
    #     # ([[14, 'S'], [9, 'S'], [2, 'C']], [[14, 'S'], [9, 'S'], [2, 'C']], 6.75, None, False, 10, {}, ('FOLD', {})),  # I have not strong enough to continue hand and it's bet into me
    #     # ([[14, 'S'], [9, 'S'], [2, 'C']], [[14, 'S'], [9, 'S'], [2, 'C']], 6.75, None, False, 0, {}, ('CALL', {})),  # I have not strong enough to continue hand and it's NOT bet into me
    # ])
    # def test_analyse_my_hand_against_flop(self, flop1, flop2, has_it_been_three_bet_or_more, my_hand_rating_made_on_board1,
    #                                       my_hand_rating_made_on_board2,my_hand_rating_draw_on_board1,my_hand_rating_draw_on_board2,
    #                                       possible_exploit, guy_to_right_bet_size, expected_action):
    #     with mock.patch('flop_turn_river_cards.TheFlop.detect_flop_nums_and_suit', return_value=(flop1, flop2)):
    #         with mock.patch('analyse_my_hand_on_flop_turn_river.analyse_my_hand_on_flop.AnalyseFlopDecision.has_it_been_three_bet_or_more', return_value=has_it_been_three_bet_or_more):
    #             afd = AnalyseFlopDecision(guy_to_right_bet_size, pot_size,
    #                                       my_position, num_list, suit_list, big_blind)
    #             afd.guy_to_right_bet_size = guy_to_right_bet_size
    #             afd.check_bet_three_bet_behind_me = 'bet'
    #             afd.SPR_tracker = {1: 10, 2: 5, 5: 10}
    #             actual_action = afd.analyse_action_on_flop(my_hand_rating_made_on_board1, my_hand_rating_made_on_board2, my_hand_rating_draw_on_board1,
    #                                                        my_hand_rating_draw_on_board2, possible_exploit)
    #             assert actual_action == expected_action

    @pytest.mark.parametrize('guy_to_right_bet_size,expected', [
        (0, 'check'),
        (5, 'bet'),
        (11, 'three_bet'),
    ])
    def test_check_bet_three_bet(self, guy_to_right_bet_size, expected):
        # The below class arguments are defined in the global scope if you scroll up a bit you will see them
        # In most cases they are just fillers, i.e. we don't care about the actual value
        with mock.patch('flop_turn_river_cards.TheFlop.detect_flop_nums_and_suit', return_value=([[10, 'H'], [8, 'C'], [14, 'D']], [[10, 'H'], [8, 'C'], [12, 'D']])):
            afd = AnalyseFlopDecision(stack_tracker, SPR_tracker, guy_to_right_bet_size,
                                        positions_of_players_to_act_ahead_of_me,
                                        pot_size, my_position, num_list, suit_list, big_blind)
            afd.pot_size = 10
            actual = afd.check_bet_three_bet()
            assert actual == expected

    @pytest.mark.parametrize('SPR_tracker,expected', [
        ({1:10, 2:20, 3:30, 4:40, 5:50, 6:60}, True),
        ({1:1, 2:2, 3:3, 4:4, 5:5, 6:6}, False),
    ])
    def test_check_bet_three_bet(self, SPR_tracker, expected):
        with mock.patch('flop_turn_river_cards.TheFlop.detect_flop_nums_and_suit', return_value=([[10, 'H'], [8, 'C'], [14, 'D']], [[10, 'H'], [8, 'C'], [12, 'D']])):
            afd = AnalyseFlopDecision(stack_tracker, SPR_tracker, guy_to_right_bet_size,
                                        positions_of_players_to_act_ahead_of_me,
                                        pot_size, my_position, num_list, suit_list, big_blind)
            actual = afd.helper_check_raise()
            assert actual == expected


    @pytest.mark.parametrize('overhouse_on_flop,flopped_top_set_no_made_flush_straight_flop,top_set_on_made_flush_straight_board_flop,'
                             'expected_hand_rating', [
        (True, False, False, 7),
        (False, True, False, 6.75),
        (False, False, True, 5.5),
        (True, True, True, 7),
        (False, False, False, 0),
        ])
    @mock.patch('flop_turn_river_cards.TheFlop.detect_flop_nums_and_suit')
    def test_my_hand_ratings_on_both_flops(self, mock_detect_flop_nums_and_suit, overhouse_on_flop, flopped_top_set_no_made_flush_straight_flop,
                                           top_set_on_made_flush_straight_board_flop, expected_hand_rating):
        amhof = AnalyseMyHandOnFlop(num_list, suit_list, [[10, 'H'], [8, 'C'], [14, 'D']], [[10, 'H'], [8, 'C'], [12, 'D']])
        amhof.overhouse_on_flop1 = overhouse_on_flop
        amhof.flopped_top_set_no_made_flush_straight_flop1 = flopped_top_set_no_made_flush_straight_flop
        amhof.top_set_on_made_flush_straight_board_flop1 = top_set_on_made_flush_straight_board_flop
        amhof.overhouse_on_flop2 = overhouse_on_flop
        amhof.flopped_top_set_no_made_flush_straight_flop2 = flopped_top_set_no_made_flush_straight_flop
        amhof.top_set_on_made_flush_straight_board_flop2 = top_set_on_made_flush_straight_board_flop

        actual_hand_rating_flop1, actual_hand_rating_flop2 = amhof.my_hand_ratings_on_both_flops()
        assert actual_hand_rating_flop1 == expected_hand_rating

    @pytest.mark.parametrize('num_list,expected', [
        ([10, 10, 9, 7, 6, 6], [10, 6]),
        ([10, 9, 8, 7, 6, 5], []),
        ([14, 13, 8, 8, 6, 5], [8]),
        ([14, 14, 14, 14, 6, 5], [14]),
        ])
    @mock.patch('flop_turn_river_cards.TheFlop.detect_flop_nums_and_suit')
    def test_paired_nums_in_my_hand(self, mock_detect_flop_nums_and_suit, num_list, expected):
        amhof = AnalyseMyHandOnFlop(num_list, ['C', 'C', 'C', 'C', 'C', 'C'], [[10, 'H'], [8, 'C'], [14, 'D']], [[10, 'H'], [8, 'C'], [12, 'D']])
        amhof.num_list = num_list
        actual = amhof.paired_nums_in_my_hand()
        assert actual == expected

    @pytest.mark.parametrize('flop_nums,list_of_nums_pairs_in_my_hand,nothing_completed_flop,expected', [
        ([9, 8, 7], [10, 6], True, (True, True)),
        ([12, 3, 2], [10, 6], True, (False, False)),
        ])
    @mock.patch('flop_turn_river_cards.TheFlop.detect_flop_nums_and_suit')
    def test_over_pair_non_completed_flop(self, mock_detect_flop_nums_and_suit, flop_nums,list_of_nums_pairs_in_my_hand,nothing_completed_flop,expected):
        amhof = AnalyseMyHandOnFlop([10, 9, 8, 7, 6, 5], ['C', 'C', 'C', 'C', 'C', 'C'], [[10, 'H'], [8, 'C'], [14, 'D']], [[10, 'H'], [8, 'C'], [12, 'D']])
        amhof.flop1_nums = flop_nums
        amhof.flop2_nums = flop_nums
        amhof.list_of_nums_pairs_in_my_hand = list_of_nums_pairs_in_my_hand
        amhof.nothing_completed_flop1 = nothing_completed_flop
        amhof.nothing_completed_flop2 = nothing_completed_flop
        actual = amhof.over_pair_non_completed_flop()
        assert actual == expected

    @pytest.mark.parametrize('any_straight_or_wrap_draw_flop, any_flush_draw_flop, any_two_pair_flop, '
                             'any_set_on_a_non_completed_flop, over_pair_non_completed_flop,flopped_top_set_no_made_flush_straight_flop,'
                             'dry_flop, hand_ratings_flop1_made, hand_ratings_flop2_made, hand_ratings_flop1_draw, hand_ratings_flop2_draw,'
                             'expected_hand_ratings', [
        (True, True, True, True, True, True, True, 0, 0, 0, 0, (7, 4, 0, 0)),
        (True, False, False, False, False, True, True, 0, 0, 0, 0, (7, 4, 0, 0)),
        ])
    def test_both_flop_combination_rating_check(self, any_straight_or_wrap_draw_flop, any_flush_draw_flop, any_two_pair_flop,
                                                any_set_on_a_non_completed_flop, over_pair_non_completed_flop,
                                                flopped_top_set_no_made_flush_straight_flop, dry_flop,
                                                hand_ratings_flop1_made, hand_ratings_flop2_made,
                                                hand_ratings_flop1_draw, hand_ratings_flop2_draw,
                                                expected_hand_ratings):
        amhof = AnalyseMyHandOnFlop(num_list, suit_list, [[10, 'H'], [8, 'C'], [14, 'D']], [[10, 'H'], [8, 'C'], [12, 'D']])
        amhof.any_straight_or_wrap_draw_flop1 = any_straight_or_wrap_draw_flop
        amhof.any_straight_or_wrap_draw_flop2 = any_straight_or_wrap_draw_flop
        amhof.any_flush_draw_flop1 = any_flush_draw_flop
        amhof.any_flush_draw_flop2 = any_flush_draw_flop
        amhof.any_two_pair_flop1 = any_two_pair_flop
        amhof.any_two_pair_flop2 = any_two_pair_flop
        amhof.any_set_on_a_non_completed_flop1 = any_set_on_a_non_completed_flop
        amhof.any_set_on_a_non_completed_flop2 = any_set_on_a_non_completed_flop
        amhof.over_pair_non_completed_flop1 = over_pair_non_completed_flop
        amhof.over_pair_non_completed_flop2 = over_pair_non_completed_flop
        amhof.flopped_top_set_no_made_flush_straight_flop1 = flopped_top_set_no_made_flush_straight_flop
        amhof.flopped_top_set_no_made_flush_straight_flop2 = flopped_top_set_no_made_flush_straight_flop
        amhof.dry_flop1 = dry_flop
        amhof.dry_flop2 = dry_flop

        amhof.num_list = num_list
        amhof.suit_list = suit_list
        actual_flopped_nut_flush_draw_flop1 = amhof.both_flop_combination_rating_check(hand_ratings_flop1_made, hand_ratings_flop2_made,
                                                                                       hand_ratings_flop1_draw, hand_ratings_flop2_draw)
        assert actual_flopped_nut_flush_draw_flop1 == expected_hand_ratings

    @pytest.mark.parametrize('is_flush_draw_on_flop,nut_flush_draw_nums_on_flop,nut_flush_draw_suit_on_flop,num_list,suit_list,expected_flopped_nut_flush_draw_flop1', [
        (True, 14, 'S', [14, 14, 13, 13, 12, 12], ['S', 'C', 'S', 'C', 'S', 'C'], (True, True)),  # I have nut flush draw
        (True, 14, 'S', [13, 14, 13, 13, 12, 12], ['S', 'C', 'S', 'C', 'S', 'C'], (False, False)),  # I do not have nut flush draw
        (True, 14, 'S', [13, 14, 13, 13, 12, 12], ['S', 'C', 'S', 'C', 'S', 'C'], (False, False)),  # there is no flush draw on board
        (True, 14, 'S', [14, 10, 9, 3, 2, 2], ['S', 'C', 'D', 'C', 'D', 'C'], (False, False))  # there is no flush draw on board
                             ])
    @mock.patch('flop_turn_river_cards.TheFlop.detect_flop_nums_and_suit')
    def test_helper_flopped_nut_flush_draw(self, mock_detect_flop_nums_and_suit, is_flush_draw_on_flop, nut_flush_draw_nums_on_flop,
                                           nut_flush_draw_suit_on_flop, num_list,suit_list, expected_flopped_nut_flush_draw_flop1):
        amhof = AnalyseMyHandOnFlop(num_list, suit_list, [[10, 'H'], [8, 'C'], [14, 'D']], [[10, 'H'], [8, 'C'], [12, 'D']])
        amhof.is_flush_draw_on_flop1 = is_flush_draw_on_flop
        amhof.is_flush_draw_on_flop2 = is_flush_draw_on_flop
        amhof.nut_flush_draw_nums_on_flop1 = nut_flush_draw_nums_on_flop
        amhof.nut_flush_draw_suit_on_flop1 = nut_flush_draw_suit_on_flop
        amhof.nut_flush_draw_nums_on_flop2 = nut_flush_draw_nums_on_flop
        amhof.nut_flush_draw_suit_on_flop2 = nut_flush_draw_suit_on_flop
        amhof.num_list = num_list
        amhof.suit_list = suit_list
        actual_flopped_nut_flush_draw_flop1 = amhof.helper_flopped_nut_flush_draw()
        assert actual_flopped_nut_flush_draw_flop1 == expected_flopped_nut_flush_draw_flop1

    @pytest.mark.parametrize('flop1,flop2,num_list,expected_res', [
    ([[14, 'S'], [9, 'S'], [2, 'C']], [[14, 'S'], [9, 'S'], [2, 'C']], [14, 14, 13, 13, 12, 12], ('top', 'top')),  # I have top set
        ([[14, 'S'], [9, 'S'], [2, 'C']], [[14, 'S'], [9, 'S'], [2, 'C']], [9, 9, 8, 8, 7, 7], ('middle', 'middle')),  # I have middle set
        ([[14, 'S'], [10, 'S'], [2, 'C']], [[14, 'S'], [10, 'S'], [2, 'C']], [9, 9, 8, 8, 2, 2], ('bottom', 'bottom')),  # I have bottom set
        ([[14, 'S'], [10, 'S'], [2, 'C']], [[14, 'S'], [10, 'S'], [2, 'C']], [9, 9, 8, 8, 3, 3], (None, None)),  # I have no set
        ([[14, 'S'], [13, 'S'], [11, 'C']], [[14, 'S'], [13, 'S'], [11, 'C']], [11, 11, 4, 3, 3, 2], ('bottom', 'bottom')),  # error from running bot
    ])
    @mock.patch('analyse_my_hand_on_flop_turn_river.analyse_my_hand_on_flop.AnalyseMyHandOnFlop.nut_flush_draw')
    def test_helper_set_checker(self, mock_nut_flush_draw, flop1, flop2, num_list, expected_res):
        with mock.patch('flop_turn_river_cards.TheFlop.detect_flop_nums_and_suit', return_value=(flop1, flop2)):
            amhof = AnalyseMyHandOnFlop(num_list, suit_list, flop1, flop2)

            actual_res = amhof.helper_set_checker()
            assert actual_res == expected_res

    @pytest.mark.parametrize('flop1,flop2,num_list,high_or_low_paired_board_flop,expected_res', [
        ([[14, 'S'], [9, 'S'], [9, 'C']], [[14, 'S'], [9, 'S'], [9, 'C']], [14, 14, 13, 13, 12, 12], 'low', (True, True)),  # I have over house
        ([[10, 'S'], [9, 'S'], [9, 'C']], [[10, 'S'], [9, 'S'], [9, 'C']], [14, 14, 13, 13, 12, 12], 'low', (False, False)),  # I do not have over house
        ([[10, 'S'], [9, 'S'], [9, 'C']], [[10, 'S'], [9, 'S'], [9, 'C']], [14, 14, 13, 13, 12, 12], 'low', (False, False)),  # I do not have over house
        ([[14, 'S'], [14, 'S'], [9, 'C']], [[14, 'S'], [14, 'S'], [9, 'C']], [14, 14, 13, 13, 12, 12], 'high', (False, False)),  # over house not possible
    ])
    @mock.patch('flop_turn_river_cards.TheFlop.detect_flop_nums_and_suit', return_value=([[10, 'H'], [8, 'C'], [14, 'D']], [[10, 'H'], [8, 'C'], [12, 'D']]))
    def test_over_house_check(self, mock_detect_flop_nums_and_suit, flop1, flop2, num_list, high_or_low_paired_board_flop, expected_res):
        with mock.patch('flop_turn_river_cards.TheFlop.detect_flop_nums_and_suit', return_value=(flop1, flop2)):
            amhof = AnalyseMyHandOnFlop(num_list, suit_list, flop1, flop2)

            actual_res = amhof.over_house_check()
            assert actual_res == expected_res

    @pytest.mark.parametrize('flop1,flop2,num_list,high_or_low_paired_board_flop,expected_res', [
        # ([[14, 'S'], [14, 'S'], [9, 'C']], [[14, 'S'], [14, 'S'], [9, 'C']], [14, 13, 13, 12, 12, 9], 'high', (True, True)),  # I have nut house
        # ([[14, 'S'], [14, 'S'], [9, 'C']], [[14, 'S'], [14, 'S'], [9, 'C']], [14, 13, 13, 12, 12, 8], 'high', (False, False)),  # I have trips
        # ([[14, 'S'], [13, 'S'], [9, 'C']], [[14, 'S'], [13, 'S'], [9, 'C']], [14, 13, 13, 12, 12, 8], None, (False, False)),  # board is not paired
        ([[14, 'S'], [12, 'S'], [12, 'C']], [[14, 'S'], [12, 'S'], [12, 'C']], [13, 12, 11, 10, 9, 8], 'low', (False, False)),  # bot detected trips as nut house
                             ])
    @mock.patch('flop_turn_river_cards.TheFlop.detect_flop_nums_and_suit', return_value=([[10, 'H'], [8, 'C'], [14, 'D']], [[10, 'H'], [8, 'C'], [12, 'D']]))
    @mock.patch('analyse_my_hand_on_flop_turn_river.analyse_my_hand_on_flop.AnalyseMyHandOnFlop.helper_flopped_nut_flush_draw')
    @mock.patch('analyse_my_hand_on_flop_turn_river.analyse_my_hand_on_flop.AnalyseMyHandOnFlop.nut_flush_draw')
    def test_check_nut_house_on_flop(self, mock_nut_flush_draw, mock_detect_flop_nums_and_suit, mock_helper_flopped_nut_flush_draw, flop1, flop2, num_list, high_or_low_paired_board_flop, expected_res):
        with mock.patch('flop_turn_river_cards.TheFlop.detect_flop_nums_and_suit', return_value=(flop1, flop2)):
            amhof = AnalyseMyHandOnFlop(num_list, suit_list, flop1, flop2, 6)
            amhof.high_or_low_paired_board_flop1 = high_or_low_paired_board_flop
            amhof.high_or_low_paired_board_flop2 = high_or_low_paired_board_flop
            actual_res = amhof.check_nut_house_on_flop()
            assert actual_res == expected_res

    @pytest.mark.parametrize('nut_flush_draw_flop,flopped_any_set_flop,expected_res', [
        (True, True, (True, True)),  # I have nut flush draw and some set
        (True, False, (False, False)),  # I have nut flush draw but no set
        (True, False, (False, False)),  # I have set but no nut flush draw
                             ])
    @mock.patch('flop_turn_river_cards.TheFlop.detect_flop_nums_and_suit', return_value=([[10, 'H'], [8, 'C'], [14, 'D']], [[10, 'H'], [8, 'C'], [12, 'D']]))
    def test_nut_flush_draw_any_set(self, mock_nut_flush_draw, nut_flush_draw_flop,flopped_any_set_flop,expected_res):
        with mock.patch('flop_turn_river_cards.TheFlop.detect_flop_nums_and_suit', return_value=([[10, 'H'], [8, 'C'], [14, 'D']], [[10, 'H'], [8, 'C'], [12, 'D']])):
            amhof = AnalyseMyHandOnFlop(num_list, suit_list, [[10, 'H'], [8, 'C'], [14, 'D']], [[10, 'H'], [8, 'C'], [12, 'D']])
            amhof.nut_flush_draw_flop1 = nut_flush_draw_flop
            amhof.nut_flush_draw_flop2 = nut_flush_draw_flop
            amhof.flopped_any_set_flop1 = flopped_any_set_flop
            amhof.flopped_any_set_flop2 = flopped_any_set_flop
            actual_res = amhof.nut_flush_draw_any_set()
            assert actual_res == expected_res

    @pytest.mark.parametrize('flop1,flop2,num_list,high_or_low_paired_board_flop,expected_res', [
        ([[14, 'S'], [14, 'S'], [9, 'C']], [[14, 'S'], [14, 'S'], [9, 'C']], [13, 13, 12, 12, 9, 9], 'high', (True, True)),  # I have underhouse
        ([[14, 'S'], [14, 'S'], [9, 'C']], [[14, 'S'], [14, 'S'], [9, 'C']], [14, 13, 12, 12, 9, 8], 'high', (False, False)),  # I do not have
                             ])
    @mock.patch('flop_turn_river_cards.TheFlop.detect_flop_nums_and_suit', return_value=([[10, 'H'], [8, 'C'], [14, 'D']], [[10, 'H'], [8, 'C'], [12, 'D']]))
    @mock.patch('analyse_my_hand_on_flop_turn_river.analyse_my_hand_on_flop.AnalyseMyHandOnFlop.helper_flopped_nut_flush_draw')
    def test_flopped_under_house(self, mock_detect_flop_nums_and_suit, mock_helper_flopped_nut_flush_draw, flop1, flop2, num_list, high_or_low_paired_board_flop, expected_res):
        with mock.patch('flop_turn_river_cards.TheFlop.detect_flop_nums_and_suit', return_value=(flop1, flop2)):
            amhof = AnalyseMyHandOnFlop(num_list, suit_list, flop1, flop2)
            amhof.high_or_low_paired_board_flop1 = high_or_low_paired_board_flop
            amhof.high_or_low_paired_board_flop2 = high_or_low_paired_board_flop
            actual_res = amhof.flopped_under_house()
            assert actual_res == expected_res

    @pytest.mark.parametrize('flopped_any_set_flop,is_board_paired_on_flop,is_flush_completed_on_flop,is_straight_completed_on_flop,expected_res', [
        (True, False, False, False, (True, True)),  # I have set and nothing is completed
        (False, False, False, False, (False, False)),  # I do not have set and nothing is completed
        (False, False, True, False, (False, False)),  # I have set and but something is completed
        ])
    @mock.patch('flop_turn_river_cards.TheFlop.detect_flop_nums_and_suit', return_value=([[10, 'H'], [8, 'C'], [14, 'D']], [[10, 'H'], [8, 'C'], [12, 'D']]))
    def test_flopped_any_set_nothing_completed_flop(self, mock_detect_flop_nums_and_suit, flopped_any_set_flop, is_board_paired_on_flop,is_flush_completed_on_flop,is_straight_completed_on_flop,expected_res):
        with mock.patch('flop_turn_river_cards.TheFlop.detect_flop_nums_and_suit', return_value=([[10, 'H'], [8, 'C'], [14, 'D']], [[10, 'H'], [8, 'C'], [12, 'D']])):
            amhof = AnalyseMyHandOnFlop(num_list, suit_list, [[10, 'H'], [8, 'C'], [14, 'D']], [[10, 'H'], [8, 'C'], [12, 'D']])
            amhof.flopped_any_set_flop1 = flopped_any_set_flop
            amhof.flopped_any_set_flop2 = flopped_any_set_flop
            amhof.is_board_paired_on_flop1 = is_board_paired_on_flop
            amhof.is_board_paired_on_flop2 = is_board_paired_on_flop
            amhof.is_flush_completed_on_flop1 = is_flush_completed_on_flop
            amhof.is_flush_completed_on_flop2 = is_flush_completed_on_flop
            amhof.is_straight_completed_on_flop1 = is_straight_completed_on_flop
            amhof.is_straight_completed_on_flop2 = is_straight_completed_on_flop
            actual_res = amhof.flopped_any_set_nothing_completed_flop()
            assert actual_res == expected_res

    @pytest.mark.parametrize('flop1,flop2,num_list,high_or_low_paired_board_flop,expected_res', [
        ([[13, 'S'], [11, 'S'], [11, 'C']], [[13, 'S'], [11, 'S'], [11, 'C']], [14, 13, 12, 11, 10, 9, 8], 'low', (True, True)),  # I have nut house with overhouse avail
        ([[13, 'S'], [11, 'S'], [11, 'C']], [[13, 'S'], [11, 'S'], [11, 'C']], [14, 14, 12, 11, 10, 9], 'low', (False, False)),  # I have trips but not house
        ([[13, 'S'], [11, 'S'], [11, 'C']], [[13, 'S'], [11, 'S'], [11, 'C']], [14, 14, 13, 13, 10, 9], 'low', (False, False)),  # I have overhouse but not the house with overhouse avail

        ])
    @mock.patch('flop_turn_river_cards.TheFlop.detect_flop_nums_and_suit', return_value=(flop1, flop2))
    @mock.patch('analyse_my_hand_on_flop_turn_river.analyse_my_hand_on_flop.AnalyseMyHandOnFlop.helper_flopped_nut_flush_draw')
    def test_flopped_house_with_overhouse_avail(self, mock_detect_flop_nums_and_suit, mock_helper_flopped_nut_flush_draw,
                                                flop1,flop2,num_list,high_or_low_paired_board_flop,expected_res):
        with mock.patch('flop_turn_river_cards.TheFlop.detect_flop_nums_and_suit', return_value=(flop1, flop2)):
            amhof = AnalyseMyHandOnFlop(num_list, suit_list, flop1, flop2)
            amhof.flop1 = flop1
            amhof.flop2 = flop2
            amhof.num_list = num_list
            amhof.high_or_low_paired_board_flop1 = high_or_low_paired_board_flop
            amhof.high_or_low_paired_board_flop2 = high_or_low_paired_board_flop
            actual_res = amhof.flopped_house_with_overhouse_avail()
            assert actual_res == expected_res

    @pytest.mark.parametrize('flop1,flop2,num_list,three_card_wrap_combis_on_flop,is_flop_rainbow,expected_res', [
        ([[13, 'S'], [11, 'S'], [11, 'C']], [[13, 'S'], [11, 'S'], [11, 'C']], [14, 13, 12, 10, 9, 8], [[10, 9, 8], [9, 8, 6], [8, 6, 5], [6, 5, 4]], True, (True, True, False, False)),  # I flopped nut wrap on a rainbow flop
        ([[13, 'S'], [11, 'S'], [11, 'C']], [[13, 'S'], [11, 'S'], [11, 'C']], [14, 13, 12, 9, 8, 6], [[10, 9, 8], [9, 8, 6], [8, 6, 5], [6, 5, 4]], True, (False, False, False, False)),  # I flopped wrap on a rainbow flop but non-nut wrap
        ([[13, 'S'], [11, 'S'], [11, 'C']], [[13, 'S'], [11, 'S'], [11, 'C']], [14, 13, 12, 10, 9, 8], [[10, 9, 8], [9, 8, 6], [8, 6, 5], [6, 5, 4]], False, (False, False, True, True)),  # I flopped nut wrap on a non-rainbow flop
        ])
    @mock.patch('flop_turn_river_cards.TheFlop.detect_flop_nums_and_suit', return_value=(flop1, flop2))
    @mock.patch('analyse_my_hand_on_flop_turn_river.analyse_my_hand_on_flop.AnalyseMyHandOnFlop.helper_flopped_nut_flush_draw')
    def test_flopped_nut_wrap_on_rainbow_board(self, mock_detect_flop_nums_and_suit, mock_helper_flopped_nut_flush_draw,
                                                flop1,flop2,num_list,three_card_wrap_combis_on_flop,is_flop_rainbow,expected_res):
        with mock.patch('flop_turn_river_cards.TheFlop.detect_flop_nums_and_suit', return_value=(flop1, flop2)):
            amhof = AnalyseMyHandOnFlop(num_list, suit_list, flop1, flop2)
            amhof.flop1 = flop1
            amhof.flop2 = flop2
            amhof.num_list = num_list
            amhof.three_card_wrap_combis_on_flop1 = three_card_wrap_combis_on_flop
            amhof.three_card_wrap_combis_on_flop2 = three_card_wrap_combis_on_flop
            amhof.is_flop1_rainbow = is_flop_rainbow
            amhof.is_flop2_rainbow = is_flop_rainbow
            actual_res = amhof.flopped_nut_wrap_on_rainbow_board()
            assert actual_res == expected_res

    @pytest.mark.parametrize('flop1,flop2,num_list,high_or_low_paired_board_flop,expected_res', [
        ([[14, 'S'], [9, 'S'], [9, 'C']], [[14, 'S'], [9, 'S'], [9, 'C']], [14, 14, 13, 13, 9, 9], 'low', (True, True)),  # I have quads
        ([[14, 'S'], [9, 'S'], [9, 'C']], [[14, 'S'], [9, 'S'], [9, 'C']], [14, 14, 13, 13, 10, 9], 'low', (False, False)),  # I do not have quads
        ([[14, 'S'], [14, 'S'], [9, 'C']], [[14, 'S'], [14, 'S'], [9, 'C']], [14, 14, 13, 13, 10, 9], 'high', (True, True)),  # I have quads
        ([[14, 'S'], [14, 'S'], [9, 'C']], [[14, 'S'], [14, 'S'], [9, 'C']], [13, 13, 12, 12, 10, 9], 'high', (False, False)),  # I do not have quads
    ])
    @mock.patch('flop_turn_river_cards.TheFlop.detect_flop_nums_and_suit', return_value=([[10, 'H'], [8, 'C'], [14, 'D']], [[10, 'H'], [8, 'C'], [12, 'D']]))
    def test_quads_checker(self, mock_detect_flop_nums_and_suit, flop1, flop2, num_list, high_or_low_paired_board_flop, expected_res):
        with mock.patch('flop_turn_river_cards.TheFlop.detect_flop_nums_and_suit', return_value=(flop1, flop2)):
            amhof = AnalyseMyHandOnFlop(num_list, suit_list, flop1, flop2)

            actual_res = amhof.quads_checker()
            assert actual_res == expected_res

    @pytest.mark.parametrize('flop1,flop2,num_list,suit_list,is_board_paired_on_flop,expected_res', [
        ([[13, 'C'], [9, 'C'], [8, 'D']], [[12, 'C'], [11, 'C'], [10, 'S']], [14, 14, 13, 13, 9, 8], ['C', 'S', 'S', 'S', 'S', 'C'], False, True),  # same nut flush draw on both boards
        ([[13, 'C'], [9, 'D'], [8, 'D']], [[12, 'C'], [11, 'C'], [10, 'D']], [14, 14, 13, 13, 9, 8], ['C', 'D', 'S', 'S', 'C', 'C'], False, False),  # same nut flush draw on both boards but they are not the same
        ([[13, 'C'], [9, 'C'], [8, 'D']], [[12, 'C'], [11, 'C'], [10, 'S']], [14, 14, 13, 13, 9, 8], ['C', 'S', 'S', 'S', 'S', 'C'], True, False),  # same nut flush draw on both boards but board paired
        ([[8, 'D'], [3, 'D'], [2, 'C']], [[11, 'D'], [3, 'D'], [2, 'C']], [14, 14, 12, 11, 6, 4], ['H', 'D', 'C', 'H', 'C', 'S'], False, False),  # issue with bot I didn't have nut flush draw but it marked it as such
        ([[13, 'H'], [9, 'C'], [8, 'D']], [[12, 'H'], [11, 'C'], [10, 'S']], [14, 14, 13, 13, 9, 8], ['C', 'S', 'S', 'S', 'S', 'C'], False, False),  # no flush draw
    ])
    def test_nut_flush_draw_both_flops(self, flop1, flop2, num_list, suit_list, is_board_paired_on_flop, expected_res):
        amhof = AnalyseMyHandOnFlop(num_list, suit_list, flop1, flop2)
        amhof.is_board_paired_on_flop1 = is_board_paired_on_flop
        amhof.is_board_paired_on_flop2 = is_board_paired_on_flop
        actual_res = amhof.nut_flush_draw_both_flops()
        assert actual_res == expected_res

    @pytest.mark.parametrize('num_list,suit_list,two_card_straight_flush_on_flop_combis,expected_res', [
        ([14, 14, 13, 13, 8, 7], ['D', 'S', 'S', 'S', 'C', 'C'], [[[8, 'C'], [7, 'C']], [[6, 'D'], [5, 'D']]], True),  # I have straight flush in my hand
        ([14, 14, 13, 13, 8, 7], ['D', 'S', 'S', 'S', 'S', 'C'], [[[8, 'C'], [7, 'C']], [[6, 'D'], [5, 'D']]], False),  # I do not have straight flush in my hand
    ])
    def test_straight_flush(self, num_list, suit_list, two_card_straight_flush_on_flop_combis, expected_res):
        # with mock.patch('analyse_my_hand_on_flop_turn_river.analyse_my_hand_on_flop.FlopHelper.two_card_straight_flush_on_flop_combis', return_value=two_card_straight_flush_combis):
        amhof = AnalyseMyHandOnFlop(num_list, suit_list, [[13, 'C'], [9, 'C'], [8, 'D']], [[12, 'C'], [11, 'C'], [10, 'S']])
        amhof.two_card_straight_flush_on_flop_combis = two_card_straight_flush_on_flop_combis
        actual_res = amhof.straight_flush()
        assert actual_res == expected_res

    @pytest.mark.parametrize('flop1,flop2,num_list,expected_res', [
        ([[10, 'S'], [10, 'D'], [2, 'C']], [[10, 'S'], [10, 'D'], [2, 'C']], [14, 13, 12, 11, 10, 5], (True, True, False, False, False, False)),  # trips with more than 3 overs on both flops
        ([[10, 'S'], [10, 'D'], [9, 'C']], [[10, 'S'], [10, 'D'], [9, 'C']], [11, 12, 10, 3, 3, 2], (False, False, True, True, False, False)),  # trips with less than 3 overs on both flops
        ([[10, 'S'], [10, 'D'], [9, 'C']], [[10, 'S'], [10, 'D'], [9, 'C']], [11, 12, 12, 3, 3, 2], (False, False, False, False, False, False)),  # I have no trips
        ([[10, 'S'], [2, 'D'], [2, 'C']], [[10, 'S'], [2, 'D'], [2, 'C']], [9, 8, 7, 6, 5, 2], (False, False, False, False, True, True)),  # trips with overcard on board and I don't have the overcard
    ])
    @mock.patch('flop_turn_river_cards.TheFlop.detect_flop_nums_and_suit', return_value=([[10, 'S'], [10, 'D'], [2, 'C']], [[10, 'S'], [10, 'D'], [2, 'C']]))
    def test_trips_checker(self, mock_detect_flop_nums_and_suit, flop1, flop2, num_list, expected_res):
        with mock.patch('flop_turn_river_cards.TheFlop.detect_flop_nums_and_suit', return_value=(flop1, flop2)):
            amhof = AnalyseMyHandOnFlop(num_list, suit_list, flop1, flop2)
            actual_res = amhof.trips_checker()
            assert actual_res == expected_res

    @pytest.mark.parametrize('num_list,is_flop_rainbow,is_straight_completed_on_flop,open_or_closed_straight_flop,two_card_combis_that_complete_the_straight_on_flop,expected_res', [
        ([14, 13, 12, 11, 7, 6], True, True, 'C', [[7, 6]], (True, True)),  # I have nut straight on a closed rainbow flop
        ([14, 13, 12, 11, 7, 6], False, True, 'C', [[7, 6]], (False, False)),  # I have nut straight on a closed on non-rainbow flop
        ([14, 13, 12, 11, 7, 6], True, True, 'O', [[7, 6]], (False, False)),  # I have nut straight on a open and rainbow flop
        ([14, 13, 12, 11, 6, 6], True, True, 'C', [[7, 6]], (False, False)),  # I do not have nut straight on rainbow closed flop
    ])
    def test_nut_straight_on_closed_rainbow_board(self, num_list,is_flop_rainbow,open_or_closed_straight_flop, is_straight_completed_on_flop,
                                                  two_card_combis_that_complete_the_straight_on_flop, expected_res):
        amhof = AnalyseMyHandOnFlop(num_list, suit_list, [[10, 'H'], [8, 'C'], [14, 'D']], [[10, 'H'], [8, 'C'], [12, 'D']])

        amhof.is_flop1_rainbow = is_flop_rainbow
        amhof.is_flop2_rainbow = is_flop_rainbow
        amhof.is_straight_completed_on_flop1 = is_straight_completed_on_flop
        amhof.is_straight_completed_on_flop2 = is_straight_completed_on_flop
        amhof.open_or_closed_straight_flop1 = open_or_closed_straight_flop
        amhof.open_or_closed_straight_flop2 = open_or_closed_straight_flop
        amhof.two_card_combis_that_complete_the_straight_on_flop1 = two_card_combis_that_complete_the_straight_on_flop
        amhof.two_card_combis_that_complete_the_straight_on_flop2 = two_card_combis_that_complete_the_straight_on_flop

        actual = amhof.nut_straight_on_closed_rainbow_board()
        assert actual == expected_res

    @pytest.mark.parametrize('flop1,flop2,num_list,expected_res', [
        ([[10, 'S'], [9, 'D'], [2, 'C']], [[10, 'S'], [9, 'D'], [2, 'C']], [14, 13, 12, 11, 10, 9], (True, True, [10, 9], [10, 9])),  # I have top two pair
        ([[10, 'S'], [9, 'D'], [2, 'C']], [[10, 'S'], [9, 'D'], [2, 'C']], [14, 13, 12, 11, 10, 2], (False, False, [], [])),  # I have two pair but not top two
    ])
    @mock.patch('flop_turn_river_cards.TheFlop.detect_flop_nums_and_suit', return_value=([[10, 'S'], [10, 'D'], [2, 'C']], [[10, 'S'], [10, 'D'], [2, 'C']]))
    def test_top_two_pair(self, mock_detect_flop_nums_and_suit, flop1, flop2, num_list, expected_res):
        with mock.patch('flop_turn_river_cards.TheFlop.detect_flop_nums_and_suit', return_value=(flop1, flop2)):
            amhof = AnalyseMyHandOnFlop(num_list, suit_list, flop1, flop2)
            actual_res = amhof.top_two_pair()
            assert actual_res == expected_res

    @pytest.mark.parametrize('flop1,flop2,num_list,expected_res', [
        ([[10, 'S'], [9, 'D'], [2, 'C']], [[10, 'S'], [9, 'D'], [2, 'C']], [11, 11, 12, 11, 10, 9], (True, True)),  # I have overpair to the flop
        ([[10, 'S'], [9, 'D'], [2, 'C']], [[10, 'S'], [9, 'D'], [2, 'C']], [9, 9, 8, 7, 6, 2], (False, False)),  # I have pair but it is not overpair to the flop
        ([[10, 'S'], [9, 'D'], [2, 'C']], [[10, 'S'], [9, 'D'], [2, 'C']], [10, 10, 12, 11, 10, 9], (False, False)),  # I have pair that is same as top card (i.e. set)
    ])
    @mock.patch('flop_turn_river_cards.TheFlop.detect_flop_nums_and_suit', return_value=([[10, 'S'], [10, 'D'], [2, 'C']], [[10, 'S'], [10, 'D'], [2, 'C']]))
    def test_overpair_on_flop(self, mock_detect_flop_nums_and_suit, flop1, flop2, num_list, expected_res):
        with mock.patch('flop_turn_river_cards.TheFlop.detect_flop_nums_and_suit', return_value=(flop1, flop2)):
            amhof = AnalyseMyHandOnFlop(num_list, suit_list, flop1, flop2)
            actual_res = amhof.overpair_on_flop()
            assert actual_res == expected_res

    @pytest.mark.parametrize('num_list,suit_list,is_flush_completed_on_flop,nut_flush_nums_flop,nut_flush_suit_flop,expected_res', [
        ([14, 14, 13, 13, 12, 12], ['S', 'C', 'H', 'C', 'S', 'C'], True, 14, 'S', (True, True)),  # I have nut flush
        ([14, 14, 13, 13, 12, 12], ['S', 'C', 'H', 'C', 'S', 'C'], True, 12, 'S', (True, True)),  # I have nut flush
        ([14, 13, 12, 9, 5, 4], ['C', 'S', 'C', 'H', 'S', 'C'], True, 13, 'S', (True, True)),  # I have nut flush, but bot did not detect
        ([14, 14, 13, 13, 12, 12], ['S', 'C', 'H', 'C', 'S', 'C'], True, 13, 'S', (False, False)),  # I do not have nut flush
        ([14, 14, 13, 13, 12, 12], ['S', 'C', 'H', 'C', 'S', 'C'], False, 14, 'S', (False, False)),  # No made flush on board
    ])
    @mock.patch('flop_turn_river_cards.TheFlop.detect_flop_nums_and_suit')
    def test_nut_flush_check(self, mock_detect_flop_nums_and_suit, num_list, suit_list, is_flush_completed_on_flop, nut_flush_nums_flop,
                             nut_flush_suit_flop, expected_res):
        amhof = AnalyseMyHandOnFlop(num_list, suit_list, [[10, 'H'], [8, 'C'], [14, 'D']], [[10, 'H'], [8, 'C'], [12, 'D']], 6)
        amhof.is_flush_completed_on_flop1 = is_flush_completed_on_flop
        amhof.is_flush_completed_on_flop2 = is_flush_completed_on_flop
        amhof.nut_flush_nums_flop1 = nut_flush_nums_flop
        amhof.nut_flush_nums_flop2 = nut_flush_nums_flop
        amhof.nut_flush_suit_flop1 = nut_flush_suit_flop
        amhof.nut_flush_suit_flop2 = nut_flush_suit_flop
        amhof.num_list = num_list
        amhof.suit_list = suit_list

        actual_res = amhof.nut_flush_check()
        assert actual_res == expected_res

    @pytest.mark.parametrize('flopped_which_set_on_flop,made_flush_on_flop,made_straight_on_flop,expected_res', [
        ('top', False, False, (True, True)),  # I flopped top set no made flush straight on flop
        ('middle', False, False, (False, False)),  # I flopped middle set no made flush straight on flop
        ('top', True, False, (False, False)),  # I flopped top set but made flush
        ('top', False, True, (False, False)),  # I flopped top set but made straight
    ])
    @mock.patch('flop_turn_river_cards.TheFlop.detect_flop_nums_and_suit')
    def test_top_set_no_made_flush_straight_checker(self, mock_detect_flop_nums_and_suit, flopped_which_set_on_flop, made_flush_on_flop,
                                                    made_straight_on_flop, expected_res):
        amhof = AnalyseMyHandOnFlop(num_list, suit_list, [[10, 'H'], [8, 'C'], [14, 'D']], [[10, 'H'], [8, 'C'], [12, 'D']])
        amhof.flopped_set_flop1 = flopped_which_set_on_flop
        amhof.flopped_set_flop2 = flopped_which_set_on_flop
        amhof.is_flush_completed_on_flop1 = made_flush_on_flop
        amhof.is_flush_completed_on_flop2 = made_flush_on_flop
        amhof.is_straight_completed_on_flop1 = made_straight_on_flop
        amhof.is_straight_completed_on_flop2 = made_straight_on_flop

        actual_res = amhof.top_set_no_made_flush_straight_checker()
        assert actual_res == expected_res

    @pytest.mark.parametrize('flopped_which_set_on_flop,made_flush_on_flop,made_straight_on_flop,expected_res', [
        ('top', False, False, (True, True)),  # I flopped top set no made flush straight on flop
        ('middle', False, False, (True, True)),  # I flopped middle set no made flush straight on flop
        ('bottom', False, False, (True, True)),  # I flopped bottom set no made flush straight on flop
        ('top', True, False, (False, False)),  # I flopped top set but made flush
        ('top', False, True, (False, False)),  # I flopped top set but made straight
    ])
    @mock.patch('flop_turn_river_cards.TheFlop.detect_flop_nums_and_suit')
    def test_any_set_no_made_flush_straight_checker(self, mock_detect_flop_nums_and_suit, flopped_which_set_on_flop, made_flush_on_flop,
                                                    made_straight_on_flop, expected_res):
        amhof = AnalyseMyHandOnFlop(num_list, suit_list, [[10, 'H'], [8, 'C'], [14, 'D']], [[10, 'H'], [8, 'C'], [12, 'D']])
        amhof.flopped_set_flop1 = flopped_which_set_on_flop
        amhof.flopped_set_flop2 = flopped_which_set_on_flop
        amhof.is_flush_completed_on_flop1 = made_flush_on_flop
        amhof.is_flush_completed_on_flop2 = made_flush_on_flop
        amhof.is_straight_completed_on_flop1 = made_straight_on_flop
        amhof.is_straight_completed_on_flop2 = made_straight_on_flop

        actual_res = amhof.any_set_no_made_flush_straight_checker()
        assert actual_res == expected_res

    @pytest.mark.parametrize('num_list,three_card_wrap_combis_on_flop,flopped_nut_flush_draw_flop,expected_res', [
        ([14, 14, 13, 8, 7, 4], [[9, 8, 7], [8, 7, 4], [7, 4, 3], [4, 3, 2]], True, (True, True)),  # I have nut flush draw and any wrap draw
        ([14, 14, 13, 4, 3, 2], [[9, 8, 7], [8, 7, 4], [7, 4, 3], [4, 3, 2]], True, (True, True)),  # I have nut flush draw and any wrap draw
        ([14, 14, 13, 5, 3, 2], [[9, 8, 7], [8, 7, 4], [7, 4, 3], [4, 3, 2]], True, (False, False)),  # I have nut flush draw and but no wrap draw
        ([14, 14, 13, 4, 3, 2], [[9, 8, 7], [8, 7, 4], [7, 4, 3], [4, 3, 2]], False, (False, False)),  # I do not have flush draw but do have wrap
        ([14, 14, 13, 8, 7, 4], [], True, (False, False)),  # No wrap draw available on flop
        ([14, 14, 13, 9, 8, 7], [[9, 8, 7], [8, 7, 4], [7, 4, 3], [4, 3, 2]], False, (False, False)),  # No flush draw available on flop

    ])
    @mock.patch('flop_turn_river_cards.TheFlop.detect_flop_nums_and_suit')
    def test_nut_flush_draw_any_wrap(self, mock_detect_flop_nums_and_suit, num_list, three_card_wrap_combis_on_flop,
                                     flopped_nut_flush_draw_flop, expected_res):
        amhof = AnalyseMyHandOnFlop(num_list, suit_list, [[10, 'H'], [8, 'C'], [14, 'D']], [[10, 'H'], [8, 'C'], [12, 'D']])
        amhof.three_card_wrap_combis_on_flop1 = three_card_wrap_combis_on_flop
        amhof.three_card_wrap_combis_on_flop2 = three_card_wrap_combis_on_flop
        amhof.flopped_nut_flush_draw_flop1 = flopped_nut_flush_draw_flop
        amhof.flopped_nut_flush_draw_flop2 = flopped_nut_flush_draw_flop

        actual_res = amhof.nut_flush_draw_any_wrap()
        assert actual_res == expected_res

    @pytest.mark.parametrize('num_list,suit_list,is_flush_draw_on_flop,nut_flush_draw_suit_on_flop,two_card_combis_that_complete_the_straight_on_flop,'
                             'flopped_set_flop,expected_res', [
        ([14, 14, 13, 9, 8, 7], ['S', 'C', 'H', 'C', 'S', 'C'], True, 'S',  [[9, 8], [8, 4], [4, 3]], None, (True, True)),  # nut straight + flush draw
        ([14, 14, 13, 9, 8, 7], ['S', 'C', 'H', 'C', 'S', 'C'], False, None,  [[9, 8], [8, 4], [4, 3]], 'middle', (True, True)),  # nut straight + set
        ([14, 14, 13, 9, 8, 7], ['S', 'C', 'H', 'C', 'S', 'C'], False, None,  [[9, 8], [8, 4], [4, 3]], None, (False, False)),  # nut straight + no set no flush draw
        ([14, 14, 13, 9, 7, 4], ['S', 'C', 'H', 'C', 'S', 'C'], True, 'S',  [[9, 8], [8, 4], [4, 3]], 'middle', (False, False)),  # got the non nut straight
    ])
    @mock.patch('flop_turn_river_cards.TheFlop.detect_flop_nums_and_suit')
    def test_flopped_nut_straight_with_house_or_flush_redraw(self, mock_detect_flop_nums_and_suit, num_list, suit_list, is_flush_draw_on_flop,
                                                             nut_flush_draw_suit_on_flop, two_card_combis_that_complete_the_straight_on_flop,
                                                             flopped_set_flop, expected_res):
        amhof = AnalyseMyHandOnFlop(num_list, suit_list, [[10, 'H'], [8, 'C'], [14, 'D']], [[10, 'H'], [8, 'C'], [12, 'D']])
        amhof.num_list = num_list
        amhof.suit_list = suit_list
        amhof.nut_flush_draw_suit_on_flop1 = nut_flush_draw_suit_on_flop
        amhof.nut_flush_draw_suit_on_flop2 = nut_flush_draw_suit_on_flop
        amhof.two_card_combis_that_complete_the_straight_on_flop1 = two_card_combis_that_complete_the_straight_on_flop
        amhof.two_card_combis_that_complete_the_straight_on_flop2 = two_card_combis_that_complete_the_straight_on_flop
        amhof.is_flush_draw_on_flop1 = is_flush_draw_on_flop
        amhof.is_flush_draw_on_flop2 = is_flush_draw_on_flop
        amhof.flopped_set_flop1 = flopped_set_flop
        amhof.flopped_set_flop2 = flopped_set_flop

        actual_res = amhof.flopped_nut_straight_with_house_or_flush_redraw()
        assert actual_res == expected_res

    @pytest.mark.parametrize('flopped_set_flop,is_straight_completed_on_flop,is_flush_completed_on_flop,expected_res', [
        ('top', True, False, (True, True)),  # I flopped top set on made straight board
        ('middle', True, False, (True, True)),  # I flopped middle set on made straight board
        ('bottom', True, False, (True, True)),  # I flopped bottom set on made straight board
        ('middle', False, False, (False, False)),  # I flopped top set but no made straight or flush
        (None, True, True, (False, False)),  # I did not flop any set
    ])
    @mock.patch('flop_turn_river_cards.TheFlop.detect_flop_nums_and_suit')
    def test_any_set_on_made_flush_straight_board(self, mock_detect_flop_nums_and_suit, flopped_set_flop,
                                                  is_straight_completed_on_flop, is_flush_completed_on_flop, expected_res):
        amhof = AnalyseMyHandOnFlop(num_list, suit_list, [[10, 'H'], [8, 'C'], [14, 'D']], [[10, 'H'], [8, 'C'], [12, 'D']])
        amhof.flopped_set_flop1 = flopped_set_flop
        amhof.flopped_set_flop2 = flopped_set_flop
        amhof.is_straight_completed_on_flop1 = is_straight_completed_on_flop
        amhof.is_straight_completed_on_flop2 = is_straight_completed_on_flop
        amhof.is_flush_completed_on_flop1 = is_flush_completed_on_flop
        amhof.is_flush_completed_on_flop2 = is_flush_completed_on_flop

        actual_res = amhof.any_set_on_made_flush_straight_board()
        assert actual_res == expected_res

    @pytest.mark.parametrize('flop1,flop2,num_list,expected_res', [
        ([[14, 'S'], [13, 'D'], [12, 'C']], [[14, 'S'], [13, 'D'], [12, 'C']], [11, 10, 8, 7, 6, 5], (True, True, False, False)),  # I have AKQJ10 straight on a rainbow board
        ([[14, 'S'], [13, 'S'], [12, 'C']], [[14, 'S'], [13, 'S'], [12, 'C']], [11, 10, 8, 7, 6, 5], (False, False, True, True)),  # I have AKQJ10 straight on non-rainbow board
        ([[13, 'H'], [11, 'S'], [10, 'C']], [[13, 'H'], [11, 'S'], [10, 'C']], [14, 5, 5, 3, 2, 2], (False, False, False, False)),  # Issue in function picked up during bot running this returned True for straight AKQJ10
    ])
    @mock.patch('flop_turn_river_cards.TheFlop.detect_flop_nums_and_suit')
    def test_nut_straight_with_AKQJ10(self, mock_detect_flop_nums_and_suit, flop1, flop2, num_list, expected_res):
        """
        N.B in case I forget, the case where I have nut flush draw with the nut straight is already considered in another function, no need to consider agian here.
        It's considered in nut straight with redraws function.
        """
        with mock.patch('flop_turn_river_cards.TheFlop.detect_flop_nums_and_suit', return_value=(flop1, flop2)):
            amhof = AnalyseMyHandOnFlop(num_list, suit_list, flop1, flop2)
            actual_res = amhof.nut_straight_with_AKQJ10()
            assert actual_res == expected_res

    @pytest.mark.parametrize('flop1,flop2,num_list,suit_list,is_flush_draw_on_flop,nut_flush_draw_suit_on_flop,'
                             'is_flush_completed_on_flop,is_board_paired_on_flop,expected_res',
                             [
        ([[14, 'S'], [13, 'D'], [2, 'C']], [[14, 'S'], [13, 'D'], [2, 'C']], [12, 11, 10, 7, 6, 5],
         ['C', 'C', 'C', 'C', 'C', 'C'], False, 'C', False, False, (True, True, False, False, False, False)),  # I have AKQJ10 wrap on a rainbow board
        ([[14, 'S'], [13, 'S'], [2, 'C']], [[14, 'S'], [13, 'S'], [2, 'C']], [12, 11, 10, 7, 6, 5],
         ['S', 'C', 'C', 'C', 'S', 'C'], True, 'S', False, False, (False, False, True, True, False, False)),  # I have AKQJ10 wrap with Q high flush draw at least
        ([[14, 'S'], [13, 'S'], [2, 'C']], [[14, 'S'], [13, 'S'], [2, 'C']], [12, 11, 10, 7, 6, 5],
         ['C', 'S', 'C', 'C', 'S', 'C'], True, 'S', False, False, (False, False, False, False, True, True)),  # I have AKQJ10 wrap with lower than Q flush draw
        ([[14, 'S'], [13, 'S'], [2, 'C']], [[14, 'S'], [13, 'S'], [2, 'C']], [12, 11, 10, 7, 6, 5],
         ['C', 'D', 'C', 'C', 'S', 'C'], True, 'S', False, False, (False, False, False, False, True, True)),  # I have AKQJ10 wrap with no flush draw
        ([[14, 'S'], [13, 'S'], [2, 'C']], [[14, 'S'], [13, 'S'], [2, 'C']], [12, 11, 10, 7, 6, 5],
         ['C', 'D', 'C', 'C', 'S', 'C'], True, 'S', True, False, (False, False, False, False, False, False)),  # I have AKQJ10 wrap but flush completed
        ([[14, 'S'], [13, 'S'], [2, 'C']], [[14, 'S'], [13, 'S'], [2, 'C']], [12, 11, 10, 7, 6, 5],
         ['C', 'D', 'C', 'C', 'S', 'C'], True, 'S', False, True, (False, False, False, False, False, False)),  # I have AKQJ10 wrap but board paired
        ([[14, 'S'], [13, 'D'], [12, 'C']], [[14, 'S'], [13, 'D'], [12, 'C']], [12, 11, 10, 7, 6, 5],
         ['C', 'C', 'C', 'C', 'C', 'C'], False, 'C', False, False, (False, False, False, False, False, False)),  # Straight completed on flop
    ])
    @mock.patch('flop_turn_river_cards.TheFlop.detect_flop_nums_and_suit')
    def test_AKQJ10_wrap(self, mock_detect_flop_nums_and_suit, flop1, flop2, num_list, suit_list, is_flush_draw_on_flop, nut_flush_draw_suit_on_flop,
                              is_flush_completed_on_flop, is_board_paired_on_flop, expected_res):
        with mock.patch('flop_turn_river_cards.TheFlop.detect_flop_nums_and_suit', return_value=(flop1, flop2)):
            amhof = AnalyseMyHandOnFlop(num_list, suit_list, flop1, flop2)
            amhof.is_flush_draw_on_flop1 = is_flush_draw_on_flop
            amhof.is_flush_draw_on_flop2 = is_flush_draw_on_flop
            amhof.nut_flush_draw_suit_on_flop1 = nut_flush_draw_suit_on_flop
            amhof.nut_flush_draw_suit_on_flop2 = nut_flush_draw_suit_on_flop
            amhof.is_flush_completed_on_flop1 = is_flush_completed_on_flop
            amhof.is_flush_completed_on_flop2 = is_flush_completed_on_flop
            amhof.is_board_paired_on_flop1 = is_board_paired_on_flop
            amhof.is_board_paired_on_flop2 = is_board_paired_on_flop

            actual_res = amhof.AKQJ10_wrap()
            assert actual_res == expected_res

    @pytest.mark.parametrize('flop1,flop2,num_list,expected_res', [
        ([[14, 'S'], [13, 'D'], [2, 'C']], [[14, 'S'], [13, 'D'], [2, 'C']], [14, 13, 12, 11, 10, 5], (True, True)),  # I have AKQJ10 wrap and top two pair
        ([[14, 'S'], [13, 'D'], [2, 'C']], [[14, 'S'], [13, 'D'], [2, 'C']], [14, 12, 11, 10, 3, 2], (True, True)),  # I have AKQJ10 wrap and two pair with top pair
        ([[14, 'S'], [13, 'D'], [2, 'C']], [[14, 'S'], [13, 'D'], [2, 'C']], [14, 12, 11, 10, 3, 3], (False, False)),  # I have AKQJ10 wrap but no two pair with top pair or top two
        ([[14, 'S'], [13, 'D'], [2, 'C']], [[14, 'S'], [13, 'D'], [2, 'C']], [14, 13, 11, 10, 3, 3], (False, False)),  # I have top two pair but not AKQJ10 wrap
    ])
    def test_AKQJ10_wrap_top_two_pair(self, flop1,flop2,num_list,expected_res):
        """
        Purely a note on unit test, this isn't a great unit test in that it relies on other functions running correctly.
        But it is okay, in my case I want the other functions to be run!!!!

        What I mean is that if you click into the AKQJ10_wrap_top_two_pair() function that we are testing,
        you will see other functions or attributes like self.flopped_top_two_pair_on_flop1 that gets run
        based on the input we are giving, but usually you want to test whatever function you are testing
        in isolation without any external dependency.

        But again this is okay, because I want to make sure other functions run as expected!
        The below unit tests also opeaate in this manner.
        """
        amhof = AnalyseMyHandOnFlop(num_list, suit_list, flop1, flop2)
        actual_res = amhof.AKQJ10_wrap_top_two_pair()
        assert actual_res == expected_res

    @pytest.mark.parametrize('flop1,flop2,num_list,suit_list,expected_res', [
        ([[14, 'S'], [13, 'S'], [2, 'C']], [[14, 'S'], [13, 'S'], [2, 'C']], [14, 13, 12, 11, 10, 5], ['C', 'C', 'S', 'S', 'H', 'H'], (True, True)),  # I have AKQJ10 wrap and nut flush draw
        ([[14, 'S'], [13, 'S'], [2, 'C']], [[14, 'S'], [13, 'S'], [2, 'C']], [14, 13, 12, 11, 10, 5], ['C', 'C', 'C', 'S', 'S', 'H'], (False, False)),  # I have AKQJ10 wrap but not the nut flush draw
        ([[14, 'S'], [13, 'S'], [2, 'C']], [[14, 'S'], [13, 'S'], [2, 'C']], [14, 13, 12, 11, 10, 5], ['C', 'C', 'S', 'C', 'H', 'H'], (False, False)),  # I have AKQJ10 wrap and nut flush draw nums but not the flush draw
    ])
    def test_AKQJ10_wrap_nut_flush_draw(self, flop1,flop2,num_list,suit_list,expected_res):
        amhof = AnalyseMyHandOnFlop(num_list, suit_list, flop1, flop2)
        actual_res = amhof.AKQJ10_wrap_nut_flush_draw()
        assert actual_res == expected_res

    @pytest.mark.parametrize('num_list,suit_list,three_card_wrap_combis_on_flop,is_flush_draw_on_flop,nut_flush_draw_suit_on_flop,expected_res', [
        ([14, 14, 13, 9, 8, 7], ['S', 'C', 'H', 'C', 'S', 'C'], [[9, 8, 7], [8, 7, 4], [7, 4, 3], [4, 3, 2]], True, 'S', (True, True, True, True)),  # nut wrap + non nut flush draw
        ([14, 14, 13, 8, 7, 4], ['S', 'C', 'H', 'C', 'S', 'C'], [[9, 8, 7], [8, 7, 4], [7, 4, 3], [4, 3, 2]], True, 'S', (False, False, False, False)),  # non nut wrap + non nut flush draw
        ([14, 14, 13, 9, 8, 7], ['S', 'C', 'H', 'C', 'S', 'C'], [[9, 8, 7], [8, 7, 4], [7, 4, 3], [4, 3, 2]], False, None, (False, False, True, True)),  # nut wrap but no flush draw on flop

    ])
    @mock.patch('flop_turn_river_cards.TheFlop.detect_flop_nums_and_suit')
    def test_nut_wrap_non_nut_flush_draw(self, mock_detect_flop_nums_and_suit, num_list, suit_list, three_card_wrap_combis_on_flop,
                                         is_flush_draw_on_flop, nut_flush_draw_suit_on_flop, expected_res):
        amhof = AnalyseMyHandOnFlop(num_list, suit_list, [[5, 'H'], [6, 'C'], [7, 'D']], [[7, 'H'], [6, 'C'], [5, 'D']])
        amhof.num_list = num_list
        amhof.suit_list = suit_list
        amhof.three_card_wrap_combis_on_flop1 = three_card_wrap_combis_on_flop
        amhof.three_card_wrap_combis_on_flop2 = three_card_wrap_combis_on_flop
        amhof.is_flush_draw_on_flop1 = is_flush_draw_on_flop
        amhof.is_flush_draw_on_flop2 = is_flush_draw_on_flop
        amhof.nut_flush_draw_suit_on_flop1 = nut_flush_draw_suit_on_flop
        amhof.nut_flush_draw_suit_on_flop2 = nut_flush_draw_suit_on_flop

        actual_res = amhof.nut_wrap_non_nut_flush_draw()
        assert actual_res == expected_res

    # @pytest.mark.parametrize('num_list,suit_list,three_card_wrap_combis_on_flop,expected_res', [
    #     ([14, 14, 13, 8, 7, 4], ['S', 'C', 'H', 'C', 'S', 'C'], [[9, 8, 7], [8, 7, 4], [7, 4, 3], [4, 3, 2]], (True, True)),  # nut flush draw + non nut wrap
    #     # ([14, 14, 13, 7, 4, 3], ['S', 'C', 'H', 'C', 'S', 'C'], [[9, 8, 7], [8, 7, 4], [7, 4, 3], [4, 3, 2]], (True, True)),  # nut flush draw + non nut wrap
    #     # ([14, 14, 13, 7, 4, 3], ['S', 'C', 'H', 'C', 'S', 'C'], [[9, 8, 7], [8, 7, 4], [7, 4, 3], [4, 3, 2]], (False, False)),  # no nut flush draw + wrap
    #     # ([14, 14, 13, 7, 3, 3], ['S', 'C', 'H', 'C', 'S', 'C'], [[9, 8, 7], [8, 7, 4], [7, 4, 3], [4, 3, 2]], (False, False)),  # nut flush draw + no wrap
    # ])
    # @mock.patch('flop_turn_river_cards.TheFlop.detect_flop_nums_and_suit')
    # def test_non_nut_wrap_nut_flush_draw(self, mock_detect_flop_nums_and_suit, num_list, suit_list, three_card_wrap_combis_on_flop,
    #                                      expected_res):
    #     amhof = AnalyseMyHandOnFlop(num_list, suit_list, [[5, 'H'], [6, 'C'], [7, 'D']], [[7, 'H'], [6, 'C'], [5, 'D']])
    #     amhof.num_list = num_list
    #     amhof.suit_list = suit_list
    #     amhof.three_card_wrap_combis_on_flop1 = three_card_wrap_combis_on_flop
    #     amhof.three_card_wrap_combis_on_flop2 = three_card_wrap_combis_on_flop
    #
    #     actual_res = amhof.non_nut_wrap_nut_flush_draw()
    #     assert actual_res == expected_res

    @pytest.mark.parametrize('flop1,flop2,num_list,suit_list,expected_res', [
        ([[10, 'S'], [9, 'S'], [2, 'C']], [[10, 'S'], [9, 'S'], [2, 'C']],[14, 11, 8, 8, 7, 4], ['S', 'S', 'C', 'C', 'C', 'C'], (True, True)),  # nut flush draw + straight open-ended
        ([[10, 'S'], [9, 'S'], [2, 'C']], [[10, 'S'], [9, 'S'], [2, 'C']],[13, 11, 8, 8, 7, 4], ['S', 'S', 'C', 'C', 'C', 'C'], (False, False)),  # no nut flush draw + do have straight draw
        ([[10, 'S'], [9, 'S'], [2, 'C']], [[10, 'S'], [9, 'S'], [2, 'C']],[14, 12, 8, 8, 6, 4], ['S', 'S', 'C', 'C', 'C', 'C'], (False, False)),  # nut flush draw + do not have straight draw
        ([[10, 'S'], [9, 'S'], [2, 'C']], [[10, 'S'], [9, 'S'], [2, 'C']],[14, 11, 8, 8, 7, 4], ['S', 'C', 'C', 'C', 'C', 'C'], (False, False)),  # nut flush draw nums but no flush draw + straight open-ended
        ([[10, 'S'], [9, 'H'], [2, 'C']], [[10, 'S'], [9, 'H'], [2, 'C']],[14, 11, 8, 8, 7, 4], ['S', 'S', 'C', 'C', 'C', 'C'], (False, False)),  # no flush draw
    ])
    @mock.patch('flop_turn_river_cards.TheFlop.detect_flop_nums_and_suit')
    def test_nut_flush_draw_and_open_ended_straight(self, mock_detect_flop_nums_and_suit, flop1,flop2,num_list,suit_list,expected_res):
        amhof = AnalyseMyHandOnFlop(num_list, suit_list, flop1, flop2)

        actual_res = amhof.nut_flush_draw_and_open_ended_straight()
        assert actual_res == expected_res

    @pytest.mark.parametrize('num_list,suit_list,nut_flush_draw_nums_on_flop,nut_flush_draw_suit_on_flop,expected_res', [
        ([14, 14, 13, 8, 7, 4], ['S', 'C', 'C', 'C', 'S', 'C'], 14, 'S', (True, True)),  # I have nut flush draw
        ([14, 14, 13, 8, 7, 4], ['C', 'C', 'S', 'S', 'C', 'C'], 14, 'S', (False, False)),  # I have flush draw but not nut flush
        ([14, 14, 13, 8, 7, 4], ['C', 'S', 'C', 'C', 'S', 'C'], 14, 'S', (True, True)),  # I have nut flush draw
        ([14, 13, 12, 8, 6, 4], ['C', 'D', 'H', 'S', 'C', 'H'], 14, 'C', (True, True)),  # I have nut flush draw
        ([14, 13, 12, 8, 6, 4], ['C', 'D', 'H', 'S', 'S', 'H'], 14, 'C', (False, False)),  # I have nut flush draw nums and suit but no flush
    ])
    def test_nut_flush_draw(self, num_list, suit_list, nut_flush_draw_nums_on_flop, nut_flush_draw_suit_on_flop, expected_res):
        amhof = AnalyseMyHandOnFlop(num_list, suit_list, [[5, 'H'], [6, 'C'], [7, 'D']], [[7, 'H'], [6, 'C'], [5, 'D']])
        amhof.num_list = num_list
        amhof.suit_list = suit_list
        amhof.nut_flush_draw_nums_on_flop1 = nut_flush_draw_nums_on_flop
        amhof.nut_flush_draw_nums_on_flop2 = nut_flush_draw_nums_on_flop
        amhof.nut_flush_draw_suit_on_flop1 = nut_flush_draw_suit_on_flop
        amhof.nut_flush_draw_suit_on_flop2 = nut_flush_draw_suit_on_flop

        actual_res = amhof.nut_flush_draw()
        assert actual_res == expected_res

    @pytest.mark.parametrize('flopped_set_flop,flopped_nut_wrap_on_rainbow_board_flop,flopped_nut_wrap_on_non_rainbow_board_flop,expected_res', [
        ('middle', True, False, (True, True, False, False)),  # flopped middle set and nut wrap on rainbow
        ('middle', False, True, (False, False, True, True)),  # flopped middle set nut wrap on non-rainbow board
        ('middle', False, False, (False, False, False, False)),  # flopped middle set no wrap
    ])
    def test_middle_set_with_nut_wrap(self, flopped_set_flop,flopped_nut_wrap_on_rainbow_board_flop,flopped_nut_wrap_on_non_rainbow_board_flop,expected_res):
        amhof = AnalyseMyHandOnFlop(num_list, suit_list, [[5, 'H'], [6, 'C'], [7, 'D']], [[7, 'H'], [6, 'C'], [5, 'D']])
        amhof.flopped_set_flop1 = flopped_set_flop
        amhof.flopped_set_flop2 = flopped_set_flop
        amhof.flopped_nut_wrap_on_rainbow_board_flop1 = flopped_nut_wrap_on_rainbow_board_flop
        amhof.flopped_nut_wrap_on_rainbow_board_flop2 = flopped_nut_wrap_on_rainbow_board_flop
        amhof.flopped_nut_wrap_on_non_rainbow_board_flop1 = flopped_nut_wrap_on_non_rainbow_board_flop
        amhof.flopped_nut_wrap_on_non_rainbow_board_flop2 = flopped_nut_wrap_on_non_rainbow_board_flop

        actual_res = amhof.middle_set_with_nut_wrap()
        assert actual_res == expected_res

    @pytest.mark.parametrize('num_list,three_card_wrap_combis_on_flop,is_flush_draw_on_flop,is_flush_completed_on_flop,expected_res', [
        ([14, 14, 13, 8, 7, 4], [[9, 8, 7], [8, 7, 4], [7, 4, 3], [4, 3, 2]], False, False, (True, True)),  # any wrap on rainbow board
        ([14, 14, 13, 8, 7, 4], [[9, 8, 7], [8, 7, 4], [7, 4, 3], [4, 3, 2]], False, True, (False, False)),  # any wrap on non rainbow board
        ([14, 14, 13, 8, 7, 4], [[9, 8, 7], [8, 7, 4], [7, 4, 3], [4, 3, 2]], True, False, (False, False)),  # any wrap on non rainbow board
        ([14, 14, 13, 8, 7, 7], [[9, 8, 7], [8, 7, 4], [7, 4, 3], [4, 3, 2]], False, False, (False, False)),  # no wrap on rainbow board
    ])
    @mock.patch('flop_turn_river_cards.TheFlop.detect_flop_nums_and_suit')
    def test_any_wrap_on_rainbow_board(self, mock_detect_flop_nums_and_suit, num_list, three_card_wrap_combis_on_flop,
                                         is_flush_draw_on_flop, is_flush_completed_on_flop, expected_res):
        amhof = AnalyseMyHandOnFlop(num_list, suit_list, [[5, 'H'], [6, 'C'], [7, 'D']], [[7, 'H'], [6, 'C'], [5, 'D']])
        amhof.num_list = num_list
        amhof.suit_list = suit_list
        amhof.three_card_wrap_combis_on_flop1 = three_card_wrap_combis_on_flop
        amhof.three_card_wrap_combis_on_flop2 = three_card_wrap_combis_on_flop
        amhof.is_flush_draw_on_flop1 = is_flush_draw_on_flop
        amhof.is_flush_draw_on_flop2 = is_flush_draw_on_flop
        amhof.is_flush_completed_on_flop1 = is_flush_completed_on_flop
        amhof.is_flush_completed_on_flop2 = is_flush_completed_on_flop

        actual_res = amhof.any_wrap_on_rainbow_board()
        assert actual_res == expected_res

    @pytest.mark.parametrize('flop1,flop2,num_list,suit_list,expected_res', [
        ([[10, 'S'], [9, 'S'], [2, 'C']], [[10, 'S'], [9, 'S'], [2, 'C']],[13, 13, 8, 8, 7, 4], ['S', 'C', 'S', 'C', 'C', 'C'], (True, True)),  # second nut flush draw with overpair
        ([[10, 'S'], [9, 'S'], [2, 'C']], [[10, 'S'], [9, 'S'], [2, 'C']],[13, 12, 8, 9, 7, 2], ['S', 'C', 'S', 'C', 'C', 'C'], (True, True)),  # second nut flush draw with two pair
        ([[10, 'S'], [9, 'S'], [2, 'C']], [[10, 'S'], [9, 'S'], [2, 'C']],[13, 13, 8, 8, 7, 4], ['S', 'C', 'C', 'C', 'C', 'C'], (False, False)),  # only second nut flush nums but no flush draw
        ([[10, 'S'], [9, 'S'], [2, 'C']], [[10, 'S'], [9, 'S'], [2, 'C']],[13, 12, 8, 8, 7, 4], ['S', 'C', 'S', 'C', 'C', 'C'], (False, False)),  # second nut flush draw but no two pair or overpair
        ([[10, 'S'], [9, 'H'], [2, 'C']], [[10, 'S'], [9, 'H'], [2, 'C']],[13, 13, 8, 8, 7, 4], ['S', 'C', 'S', 'C', 'C', 'C'], (False, False)),  # no flush draw
    ])
    @mock.patch('flop_turn_river_cards.TheFlop.detect_flop_nums_and_suit')
    def test_second_nut_flush_draw_with_two_pair_or_overpair_on_flop(self, mock_detect_flop_nums_and_suit, flop1,flop2,num_list,suit_list,expected_res):
        amhof = AnalyseMyHandOnFlop(num_list, suit_list, flop1, flop2)

        actual_res = amhof.second_nut_flush_draw_with_two_pair_or_overpair_on_flop()
        assert actual_res == expected_res

    @pytest.mark.parametrize('num_list,two_card_straight_draw_combi_flop,is_flop_rainbow,expected_res', [
        ([14, 14, 13, 9, 8, 4], [[9, 8], [8, 7]], True, (True, True)),  # I have open-ended nut straight on rainbow board with an overpair in my hand
        ([14, 14, 13, 8, 7, 4], [[9, 8], [8, 7]], True, (False, False)),  # I have open-ended non-nut straight on rainbow board with an overpair in my hand
        ([14, 13, 12, 9, 8, 4], [[9, 8], [8, 7]], True, (False, False)),  # I have open-ended nut straight on rainbow board without overpair
        ([14, 14, 13, 9, 8, 4], [[9, 8], [8, 7]], False, (False, False)),  # I have open-ended nut straight on non-rainbow board with an overpair in my hand
    ])
    @mock.patch('flop_turn_river_cards.TheFlop.detect_flop_nums_and_suit')
    def test_open_ended_straight_with_overpair_on_rainbow_flop(self, mock_detect_flop_nums_and_suit, num_list,
                                                               two_card_straight_draw_combi_flop,is_flop_rainbow,expected_res):
        with mock.patch('analyse_my_hand_on_flop_turn_river.analyse_my_hand_on_flop.FlopHelper.straight_draw_on_flop', return_value=([two_card_straight_draw_combi_flop, two_card_straight_draw_combi_flop])):
            amhof = AnalyseMyHandOnFlop(num_list, ['S', 'S', 'S', 'S', 'S', 'S'], [[5, 'H'], [6, 'C'], [7, 'D']], [[7, 'H'], [6, 'C'], [5, 'D']])
            amhof.num_list = num_list
            amhof.two_card_straight_draw_combi_flop1 = two_card_straight_draw_combi_flop
            amhof.two_card_straight_draw_combi_flop2 = two_card_straight_draw_combi_flop
            amhof.is_flop1_rainbow = is_flop_rainbow
            amhof.is_flop2_rainbow = is_flop_rainbow

            actual_res = amhof.open_ended_straight_draw_with_overpair_on_rainbow_flop()
            assert actual_res == expected_res

    @pytest.mark.parametrize('num_list,is_flop_rainbow,is_straight_completed_on_flop,open_or_closed_straight_flop,two_card_combis_that_complete_the_straight_on_flop,expected_res', [
        ([14, 13, 12, 11, 7, 6], True, True, 'C', [[7, 6]], (False, False)),  # I have nut straight on a closed rainbow flop
        ([14, 13, 12, 11, 7, 6], False, True, 'C', [[7, 6]], (True, True)),  # I have nut straight on a closed on non-rainbow flop
        ([14, 13, 12, 11, 7, 6], False, True, 'O', [[7, 6]], (False, False)),  # I have nut straight on a open and non-rainbow flop
        ([14, 13, 12, 11, 6, 6], True, True, 'C', [[7, 6]], (False, False)),  # I do not have nut straight on rainbow closed flop
    ])
    def test_nut_straight_on_closed_non_rainbow_board(self, num_list,is_flop_rainbow,open_or_closed_straight_flop, is_straight_completed_on_flop,
                                                  two_card_combis_that_complete_the_straight_on_flop, expected_res):
        amhof = AnalyseMyHandOnFlop(num_list, suit_list, [[10, 'H'], [8, 'C'], [14, 'D']], [[10, 'H'], [8, 'C'], [12, 'D']])

        amhof.is_flop1_rainbow = is_flop_rainbow
        amhof.is_flop2_rainbow = is_flop_rainbow
        amhof.is_straight_completed_on_flop1 = is_straight_completed_on_flop
        amhof.is_straight_completed_on_flop2 = is_straight_completed_on_flop
        amhof.open_or_closed_straight_flop1 = open_or_closed_straight_flop
        amhof.open_or_closed_straight_flop2 = open_or_closed_straight_flop
        amhof.two_card_combis_that_complete_the_straight_on_flop1 = two_card_combis_that_complete_the_straight_on_flop
        amhof.two_card_combis_that_complete_the_straight_on_flop2 = two_card_combis_that_complete_the_straight_on_flop

        actual = amhof.nut_straight_on_closed_non_rainbow_board()
        assert actual == expected_res

    @pytest.mark.parametrize('flop1,flop2,num_list,suit_list,expected_res', [
        ([[14, 'S'], [13, 'C'], [2, 'D']], [[14, 'S'], [13, 'C'], [2, 'D']], [14, 14, 8, 8, 7, 4], ['S', 'C', 'S', 'C', 'C', 'C'], (True, True)),  # I have top set nothing completed
        ([[14, 'S'], [13, 'C'], [2, 'D']], [[14, 'S'], [13, 'C'], [2, 'D']], [13, 13, 8, 8, 7, 4], ['S', 'C', 'S', 'C', 'C', 'C'], (True, True)),  # I have middle set nothing completed
        ([[14, 'S'], [13, 'C'], [2, 'D']], [[14, 'S'], [13, 'C'], [2, 'D']], [13, 12, 8, 8, 2, 2], ['S', 'C', 'S', 'C', 'C', 'C'], (True, True)),  # I have bottom set nothing completed
        ([[14, 'S'], [13, 'S'], [2, 'S']], [[14, 'S'], [13, 'S'], [2, 'S']], [14, 14, 8, 8, 7, 4], ['S', 'C', 'S', 'C', 'C', 'C'], (False, False)),  # I have top set but flush completed
        ([[14, 'S'], [13, 'C'], [10, 'D']], [[14, 'S'], [13, 'C'], [10, 'D']], [14, 14, 8, 8, 7, 4], ['S', 'C', 'S', 'C', 'C', 'C'], (False, False)),  # I have top set but straight completed
    ])
    @mock.patch('flop_turn_river_cards.TheFlop.detect_flop_nums_and_suit')
    def test_any_set_on_a_non_completed_flop(self, mock_detect_flop_nums_and_suit, flop1,flop2,num_list,suit_list,expected_res):
        amhof = AnalyseMyHandOnFlop(num_list, suit_list, flop1, flop2)

        actual_res = amhof.any_set_on_a_non_completed_flop()
        assert actual_res == expected_res

    @pytest.mark.parametrize('flop1,flop2,num_list,suit_list,expected_res', [
        ([[14, 'S'], [13, 'C'], [12, 'D']], [[14, 'S'], [13, 'C'], [12, 'D']],[11, 10, 8, 8, 7, 4], ['S', 'C', 'S', 'C', 'C', 'C'], (True, True)),  # I have nut straight
        ([[14, 'S'], [13, 'S'], [12, 'S']], [[14, 'S'], [13, 'S'], [12, 'S']],[11, 10, 8, 8, 7, 4], ['S', 'C', 'S', 'C', 'C', 'C'], (False, False)),  # I have nut straightut flush completed
        ([[10, 'S'], [8, 'C'], [7, 'D']], [[10, 'S'], [8, 'C'], [7, 'D']],[11, 9, 8, 8, 7, 4], ['S', 'C', 'S', 'C', 'C', 'C'], (True, True)),  # I have nut straight
        ([[10, 'S'], [8, 'C'], [7, 'D']], [[10, 'S'], [8, 'C'], [7, 'D']],[9, 8, 8, 7, 6], ['S', 'C', 'S', 'C', 'C', 'C'], (False, False)),  # I have straight but not nut straight
    ])
    @mock.patch('flop_turn_river_cards.TheFlop.detect_flop_nums_and_suit')
    def test_nut_straight_on_any_board_flop(self, mock_detect_flop_nums_and_suit, flop1,flop2,num_list,suit_list,expected_res):
        amhof = AnalyseMyHandOnFlop(num_list, suit_list, flop1, flop2)

        actual_res = amhof.nut_straight_on_any_board_flop()
        assert actual_res == expected_res

    @pytest.mark.parametrize('flop1,flop2,num_list,suit_list,expected_res', [
        ([[14, 'S'], [13, 'C'], [2, 'D']], [[14, 'S'], [13, 'C'], [2, 'D']],[14, 13, 8, 8, 7, 4], ['S', 'C', 'S', 'C', 'C', 'C'], (True, True)),  # I have high two pair
        ([[12, 'S'], [11, 'C'], [2, 'D']], [[12, 'S'], [11, 'C'], [2, 'D']],[12, 11, 8, 8, 7, 4], ['S', 'C', 'S', 'C', 'C', 'C'], (True, True)),  # I have high two pair just about
        ([[12, 'S'], [11, 'C'], [2, 'D']], [[12, 'S'], [11, 'C'], [2, 'D']],[12, 10, 8, 8, 7, 4], ['S', 'C', 'S', 'C', 'C', 'C'], (False, False)),  # I do not have high two pair
        ([[11, 'S'], [10, 'C'], [2, 'D']], [[11, 'S'], [10, 'C'], [2, 'D']],[11, 10, 8, 8, 7, 4], ['S', 'C', 'S', 'C', 'C', 'C'], (False, False)),  # There is no high two pair
        ([[14, 'S'], [13, 'S'], [2, 'D']], [[14, 'S'], [13, 'S'], [2, 'D']],[14, 13, 8, 8, 7, 4], ['S', 'C', 'S', 'C', 'C', 'C'], (False, False)),  # I have high two pair but flop is not rainbow
    ])
    @mock.patch('flop_turn_river_cards.TheFlop.detect_flop_nums_and_suit')
    def test_high_two_pair_on_flop_rainbow_board(self, mock_detect_flop_nums_and_suit, flop1,flop2,num_list,suit_list,expected_res):
        amhof = AnalyseMyHandOnFlop(num_list, suit_list, flop1, flop2)

        actual_res = amhof.high_two_pair_on_flop_rainbow_board()
        assert actual_res == expected_res

    @pytest.mark.parametrize('num_list,three_card_wrap_combis_on_flop,two_card_straight_draw_combi_flop,expected_res',
                             [
        ([14, 14, 13, 9, 6, 5], [[11, 10, 9], [10, 9, 6], [9, 6, 5], [6, 5, 4]], [], (True, True)),  # I have a wrap
        ([14, 14, 13, 9, 6, 4], [[11, 10, 9], [10, 9, 6], [9, 6, 5], [6, 5, 4]], [], (False, False)),  # I do not have a wrap
        ([14, 14, 12, 11, 6, 4], [], [[12, 11], [11, 8], [8, 7]], (True, True)),  # I have a straight draw
        ([14, 14, 12, 6, 6, 4], [], [[12, 11], [11, 8], [8, 7]], (False, False)),  # I do not have a straight draw
        ([14, 14, 13, 9, 6, 4], [], [], (False, False)),  # No wraps or straight draws avail
        ([14, 13, 11, 9, 8, 8], [[11, 10, 9], [14, 11, 10]], [[11, 10]], (False, False)),  # error from running bot, corrected
        ([14, 13, 11, 9, 8, 8], [[11, 10, 9], [14, 11, 10]], [[11, 10]], (False, False)),  # error from running bot, corrected
    ])
    def test_any_straight_or_wrap_draw(self, num_list, three_card_wrap_combis_on_flop, two_card_straight_draw_combi_flop, expected_res):
        amhof = AnalyseMyHandOnFlop(num_list, suit_list, [[13, 'H'], [12, 'C'], [7, 'D']], [[13, 'H'], [12, 'C'], [7, 'D']])
        amhof.three_card_wrap_combis_on_flop1 = three_card_wrap_combis_on_flop
        amhof.three_card_wrap_combis_on_flop2 = three_card_wrap_combis_on_flop
        amhof.two_card_straight_draw_combi_flop1 = two_card_straight_draw_combi_flop
        amhof.two_card_straight_draw_combi_flop2 = two_card_straight_draw_combi_flop

        # For now mock out nullify, add unit test later
        amhof.is_straight_completed_on_flop1 = False
        amhof.is_board_paired_on_flop1 = False
        amhof.is_flush_completed_on_flop1 = False
        amhof.is_straight_completed_on_flop2 = False
        amhof.is_board_paired_on_flop2 = False
        amhof.is_flush_completed_on_flop2 = False

        actual_res = amhof.any_straight_or_wrap_draw()
        assert actual_res == expected_res

    @pytest.mark.parametrize('flop1,flop2,num_list,suit_list,expected_res', [
        ([[14, 'S'], [13, 'S'], [12, 'C']], [[14, 'S'], [13, 'S'], [12, 'C']], [12, 11, 10, 10, 6, 5], ['S', 'S', 'C', 'C', 'C', 'C'], ('first', 'first')),  # I have nut flush
        ([[14, 'S'], [13, 'S'], [12, 'C']], [[14, 'S'], [13, 'S'], [12, 'C']], [11, 10, 10, 10, 6, 5], ['S', 'S', 'C', 'C', 'C', 'C'], ('second', 'second')),  # I have second nut flush
        ([[14, 'S'], [13, 'S'], [12, 'C']], [[14, 'S'], [13, 'S'], [12, 'C']], [10, 10, 10, 9, 6, 5], ['S', 'C', 'C', 'S', 'C', 'C'], ('third', 'third')),  # I have third nut flush
        ([[14, 'S'], [13, 'S'], [12, 'C']], [[14, 'S'], [13, 'S'], [12, 'C']], [9, 10, 10, 8, 6, 5], ['S', 'C', 'C', 'S', 'C', 'C'], ('baby', 'baby')),  # I have baby nut flush
        ([[14, 'S'], [13, 'S'], [12, 'C']], [[14, 'S'], [13, 'S'], [12, 'C']], [12, 11, 10, 10, 6, 5], ['S', 'C', 'C', 'C', 'C', 'C'], (None, None)),  # I have nut flush nums but no flush
        ([[14, 'S'], [13, 'S'], [12, 'C']], [[14, 'S'], [12, 'S'], [9, 'D']], [11, 10, 10, 6, 5, 4], ['S', 'S', 'C', 'C', 'C', 'C'], ('first', 'first')),  # I have nut flush, but with higher flush nums across the flops
        ([[14, 'S'], [13, 'S'], [12, 'C']], [[14, 'S'], [13, 'S'], [12, 'S']], [12, 11, 10, 10, 6, 5], ['S', 'S', 'C', 'C', 'C', 'C'], ('first', None)),  # I have nut flush on one board but on other board flush is completed
    ])
    def test_how_nutted_is_my_flush(self, flop1,flop2,num_list,suit_list,expected_res):
        amhof = AnalyseMyHandOnFlop(num_list, suit_list, flop1, flop2)
        actual_res = amhof.how_nutted_is_my_flush()
        assert actual_res == expected_res

    @pytest.mark.parametrize('flop1,flop2,num_list,expected_res',
                             [
        ([[14, 'S'], [13, 'S'], [12, 'C']], [[14, 'S'], [13, 'S'], [12, 'C']], [11, 11, 10, 10, 6, 5], (True, True)),  # I have nut straight
        ([[10, 'S'], [7, 'S'], [6, 'C']], [[10, 'S'], [7, 'S'], [6, 'C']], [9, 8, 3, 3, 2, 2], (True, True)),  # I have nut straight
        ([[10, 'S'], [9, 'S'], [7, 'C']], [[10, 'S'], [9, 'S'], [7, 'C']], [11, 8, 3, 3, 2, 2], (True, True)),  # I have nut straight
        ([[10, 'S'], [9, 'S'], [7, 'C']], [[10, 'S'], [9, 'S'], [7, 'C']], [8, 8, 6, 3, 2, 2], (False, False)),  # I have straight but not nut straight
        ([[10, 'S'], [7, 'S'], [6, 'C']], [[10, 'S'], [7, 'S'], [6, 'C']], [9, 9, 3, 3, 2, 2], (False, False)),  # I DO NOT have nut straight
    ])
    def test_flopped_nut_straight(self, flop1,flop2,num_list,expected_res):
        amhof = AnalyseMyHandOnFlop(num_list, suit_list, flop1, flop2)
        actual_res = amhof.flopped_nut_straight()
        assert actual_res == expected_res

    @pytest.mark.parametrize('flop1,flop2,suit_list,nut_flush_draw_suit_on_flop,is_flush_draw_on_flop,expected_res',
                             [
        ([[14, 'S'], [13, 'S'], [2, 'C']], [[14, 'S'], [13, 'S'], [2, 'C']], ['S', 'S', 'C', 'C', 'C', 'C'], 'S', True, (True, True)),  # I have flush draw
        ([[14, 'S'], [13, 'C'], [2, 'C']], [[14, 'S'], [13, 'C'], [2, 'C']], ['S', 'C', 'C', 'C', 'C', 'C'], 'S', True, (False, False)),  # I do not have flush draw
    ])
    def test_any_flush_draw(self, flop1, flop2, suit_list, nut_flush_draw_suit_on_flop, is_flush_draw_on_flop, expected_res):
        amhof = AnalyseMyHandOnFlop(num_list, suit_list, flop1, flop2)
        amhof.nut_flush_draw_suit_on_flop1 = nut_flush_draw_suit_on_flop
        amhof.nut_flush_draw_suit_on_flop2 = nut_flush_draw_suit_on_flop
        amhof.is_flush_draw_on_flop1 = is_flush_draw_on_flop
        amhof.is_flush_draw_on_flop2 = is_flush_draw_on_flop
        amhof.suit_list = suit_list
        actual_res = amhof.any_flush_draw()
        assert actual_res == expected_res

    @pytest.mark.parametrize('is_flush_completed_on_flop,suit_list,nut_flush_suit_flop,is_board_paired_on_flop,expected_res',
                             [
        (True, ['S', 'S', 'C', 'C', 'C', 'C'], 'S', False, (True, True)),  # I have some flush
        (True, ['S', 'C', 'C', 'C', 'C', 'C'], 'S', False, (False, False)),  # I do not have any flush
        (True, ['S', 'S', 'C', 'C', 'C', 'C'], 'S', True, (False, False)),  # I have some flush but board is paired
    ])
    def test_any_made_flush(self, is_flush_completed_on_flop, suit_list, nut_flush_suit_flop, is_board_paired_on_flop, expected_res):
        amhof = AnalyseMyHandOnFlop(num_list, suit_list, [[14, 'S'], [13, 'S'], [2, 'C']], [[14, 'S'], [13, 'S'], [2, 'C']])
        amhof.is_flush_completed_on_flop1 = is_flush_completed_on_flop
        amhof.is_flush_completed_on_flop2 = is_flush_completed_on_flop
        amhof.nut_flush_suit_flop1 = nut_flush_suit_flop
        amhof.nut_flush_suit_flop2 = nut_flush_suit_flop
        amhof.is_board_paired_on_flop1 = is_board_paired_on_flop
        amhof.is_board_paired_on_flop2 = is_board_paired_on_flop
        amhof.suit_list = suit_list
        actual_res = amhof.any_made_flush()
        assert actual_res == expected_res

    @pytest.mark.parametrize('flop1,flop2,board_paired,flush_completed,straight_completed,num_list,expected_res',
                             [
        ([[14, 'S'], [13, 'D'], [2, 'C']], [[14, 'S'], [13, 'D'], [2, 'C']], False, False, False, [14, 13, 10, 5, 5, 5], (True, True)),  # I have top two pair
        ([[14, 'S'], [13, 'D'], [2, 'C']], [[14, 'S'], [13, 'D'], [2, 'C']], False, False, False, [14, 10, 10, 5, 5, 2], (True, True)),  # I have any two pair
        ([[14, 'S'], [13, 'D'], [2, 'C']], [[14, 'S'], [13, 'D'], [2, 'C']], False, False, False, [14, 10, 10, 5, 5, 5], (False, False)),  # I have one pair
        ([[14, 'S'], [13, 'D'], [2, 'C']], [[14, 'S'], [13, 'D'], [2, 'C']], False, True, False, [14, 13, 10, 5, 5, 5], (False, False)),  # I have top two pair but flush completed
    ])
    def test_any_two_pair(self, flop1,flop2,board_paired,flush_completed,straight_completed,num_list,expected_res):
        amhof = AnalyseMyHandOnFlop(num_list, suit_list, flop1, flop2)
        amhof.flop1 = flop1
        amhof.flop2 = flop2
        amhof.is_board_paired_on_flop1 = board_paired
        amhof.is_board_paired_on_flop2 = board_paired
        amhof.is_flush_completed_on_flop1 = flush_completed
        amhof.is_flush_completed_on_flop2 = flush_completed
        amhof.is_straight_completed_on_flop1 = straight_completed
        amhof.is_straight_completed_on_flop2 = straight_completed
        actual_res = amhof.any_two_pair()
        assert actual_res == expected_res
