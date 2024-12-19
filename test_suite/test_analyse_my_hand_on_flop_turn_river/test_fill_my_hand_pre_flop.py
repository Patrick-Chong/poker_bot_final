from poker_bot_final.analyse_my_hand_on_flop_turn_river.fill_my_hand_pre_flop import PreFlopHandCombinations, ShouldWePlayThisPreFlopHand

import pytest
import mock


stack_tracker = {1: 500, 2: 600, 3: 100, 4: 100, 5: 300, 6: 200}
SPR_tracker = {1: 5, 2: 6, 3: 1, 4: 1, 5: 3, 6: 2}
guy_to_right_bet_size = 100
positions_of_players_to_act_ahead_of_me = []
pot_size = 100
my_position = 5
num_list = [10, 7, 3, 3, 2, 2]
suit_list = ['S', 'S', 'S', 'S', 'S', 'S']
big_blind = 0.4


class TestPreFlopHandCombinations:

    @pytest.mark.parametrize('num_list,expected_res', [
        ([14, 14, 13, 12, 10, 4], True),  # 4 high cards above 10 excluding paired cards
        ([14, 13, 12, 11, 9, 4], True),  # 4 high cards above 10 excluding paired cards
        ([14, 14, 13, 10, 9, 4], False),  # only 3 high cards if we exclude paired cards
        ([14, 14, 13, 13, 10, 2], False),  # 5 high cards >= 10
    ])
    def test_four_high_cards_above_10_with_an_ace(self, num_list, expected_res):
        pfhc = PreFlopHandCombinations(my_position, num_list, suit_list)
        pfhc.num_list = num_list
        actual_res = pfhc.four_high_cards_above_10_with_an_ace()
        assert actual_res == expected_res

    @pytest.mark.parametrize('num_list,suit_list,expected_res', [
        ([14, 13, 13, 9, 8, 4], ['S', 'C', 'H', 'C', 'S', 'C'], True),  # single suited ace
        ([14, 14, 13, 13, 12, 4], ['S', 'C', 'H', 'C', 'S', 'C'], True),  # double suited ace - same result as single suited for this function
        ([13, 13, 13, 9, 9, 4], ['S', 'C', 'H', 'C', 'S', 'C'], False),  # suited but not ace suited
        ([14, 13, 13, 9, 9, 4], ['S', 'C', 'H', 'C', 'H', 'C'], False),  # Just ace suited but not other card
    ])
    def test_single_suited_ace(self, num_list, suit_list, expected_res):
        pfhc = PreFlopHandCombinations(my_position, num_list, suit_list)
        pfhc.num_list = num_list
        pfhc.suit_list = suit_list
        actual_res = pfhc.single_suited_ace()
        assert actual_res == expected_res

    @pytest.mark.parametrize('suit_list,expected_res', [
        (['S', 'S', 'C', 'C', 'D', 'D'], True),
        (['S', 'S', 'C', 'C', 'C', 'D'], False),
    ])
    def test_triple_suited(self, suit_list, expected_res):
        pfhc = PreFlopHandCombinations(my_position, [1,1,1,1,1,1], suit_list)
        pfhc.num_list = num_list
        pfhc.suit_list = suit_list
        actual_res = pfhc.triple_suited()
        assert actual_res == expected_res

    @pytest.mark.parametrize('num_list,suit_list,expected_res', [
        ([14, 14, 10, 9, 8, 4], ['S', 'C', 'H', 'C', 'S', 'C'], False),  # not king in hand
        ([14, 14, 13, 13, 12, 4], ['S', 'C', 'H', 'C', 'S', 'C'], True),  # suited king
        ([13, 13, 13, 9, 9, 4], ['S', 'C', 'H', 'C', 'H', 'C'], True),  # double suited kings; should be same result as single suited for this function
        ([14, 13, 13, 9, 9, 4], ['S', 'C', 'H', 'S', 'D', 'S'], False),  # Just King suited but not other card
    ])
    def test_single_suited_king(self, num_list, suit_list, expected_res):
        pfhc = PreFlopHandCombinations(my_position, num_list, suit_list)
        pfhc.num_list = num_list
        pfhc.suit_list = suit_list
        actual_res = pfhc.single_suited_king()
        assert actual_res == expected_res

    @pytest.mark.parametrize('num_list,suit_list,expected_res', [
        ([14, 13, 13, 9, 8, 4], ['S', 'C', 'H', 'C', 'S', 'C'], False),  # single suited ace
        ([14, 14, 13, 13, 12, 4], ['S', 'C', 'H', 'C', 'S', 'C'], True),  # double suited ace
        ([13, 13, 13, 9, 9, 4], ['S', 'C', 'H', 'C', 'S', 'C'], False),  # No ace in hand
        ([14, 14, 13, 9, 9, 4], ['S', 'C', 'H', 'H', 'H', 'D'], False),  # Two aces but both not suited
        ([14, 14, 13, 9, 9, 4], ['S', 'C', 'H', 'S', 'H', 'D'], False),  # Single suited ace
    ])
    def test_double_suited_aces(self, num_list, suit_list, expected_res):
        pfhc = PreFlopHandCombinations(my_position, num_list, suit_list)
        pfhc.num_list = num_list
        pfhc.suit_list = suit_list
        actual_res = pfhc.double_suited_aces()
        assert actual_res == expected_res

    @pytest.mark.parametrize('num_list,suit_list,suited_ace,expected_res', [
        ([14, 13, 13, 9, 8, 4], ['S', 'C', 'H', 'C', 'S', 'C'], True, True),  # Double suited to Ace and King #Scenario1
        ([14, 13, 13, 9, 8, 4], ['S', 'S', 'H', 'C', 'S', 'H'], True, True),  # Double suited to Ace and King; second king suited #Scenario2
        ([14, 14, 13, 13, 8, 4], ['S', 'D', 'H', 'C', 'C', 'S'], True, True),  # Double suited to Ace and King; First ace and second king suited #Scenario3
        ([14, 13, 13, 9, 8, 4], ['S', 'C', 'D', 'S', 'S', 'S'], False, False),  # Single suited ace only
        ([14, 13, 13, 9, 8, 4], ['S', 'C', 'H', 'C', 'H', 'C'], False, False),  # Double suited Kings only
    ])
    def test_double_suited_ace_or_king_with_one_ace_suited(self, num_list, suit_list, suited_ace, expected_res):
        pfhc = PreFlopHandCombinations(my_position, num_list, suit_list)
        pfhc.suited_aces_f = suited_ace
        pfhc.num_list = num_list
        pfhc.suit_list = suit_list
        actual_res = pfhc.double_suited_ace_or_king_with_one_ace_suited()
        assert actual_res == expected_res

    @pytest.mark.parametrize('num_list,suit_list,expected_res', [
        ([13, 13, 9, 8, 4, 2], ['S', 'C', 'H', 'C', 'S', 'C'], (True, True)),  # Double suited Kings
        ([14, 13, 13, 8, 4, 2], ['S', 'C', 'H', 'C', 'S', 'C'], (True, True)),  # Suited ace and suited king
        ([14, 14, 12, 8, 4, 2], ['S', 'C', 'H', 'C', 'S', 'C'], (True, True)),  # Suited aces

        ([13, 13, 9, 8, 4, 2], ['S', 'D', 'H', 'C', 'S', 'C'], (True, False)),  # Single suited Kings
        ([14, 13, 9, 8, 4, 2], ['S', 'D', 'H', 'C', 'S', 'C'], (True, False)),  # Single suited Ace

        ([12, 12, 9, 8, 4, 2], ['S', 'D', 'H', 'C', 'S', 'C'], (False, False)),  # No aces or kings
        ([14, 14, 13, 12, 4, 2], ['S', 'D', 'H', 'C', 'C', 'C'], (False, False)),  # Aces and Kings but nothing suited
    ])
    def test_pair_of_kings_suited(self, num_list,suit_list,expected_res):
        pfhc = PreFlopHandCombinations(my_position, num_list, suit_list)
        pfhc.num_list = num_list
        pfhc.suit_list = suit_list
        actual_res = pfhc.pair_of_kings_suited()
        assert actual_res == expected_res

    @pytest.mark.parametrize('num_list,suit_list,triple_suited_f,expected_res', [
        ([14, 13, 13, 9, 8, 4], ['S', 'C', 'S', 'C', 'D', 'D'], True, True),  # triple suited to AK
        ([14, 10, 13, 9, 8, 4], ['S', 'C', 'S', 'C', 'D', 'D'], True, False),  # triple suited to A10 only
        ([14, 11, 13, 9, 8, 4], ['S', 'C', 'S', 'C', 'D', 'D'], True, True),  # triple suited to AJ exactly
        ([14, 10, 13, 9, 8, 4], ['S', 'S', 'S', 'C', 'D', 'D'], False, False),  # not triple suited
    ])
    def test_triple_suited_to_ace_jack(self, num_list, suit_list, triple_suited_f, expected_res):
        pfhc = PreFlopHandCombinations(my_position, num_list, suit_list)
        pfhc.num_list = num_list
        pfhc.suit_list = suit_list
        actual_res = pfhc.triple_suited_to_ace_jack()
        assert actual_res == expected_res

    @pytest.mark.parametrize('num_list,suit_list,expected_res', [
        ([11, 11, 10, 9, 8, 4], ['S', 'C', 'S', 'C', 'H', 'D'], True),  # Double suited to JJ
        ([11, 10, 10, 9, 8, 4], ['S', 'C', 'S', 'C', 'H', 'D'], False),  # Double suited to J10
    ])
    def test_double_suited_both_J_high_at_least(self, num_list,suit_list,expected_res):
        pfhc = PreFlopHandCombinations(my_position, num_list, suit_list)
        pfhc.num_list = num_list
        pfhc.suit_list = suit_list
        actual_res = pfhc.double_suited_both_J_high_at_least()
        assert actual_res == expected_res

    @pytest.mark.parametrize('suit_list,expected_res', [
        (['S', 'C', 'H', 'C', 'S', 'C'], True),  # double suited anything
        (['S', 'C', 'H', 'S', 'S', 'D'], False),  # single suited anything
        (['S', 'C', 'H', 'S', 'C', 'H'], True),  # triple suited anything
        (['S', 'C', 'C', 'C', 'C', 'C'], False),  # single suited
    ])
    def test_double_suited(self, suit_list, expected_res):
        pfhc = PreFlopHandCombinations(my_position, num_list, suit_list)
        pfhc.suit_list = suit_list
        actual_res = pfhc.double_suited()
        assert actual_res == expected_res

    @pytest.mark.parametrize('num_list,expected_res', [
        ([14, 14, 13, 9, 8, 4], 1),
        ([14, 10, 10, 9, 8, 4], 1),
        ([14, 14, 10, 10, 8, 4], 2),
        ([14, 10, 9, 9, 8, 4], 0),
        ([14, 10, 10, 9, 9, 4], 1),
    ])
    def test_no_of_pair_above_10(self, num_list, expected_res):
        pfhc = PreFlopHandCombinations(my_position, num_list, suit_list)
        pfhc.num_list = num_list
        actual_res = pfhc.no_of_pair_above_10()
        assert actual_res == expected_res

    @pytest.mark.parametrize('num_list,expected_res', [
        ([14, 13, 12, 7, 3, 2], True),  # One potential wrap to ace
        ([14, 11, 10, 7, 3, 2], True),  # Another potential wrap to ace
        ([13, 12, 11, 3, 2, 2], False),  # Wrap but not to ace
        ([14, 14, 13, 7, 3, 2], False),  # No wrap
    ])
    def test_wrap_to_ace(self, num_list, expected_res):
        pfhc = PreFlopHandCombinations(my_position, num_list, suit_list)
        pfhc.num_list = num_list
        actual_res = pfhc.wrap_to_ace()
        assert actual_res == expected_res

    @pytest.mark.parametrize('num_list,expected_res', [
        ([14, 13, 12, 7, 3, 2], 1),  # One wrap
        ([14, 13, 12, 7, 5, 4], 1),  # Two wraps, but second one is smaller than 9!
        ([14, 13, 12, 9, 2, 2], 2),  # Two wraps, both greater than 9
        ([14, 13, 12, 11, 2, 2], 4),  # Classic 4 wrap to ace
    ])
    def test_number_of_wraps_to_at_least_9(self, num_list, expected_res):
        pfhc = PreFlopHandCombinations(my_position, num_list, suit_list)
        pfhc.num_list = num_list
        actual_res = pfhc.number_of_wraps_to_at_least_9()
        assert actual_res == expected_res

    @pytest.mark.parametrize('num_list,expected_res', [
        ([14, 14, 13, 9, 8, 4], True),
        ([14, 10, 10, 9, 8, 4], False),
        ([14, 12, 12, 9, 8, 4], True),
        ([14, 14, 12, 12, 8, 4], True),
        ([14, 10, 9, 9, 8, 4], False),
        ([14, 10, 10, 9, 9, 4], False),
    ])
    def test_high_pair_at_least_Q(self, num_list, expected_res):
        pfhc = PreFlopHandCombinations(my_position, num_list, suit_list)
        pfhc.num_list = num_list
        actual_res = pfhc.high_pair_at_least_Q()
        assert actual_res == expected_res

    @pytest.mark.parametrize('num_list,expected_res', [
        ([14, 14, 13, 9, 8, 4], True),
        ([14, 10, 10, 9, 8, 4], True),
        ([14, 12, 12, 9, 8, 4], True),
        ([14, 14, 12, 12, 8, 4], True),
        ([14, 10, 9, 9, 8, 4], True),
        ([14, 10, 10, 9, 9, 4], True),
        ([14, 10, 13, 12, 9, 4], False),
        ([14, 10, 13, 12, 6, 6], False),
    ])
    def test_medium_pair_at_least_7(self, num_list, expected_res):
        pfhc = PreFlopHandCombinations(my_position, num_list, suit_list)
        pfhc.num_list = num_list
        actual_res = pfhc.medium_pair_at_least_7()
        assert actual_res == expected_res

    @pytest.mark.parametrize('num_list,expected_res', [
        ([14, 14, 13, 9, 8, 4], False),
        ([14, 14, 10, 10, 8, 4], True),
        ([11, 11, 10, 10, 3, 2], True),
        ([10, 10, 9, 9, 2, 2], False),
        ([14, 13, 12, 11, 10, 9], False),
    ])
    def test_two_pair_at_least_10(self, num_list, expected_res):
        pfhc = PreFlopHandCombinations(my_position, num_list, suit_list)
        pfhc.num_list = num_list
        actual_res = pfhc.two_pair_at_least_10()
        assert actual_res == expected_res

    @pytest.mark.parametrize('num_list,expected_res', [
        ([14, 14, 13, 9, 8, 4], True),  # two aces in my hand
        ([14, 13, 13, 9, 8, 4], False),  # single aces in my hand
        ([13, 13, 13, 9, 8, 4], False),  # No ace in my hand
    ])
    def test_aces_in_my_hand(self, num_list,expected_res):
        pfhc = PreFlopHandCombinations(my_position, num_list, suit_list)
        pfhc.num_list = num_list
        actual_res = pfhc.aces_in_my_hand()
        assert actual_res == expected_res

    @pytest.mark.parametrize('num_list,expected_res', [
        ([14, 13, 12, 9, 8, 4], 3),  # three unique nums above 10
        ([14, 13, 13, 9, 8, 4], 2),  # two unique nums above 10
        ([9, 8, 8, 8, 7, 4], 0),  # no unique nums above 10
    ])
    def test_number_of_cards_above_10_in_my_hand(self, num_list,expected_res):
        pfhc = PreFlopHandCombinations(my_position, num_list, suit_list)
        pfhc.num_list = num_list
        actual_res = pfhc.number_of_cards_above_10_in_my_hand()
        assert actual_res == expected_res

    @pytest.mark.parametrize('num_list,expected_res', [
        ([14, 14, 13, 9, 8, 4], 1),
        ([14, 14, 10, 10, 8, 4], 2),
        ([14, 12, 10, 9, 8, 4], 0),
        ([14, 14, 14, 12, 8, 4], 1),
    ])
    def test_no_of_pairs_in_my_hand(self, num_list, expected_res):
        pfhc = PreFlopHandCombinations(my_position, num_list, suit_list)
        pfhc.num_list = num_list
        actual_res = pfhc.no_of_pairs_in_my_hand()
        assert actual_res == expected_res

    @pytest.mark.parametrize('num_list,expected_res', [
        ([14, 13, 12, 11, 2, 2], True),  # no gap
        ([14, 13, 11, 10, 2, 2], True),  # one gapper
        ([14, 13, 10, 9, 2, 2], True),  # two gapper
        ([14, 13, 9, 8, 8, 8], False),  # three gapper together (should fail)
        ([14, 13, 10, 9, 8, 8], True),  # three gapper not together (should pass)
        ([5, 4, 3, 2, 2, 2], False),  # no gap but smallest card is smaller than 4
        ([6, 5, 4, 3, 2, 2], False),  # one gap but smallest card is smaller than 4
    ])
    def test_four_running_cards_with_at_most_three_gap_generator(self, num_list,expected_res):
        pfhc = PreFlopHandCombinations(my_position, num_list, suit_list)
        pfhc.num_list = num_list
        actual_res = pfhc.four_running_cards_with_at_most_three_gap_generator()
        assert actual_res == expected_res

    @pytest.mark.parametrize('num_list,expected_res', [
        ([14, 13, 12, 2, 2, 2], True),  # no gap
        ([14, 12, 11, 2, 2, 2], True),  # one gap
        ([14, 11, 9, 2, 2, 2], True),  # three gap, but three gaps not between two numbers
        ([14, 10, 9, 2, 2, 2], False),  # three gap, but they are between two numbers
        ([14, 11, 3, 2, 2, 2], False),  # no three running cards
    ])
    def test_three_running_cards_with_at_most_three_gaps(self, num_list,expected_res):
        pfhc = PreFlopHandCombinations(my_position, num_list, suit_list)
        pfhc.num_list = num_list
        actual_res = pfhc.three_running_cards_with_at_most_three_gaps()
        assert actual_res == expected_res

    @pytest.mark.parametrize('num_list,expected_res', [
        ([14, 13, 12, 2, 2, 2], False),  # no 4 cards running
        ([14, 13, 12, 11, 2, 2], True),  # 4 cards running no gap
        ([14, 13, 12, 10, 2, 2], True),  # 4 cards running one gap
        ([14, 13, 12, 9, 2, 2], False),  # 4 cards running two gap
        ([14, 14, 13, 13, 12, 11], True),  # 4 cards running with dupes
    ])
    def test_four_card_wrap_with_at_most_one_gap(self, num_list,expected_res):
        pfhc = PreFlopHandCombinations(my_position, num_list, suit_list)
        pfhc.num_list = num_list
        actual_res = pfhc.four_card_wrap_with_at_most_one_gap()
        assert actual_res == expected_res

    @pytest.mark.parametrize('num_list,double_suited_f,four_card_wrap_with_at_most_one_gap_f,expected_res', [
        ([10, 9, 8, 7, 6, 6], True, True, True),  # all requirements met
        ([10, 9, 8, 7, 6, 5], True, True, False),  # no pair
        ([10, 9, 8, 7, 6, 6], False, True, False),  # not double suited
        ([10, 9, 8, 7, 6, 6], True, False, False),  # no four card wrap
    ])
    def test_four_card_wrap_with_at_most_one_gap_with_pair_double_suited(self, num_list, double_suited_f,
                                                                         four_card_wrap_with_at_most_one_gap_f, expected_res):
        pfhc = PreFlopHandCombinations(my_position, num_list, suit_list)
        pfhc.num_list = num_list
        pfhc.double_suited_f = double_suited_f
        pfhc.four_card_wrap_with_at_most_one_gap_f = four_card_wrap_with_at_most_one_gap_f
        actual_res = pfhc.four_card_wrap_with_at_most_one_gap_with_pair_double_suited()
        assert actual_res == expected_res

    @pytest.mark.parametrize('five_running_cards_one_gap_one_pair,six_running_cards_at_most_two_gaps,'
                             'four_card_wrap_with_at_most_one_gap_with_pair_double_suited_f,expected_res', [
        (True, True, True, True),  # all requirements met
        (False, False, True, True),  # at least one combo is met
        (False, False, False, False),  # none of the combos are met
    ])
    def test_six_cards_connected_generator(self, five_running_cards_one_gap_one_pair,six_running_cards_at_most_two_gaps,
                                           four_card_wrap_with_at_most_one_gap_with_pair_double_suited_f,expected_res):
        pfhc = PreFlopHandCombinations(my_position, num_list, suit_list)
        pfhc.five_running_cards_one_gap_one_pair = five_running_cards_one_gap_one_pair
        pfhc.six_running_cards_at_most_two_gaps = six_running_cards_at_most_two_gaps
        pfhc.four_card_wrap_with_at_most_one_gap_with_pair_double_suited_f = four_card_wrap_with_at_most_one_gap_with_pair_double_suited_f
        actual_res = pfhc.six_cards_connected_generator()
        assert actual_res == expected_res

    @pytest.mark.parametrize('num_list,no_of_pairs_in_my_hand_f,expected_res', [
        ([14, 14, 13, 12, 12, 2], 5, (True, False, False, False)),  # three_running_cards_no_gap_two_pair
        ([14, 13, 12, 11, 10, 2], 0, (False, False, False, False)),  # three_running_cards_no_gap no pair
        ([14, 14, 12, 11, 11, 2], 1, (False, False, False, False)),  # three_running_cards one _gap_two_pair
        ([11, 10, 9, 8, 8, 2], 1, (False, True, False, False)),  # four_running_cards_no_gap_one_pair
        ([11, 10, 7, 6, 6, 2], 1, (False, False, False, False)),  # four_running_cards one _gap_one_pair
        ([11, 10, 8, 7, 6, 6], 1, (False, False, True, False)),  # five_running_cards_one_gap_one_pair
        ([11, 10, 8, 6, 5, 5], 1, (False, False, True, False)),  # five_running_cards two _gap_one_pair
        ([12, 12, 11, 10, 10, 2], 2, (True, False, False, False)),  # three_running_cards no _gap_ two pair
        ([12, 11, 10, 9, 8, 7], 0, (False, False, False, True)),  # six_running_cards no gaps
        ([12, 11, 10, 9, 8, 5], 0, (False, False, False, True)),  # six_running_cards two gaps
        ([12, 11, 10, 9, 8, 4], 0, (False, False, False, False)),  # six_running_cards three gaps
    ])
    def test_running_cards_with_pairs(self, num_list, no_of_pairs_in_my_hand_f, expected_res):
        pfhc = PreFlopHandCombinations(my_position, num_list, suit_list)
        pfhc.num_list = num_list
        pfhc.no_of_pairs_in_my_hand_f = no_of_pairs_in_my_hand_f
        actual_res = pfhc.running_cards_with_pairs()
        assert actual_res == expected_res

    @pytest.mark.parametrize('num_list,expected_res', [
        ([10, 10, 9, 8, 3, 2], (True, True)),  # 3 card wrap plus pair in my hand
        ([11, 10, 7, 3, 2, 2], (True, False)),  # 3 card wrap only in my hand (reminder: smallest wrap card has to be larger than 7)
        #
        ([13, 11, 11, 10, 9, 9], (True, True)),  # example of hand in bot
        ([10, 9, 8, 3, 3, 2], (True, False)),  # 3 card wrap with pair but pair is not one of the wrap making cards
    ])
    def test_three_card_wrap_and_three_card_wrap_plus_pair(self, num_list, expected_res):
        """
        As a gentle reminder, I will only consider 4 card wraps as wraps- after the epiphany that I encountered
        3 card wraps are far inferior to 4 card wraps.
        """
        pfhc = PreFlopHandCombinations(my_position, num_list, suit_list)
        pfhc.num_list = num_list
        actual_res = pfhc.three_card_wrap_and_three_card_wrap_plus_pair()
        assert actual_res == expected_res

    @pytest.mark.parametrize('num_list,double_suited_f,expected_res', [
        ([14, 14, 13, 12, 11, 10], True, True),  # all 6 cards 10 or above and double suited
        ([14, 14, 13, 12, 11, 9], True, False),  # not all 6 cards above 10 and double suited
        ([14, 14, 13, 12, 11, 10], False, False),  # all 6 cards above 10  but not double suited
    ])
    def test_all_six_cards_above_10_ds(self, num_list,double_suited_f,expected_res):
        pfhc = PreFlopHandCombinations(my_position, num_list, suit_list)
        pfhc.num_list = num_list
        pfhc.double_suited_f = double_suited_f
        actual_res = pfhc.all_six_cards_above_10_ds()
        assert actual_res == expected_res

    @pytest.mark.parametrize('num_list,expected_res', [
        ([14, 14, 13, 12, 11, 10], True),  # all 6 cards 10 or above
        ([14, 14, 13, 12, 11, 9], False),  # not all 6 cards 10 or above
    ])
    def test_all_six_cards_above_10_only(self, num_list, expected_res):
        pfhc = PreFlopHandCombinations(my_position, num_list, suit_list)
        pfhc.num_list = num_list
        actual_res = pfhc.all_six_cards_above_10_only()
        assert actual_res == expected_res

    @pytest.mark.parametrize('aces_in_my_hand_f,single_suited_ace_f,double_suited_f,'
                             'number_of_unique_nums_above_10_in_my_hand_f,expected_res', [
        (True, True, True, 4, True),  # all conditions met
        (True, True, True, 3, False),  # all conditions met except number of unique nums in hand is < 4
        (True, True, False, 4, False),  # all conditions met except not double suited
    ])
    def test_aces_with_other_high_cards_double_suited(self, aces_in_my_hand_f,single_suited_ace_f,double_suited_f,
                                                      number_of_unique_nums_above_10_in_my_hand_f,expected_res):
        pfhc = PreFlopHandCombinations(my_position, num_list, suit_list)
        pfhc.aces_in_my_hand_f = aces_in_my_hand_f
        pfhc.single_suited_ace_f = single_suited_ace_f
        pfhc.double_suited_f = double_suited_f
        pfhc.number_of_unique_nums_above_10_in_my_hand_f = number_of_unique_nums_above_10_in_my_hand_f
        actual_res = pfhc.aces_with_other_high_cards_double_suited()
        assert actual_res == expected_res

    @pytest.mark.parametrize('aces_in_my_hand_f,single_suited_ace_f,double_suited_f,'
                             'no_of_pair_above_10_f,expected_res', [
                                 (True, True, True, 2, True),  # all conditions met
                                 (True, True, True, 1, False),  # all conditions met except no_of_pair_above_10_f < 2
                                 (True, True, False, 2, False),  # all conditions met except not double suited
                             ])
    def test_aces_with_one_other_high_pair_double_suited(self, aces_in_my_hand_f, single_suited_ace_f, double_suited_f,
                                                      no_of_pair_above_10_f, expected_res):
        pfhc = PreFlopHandCombinations(my_position, num_list, suit_list)
        pfhc.aces_in_my_hand_f = aces_in_my_hand_f
        pfhc.single_suited_ace_f = single_suited_ace_f
        pfhc.double_suited_f = double_suited_f
        pfhc.no_of_pair_above_10_f = no_of_pair_above_10_f
        actual_res = pfhc.aces_with_one_other_high_pair_double_suited()
        assert actual_res == expected_res


class TestShouldWePlayThisPreFlopHand:

    @pytest.mark.parametrize('double_suited_ace_or_king_with_one_ace_suited_f,four_high_cards_above_10_with_an_ace_f,wrap_to_ace_f,'
                             'number_of_wraps_to_at_least_9_f,high_pair_at_least_Q_f,'
                             'triple_suited_to_ace_jack_f,single_suited_ace_f,double_suited_f,'
                             'medium_pair_at_least_7_f,single_suited_king_f,double_suited_both_J_high_at_least_f,'
                             'no_of_pair_above_10_f,expected_res', [
        (True, True, True, True, True, True, True, True, True, True, True, 1, True),  # all pillars marked as True
    ])
    def test_does_my_hand_meet_5k_strat(self, double_suited_ace_or_king_with_one_ace_suited_f,four_high_cards_above_10_with_an_ace_f,wrap_to_ace_f,
                                        number_of_wraps_to_at_least_9_f,high_pair_at_least_Q_f, triple_suited_to_ace_jack_f,
                                        single_suited_ace_f,double_suited_f, medium_pair_at_least_7_f,single_suited_king_f,
                                        double_suited_both_J_high_at_least_f, no_of_pair_above_10_f,expected_res):

        # TO DO - ADD OTHER CASES. Only doing the one at the moment where everything passes!
        swptpfh = ShouldWePlayThisPreFlopHand(5, [1, 1, 1, 1, 1, 1], ['S', 'S', 'S', 'S', 'S', 'S'])
        swptpfh.double_suited_ace_or_king_with_one_ace_suited_f = double_suited_ace_or_king_with_one_ace_suited_f
        swptpfh.four_high_cards_above_10_with_an_ace_f = four_high_cards_above_10_with_an_ace_f
        swptpfh.wrap_to_ace_f = wrap_to_ace_f
        swptpfh.number_of_wraps_to_at_least_9_f = number_of_wraps_to_at_least_9_f
        swptpfh.high_pair_at_least_Q_f = high_pair_at_least_Q_f
        swptpfh.triple_suited_to_ace_jack_f = triple_suited_to_ace_jack_f
        swptpfh.single_suited_ace_f = single_suited_ace_f
        swptpfh.double_suited_f = double_suited_f
        swptpfh.medium_pair_at_least_7_f = medium_pair_at_least_7_f
        swptpfh.single_suited_king_f = single_suited_king_f
        swptpfh.double_suited_both_J_high_at_least_f = double_suited_both_J_high_at_least_f
        swptpfh.no_of_pair_above_10_f = no_of_pair_above_10_f

        actual_res = swptpfh.does_my_hand_meet_5k_strat()
        assert actual_res == expected_res
